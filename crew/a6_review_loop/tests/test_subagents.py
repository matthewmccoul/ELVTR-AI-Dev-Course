#!/usr/bin/env python3
"""Free test of the fork's goal-oriented Software Engineer workflow: the sub-agent rule in orchestration/invoke_agent.sh,
orchestration/dispatch_batch.sh (at most 4 coders at once), locked ledger writes, and the S0 / S1 / R boxes in run_pipeline.py.
Standard library only. It copies this folder to a temporary folder and uses tests/fake_claude/claude (spends nothing).
Usage: python3 tests/test_subagents.py     Exit 0 only if every check passes."""
import csv, json, os, pathlib, shutil, subprocess, sys, tempfile, time

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent
fails, checks = [], 0


def check(name, cond, detail=""):
    global checks
    checks += 1
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else f"   <- {detail}"))
    if not cond:
        fails.append(name)


tmp = pathlib.Path(tempfile.mkdtemp(prefix="subagent_test_"))
T = tmp / "copy"
shutil.copytree(SRC, T, ignore=shutil.ignore_patterns("pipeline_state", "work", "tests", "__pycache__", "tests_logs"))
(T / "agent_design" / "tests").mkdir(parents=True, exist_ok=True)
plan_f, log_f = tmp / "plan.json", tmp / "dispatch_log.txt"
(tmp / "fixtures").mkdir()
(tmp / "fixtures" / "anthropic.md").write_text("""| Model | Base input tokens | 5m cache writes | 1h cache writes | Cache hits and refreshes | Output tokens |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Claude Sonnet 5.5 | $2 / MTok | $2.50 / MTok | $4 / MTok | $0.10 / MTok<sup>2</sup> | $10 / MTok |
| Claude Haiku 5.5 (for prompts up to 100,000 tokens) | $0.10 / MTok | $0.125 / MTok | $0.20 / MTok | $0.01 / MTok | $0.50 / MTok |
| Claude Haiku 5.5 (for prompts over 100,000 tokens) | $0.50 / MTok | $0.625 / MTok | $1 / MTok | $0.05 / MTok | $2.50 / MTok |
""")
(tmp / "fixtures" / "vercel.json").write_text(json.dumps({"data": [
    {"id": "anthropic/claude-sonnet-5.5", "pricing": {"input": "0.000002", "output": "0.00001", "input_cache_read": "0.0000001", "input_cache_write": "0.0000025"}},
    {"id": "anthropic/claude-haiku-5.5", "pricing": {"input": "0.0000002", "output": "0.0000005", "input_cache_read": "0.00000001", "input_cache_write": "0.000000125"}}]}))
ENV = dict(os.environ, PATH=str(HERE / "fake_claude") + os.pathsep + os.environ["PATH"], FAKE_PLAN=str(plan_f), FAKE_LOG=str(log_f),
           PIPELINE_PRICE_URL_ANTHROPIC=(tmp / "fixtures" / "anthropic.md").as_uri(),
           PIPELINE_PRICE_URL_VERCEL=(tmp / "fixtures" / "vercel.json").as_uri())
ENV = {k: v for k, v in ENV.items() if not k.startswith("DD_")}
ENV["DD_WATCH"] = "0"   # the Systems Analyst's watch before every choice is tested in test_pipeline.py

# Safety: these tests must call the stand-in, never the real `claude` (that would spend money). A zip loses the executable bit,
# so restore it, then refuse to run unless the stand-in is the `claude` that PATH resolves to.
_fake = HERE / "fake_claude" / "claude"
try:
    os.chmod(_fake, 0o755)
except OSError:
    pass
if shutil.which("claude", path=ENV["PATH"]) != str(_fake):
    sys.exit(f"REFUSING TO RUN: `claude` resolves to {shutil.which('claude', path=ENV['PATH'])}, not the stand-in {_fake}; the real one would spend money.")


def plan(d):
    plan_f.write_text(json.dumps(d))


def log():
    return log_f.read_text() if log_f.exists() else ""


