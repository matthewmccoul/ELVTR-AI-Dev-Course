#!/usr/bin/env bash
# Ask several agents for a consultation at the same time and wait for all of them. Only the Producer has this command.
# Usage: orchestration/consult_batch.sh <agent> <brief.md> <label> [<agent> <brief.md> <label> ...]    (three words per consultation)
# Each consultation is one run of orchestration/invoke_agent.sh (labels contain -consult-), so every guard there still applies
# (allowed consult roles, task budget, label prefix, validation, ledger row, the consultation's read-only tools and cost cap).
# The consultations run concurrently. Output: one block per consultation (label, exit code, the end of the agent's reply, which
# ends with CONSULT-REPLY: ...). Exit 0 only if every consultation exited 0.
set -uo pipefail
cd "$(dirname "$0")/.."
usage() { echo "usage: $0 <agent> <brief.md> <label> [<agent> <brief.md> <label> ...]" >&2; exit 2; }
[[ $# -ge 3 && $(( $# % 3 )) -eq 0 ]] || usage
N=$(( $# / 3 ))
MAXPAR="${DD_MAX_PARALLEL_CONSULTS:-12}"
(( N <= MAXPAR )) || { echo "at most ${MAXPAR} consultations per batch (you gave ${N}): send the rest in a later batch" >&2; exit 2; }
[[ -n "${DD_LABEL_PREFIX:-}" ]] || { echo "pipeline guard: refused: this run was not started by run_pipeline.py (no label prefix)" >&2; exit 6; }
declare -a AG BR LB
declare -A SEEN
i=0
while [[ $# -gt 0 ]]; do
  AG[$i]="$1"; BR[$i]="$2"; LB[$i]="$3"; shift 3
  [[ -f "${BR[$i]}" ]] || { echo "brief not found: ${BR[$i]}" >&2; exit 2; }
  [[ "${LB[$i]}" == *-consult-* ]] || { echo "the label ${LB[$i]} must contain -consult-" >&2; exit 2; }
  [[ -z "${SEEN[${LB[$i]}]:-}" ]] || { echo "the label ${LB[$i]} is listed twice" >&2; exit 2; }
  SEEN[${LB[$i]}]=1
  i=$(( i + 1 ))
done
OUT="$(mktemp -d)"
trap 'rm -rf "$OUT"' EXIT
PIDS=()
for (( k = 0; k < N; k++ )); do
  ( orchestration/invoke_agent.sh "${AG[$k]}" "${BR[$k]}" "${LB[$k]}" --staged >"$OUT/$k.out" 2>&1; echo $? >"$OUT/$k.rc" ) &
  PIDS+=($!)
done
for p in "${PIDS[@]}"; do wait "$p" 2>/dev/null; done
FAILED=0
for (( k = 0; k < N; k++ )); do
  RC="$(cat "$OUT/$k.rc" 2>/dev/null || echo 1)"
  echo "=== consultation $(( k + 1 )) of ${N}: ${LB[$k]} (${AG[$k]}, brief ${BR[$k]}) exit=${RC} ==="
  tail -c 1500 "$OUT/$k.out" 2>/dev/null
  echo
  [[ "$RC" == "0" ]] || FAILED=$(( FAILED + 1 ))
done
echo "=== batch: ${N} consultations, ${FAILED} did not exit 0 ==="
(( FAILED == 0 ))
