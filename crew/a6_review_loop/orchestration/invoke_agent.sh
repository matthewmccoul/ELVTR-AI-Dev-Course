#!/usr/bin/env bash
# Run one named agent as an independent headless Claude Code session (separate process, separate log).
# Orchestration v2 (definition-software-engineer; fixes listed in agent_design/versions/orchestration_v2/CHANGELOG.md).
# Usage: orchestration/invoke_agent.sh <agent-name> <task-brief.md> <run-label> [--staged] [--timeout <s>]
#   --staged : load agents from agent_design/development_candidates/ via --agents (session-only;
#              does NOT activate them in .claude/agents/). Definition-readiness TEST use only.
#   --timeout: wall-clock limit for THIS run. Default: DD_TIMEOUT_S if set, else 3600 for an outer run,
#              1500 for a nested run. DD_TIMEOUT_S is NOT passed to nested runs; each nested run is
#              also capped by the outer run's deadline (DD_RUNNER_DEADLINE) so it cannot outlive its parent.
# Before every run the relevant agent set is validated (validate_agents.py, with a cross-set name check);
# any error aborts the run with the validator report on stderr.
# Log: agent_design/tests/logs/<run-label>__<UTC timestamp>.json (never overwritten).
# Ledger: one row per run in agent_design/tests/run_ledger.csv, incl. UTC time, staged flag and the SHA-256 of
#         the agent file and brief computed before the run.
# Permissions: no permission-mode override; tools granted only via orchestration/allowlists.json.
# Optional env: DD_MAX_BUDGET_USD (passes --max-budget-usd; only if the user set a budget).
# Pipeline guard (added 2026-11-08 for the content pipeline): every run must come from run_pipeline.py.
#   DD_STEP_LAUNCH=1     set only by run_pipeline.py when it starts the Producer for one box of the diagram;
#                        that launch may only start development-producer.
#   DD_ALLOWED_AGENTS    the roles the Producer may dispatch in that box (pipeline.json); inherited by the
#                        Producer's commands. Roles the Producer starts get an empty list, so they dispatch nobody.
#   DD_LABEL_PREFIX      every label must start with it (task and step), so the ledger maps each run to its box.
#   DD_TASK_PREFIX, DD_TASK_BUDGET_USD  refuse to start a run once the task's ledger total reaches the budget
#                        the user approved.
#   Sub-agents (fork): in a box whose roles include development-coder, the Software Engineer may start it (up to DD_MAX_PARALLEL at
#                        once, through orchestration/dispatch_batch.sh); a coder starts nobody.
#   DD_ASK_AGENTS       set only by run_pipeline.py, for one run at the top level (depth 0): the user's "tell/ask producer ..." named this agent and
#                        the program validated the request. A read-only question run (label contains -askagent-), like a consultation: haiku,
#                        Read/Glob/Grep, the consultation cost cap, the same task budget. Never passed to nested runs.
#   A run without these variables is refused (exit 6).
set -euo pipefail
cd "$(dirname "$0")/.."
usage() { echo "usage: $0 <agent> <brief> <label> [--staged] [--timeout <s>]" >&2; exit 2; }
[[ $# -ge 3 ]] || usage
AGENT="$1"; BRIEF="$2"; LABEL="$3"; shift 3
# flog <kind> <summary> [evidence...]: add one entry to the task's failure log (orchestration/failure_log.py).
# Best effort: it never changes this script's exit code. Only runs when run_pipeline.py gave a task prefix.
flog() {
  local kind="$1" summary="$2"; shift 2
  [[ -n "${DD_TASK_PREFIX:-}" ]] || return 0
  python3 -I orchestration/failure_log.py append --task "${DD_TASK_PREFIX%-}" --label "$LABEL" --box "${DD_BOX:-}" \
    --agent "$AGENT" --kind "$kind" --summary "$summary" --evidence "$@" --action "this run was refused or failed; see the evidence" \
    >/dev/null 2>&1 || true
}
STAGED=False; TMO_ARG=""
while [[ $# -gt 0 ]]; do
  case "$1" in
    --staged) STAGED=True; shift ;;
    --timeout) [[ $# -ge 2 && "$2" =~ ^[0-9]+$ ]] || usage; TMO_ARG="$2"; shift 2 ;;
    *) usage ;;
  esac
done
[[ -f "$BRIEF" ]] || { echo "brief not found: $BRIEF" >&2; flog guard-refusal "brief not found: $BRIEF"; exit 2; }
[[ "$LABEL" =~ ^[A-Za-z0-9._-]+$ ]] || { echo "bad label" >&2; flog guard-refusal "bad label: $LABEL" "$BRIEF"; exit 2; }

# --- pipeline guard: only run_pipeline.py's Producer, and only the roles allowed in the current box ---
guard() { echo "pipeline guard: refused: $*" >&2; flog guard-refusal "pipeline guard refused: $*" "$BRIEF"; exit 6; }
MODE=work   # work = a normal job; consult = a read-only consultation; flag = a high-cost-flag assessment; ask = a read-only question the USER put to one agent
if [[ "${DD_STEP_LAUNCH:-}" == "1" ]]; then
  [[ "$AGENT" == "development-producer" ]] || guard "run_pipeline.py may only launch development-producer"
  CHILD_ALLOWED="${DD_ALLOWED_AGENTS:-}"; CHILD_CONSULT="${DD_CONSULT_AGENTS:-}"; CHILD_FLAG="${DD_FLAG_AGENTS:-}"   # the Producer gets the lists; its own children get none
else
  [[ -n "${DD_ALLOWED_AGENTS+x}" ]] || guard "this run was not started by run_pipeline.py"
  case " ${DD_ALLOWED_AGENTS} " in
    *" ${AGENT} "*) ;;
    *) if [[ " ${DD_CONSULT_AGENTS:-} " == *" ${AGENT} "* && "$LABEL" == *-consult-* ]]; then MODE=consult
       elif [[ " ${DD_FLAG_AGENTS:-} " == *" ${AGENT} "* && "$LABEL" == *-flag-* ]]; then MODE=flag
       # ask: set only by run_pipeline.py itself (never inherited: the depth must be 0, so no agent's own command can start one) when the user's
       # "tell/ask producer ..." names an action the Producer requested and the program validated. One named agent, read-only, like a consultation.
       elif [[ " ${DD_ASK_AGENTS:-} " == *" ${AGENT} "* && "$LABEL" == *-askagent-* && "${DD_RUNNER_DEPTH:-0}" == "0" ]]; then MODE=ask
       else guard "${AGENT} may not work in this box of the diagram (allowed here: ${DD_ALLOWED_AGENTS:-nobody}; consultations need a label containing -consult-, flag assessments -flag-, the user's questions -askagent-)"; fi ;;
  esac
  CHILD_ALLOWED=""; CHILD_CONSULT=""; CHILD_FLAG=""
  # Sub-agent rule (goal-oriented Software Engineer): in a box that allows development-coder, the Software Engineer may start it
  # (through orchestration/dispatch_batch.sh). The coder gets an empty list, so it dispatches nobody. No other role gets children.
  if [[ "$AGENT" == "development-software-engineer" && "$MODE" == "work" && " ${DD_ALLOWED_AGENTS} " == *" development-coder "* ]]; then
    CHILD_ALLOWED="development-coder"
  fi
fi
[[ -n "${DD_LABEL_PREFIX:-}" && "$LABEL" == "${DD_LABEL_PREFIX}"* ]] || guard "label must start with ${DD_LABEL_PREFIX:-<unset>}"
# DD_REQUIRE_IN_BRIEF (set by run_pipeline.py for boxes that must carry earlier findings forward): a job's brief must list
# every path named here. A brief that leaves one out is refused with a message saying which, so the Producer can add them.
if [[ "$MODE" == "work" && -n "${DD_REQUIRE_IN_BRIEF:-}" ]]; then
  MISSING=""
  for REQ in ${DD_REQUIRE_IN_BRIEF}; do grep -qF -- "$REQ" "$BRIEF" || MISSING="${MISSING} ${REQ}"; done
  [[ -z "$MISSING" ]] || guard "the brief ${BRIEF} must list these paths (earlier findings the crew carries forward), and does not:${MISSING}. Add them (a line each, saying what the file is) and run the same command again; nothing else in the brief needs to change"
fi
if [[ -n "${DD_TASK_BUDGET_USD:-}" ]]; then
  python3 -I orchestration/ledger_total.py "${DD_TASK_PREFIX:?}" --max "$DD_TASK_BUDGET_USD" >/dev/null \
    || guard "this task has reached its approved budget of ${DD_TASK_BUDGET_USD} USD"
fi

# --- timeout: outer default 3600s; nested runs never inherit the parent's DD_TIMEOUT_S ---
DEPTH="${DD_RUNNER_DEPTH:-0}"
if [[ "$DEPTH" == "0" ]]; then DEF_TMO=3600; else DEF_TMO=1500; fi
TMO="${TMO_ARG:-${DD_TIMEOUT_S:-$DEF_TMO}}"
NOW="$(date -u +%s)"
if [[ -n "${DD_RUNNER_DEADLINE:-}" ]]; then
  LEFT=$(( DD_RUNNER_DEADLINE - NOW - 60 ))
  (( LEFT > 0 )) || { echo "parent run deadline reached; refusing nested run" >&2; flog guard-refusal "parent run deadline reached; nested run refused" "$BRIEF"; exit 4; }
  (( TMO > LEFT )) && TMO=$LEFT
fi
DEADLINE=$(( NOW + TMO ))

# --- validation of the agent set this run will load ---
ACTIVE=.claude/agents; CAND=agent_design/development_candidates
run_validator() {  # args: validator args...
  local out
  if ! out="$(python3 -I orchestration/validate_agents.py "$@")"; then
    echo "agent validation failed; run aborted:" >&2; echo "$out" >&2; flog guard-refusal "agent validation failed; run aborted: $(echo "$out" | head -c 600)" "$BRIEF"; exit 5
  fi
}
EXTRA=()
if [[ "$STAGED" == "True" ]]; then
  run_validator "$CAND" development- --against "$ACTIVE"
  AGENTS_JSON="$(python3 -I orchestration/staged_agents_json.py)"
  EXTRA+=(--agents "$AGENTS_JSON")
  if [[ -f "$CAND/${AGENT}.md" ]]; then AFILE="$CAND/${AGENT}.md"; else AFILE="$ACTIVE/${AGENT}.md"; fi
  KEY="$AGENT"; python3 -I -c "import json,sys;a=json.load(open('orchestration/allowlists.json'));sys.exit(0 if sys.argv[1] in a else 1)" "$KEY" || KEY="_staged_default"
else
  [[ -f "$ACTIVE/${AGENT}.md" ]] || { echo "agent not active: $AGENT" >&2; flog guard-refusal "agent not active: $AGENT" "$BRIEF"; exit 2; }
  run_validator "$ACTIVE" definition-,development- --against "$CAND"
  AFILE="$ACTIVE/${AGENT}.md"; KEY="$AGENT"
fi
[[ -f "$AFILE" ]] || { echo "agent file not found for $AGENT" >&2; flog guard-refusal "agent file not found for $AGENT" "$BRIEF"; exit 2; }
ASHA="$(sha256sum "$AFILE" | cut -d' ' -f1)"; BSHA="$(sha256sum "$BRIEF" | cut -d' ' -f1)"
ALLOW="$(python3 -I -c "import json,sys;a=json.load(open('orchestration/allowlists.json'));print(a.get(sys.argv[1], a['_test_default']))" "$KEY")"
CAP="${DD_MAX_BUDGET_USD:-}"
[[ "$MODE" == "consult" || "$MODE" == "ask" ]] && CAP="${DD_CONSULT_BUDGET_USD:-0.30}"   # a consultation is a few questions, not a job
[[ -n "$CAP" ]] && EXTRA+=(--max-budget-usd "$CAP")
MODEL="$(python3 -I -c "import json,sys;m=json.load(open('orchestration/models.json'));print(m.get(sys.argv[1], m['_default']))" "$AGENT")"
[[ "$MODE" == "consult" || "$MODE" == "ask" ]] && MODEL="haiku"   # a consultation is one short, read-only question: always the cheap model, whatever the agent normally runs on

TS="$(date -u +%Y%m%dT%H%M%SZ)"
LOG="agent_design/tests/logs/${LABEL}__${TS}.json"
[[ -e "$LOG" ]] && { echo "log exists, refusing overwrite: $LOG" >&2; flog guard-refusal "log exists, refusing overwrite: $LOG" "$LOG"; exit 3; }
# Deny rules for this agent (allowlists.json "_deny"): paths it may not read even though it holds Read.
DENY="$(python3 -I -c "import json,sys;a=json.load(open('orchestration/allowlists.json')).get('_deny',{});print(a.get(sys.argv[1],''))" "$KEY")"
[[ -n "$DENY" ]] && EXTRA+=(--disallowedTools "$DENY")
# An agent with deny rules may not read work/<task>/briefs/ (it holds the briefs for the other agents). It gets a copy of its own brief in
# work/<task>/review_briefs/ and reads that one (the prompt below names the copy, never the original): a consultation brief written by the Producer is handled here, a reviewer's by run_pipeline.py.
[[ -n "$DENY" && "$BRIEF" == "$PWD"/* ]] && BRIEF="${BRIEF#"$PWD"/}"   # an absolute path to a brief in this folder is the same brief
if [[ -n "$DENY" && "$BRIEF" == work/*/briefs/* ]]; then
  CDIR="${BRIEF%/briefs/*}/review_briefs"; mkdir -p "$CDIR"
  cp -f -- "$BRIEF" "$CDIR/$(basename "$BRIEF")"; BRIEF="$CDIR/$(basename "$BRIEF")"
fi
PROMPT="You are running as agent '${AGENT}'. Task label: ${LABEL}. Read and execute the task brief at ${BRIEF}. Write outputs only to the paths the brief names, using each path exactly as written (relative to the current folder, never turned into an absolute path), then confirm every file exists with ls. You cannot ask the user anything and you cannot record user approvals. End with: STATUS (done|blocked|needs-revision), OUTPUTS (paths), ISSUES."
if [[ "$MODE" == "consult" ]]; then
  PROMPT="You are being CONSULTED as agent '${AGENT}', not given a job. Read the consultation brief at ${BRIEF}. You have read-only tools; write no files. The Producer sees no job for you in this task and asks whether you disagree. Answer briefly and end with exactly one line: CONSULT-REPLY: AGREE (no job for me now) or CONSULT-REPLY: DISAGREE (job: <what you would do and why>)."
fi
if [[ "$MODE" == "ask" ]]; then
  PROMPT="You are being ASKED a question as agent '${AGENT}' by the user (relayed by run_pipeline.py), not given a job. Task label: ${LABEL}. Read the brief at ${BRIEF}. You have read-only tools; write no files. Answer the question plainly and directly, in your own voice, in about 200 words or fewer. If you do not know, or cannot read what you need, say so; never invent. End with: STATUS: done."
fi
[[ "$MODE" == "consult" || "$MODE" == "ask" ]] && ALLOW="Read Glob Grep"
set +e
set -C   # noclobber: the redirect itself refuses to overwrite an existing log
env -u DD_TIMEOUT_S -u DD_STEP_LAUNCH -u DD_ASK_AGENTS DD_ALLOWED_AGENTS="$CHILD_ALLOWED" DD_CONSULT_AGENTS="$CHILD_CONSULT" DD_FLAG_AGENTS="$CHILD_FLAG" \
  DD_RUNNER_DEPTH=$(( DEPTH + 1 )) DD_RUNNER_DEADLINE="$DEADLINE" \
  timeout --kill-after=30 "$TMO" claude -p "${EXTRA[@]}" --model "$MODEL" --agent "$AGENT" --allowedTools "$ALLOW" \
  --output-format json "$PROMPT" > "$LOG"
RC=$?
set +C
set -e
python3 -I orchestration/log_summary.py "$LOG" "$AGENT" "$LABEL" "$BRIEF" "$RC" "$TS" "$STAGED" "$AFILE" "$ASHA" "$BSHA" "$TMO"
if [[ $RC -eq 124 || $RC -eq 137 ]]; then
  flog timeout "the run was stopped after its time limit of ${TMO}s (exit code $RC)" "$LOG" "$BRIEF"
elif [[ $RC -ne 0 ]]; then
  flog exit "the run ended with exit code $RC" "$LOG" "$BRIEF"
fi
exit $RC