def reset():
    log_f.unlink(missing_ok=True)
    for _c in tmp.glob("dispatch_log.txt.*.count"):
        _c.unlink()
    shutil.rmtree(T / "agent_design" / "tests" / "logs", ignore_errors=True)
    (T / "agent_design" / "tests" / "run_ledger.csv").unlink(missing_ok=True)
    shutil.rmtree(T / "work", ignore_errors=True)


def ledger():
    f = T / "agent_design" / "tests" / "run_ledger.csv"
    return list(csv.DictReader(f.open())) if f.exists() else []


_n = [0]


def invoke(agent, label, allowed, **extra):
    """Start one agent the way a Producer's command would (outside run_pipeline.py), with the guard's variables set.
    Log files are named by label and second, so each start here gets a unique label."""
    _n[0] += 1
    label = f"{label}-{_n[0]}"
    brief = T / "work" / "T9" / "briefs" / f"{label}.md"
    brief.parent.mkdir(parents=True, exist_ok=True)
    brief.write_text("brief")
    (T / "agent_design" / "tests" / "logs").mkdir(parents=True, exist_ok=True)
    env = {**ENV, "DD_ALLOWED_AGENTS": allowed, "DD_LABEL_PREFIX": "T9-s001-", "DD_TASK_PREFIX": "T9-", "DD_MAX_BUDGET_USD": "2.00",
           "DD_CODER_CAP_USD": "0.50", "DD_CODER_TIMEOUT_S": "60", **extra}
    return subprocess.run([str(T / "orchestration" / "invoke_agent.sh"), agent, str(brief), "T9-s001-" + label, "--staged"],
                          cwd=T, env=env, capture_output=True, text=True)


SE, CODER, QA = "development-software-engineer", "development-coder", "development-qa-tester"
batch3 = [{"make_briefs": [f"work/T9/briefs/piece-{i}.md" for i in (1, 2, 3)]},
          {"argv": ["orchestration/dispatch_batch.sh", "b1"] + [f"work/T9/briefs/piece-{i}.md" for i in (1, 2, 3)]}]

# ---------------------------------------------------------------- reviewers read a copy of a consultation brief
reset()
plan({})
STYLE = "development-style-guide"
r = invoke(STYLE, "consult-style-guide", f"{STYLE}", DD_CONSULT_AGENTS=STYLE)
_l = log()
check("a consultation brief for an agent with deny rules is read from the copy in review_briefs/, which the prompt names (never the original in briefs/)",
      r.returncode == 0 and f"prompt for {STYLE} names brief work/T9/review_briefs/" in _l and f"names brief work/T9/briefs/" not in _l, r.stderr + _l)

# ---------------------------------------------------------------- consultations always run on Haiku
reset()
plan({})
r = invoke(QA, "consult-qa", SE, DD_CONSULT_AGENTS=QA)
r2 = invoke(SE, "work-se", SE)
_l = log()
check("a consultation runs on haiku even for an agent that normally runs on sonnet; the same agent's normal job still runs on sonnet",
      f"ran {QA} with model haiku as a consultation" in _l and f"ran {SE} with model sonnet" in _l, r.stderr + _l)

# ---------------------------------------------------------------- the sub-agent rule
plan({"specialist_runs": {SE: batch3}, "specialist_sleep": {CODER: 1.0}})
r = invoke("development-software-engineer", "software-engineer", f"{SE} {CODER}")
check("the Software Engineer, in a box that allows the coder, starts three coders at once (3 coder rows, exit 0)",
      r.returncode == 0 and len([x for x in ledger() if x["agent"] == CODER]) == 3 and "dispatch_batch.sh -> exit 0" in log(), r.stderr + log())
check("the coders ran on Haiku with their own 0.50 USD cap, and the engineer on Sonnet",
      log().count("ran development-coder with model haiku") == 3 and "cap 0.50" in log() and "ran development-software-engineer with model sonnet" in log(), log())
check("coder labels carry the task and step prefix and the batch name",
      sorted(x["label"] for x in ledger() if x["agent"] == CODER) == [f"T9-s001-coder-b1-{i}" for i in (1, 2, 3)], [x["label"] for x in ledger()])
took = float(log().split("dispatch_batch.sh -> exit 0 in ")[1].split("s")[0]) if "dispatch_batch.sh -> exit 0 in " in log() else 99
check("the three coders run at the same time (3 pieces of 1 s each finish in well under 3 s)", took < 2.5, f"took {took}s")

reset()
plan({"specialist_runs": {SE: batch3}})
invoke(SE, "software-engineer", SE)   # a box that does not list the coder
check("in a box that does not allow the coder, the Software Engineer cannot start one (dispatch_batch.sh refuses, exit 6)",
      "dispatch_batch.sh -> exit 6" in log() and not [x for x in ledger() if x["agent"] == CODER], log())

reset()
plan({"specialist_runs": {QA: batch3}})
invoke(QA, "qa-tester", f"{QA} {CODER}")
check("no other role may start coders, even in a box that lists the coder (exit 6)",
      "dispatch_batch.sh -> exit 6" in log() and not [x for x in ledger() if x["agent"] == CODER], log())

reset()
plan({"specialist_runs": {SE: [{"make_briefs": ["work/T9/briefs/piece-1.md"]}, {"argv": ["orchestration/dispatch_batch.sh", "b1", "work/T9/briefs/piece-1.md"]}],
                          CODER: [{"make_briefs": ["work/T9/briefs/x.md"]}, {"argv": ["orchestration/invoke_agent.sh", CODER, "work/T9/briefs/x.md", "T9-s001-deeper", "--staged"]}]}})
invoke(SE, "software-engineer", f"{SE} {CODER}")
check("a coder cannot start anyone (its own start attempt is refused with exit 6)",
      f"{CODER} ran invoke_agent.sh -> exit 6" in log(), log())

reset()
plan({"specialist_runs": {SE: [{"make_briefs": [f"work/T9/briefs/p{i}.md" for i in range(1, 6)]},
                               {"argv": ["orchestration/dispatch_batch.sh", "b1"] + [f"work/T9/briefs/p{i}.md" for i in range(1, 6)]}]}})
invoke(SE, "software-engineer", f"{SE} {CODER}")
check("a batch of five pieces is refused: at most four at a time (exit 2, no coder runs)",
      "dispatch_batch.sh -> exit 2" in log() and "at most 4" in log() and not [x for x in ledger() if x["agent"] == CODER], log())

reset()
four = [{"make_briefs": [f"work/T9/briefs/q{i}.md" for i in range(1, 5)]},
        {"argv": ["orchestration/dispatch_batch.sh", "b1"] + [f"work/T9/briefs/q{i}.md" for i in range(1, 5)]}]
plan({"specialist_runs": {SE: four}, "specialist_sleep": {CODER: 0.5}})
r = invoke(SE, "software-engineer", f"{SE} {CODER}")
rows = ledger()
check("four coders finishing together leave a ledger with every row intact (4 coders + the engineer, no row lost or torn)",
      len(rows) == 5 and all(None not in r and len(r) == len(rows[0]) for r in rows), (r.returncode, r.stderr[-300:], r.stdout[-300:], log(), rows))

reset()
plan({"specialist_runs": {SE: batch3}})
(T / "agent_design" / "tests").mkdir(parents=True, exist_ok=True)
r = invoke(SE, "software-engineer", f"{SE} {CODER}", DD_TASK_BUDGET_USD="0.005")
r2 = invoke(CODER, "coder-direct", f"{SE} {CODER}", DD_TASK_BUDGET_USD="0.005")
check("the task budget still stops coders once it is reached (guard refusal, exit 6)",
      r2.returncode == 6 and "approved budget" in r2.stderr, (r.returncode, r.stderr[-200:], r2.returncode, r2.stderr[-200:], ledger()))

# ---------------------------------------------------------------- the pipeline walk: S0 proposal loop, S1 build, R review
reset()
shutil.rmtree(T / "pipeline_state", ignore_errors=True)


def run():
    r = subprocess.run([sys.executable, "run_pipeline.py"], cwd=T, env=ENV, capture_output=True, text=True)
    return r.stdout + r.stderr, (T / "pipeline_state" / "message_for_user.md").read_text()


def reply(text):
    (T / "pipeline_state").mkdir(exist_ok=True)
    (T / "pipeline_state" / "reply.txt").write_text(text)
    return run()


# a real Producer labelled its roster lines with role ids; the program accepts the id as well as the display name
plan({"P0": {"roster_ids": True}})
run()
_, msg = reply("make a pong game")
check("a roster whose lines start with role ids (development-systems-designer) is accepted like one with display names",
      "You approve the starting brief?" in msg and "did not finish" not in msg, msg)
shutil.rmtree(T / "pipeline_state", ignore_errors=True)
reset()


def run():
    r = subprocess.run([sys.executable, "run_pipeline.py"], cwd=T, env=ENV, capture_output=True, text=True)
    return r.stdout + r.stderr, (T / "pipeline_state" / "message_for_user.md").read_text()


def reply(text):
    (T / "pipeline_state").mkdir(exist_ok=True)
    (T / "pipeline_state" / "reply.txt").write_text(text)
    return run()


def state():
    return json.loads((T / "pipeline_state" / "state.json").read_text())


pieces = [f"work/T001/briefs/piece-{i}.md" for i in (1, 2)]
se_cmds = [{"make_briefs": pieces}, {"argv": ["orchestration/dispatch_batch.sh", "b1"] + pieces}]
walk = {"P": {"next": "Software task for the Software Engineer"},
        "S0": {"dispatch": [SE], "next": "Proposal denied"},
        "S1": {"dispatch": [SE]}, "R": {"next": "Send to QA"}, "I2": {"dispatch": [QA]},
        "specialist_runs": {SE: se_cmds}, "specialist_sleep": {}}
plan(walk)
run()
reply("add a weapon with equip code")
_, msg = reply("Approved brief")
check("at box P the Producer can choose 'Software task for the Software Engineer'; the engineer runs in S0 and the proposal is denied twice, then the user is asked",
      "has already run 2 times" in msg and "Proposal denied" in msg and "Proposal approved" in msg, msg)
check("in S0 the engineer could not start coders (its dispatch attempts were refused)",
      "dispatch_batch.sh -> exit 6" in log() and not [x for x in ledger() if x["agent"] == CODER], log())
check("the loop limit applies to the denial arrow: three S0 steps ran, not more", [h["box"] for h in state()["task"]["history"]].count("S0") == 3, state()["task"]["history"])
_, msg = reply("Proposal approved")
check("after approval the build box S1 runs: the engineer starts its coders and the Producer's result goes on to its own review box R, then QA, then the user",
      "Feature accepted?" in msg and [h["box"] for h in state()["task"]["history"]][-3:] == ["S1", "R", "I2"], msg + str([h["box"] for h in state()["task"]["history"]]))
check("in S1 two coders ran on Haiku, started by the engineer, and their rows are in the ledger under the S1 step",
      len([x for x in ledger() if x["agent"] == CODER and "-s0" in x["label"]]) == 2 and "dispatch_batch.sh -> exit 0" in log(), [x["label"] for x in ledger()])
check("the roster rule ignores the coder (the starting-brief packet listed ten agents, not eleven)",
      "did not finish" not in msg and not any("development-coder" in str(h) for h in state()["task"]["history"][:1]), msg)
check("the Producer's brief for S1 explains the sub-agent rule",
      "Sub-agent role development-coder is started by the Software Engineer" in (T / "pipeline_state/tasks/T001/step_briefs/s006-S1.md").read_text()
      if (T / "pipeline_state/tasks/T001/step_briefs/s006-S1.md").exists() else False,
      [p.name for p in (T / "pipeline_state/tasks/T001/step_briefs").glob("*")])

# ---------------------------------------------------------------- routing found by the first real run
mmd = (SRC / "03_DEVELOPMENT_WORKFLOW.mmd").read_text()
check("an approved specification (D3) and interface specifications (U) lead to the Software Engineer's scan box S0, not the old box I1",
      "D3 -->|Approved specification| S0" in mmd and "U -->|Interface specifications| S0" in mmd, mmd)
reset()
shutil.rmtree(T / "pipeline_state", ignore_errors=True)
plan({"P": {"next": "Approved capability needs building"}, "I1": {"next": "Software task for the Software Engineer"},
      "S0": {"dispatch": [SE], "next": "Proposal approved"}, "S1": {"dispatch": [SE]}, "R": {"next": "Send to QA"}, "I2": {"dispatch": [QA]},
      "specialist_runs": {SE: se_cmds}})
run()
reply("build the weapon")
_, msg = reply("Approved brief")
hist = [(h["box"], h["outcome"]) for h in state()["task"]["history"]]
check("at box I1 the Producer may pass a software task on to S0 without dispatching anyone, and the box still counts as done",
      ("I1", "done") in hist and hist[hist.index(("I1", "done")) + 1][0] == "S0" and "did not finish" not in msg, hist)

# ---------------------------------------------------------------- NEXT.md and engage
code = ("import sys, json; sys.argv = ['x']; import run_pipeline as rp; "
        "g = [{'text': 'Revise recommendation', 'dst': 'P0'}, {'text': 'Approved brief', 'dst': 'P'}, {'text': 'End this task here', 'dst': None}]; "
        "b = [{'text': 'Raise the budget', 'dst': 'I1'}, {'text': 'End this task here', 'dst': None}]; "
        "m = lambda o, x, k='': (rp.match_choice(o, x, k) or {}).get('text'); "
        "print(json.dumps([m(g, 'approved'), m(g, '2'), m(g, 'rev'), m(g, 'approve'), m(g, 'end'), m(g, 'brief'), m(g, 'reco'), m(g, 're'), m(g, 'xyz'), m(g, 'the'), "
        "m(g, 'Approved brief please'), m(g, '9'), m(b, 'budget 5', 'budget'), m(b, '5', 'budget'), m(b, 'end', 'budget'), m(b, 'raise it', 'budget')]))")
r = subprocess.run([sys.executable, "-B", "-c", code], cwd=T, capture_output=True, text=True, env=ENV)
got = json.loads(r.stdout) if r.returncode == 0 else r.stderr
want = ["Approved brief", "Approved brief", "Revise recommendation", "Approved brief", "End this task here", "Approved brief", "Revise recommendation", None, None, None,
        "Approved brief", None, "Raise the budget", "Raise the budget", "End this task here", None]
check("engage matching: a number, or words that begin the words of exactly one choice, picks it; nothing ambiguous or unknown picks anything", got == want, got)

reset()
shutil.rmtree(T / "pipeline_state", ignore_errors=True)
(T / "NEXT.md").unlink(missing_ok=True)
plan({"P0": {"budget_usd": 0.05, "cost": 0.1}})
run()
reply("make a pong game")
nx = (T / "NEXT.md").read_text()
check("a waiting question writes NEXT.md as an exact copy of the message the user was shown",
      nx == (T / "pipeline_state/message_for_user.md").read_text() and "You approve the starting brief?" in nx, nx[:300])
before = len(ledger())
_, msg = reply("sounds good, go ahead")
check("a reply without 'engage' starts nothing and says how to authorize", len(ledger()) == before and "Nothing was started" in msg and "engage" in msg, msg)
_, msg = reply("engage purple")
check("'engage' with a choice that matches nothing starts nothing", len(ledger()) == before and "Nothing was started" in msg, msg)
(T / "NEXT.md").write_text(nx + "\n- Make the title PONG, nothing fancier.\n")   # the chat session's conversational edit
_, msg = reply("engage approved")
dec = (T / "pipeline_state/tasks/T001/decisions.md").read_text()
frozen = list((T / "pipeline_state/tasks/T001/next_engaged").glob("*.md"))
check("'engage approved' authorizes 'Approved brief'; NEXT.md is frozen with its notes and the fingerprint goes in the decision record",
      "engaged; NEXT sha256" in dec and len(frozen) == 1 and "Make the title PONG" in frozen[0].read_text(), dec[-400:])
check("at the budget question NEXT.md is again an exact copy of the new message (the old one is kept in next_history)",
      (T / "NEXT.md").read_text() == (T / "pipeline_state/message_for_user.md").read_text() and list((T / "pipeline_state/next_history").glob("*.md")),
      (T / "NEXT.md").read_text()[:600])
_, msg = reply("engage budget 5")
check("'engage budget 5' is accepted at the budget question", state()["task"]["budget_usd"] == 5.0, msg)
brief = (T / "pipeline_state/tasks/T001/step_briefs/s002-P.md")
check("the Producer's brief for the box that then runs carries the engaged plan with the user's note (an engage at the budget question does not wipe it), and it is used for that box only",
      brief.exists() and "The engaged plan for this action" in brief.read_text() and "Make the title PONG" in brief.read_text()
      and not state()["task"].get("engaged_next"), brief.exists())
check("the previous NEXT.md is kept under pipeline_state/next_history/", len(list((T / "pipeline_state" / "next_history").glob("*.md"))) >= 2, "")

# ---------------------------------------------------------------- the Producer must contact every agent: automatic send-back
ANA, WORLD = "development-development-systems-analyst", "development-world-designer"
claim = {"World Designer": "CONSULTED then BENCHED (fake)", "Development Systems Analyst": "CONSULTED then BENCHED (fake)"}
reset()
shutil.rmtree(T / "pipeline_state", ignore_errors=True)
plan({"P0": {"attempts": [{"consult": [WORLD], "roster_lines": claim},     # claims the Analyst was consulted; the ledger shows no such run
                          {"consult": [ANA], "roster_lines": claim}]}})   # contacts only the one that was missed
run()
_, msg = reply("make a pong game")
consults = [x["agent"] for x in ledger() if "-consult-" in x["label"]]
hist = [(h["box"], h["outcome"]) for h in state()["task"]["history"]]
check("a roster that claims a consultation the ledger does not show is sent back automatically, and the user is not asked",
      hist[0][0] == "P0" and hist[0][1].startswith("sent back automatically (attempt 1 of 3)") and ("P0", "done") in hist
      and "You approve the starting brief?" in msg and "did not finish" not in msg, hist)
check("the second attempt contacts only the agent that was missed: each agent has exactly one consultation",
      consults.count(WORLD) == 1 and consults.count(ANA) == 1, consults)
b2 = (T / "pipeline_state/tasks/T001/step_briefs/s002-P0.md").read_text() if (T / "pipeline_state/tasks/T001/step_briefs/s002-P0.md").exists() else ""
check("the brief for the second attempt says it was sent back, that it is not optional, who is already consulted (not to be consulted again) and who is still to be contacted",
      "was sent back (attempt 1 of 3). This is not optional." in b2 and "do NOT consult these again): World Designer" in b2
      and "Still to contact now" in b2 and "Development Systems Analyst" in b2.split("Still to contact now")[1].split("\n")[0], b2[-900:])

reset()
shutil.rmtree(T / "pipeline_state", ignore_errors=True)
plan({"P0": {"attempts": [{"consult": [WORLD], "roster_lines": claim}]}})   # fails the same way every time
run()
_, msg = reply("make a pong game")
runs = [x for x in ledger() if x["agent"] == "development-producer"]
check("if the Producer keeps failing, it is sent back automatically 3 times (4 attempts in all) and only then is the user asked",
      len(runs) == 4 and "was already sent back to the Producer automatically 3 times" in msg and "Run this box again" in msg, (len(runs), msg[-500:]))
# ---------------------------------------------------------------- a flag assessment named after the Analyst's dispatch label (found in a real run)
reset()
shutil.rmtree(T / "pipeline_state", ignore_errors=True)
(T / "work" / "T7" / "flags").mkdir(parents=True, exist_ok=True)
(T / "work" / "T7" / "flags" / "T7-s009-flag-1.md").write_text("assessment\n\nVerdict: FIXABLE (split it)\n")
hdr = "label,agent,brief,log,exit,is_error,turns,cost_usd,input_tokens_total,output_tokens,session_id,utc_ts,staged,agent_file,agent_sha256,brief_sha256,timeout_s\n"
(T / "agent_design" / "tests" / "run_ledger.csv").write_text(hdr + "T7-s009-flag-1,development-development-systems-analyst,b,l,0,False,5,0.1,1,1,s,t,True,f,a,b,60\n")
code = ("import sys, json; sys.argv = ['x']; import run_pipeline as rp; "
        "t = {'id': 'T7', 'flags': [{'label': 'T7-s007-software-engineer', 'status': 'open', 'step': 7}]}; "
        "reasons = []; rp.resolve_flags(json.load(open('pipeline.json')), t, 'T7-s009-', reasons); "
        "print(json.dumps({'status': t['flags'][0]['status'], 'verdict': t['flags'][0].get('verdict'), 'reasons': reasons}))")
r = subprocess.run([sys.executable, "-B", "-c", code], cwd=T, capture_output=True, text=True, env=ENV)
got = json.loads(r.stdout) if r.returncode == 0 else r.stderr
check("an assessment file named after the Analyst's dispatch label is accepted for the open flag (status assessed, verdict read, no reason raised)",
      isinstance(got, dict) and got["status"] == "assessed" and got["verdict"].startswith("FIXABLE") and got["reasons"] == [], got)
r = subprocess.run([sys.executable, "-B", "-c", code.replace("'T7-s009-'", "'T7-'")], cwd=T, capture_output=True, text=True, env=ENV)
got = json.loads(r.stdout) if r.returncode == 0 else r.stderr
check("checked over the whole task before a later box (the flag was left open by a failed box), the same file closes the flag, so the Analyst is not dispatched again",
      isinstance(got, dict) and got["status"] == "assessed", got)

# ---------------------------------------------------------------- re-running a box whose specialist already ran (found in a real run)
reset()
shutil.rmtree(T / "pipeline_state", ignore_errors=True)
plan({"P": {"next": "Software task for the Software Engineer"}, "S0": {"dispatch": [SE], "next": "Proposal approved"}, "S1": {"dispatch": [SE]},
      "R": {"next": "Send to QA"}, "I2": {"attempts": [{"dispatch": [QA], "tamper": True}, {}]}, "specialist_runs": {SE: se_cmds}})
run()
reply("build the weapon")
_, msg = reply("Approved brief")
check("a box that fails for another reason after its specialist ran stops with that reason (first attempt)", "did not finish" in msg and "pipeline_state" in msg, msg)
_, msg = reply("Run this box again")
b2 = list((T / "pipeline_state/tasks/T001/step_briefs").glob("*-I2.md"))
b2.sort()
check("when the box is run again, the specialist run from the earlier attempt counts: it is not forced to run again, and the user reaches the next question",
      "Feature accepted?" in msg and "no specialist run was recorded" not in msg, msg)
check("the brief for the second attempt tells the Producer what already ran and that it need not be dispatched again if complete",
      len(b2) == 2 and "## Earlier attempts of this box" in b2[1].read_text() and "development-qa-tester" in b2[1].read_text(), [p.name for p in b2])

print(f"\n{checks - len(fails)} of {checks} checks passed")
if fails:
    print("kept for inspection:", tmp)
else:
    shutil.rmtree(tmp, ignore_errors=True)
sys.exit(1 if fails else 0)
