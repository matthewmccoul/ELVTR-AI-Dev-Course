#!/usr/bin/env python3
"""Free test of run_pipeline.py and the guard in orchestration/invoke_agent.sh. Standard library only.

Usage: python3 tests/test_pipeline.py

It copies this folder to a temporary folder and puts tests/fake_claude/claude (a stand-in for Claude Code that
spends nothing) first on PATH. The stand-in plays the Producer from a plan, so the test checks what the PROGRAM
enforces: the diagram's arrows, the user's questions, the roles allowed in each box, the budget, and tampering.
It does not test what real agents write. Exit 0 only if every check passes.
"""
import json, os, pathlib, shutil, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
SRC = HERE.parent
fails, checks = [], 0


def check(name, cond, detail=""):
    global checks
    checks += 1
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else f"   <- {detail}"))
    if not cond:
        fails.append(name)


tmp = pathlib.Path(tempfile.mkdtemp(prefix="pipeline_test_"))
T = tmp / "copy"
shutil.copytree(SRC, T, ignore=shutil.ignore_patterns("pipeline_state", "work", "tests", "__pycache__", "tests_logs", "analyst_thoughts"))
(T / "agent_design" / "tests").mkdir(parents=True, exist_ok=True)
plan_f, log_f = tmp / "plan.json", tmp / "dispatch_log.txt"
(tmp / "fixtures").mkdir(exist_ok=True)
ENV = dict(os.environ, PATH=str(HERE / "fake_claude") + os.pathsep + os.environ["PATH"],
           FAKE_PLAN=str(plan_f), FAKE_LOG=str(log_f),
           PIPELINE_PRICE_URL_ANTHROPIC=(tmp / "fixtures" / "anthropic.md").as_uri(),
           PIPELINE_PRICE_URL_VERCEL=(tmp / "fixtures" / "vercel.json").as_uri())
ENV = {k: v for k, v in ENV.items() if not k.startswith("DD_")}
ENV["DD_WATCH"] = "0"   # the Systems Analyst's watch before every choice has its own test below
ENV["DD_ANALYZE_INLINE"] = "1"   # the failure analyst runs inside the run in these tests; the background mode has its own test below

# Safety: these tests must call the stand-in, never the real `claude` (that would spend money). A zip loses the executable bit,
# so restore it, then refuse to run unless the stand-in is the `claude` that PATH resolves to.
_fake = HERE / "fake_claude" / "claude"
try:
    os.chmod(_fake, 0o755)
except OSError:
    pass
if shutil.which("claude", path=ENV["PATH"]) != str(_fake):
    sys.exit(f"REFUSING TO RUN: `claude` resolves to {shutil.which('claude', path=ENV['PATH'])}, not the stand-in {_fake}; the real one would spend money.")


FIX = tmp / "fixtures"
(FIX / "anthropic.md").write_text("""| Model | Base input tokens | 5m cache writes | 1h cache writes | Cache hits and refreshes | Output tokens |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Claude Sonnet 5.5 | $2 / MTok | $2.50 / MTok | $4 / MTok | $0.10 / MTok<sup>2</sup> | $10 / MTok |
| Claude Haiku 5.5 (for prompts up to 100,000 tokens) | $0.10 / MTok | $0.125 / MTok | $0.20 / MTok | $0.01 / MTok | $0.50 / MTok |
| Claude Haiku 5.5 (for prompts over 100,000 tokens) | $0.50 / MTok | $0.625 / MTok | $1 / MTok | $0.05 / MTok | $2.50 / MTok |
""")
(FIX / "vercel.json").write_text(json.dumps({"data": [
    {"id": "anthropic/claude-sonnet-5.5", "pricing": {"input": "0.000002", "output": "0.00001", "input_cache_read": "0.0000001", "input_cache_write": "0.0000025"}},
    # the haiku input price here is deliberately different (0.20 instead of 0.10) so a test can tell which source was used
    {"id": "anthropic/claude-haiku-5.5", "pricing": {"input": "0.0000002", "output": "0.0000005", "input_cache_read": "0.00000001", "input_cache_write": "0.000000125"}}]}))
GOOD_A, GOOD_V = (FIX / "anthropic.md").as_uri(), (FIX / "vercel.json").as_uri()
BAD = (FIX / "does_not_exist").as_uri()


def prices(a, v):
    code = "import sys,json; sys.argv=['x']; import run_pipeline as rp; print('\\n'.join(rp.price_lines(json.load(open('pipeline.json')))))"
    r = subprocess.run([sys.executable, "-B", "-c", code], cwd=T, capture_output=True, text=True,
                       env={**ENV, "PIPELINE_PRICE_URL_ANTHROPIC": a, "PIPELINE_PRICE_URL_VERCEL": v})
    return r.stdout + r.stderr


def plan(d):
    plan_f.write_text(json.dumps(d))


def run():
    r = subprocess.run([sys.executable, "run_pipeline.py"], cwd=T, env=ENV, capture_output=True, text=True)
    return r.stdout + r.stderr, (T / "pipeline_state" / "message_for_user.md").read_text()


def reply(text):
    (T / "pipeline_state").mkdir(exist_ok=True)
    (T / "pipeline_state" / "reply.txt").write_text(text)
    return run()


def state():
    return json.loads((T / "pipeline_state" / "state.json").read_text())


def dispatch_log():
    return log_f.read_text() if log_f.exists() else ""


plan({})
setup_ok = subprocess.run([sys.executable, "run_pipeline.py", "--check"], cwd=T, env=ENV, capture_output=True, text=True)
check("the diagram and pipeline.json match (run_pipeline.py --check)", setup_ok.returncode == 0, setup_ok.stdout + setup_ok.stderr)
roles_made = sorted(f.name for f in (T / "agent_design" / "development_candidates").glob("*.md"))
check("all fourteen role files exist after unpacking: the ten, the critic, the coder, the Style Guide Agent and the failure analyst shipped as their own files",
      len(roles_made) == 14 and "development-critic.md" in roles_made and "development-coder.md" in roles_made and "development-producer.md" in roles_made
      and "development-style-guide.md" in roles_made and "development-failure-analyst.md" in roles_made, roles_made)

_, msg = run()
nothing_ran = (not (T / "agent_design" / "tests" / "run_ledger.csv").exists()
               and not any(f for f in (T / "work").rglob("*") if f.name != "lore.md"))
check("the first thing it does is ask the opening question, and nothing runs",
      msg.strip() == json.loads((SRC / "pipeline.json").read_text())["opening_question"] and nothing_ran, msg)

_, msg = reply("I want to generate 3 monsters")
check("after the request it stops at the starting-brief decision, offering exactly the diagram's arrows plus 'end'",
      'You approve the starting brief?' in msg and "- Revise recommendation" in msg and "- Approved brief" in msg and "- End this task here" in msg, msg)
brief1 = (T / "pipeline_state/tasks/T001/step_briefs/s001-P0.md").read_text()
check("the Producer's brief tells it which model every agent runs on",
      "development-software-engineer: sonnet" in brief1 and "development-coder: haiku" in brief1 and "development-qa-tester: sonnet" in brief1 and "development-producer: sonnet" in brief1, brief1[-700:])
check("the Producer's brief carries prices fetched from the Anthropic source, with both of Haiku's price tiers",
      "Source: Anthropic pricing page" in brief1 and "haiku (Claude Haiku 5.5): input 0.10" in brief1 and "For prompts over 100,000 tokens: input 0.50" in brief1
      and "sonnet (Claude Sonnet 5.5): input 2.00; output 10.00" in brief1, brief1[-1500:])
out = prices(BAD, GOOD_V)
check("if Anthropic fails the prices come from Vercel, and the brief says Anthropic failed",
      "Source: Vercel AI Gateway" in out and "Anthropic pricing page (" in out and "haiku (Claude Haiku 5.5): input 0.20" in out and "FAILED" not in out, out)
out = prices(BAD, BAD)
i_say, i_label = out.find("First, say plainly that the price check FAILED"), out.find('label every one exactly "PAST REMEMBERED PRICE (not verified)"')
check("if both sources fail the brief says FAILED, names both failures, and has the Producer say it has no prices BEFORE giving labelled remembered ones",
      "## Model prices: FAILED" in out and out.count("URLError") == 2 and "NO current price data" in out and 0 <= i_say < i_label
      and "Do not present the budget as built on current prices" in out, out)
check("the request is stored word for word",
      "I want to generate 3 monsters" in (T / "pipeline_state/tasks/T001/request.md").read_text())

_, msg = reply("sure, go ahead")
check("a reply that names no choice is not taken as approval", "Nothing was started" in msg and state()["task"]["position"] == "H0", msg)
_, msg = reply("Approved brief, or maybe Revise recommendation")
check("a reply naming two different choices picks neither", "Nothing was started" in msg and state()["task"]["position"] == "H0", msg)

plan({"P": {"next": "Rules unresolved"},
      "D1": {"dispatch": ["development-systems-designer", "development-narrative-designer"]},
      "D2": {"dispatch": ["development-narrative-designer", "development-qa-tester"]}})
_, msg = reply("I think the answer is: APPROVED BRIEF, looks good")
log = dispatch_log()
check("approving runs P, D1 and D2 in the diagram's order, then stops at 'You approve design or experiment?'",
      "You approve design or experiment?" in msg and [h["box"] for h in state()["task"]["history"]] == ["P0", "P", "D1", "D2"], msg)
check("a role that belongs in D2 but not D1 was refused in D1",
      "D1 dispatch development-narrative-designer -> exit 6" in log, log)
check("the roles listed for a box were allowed in it",
      "D1 dispatch development-systems-designer -> exit 0" in log and "D2 dispatch development-narrative-designer -> exit 0" in log, log)
check("each agent is started on its own model: haiku for the Narrative Designer, sonnet for QA",
      "ran development-narrative-designer with model haiku" in log and "ran development-qa-tester with model sonnet" in log, log)
check("the budget the user approved is the one in force", state()["task"]["budget_usd"] == 3.0)

(T / "x.md").write_text("brief")
r = subprocess.run(["orchestration/invoke_agent.sh", "development-qa-tester", "x.md", "T001-s999-x", "--staged"],
                   cwd=T, env=ENV, capture_output=True, text=True)
check("starting an agent by hand, outside run_pipeline.py, is refused", r.returncode == 6 and "not started by run_pipeline.py" in r.stderr, r.stderr)

# in the fork an approved specification leads to S0 (the Software Engineer's scan box), not I1
# (no specialist is dispatched here, so that the next check still starts from a box with no earlier specialist run)
plan({"S0": {"tamper": True}})
_, msg = reply("Approved specification")
check("a box that edits pipeline_state/ is stopped and the user is told",
      "did not finish" in msg and "pipeline_state/state.json" in msg, msg)

plan({"S0": {}})
_, msg = reply("Run this box again")
check("a box with specialists that dispatches none of them is stopped (the Producer may not do their work itself)",
      "did not finish" in msg and "no specialist run was recorded" in msg, msg)

GOOD = '"FINAL GDD" (08_Final_GDD_Extracted.txt:1)'
BAD = '"this sentence is not in the GDD" (08_Final_GDD_Extracted.txt:1)'
CR_BAD = {"critic": {"report": f"Read check: x\n{BAD}\nVerdict: CONSISTENT\n"}}
CR_OK = {}
CR_NO = {"critic": {"report": f"Read check: x\n{GOOD}\nVerdict: CONTRADICTIONS\n"}}
base = {"S0": {"dispatch": ["development-software-engineer"], "next": "Proposal approved"}, "S1": {"dispatch": ["development-software-engineer"]},
        "R": {"next": "Send to QA"}, "I1": {"dispatch": ["development-software-engineer"]}, "I2": {"dispatch": ["development-qa-tester"]},
        "C1": {"dispatch": ["development-world-designer"]}, "C2": {"dispatch": ["development-qa-tester"]},
        "K": {"next": "Not an arrow"}}
plan({**base, "CR": CR_BAD})
_, msg = reply("Run this box again")
check("the diagram's feature question 'Feature accepted?' reaches the user", "Feature accepted?" in msg, msg)
_, msg = reply("Accepted capabilities and formats")
check("new content goes through the critic box before assembly, and a critic quote that does not match its file stops the box",
      "did not finish" in msg and "its quotes did not verify" in msg and state()["task"]["position"] == "CR", msg)
plan({**base, "CR": CR_OK})
_, msg = reply("Run this box again")
check("with verified quotes and a CONSISTENT verdict the content goes on to assembly and then to the user",
      "You accept content?" in msg and "CR" in [h["box"] for h in state()["task"]["history"]], msg)
plan({**base, "CR": CR_NO})
_, msg = reply("Content revision")
check("when the critic finds contradictions the content goes back to C1, and after the loop limit the user is asked",
      "has already run 2 times" in msg and "Report from development-critic:" in msg and "Producer's assessment:" in msg, msg)
check("the loop-limit question (it shows the Producer's brief to run the loop again) also offers Revise, and Revise is just before 'End this task here'",
      "\n- Revise (write your changes after it" in msg and msg.index("- Revise (") < msg.index("- End this task here"), msg)
n_hist = len(state()["task"]["history"])
plan({**base, "CR": CR_NO, "revise": {"brief": "CAP-REVISED-BRIEF-BODY"}})
_, msg = reply("engage revise ask the critic to also check the new monster names against the lore")
st_ = state()
check("'engage revise <words>' at the loop-limit question: the Producer drafts a new brief from the exact words, the same question comes back with it, and nothing ran",
      "Has already run 2 times".lower() in msg.lower() and "CAP-REVISED-BRIEF-BODY" in msg and "> ask the critic to also check the new monster names against the lore" in msg
      and "nothing has run yet" in msg and len(st_["task"]["history"]) == n_hist and st_["pending"]["kind"] == "cap"
      and "producer drafted a revised brief at CR (kind cap" in dispatch_log() and "allowed []" in dispatch_log().split("producer drafted a revised brief")[-1].splitlines()[0], msg[-900:])
_, msg = reply("Reviews pass")
check("the user can send it on to assembly despite the contradictions, and it reaches 'You accept content?'",
      "You accept content?" in msg, msg)
_, msg = reply("Accepted package")
check("an arrow the Producer invents is rejected", "did not finish" in msg and "Not an arrow" in msg, msg)

plan({"K": {"next": "New goal or changed boundaries"}})
_, msg = reply("Run this box again")
check("'New goal or changed boundaries' ends the task and asks the opening question again",
      "Producer: How can I help with development?" in msg and state()["task"]["status"].startswith("completed"), msg)

plan({"P0": {"budget_usd": 0.15, "cost": 0.1}, "P": {"next": "Rules unresolved", "cost": 0.1}})
reply("research existing RPG systems")
_, msg = reply("Approved brief")
check("a task whose spending reaches its approved budget stops before the next box",
      "approved 0.15 USD budget" in msg and "nothing more will run" in msg, msg)
_, msg = reply("Raise the budget")
check("raising the budget needs a new total above what is spent", "above the" in msg, msg)
_, msg = reply("Raise the budget to 20 dollars")
check("raising the budget takes the new total from the user's own words", state()["task"]["budget_usd"] == 20.0, msg)


# ======================================================================= sandbox scenarios (each runs in its own copy of the folder)
import time as _time

class Box:
    def __init__(self, name, extra_env=None):
        self.T = tmp / name
        shutil.copytree(SRC, self.T, ignore=shutil.ignore_patterns("pipeline_state", "work", "tests", "__pycache__", "tests_logs", "analyst_thoughts"))
        (self.T / "agent_design" / "tests").mkdir(parents=True, exist_ok=True)
        self.plan_f, self.log_f = tmp / f"{name}_plan.json", tmp / f"{name}_log.txt"
        env = dict(os.environ, PATH=str(HERE / "fake_claude") + os.pathsep + os.environ["PATH"], FAKE_PLAN=str(self.plan_f), FAKE_LOG=str(self.log_f),
                   PIPELINE_PRICE_URL_ANTHROPIC=GOOD_A, PIPELINE_PRICE_URL_VERCEL=GOOD_V)
        self.env = {k: v for k, v in env.items() if not k.startswith("DD_")}
        self.env["DD_ANALYZE_INLINE"] = "1"
        self.env["DD_WATCH"] = "0"
        self.env.update(extra_env or {})
        self.plan({})
    def plan(self, d): self.plan_f.write_text(json.dumps(d))
    def run(self):
        r = subprocess.run([sys.executable, "run_pipeline.py"], cwd=self.T, env=self.env, capture_output=True, text=True)
        return (r.stdout + r.stderr) if not (self.T / "pipeline_state" / "message_for_user.md").exists() else \
            (self.T / "pipeline_state" / "message_for_user.md").read_text()
    def reply(self, text):
        (self.T / "pipeline_state").mkdir(exist_ok=True); (self.T / "pipeline_state" / "reply.txt").write_text(text); return self.run()
    def state(self): return json.loads((self.T / "pipeline_state" / "state.json").read_text())
    def log(self): return self.log_f.read_text() if self.log_f.exists() else ""
    def read(self, rel): return (self.T / rel).read_text()

def at_d3(name, p_plan, d1, d2):
    """Request -> approved brief -> P -> D1 -> D2 -> stops at the user's D3 decision."""
    b = Box(name); b.plan({"P0": p_plan} if p_plan else {}); b.run(); b.reply("a test request"); b.reply("Approved brief")
    return b

# ---- packet checks
b = Box("packets"); b.plan({"P0": {"packet_text": "# Packet\nonly this\n"}}); b.run(); m = b.reply("a test request")
check("a packet with no evidence, decision, budget or roster section stops the box and says what is missing",
      "did not finish" in m and "no 'Test evidence and known limits' section" in m and "no 'Decisions needed' section" in m
      and "no 'Budget' section" in m and "no 'Roster' section" in m, m)
good_roster = "## Roster\n" + "".join(f"- {r}: TASKED\n" for r in ["Systems Designer", "World Designer", "Narrative Designer", "UI/UX Designer", "Software Engineer", "AI Integration Engineer", "Asset Curator", "QA Tester", "Critic", "Style Guide Agent", "Development Systems Analyst"])
b.plan({"P0": {"packet_text": "# P\n## Test evidence and known limits\nx\n## Decisions needed\nsee ISSUES\n## Budget\nQA, Critic and Analyst: 3 runs, 1.00 USD\nHaiku roles: 4 runs\n" + good_roster}})
m = b.reply("Run this box again")
check("a budget with QA lumped in with other roles, no prices or tokens, no Haiku price tiers, and 'see ISSUES' with no ISSUES section is refused",
      "did not finish" in m and "does not state the prices and the token counts" in m and "no row of its own for QA" in m
      and "neither of its price tiers" in m and "'see ISSUES' but has no ISSUES section" in m, m)

# ---- roster rule and consultations
b = Box("roster"); b.plan({"P0": {"roster_lines": {"World Designer": "BENCHED (no job seen)"}}}); b.run(); m = b.reply("a test request")
check("benching an agent that was never consulted is refused", "did not finish" in m and "benches World Designer but it was never consulted" in m, m)
b.plan({"P0": {"consult": ["development-world-designer"], "roster_lines": {"World Designer": "BENCHED (consulted, agrees)"}}})
m = b.reply("Run this box again")
roster_md = b.read("work/T001/roster.md") if (b.T / "work/T001/roster.md").exists() else ""
check("an agent consulted first and then benched is allowed, runs read-only with a small cap, and the roster record sorts it into 'consulted, then benched'",
      "You approve the starting brief?" in m and "ran development-world-designer with model haiku as a consultation with tools [Read Glob Grep] cap 0.30" in b.log()
      and "## In question (consulted), then benched\n- World Designer" in roster_md and "- Systems Designer" in roster_md.split("## In question (consulted), then tasked")[0], roster_md + b.log())
b = Box("roster2"); b.plan({"P0": {"consult": ["development-qa-tester"], "roster_lines": {"QA Tester": "CONSULTED, then TASKED (it saw a job)"}}}); b.run(); m = b.reply("a test request")
rm = b.read("work/T001/roster.md") if (b.T / "work/T001/roster.md").exists() else ""
check("an agent consulted and then tasked is recorded as 'consulted, then tasked'", "## In question (consulted), then tasked\n- QA Tester" in rm, rm)
b.plan({"P0": {"roster_lines": {"Critic": "CONSULTED (replied)"}}}); b.reply("Revise recommendation")
m = (b.T / "pipeline_state" / "message_for_user.md").read_text()
check("saying an agent was CONSULTED when no consultation run exists is refused", "did not finish" in m and "says Critic was CONSULTED but no consultation run is recorded" in m, m)
b.plan({"P0": {"packet_text": "# P\n## Test evidence and known limits\nx\n## Decisions needed\nx\n## Budget\nprices per million tokens, tokens assumed\n| QA Tester | 1 | 1 |\n"}})
m = b.reply("Run this box again")
check("a packet that leaves out the roster is refused: no agent may simply be dropped", "no 'Roster' section" in m, m)

# ---- guard: consultation and flag modes
def guard(env_extra, agent, label):
    bp = tmp / "guard_brief.md"; bp.write_text("brief")
    gp = tmp / "guard_plan.json"; gp.write_text("{}")
    env = {k: v for k, v in dict(os.environ, PATH=str(HERE / "fake_claude") + os.pathsep + os.environ["PATH"], FAKE_PLAN=str(gp), FAKE_LOG=str(tmp / "guard_log.txt")).items() if not k.startswith("DD_")}
    env.update({"DD_ALLOWED_AGENTS": "", "DD_LABEL_PREFIX": "T9-", **env_extra})
    r = subprocess.run(["orchestration/invoke_agent.sh", agent, str(bp), label, "--staged"], cwd=T, env=env, capture_output=True, text=True)
    return r.returncode
WD, AN = "development-world-designer", "development-development-systems-analyst"
check("consultation mode: allowed only for an agent on the consult list and a label with -consult-",
      guard({"DD_CONSULT_AGENTS": WD}, WD, "T9-consult-wd") == 0 and guard({"DD_CONSULT_AGENTS": WD}, WD, "T9-wd") == 6
      and guard({"DD_CONSULT_AGENTS": WD}, "development-qa-tester", "T9-consult-qa") == 6 and guard({}, WD, "T9-consult-wd") == 6)
check("flag mode: allowed only for the Analyst with -flag- in the label, and only while a flag is open",
      guard({"DD_FLAG_AGENTS": AN}, AN, "T9-flag-1") == 0 and guard({"DD_FLAG_AGENTS": AN}, AN, "T9-analysis") == 6
      and guard({"DD_FLAG_AGENTS": AN}, WD, "T9-flag-1") == 6 and guard({}, AN, "T9-flag-1") == 6)

# ---- cost flags
FLAG_PLAN = {"P": {"next": "Rules unresolved"}, "D1": {"dispatch": ["development-systems-designer"]},
             "D2": {"dispatch": ["development-qa-tester"], "flag_assess": [{"label": "T001-s003-systems-designer", "text": "Why: long input.\nVerdict: JUSTIFIED"}]},
             "costs": {"development-systems-designer": 0.30, "development-qa-tester": 1.20}}
b = Box("flags"); b.run(); b.reply("a test request"); b.plan(FLAG_PLAN); m = b.reply("Approved brief")
st = b.state()["task"]; fl = {f["label"]: f for f in st.get("flags", [])}
d2 = b.read("pipeline_state/tasks/T001/step_briefs/s004-D2.md")
check("a Haiku run over 0.25 USD and a Sonnet run over 1.00 USD are flagged; the per-run cap is untouched",
      set(fl) == {"T001-s003-systems-designer", "T001-s004-qa-tester"} and fl["T001-s003-systems-designer"]["model"] == "haiku"
      and fl["T001-s004-qa-tester"]["model"] == "sonnet" and "DD_MAX_BUDGET_USD" not in d2, str(fl))
check("the next brief tells the Producer about the open flag, points to the raw files, and says it is a consultation that never replaces QA",
      "OPEN `T001-s003-systems-designer`" in d2 and "agent_design/tests/logs/" in d2 and "never instead" in d2 and "do not paste their contents" in d2
      and "Verdict: JUSTIFIED" in d2 and "-flag-" in d2, d2[-2500:])
check("the Analyst's assessment with a Verdict line closes its flag, the other stays open, QA still ran, and the user's question reports both",
      fl["T001-s003-systems-designer"]["status"] == "assessed" and fl["T001-s003-systems-designer"]["verdict"] == "JUSTIFIED"
      and fl["T001-s004-qa-tester"]["status"] == "open" and "High-cost flags in this task: 1 open, 1 assessed" in m
      and "D2 dispatch development-qa-tester -> exit 0" in b.log() and "D2 dispatch development-development-systems-analyst -> exit 0 (label flag-1)" in b.log(), m + b.log())
b = Box("flags_missing"); b.run(); b.reply("a test request")
bad = json.loads(json.dumps(FLAG_PLAN)); bad["D2"]["flag_assess"] = [{"label": "T001-s003-systems-designer", "text": None}]
b.plan(bad); m = b.reply("Approved brief")
check("dispatching the Analyst on a flag without getting an assessment file stops the box",
      "did not finish" in m and "no assessment" in m and "Verdict:" in m, m)
b = Box("noflag"); b.run(); b.reply("a test request")
ok = json.loads(json.dumps(FLAG_PLAN)); ok["costs"] = {"development-systems-designer": 0.20, "development-qa-tester": 0.90}; ok["D2"].pop("flag_assess")
b.plan(ok); m = b.reply("Approved brief")
check("a Haiku run at 0.20 USD and a Sonnet run at 0.90 USD are not flagged", not b.state()["task"].get("flags"), str(b.state()["task"].get("flags")))

# ---- the model each run was served must match orchestration/models.json
b = Box("models"); b.run(); b.reply("a test request")
b.plan({"P": {"next": "Rules unresolved"}, "D1": {"dispatch": ["development-systems-designer"], "outputs": ["x.md"]}, "serve_model": {"development-systems-designer": "claude-opus-5-5"}})
m = b.reply("Approved brief")
check("a run served a different model from the one models.json names stops the box and says which",
      "did not finish" in m and "is set to haiku in orchestration/models.json but ran on claude-opus-5-5" in m, m)

# ---- stuck-run detector
b = Box("stuck", {"PIPELINE_STUCK_SECONDS": "3", "PIPELINE_POLL_SECONDS": "1"}); b.plan({"P0": {"hang": 25}}); b.run()
t0 = _time.time(); m = b.reply("a test request"); took = _time.time() - t0
check("a box that shows no activity for the stuck limit is stopped and the user is told why (here after 3 seconds, not 25)",
      "did not finish" in m and "was stopped: no activity" in m and took < 15, f"{took:.1f}s\n{m}")

# ---- run_check.sh wrapper
def rc(*args):
    r = subprocess.run(["orchestration/run_check.sh", *args], cwd=T, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True); return r.stdout
(T / "work").mkdir(exist_ok=True); prog = T / "work" / "prog.sh"; prog.write_text("#!/bin/sh\necho hello from work\n"); prog.chmod(0o755)
check("run_check.sh prints the program's output and its exit code, and refuses programs that are not allowed",
      rc("python3", "-c", "import sys; sys.exit(3)").strip().endswith("EXIT=3") and "hello from work" in rc("work/prog.sh") and rc("work/prog.sh").strip().endswith("EXIT=0")
      and "refused" in rc("rm", "-rf", "x") and rc("rm", "-rf", "x").strip().endswith("EXIT=126") and "refused" in rc("bash", "-c", "id")
      and "refused" in rc("/bin/ls") and "refused" in rc("../outside.sh"), rc("rm", "-rf", "x"))

# ---- allowlists
al = json.loads((SRC / "orchestration" / "allowlists.json").read_text())
comp = ["g++", "clang++", "cmake", "make", "ninja"]
check("compilers are granted to the Software Engineer and QA only; WebFetch to the Systems Designer and the Asset Curator only; the Critic has its own entry without WebSearch",
      all(f"Bash({c}:*)" in al["development-software-engineer"] and f"Bash({c}:*)" in al["development-qa-tester"] for c in comp)
      and not any("Bash(g++:*)" in v for k, v in al.items() if k not in ("development-software-engineer", "development-qa-tester") and isinstance(v, str))
      and "WebFetch" in al["development-systems-designer"] and "WebFetch" in al["development-asset-curator"] and not any("WebFetch" in v for k, v in al.items() if k not in ("development-systems-designer", "development-asset-curator") and k != "_comment" and isinstance(v, str))
      and "development-critic" in al and "WebSearch" not in al["development-critic"], str(al.get("development-critic")))
check("every role that can run python also has run_check.sh",
      all("run_check.sh" in v for k, v in al.items() if not k.startswith("_comment") and "Bash(python3:*)" in v and isinstance(v, str)))

# ---- what the Producer is told
b = Box("brief"); b.run(); b.reply("a test request"); br = b.read("pipeline_state/tasks/T001/step_briefs/s001-P0.md")
check("the Producer's starting brief tells it to estimate the budget with orchestration/estimate_cost.py and to propose the budget it prints (twice its estimate), not a guess",
      "orchestration/estimate_cost.py route" in br and "Propose the budget it prints (twice its estimate)" in br, br[-600:])
check("the Producer's brief carries the team, tools, build-tool advice, inputs, prices, measured cost history, consultation and roster rules",
      "## The team you coordinate" in br and "Build tools: the Software Engineer and QA may run g++" in br and "engine-neutral C++ core" in br
      and "run_check.sh <program>" in br and "## Data the user has supplied" in br and "Source: Anthropic pricing page" in br
      and "## Measured cost history" in br and "Consultations: you may dispatch any of the other eleven agents read-only" in br and "Roster rule" in br
      and "QA on its own row" in br and "Mordor-Original-Manual.pdf" not in br and "Mordor-Recovered-Community-Archive.zip" not in br, br[-3000:])


# ======================================================================= review box, failure log, failure analyst, carry-forward
CR_START = {"P": {"next": "Required systems accepted"}, "C1": {"dispatch": ["development-world-designer"]},
            "C2": {"dispatch": ["development-qa-tester"]}, "K": {"next": "Not an arrow"}}

def at_cr(name, cr, extra=None, pre=None):
    """Request -> approved brief -> P -> C1 -> the review box (-> assembly -> 'You accept content?' if it passes)."""
    b = Box(name); b.run(); b.reply("a test request")
    if pre: pre(b)
    b.plan({**CR_START, **(extra or {}), "CR": cr})
    return b, b.reply("Approved brief")

def flog_entries(b):
    f = b.T / "pipeline_state/tasks/T001/failures.jsonl"
    return [json.loads(x) for x in f.read_text().splitlines()] if f.exists() else []

FL = lambda b: (b.T / "pipeline_state/tasks/T001/failures.md").read_text()

b, m = at_cr("rv_pass", {})
st = b.state()["task"]; lg = b.log()
check("both reviewers pass: the program sends the content on to assembly, and the user is asked 'You accept content?'",
      "You accept content?" in m and [h["box"] for h in st["history"]][:4] == ["P0", "P", "C1", "CR"] and "\"Reviews pass\" to C2" in str(st["history"][3]["arrow"]), m + str(st["history"]))
check("in the review box the Producer is allowed to dispatch nobody; the program ran both reviewers, labeled by role",
      "producer CR prepare effort medium allowed []" in lg and "producer CR decide effort medium allowed []" in lg
      and "ran development-critic with model sonnet" in lg and "ran development-style-guide with model sonnet" in lg
      and "label T001-s004-critic" in lg and "label T001-s004-style-guide" in lg, lg)
check("each reviewer reads a copy of its brief outside work/<task>/briefs/, and may not read pipeline_state, the other agents' briefs or the run logs",
      list((b.T / "work/T001/review_briefs").glob("s004-*.md")) and "denied development-style-guide: Read(./pipeline_state/**)" in lg
      and "Read(./work/*/briefs/**)" in lg.split("denied development-style-guide:")[1].splitlines()[0]
      and "denied development-critic:" in lg, lg)
check("both reports, the request and the assessment are kept under work/<task>/review/<step>/, and both reports are named in the assessment",
      all((b.T / f"work/T001/review/s004/{n}").is_file() for n in ("critic_report.md", "style_report.md", "assessment.md", "request.json"))
      and "critic_report.md" in b.read("work/T001/review/s004/assessment.md") and "style_report.md" in b.read("work/T001/review/s004/assessment.md"), "")
check("with no failures at all the analyst is skipped and the message says so, under the question", m.startswith("Producer:") and "Failure analyst: skipped" in m and "failure-analyst" not in b.log(), m[:200])
check("one combined round was counted, and nothing about a failed review is in the failure log", st.get("review_rounds") == 1 and not [e for e in flog_entries(b) if e["kind"] in ("reviewer-failed", "send-back")], str(flog_entries(b)))

# a reviewer whose quotes do not verify is sent back by the program, up to max_quote_retries (2) times, before the box stops
CR_FIXABLE = {"critic": {"report": f"Read check: x\n{BAD}\nVerdict: CONSISTENT\n", "retry_report": f"Read check: x\n{GOOD}\nVerdict: CONSISTENT\n"}}
b, m = at_cr("rv_quote_fix", CR_FIXABLE)
lg = b.log(); es = flog_entries(b)
check("a critic whose quote does not verify is run again by the program, told which quote failed, and the box then passes without asking the user",
      "You accept content?" in m and "label T001-s004-critic-retry1" in lg and "label T001-s004-critic-retry2" not in lg
      and "brief for development-critic mentions failed quotes: True" in lg and lg.count("ran development-style-guide") == 1, m + lg)
check("the failed quote is in the failure log with the action 'sent the reviewer back'",
      any(e["kind"] == "reviewer-failed" and "sent the reviewer back" in e.get("action", "") for e in es), str(es))
b, m = at_cr("rv_quote_bad", {"critic": {"report": f"Read check: x\n{BAD}\nVerdict: CONSISTENT\n"}})
lg = b.log()
check("a critic whose quotes still fail after two retries stops the box: three critic runs in all, the style reviewer runs once",
      "did not finish" in m and "its quotes did not verify" in m and "after 2 automatic retries" in m
      and "label T001-s004-critic-retry2" in lg and "label T001-s004-critic-retry3" not in lg and lg.count("ran development-style-guide") == 1, m + lg)

# any other reviewer failure (exit, no report) is also sent back, up to two times
b, m = at_cr("rv_exit_fix", {"critic": {"exit": 1, "retry_exit": 0}})
lg = b.log()
check("a critic that exits with an error is run again, and when the retry succeeds the box passes without asking the user",
      "You accept content?" in m and "label T001-s004-critic-retry1" in lg and "label T001-s004-critic-retry2" not in lg, m + lg)
b, m = at_cr("rv_noreport_fix", {"style": {"no_report": True, "retry_no_report": False}})
lg = b.log()
check("a style reviewer that wrote no report is run again; the retry's brief says what went wrong",
      "You accept content?" in m and "label T001-s004-style-guide-retry1" in lg, m + lg)
b, m = at_cr("rv_exit_bad", {"critic": {"exit": 1}})
lg = b.log()
check("a critic that keeps failing is tried three times in all, then the box stops with the reason and the retry count",
      "did not finish" in m and "ended with exit code 1" in m and "after 2 automatic retries" in m
      and "label T001-s004-critic-retry2" in lg and "label T001-s004-critic-retry3" not in lg, m + lg)

# "tell producer ..." / "ask producer ...": the user says something to the Producer without choosing. The Producer responds NOW; what it requests
# (asking a named agent a question) the program validates and carries out; the question stays waiting; nothing is chosen; nothing is carried to a later brief.
def ledger_rows(b):
    import csv
    f = b.T / "agent_design/tests/run_ledger.csv"
    return list(csv.DictReader(f.open())) if f.exists() else []

def decisions_n(b): return len(b.state()["task"]["decisions"])

b = Box("note"); b.run(); m0 = b.reply("a test request")
before = b.state()["task"]["position"]; nd = decisions_n(b)
b.plan({"ask": {"answer": "Fine, I will keep it in mind.", "actions": []}})
m = b.reply("tell the producer the townsperson must be free of any copyright claim")
st = b.state()
check("'tell the producer ...' runs the Producer at once (not a note for later), shows its reply, and the same question stays waiting with nothing chosen",
      m.startswith("Producer's reply:") and "Fine, I will keep it in mind." in m and "You approve the starting brief?" in m
      and "producer answered a question: the townsperson must be free of any copyright claim (kind tell" in b.log()
      and st["pending"] is not None and st["task"]["position"] == before and decisions_n(b) == nd and "producer_notes" not in st["task"], m[:400] + b.log())
check("the Producer started by a tell/ask has no right to dispatch or consult anyone itself", "allowed []" in b.log() and "consult []" in b.log(), b.log())
check("a tell/ask with no action named starts no other agent", not [r for r in ledger_rows(b) if "askagent" in r["label"]], b.log())
b.plan({"ask": {"answer": "I will have the Asset Curator ask itself.", "actions": [{"agent": "Asset Curator", "question": "why did you refuse?"}]},
        "askagent": {"development-asset-curator": {"answer": "I refused because the asset had no licence.\nSecond line."}}})
m = b.reply("engage ask producer ask the curator why it refused")
st = b.state(); rows = [r for r in ledger_rows(b) if "askagent" in r["label"]]
check("'ask producer ask the curator why it refused': the Producer asks for the Asset Curator, the program runs the Asset Curator once (read-only, haiku, consultation cap), "
      "and the Curator's own answer is shown word for word with the Producer's reply above the same waiting question",
      m.startswith("Producer's reply:") and "Asset Curator was asked: \"why did you refuse?\"" in m
      and "> I refused because the asset had no licence.\n> Second line." in m and m.index("I refused") < m.index("still waiting") < m.index("You approve the starting brief?")
      and len(rows) == 1 and rows[0]["agent"] == "development-asset-curator"
      and "development-asset-curator was asked by the user: why did you refuse? (label T001-s001-askagent-1-asset-curator, model haiku, tools [Read Glob Grep], cap 0.30)" in b.log()
      and st["pending"] is not None and st["task"]["position"] == before and decisions_n(b) == nd, m[:600] + b.log())
check("the question stays waiting, no choice is recorded, no box ran, and nothing the user said counts as engage",
      not st["task"].get("engaged_next") and not list((b.T / "pipeline_state/tasks/T001/next_engaged").glob("*"))
      and [h["box"] for h in st["task"]["history"]] == ["P0"] and st["task"]["budget_usd"] is None, m[:200])
talk = b.read("pipeline_state/tasks/T001/producer_talk.md")
check("what was said and answered is kept in producer_talk.md (a record only), word for word, and not in decisions.md",
      "ask the curator why it refused" in talk and "I refused because the asset had no licence." in talk
      and "ask the curator why it refused" not in b.read("pipeline_state/tasks/T001/decisions.md"), talk)
check("an ask run is charged to the task's ledger", float(rows[0]["cost_usd"] or 0) > 0, rows)
# a named agent that does not exist
b.plan({"ask": {"answer": "I will ask them.", "actions": [{"agent": "Cheese Wizard", "question": "why?"}]}})
n_rows = len([r for r in ledger_rows(b) if "askagent" in r["label"]])
m = b.reply("ask producer ask the cheese wizard why")
es = flog_entries(b)
check("a named agent that does not exist: nothing is run, a clear message names it and the agents that can be asked, the failure log has an entry, and the question stays waiting",
      "no agent called 'Cheese Wizard'" in m and "Asset Curator" in m and "You approve the starting brief?" in m and len([r for r in ledger_rows(b) if "askagent" in r["label"]]) == n_rows
      and any(e["kind"] == "invalid-request" and "Cheese Wizard" in e["summary"] for e in es) and b.state()["pending"] is not None, m[:500] + str(es))
# the Producer asks for a task instead of a question: not carried out
b.plan({"ask": {"answer": "Done.", "actions": [{"agent": "QA Tester", "task": "test everything"}]}})
n_rows = len([r for r in ledger_rows(b) if "askagent" in r["label"]])
m = b.reply("tell producer have QA test everything")
check("an action that is work, not a question, is not carried out and the user is told so",
      "from here an agent can only be asked a question" in m and len([r for r in ledger_rows(b) if "askagent" in r["label"]]) == n_rows and "You approve the starting brief?" in m, m[:500])
# the named agent fails (both tries)
b.plan({"ask": {"answer": "I will ask.", "actions": [{"agent": "development-asset-curator", "question": "why?"}]},
        "askagent": {"development-asset-curator": {"exit": 1}}})
m = b.reply("ask producer ask the curator why")
es = flog_entries(b)
check("a named agent that fails is tried once more, then the message says it could not be asked, the failure log has the entries, and the question stays waiting",
      "Asset Curator could not be asked" in m and "exit code 1" in m and "You approve the starting brief?" in m
      and "askagent-2-asset-curator-retry1" in b.log() and "askagent-2-asset-curator-retry2" not in b.log()
      and any(e["kind"] == "ask-agent-failed" and "after one retry" in e["summary"] for e in es) and any(e["kind"] == "exit" and "askagent" in e["label"] for e in es)
      and b.state()["pending"] is not None, m[:500] + str(es)[-600:])
# fails once, the retry works
b.plan({"ask": {"answer": "I will ask.", "actions": [{"agent": "development-asset-curator", "question": "why?"}]},
        "askagent": {"development-asset-curator": {"attempts": [{"exit": 1}, {"answer": "Second time lucky."}]}}})
m = b.reply("ask producer ask the curator why")
check("a named agent that fails once and answers on its one retry: its answer is shown", "> Second time lucky." in m, m[:500])
# an empty answer
b.plan({"ask": {"answer": "I will ask.", "actions": [{"agent": "development-asset-curator", "question": "why?"}]},
        "askagent": {"development-asset-curator": {"empty": True}}})
m = b.reply("ask producer ask the curator why")
check("an agent that gives no answer is reported as such", "could not be asked" in m and "gave no answer" in m, m[:500])
# the guard: budget reached
b.plan({"ask": {"answer": "I will ask.", "actions": [{"agent": "development-asset-curator", "question": "why?"}]}})
tt = json.loads((b.T / "pipeline_state/state.json").read_text()); import csv as _csv; tt["task"]["budget_usd"] = sum(float(r["cost_usd"] or 0) for r in ledger_rows(b)) + 0.01   # the Producer run still fits; the agent after it does not
(b.T / "pipeline_state/state.json").write_text(json.dumps(tt))
n_rows = len([r for r in ledger_rows(b) if "askagent" in r["label"]])
m = b.reply("ask producer ask the curator why")
check("the budget guard applies: past the task's approved budget the agent is not run, the program's own refusal is the reason, and the question stays waiting",
      "could not be asked" in m and "refused by the program's own guard" in m and "approved budget" in m
      and len([r for r in ledger_rows(b) if "askagent" in r["label"]]) == n_rows and "You approve the starting brief?" in m, m[:600])
# the Producer itself fails
b.plan({"ask": {"exit": 1}})
m = b.reply("ask producer will this work?")
check("if the Producer cannot respond, the message says so plainly, nothing is asked of anyone, and the question stays waiting",
      m.startswith("Producer: I could not respond to that") and "Nothing was asked of anyone" in m and "You approve the starting brief?" in m, m[:300])
b.plan({})
m = b.reply("Approved brief")
brief = b.read("pipeline_state/tasks/T001/step_briefs/s002-P.md")
check("nothing the user said to the Producer is carried into the next brief (it cannot change the plan), and no notes are kept",
      "Notes from the user" not in brief and "townsperson" not in brief and "why did you refuse" not in brief and "no licence" not in brief
      and "producer_notes" not in b.state()["task"], brief[-600:])
b2 = Box("note_empty2"); b2.run(); b2.reply("a test request"); m = b2.reply("tell producer")
check("'tell producer' with nothing after it sends nothing and says so", "Nothing was sent" in m and "You approve the starting brief?" in m, m[:300])
# the guard in invoke_agent.sh: an ask-mode run only from the program at the top level
(b2.T / "work" / "T001").mkdir(parents=True, exist_ok=True)
(b2.T / "work/T001/x.md").write_text("brief")
def inv(extra):
    return subprocess.run(["orchestration/invoke_agent.sh", "development-asset-curator", "work/T001/x.md", "T001-s001-askagent-1-asset-curator", "--staged"],
                          cwd=b2.T, env={**b2.env, "DD_LABEL_PREFIX": "T001-s001-", "DD_TASK_PREFIX": "T001-", "DD_ALLOWED_AGENTS": "", **extra}, capture_output=True, text=True)
r = inv({})
check("a question run with no DD_ASK_AGENTS is refused by the guard", r.returncode == 6 and "may not work in this box" in r.stderr, r.stderr)
r = inv({"DD_ASK_AGENTS": "development-asset-curator", "DD_RUNNER_DEPTH": "1"})
check("a question run started by an agent's own command (nested) is refused by the guard", r.returncode == 6, r.stderr)
r = inv({"DD_ASK_AGENTS": "development-qa-tester"})
check("a question run for an agent other than the one the program named is refused", r.returncode == 6, r.stderr)

STYLE_REVISE = {"style": {"report": "Read check: x\nVerdict: revise\n"}}
b, m = at_cr("rv_fail", STYLE_REVISE)
st = b.state()["task"]; es = flog_entries(b); lg = b.log()
check("a style 'revise' alone sends the content back to C1 even though the critic passed (hard gate), up to the cap, then the user is asked",
      "has already run 2 times" in m and [h["box"] for h in st["history"]].count("CR") == 3 and [h["box"] for h in st["history"]].count("C1") == 3
      and "Report from development-critic:" in m and "Report from development-style-guide:" in m, m + str([h["box"] for h in st["history"]]))
check("each send-back and the cap are in the failure log, with the reports as evidence",
      len([e for e in es if e["kind"] == "send-back"]) == 2 and any(e["kind"] == "loop-cap" for e in es)
      and any("style_report.md" in " ".join(e["evidence"]) for e in es if e["kind"] == "send-back"), str(es))
c1 = b.read("pipeline_state/tasks/T001/step_briefs/s005-C1.md")
check("the C1 brief after a failed review carries the failure log, both reports and the assessment forward",
      "Earlier findings to carry into every brief" in c1 and "failures_recent.md" in c1 and "review/s004/critic_report.md" in c1 and "review/s004/style_report.md" in c1 and "review/s004/assessment.md" in c1, c1[-900:])
check("the Producer's dispatch in C1 went through the guard (the brief listed the carried paths)",
      "C1 dispatch development-world-designer -> exit 0" in lg and "failures_recent.md" in b.read("work/T001/briefs/005-development-world-designer.md"), lg)
check("the analyst ran before the cap question on Haiku at max effort, started by the program, and its report is shown under the question",
      "ran development-failure-analyst with model haiku cap 1.00 effort max" in lg and "Failure analyst report on failure-log entries #1 to" in m
      and m.index("- End this task here (not an arrow in the diagram: ends this task)") < m.index("Failure analyst report on"), lg + m[:300])
check("the failure log is a readable file with program-detected entries, and the analyst's report is a file",
      (b.T / "work/T001/analysis/failure_report_01.md").is_file() and "program-detected" in FL(b), FL(b)[:600])
m2 = b.reply("Reviews pass")
check("the user can pick 'Reviews pass' at the cap, and the next report analyses only what is new",
      "You accept content?" in m2 and ("Failure analyst: skipped" in m2 or "Failure analyst report" in m2), m2[:300])

# ---- the Systems Analyst is started by the program before every choice, and its thoughts (a .md file) come with the message
b = Box("watch", extra_env={"DD_WATCH": "1"}); m = b.run(); m = b.reply("a test request")
lg = b.log()
import glob as _glob
_f1 = sorted(_glob.glob(str(b.T / "analyst_thoughts" / "*_T001_watch01*.md")))
check("before the starting-brief choice the program starts the Systems Analyst, on its own label, and the message names its thoughts file and its summary",
      len(_f1) == 1 and "ran development-development-systems-analyst watch analyst_thoughts/" in lg
      and f"Systems Analyst's thoughts (a .md file): analyst_thoughts/{pathlib.Path(_f1[0]).name}" in m
      and "fake thought about the crew" in m, lg[-400:] + m[-500:])
check("the choices still come first and the analyst's thoughts are under them",
      m.startswith("Producer:") and m.index("Approved brief") < m.index("Systems Analyst's thoughts"), m[:300])
check("the Systems Analyst's run is in the ledger under the task and costs go to the task budget",
      "watch01-systems-analyst" in b.read("agent_design/tests/run_ledger.csv"), "")
b.plan({}); m3 = b.reply("Revise recommendation")
_all = sorted(_glob.glob(str(b.T / "analyst_thoughts" / "*.md")))
check("every watch writes a new thoughts file with its own name (time, task, watch number), and an earlier file is never overwritten",
      len(_all) == 2 and len({pathlib.Path(x).name for x in _all}) == 2 and pathlib.Path(_f1[0]).name in [pathlib.Path(x).name for x in _all]
      and "_T001_watch02" in _all[1], str(_all))
check("the second watch's brief lists the first file as one of the Analyst's earlier files",
      pathlib.Path(_f1[0]).name in b.read("work/T001/analyst/brief_02.md"), b.read("work/T001/analyst/brief_02.md")[:900])
b.plan({"watch": {"no_report": True}}); m2 = b.reply("Revise recommendation")
check("a Systems Analyst run that writes no file is reported, logged as a failure, and the question is still asked",
      "Systems Analyst: it did not finish this time" in m2 and "Approved brief" in m2 and any(e["kind"] == "watch-failed" for e in flog_entries(b)), m2[-400:])


# ---- the brief points the Systems Analyst at the failure log and the other records, and its tools let it read them
_al = json.loads((SRC / "orchestration" / "allowlists.json").read_text())
_sa_tools = _al["development-development-systems-analyst"].split()
check("the Systems Analyst may Read, Grep and Glob, and no deny rule keeps it out of pipeline_state/, work/ or the logs",
      all(x in _sa_tools for x in ("Read", "Grep", "Glob")) and "development-development-systems-analyst" not in _al.get("_deny", {}), str(_sa_tools))
_rolef = (SRC / "agent_design/development_candidates/development-development-systems-analyst.md").read_text()
check("its role file points to the failure log and the failure analyst's reports", "failures.md" in _rolef and "failures.jsonl" in _rolef and "failure_report_NN.md" in _rolef, "")

# ---- the Systems Analyst runs after the message is out, as its own process (DD_ANALYZE_INLINE unset)
import glob as _glob2, re as _re2
b = Box("watch_bg", extra_env={"DD_WATCH": "1", "DD_ANALYZE_INLINE": ""}); b.run()
subprocess.run([sys.executable, "-I", "orchestration/failure_log.py", "append", "--task", "T001", "--kind", "exit", "--summary", "seeded for the watch", "--label", "T001-s001-x"],
               cwd=b.T, env=b.env, check=True)
b.plan({"watch": {"hang": 12}})
m = b.reply("a test request")
_pm = _re2.search(r"will appear at (analyst_thoughts/\S+?\.md)", m)
_p1 = _pm.group(1) if _pm else "none"
check("the message is shown at once: it says the Systems Analyst is working and gives the exact path of its thoughts file, which does not exist yet",
      _pm is not None and "_T001_watch01" in _p1 and "Systems Analyst: working on this choice's thoughts" in m and "Approved brief" in m
      and not (b.T / _p1).exists() and "Systems Analyst's thoughts (a .md file)" not in m, m[-500:])
check("the run is over, holds no lock, and the analyst is its own live process with a marker; state.json has no thoughts file yet",
      not (b.T / "pipeline_state" / "run.lock").exists() and (b.T / "work/T001/analyst/running.json").is_file()
      and not b.state()["task"].get("analyst_files") and b.state()["task"]["analyst_runs"] == 1, str(b.state()["task"].get("analyst_files")))
brief1 = b.read("work/T001/analyst/brief_01.md")
check("its brief lists the failure log (failures.md, failures.jsonl), the failure analyst's reports, the step logs, the run logs and the ledger as available at its discretion",
      "## Available to read at your discretion" in brief1 and all(x in brief1 for x in ("pipeline_state/tasks/T001/failures.md", "pipeline_state/tasks/T001/failures.jsonl",
      "work/T001/analysis/", "failure_report_NN.md", "pipeline_state/tasks/T001/step_logs/", "agent_design/tests/logs/", "agent_design/tests/run_ledger.csv"))
      and f"`{_p1}`" in brief1, brief1[:2500])
m2 = b.reply("Revise recommendation")   # a second question while the first analyst is still working
check("two questions in a row never run two analysts at once: the second message says the first is still working and names its file",
      f"Systems Analyst: still working on its thoughts for an earlier choice (they will appear at {_p1})" in m2
      and b.log().count("ran development-development-systems-analyst watch") == 1 and b.state()["task"]["analyst_runs"] == 1, m2[-400:])
for _ in range(120):
    if (b.T / "work/T001/analyst/result_01.json").is_file():
        break
    _time.sleep(0.5)
check("the thoughts file appears later at that exact path, with a unique name, and the stand-in could read the failure log, its json, the step logs, the ledger and the run logs",
      (b.T / _p1).is_file() and "watch could read:" in b.log() and all(x in b.log().split("watch could read:")[1].split("\n")[0] for x in
      ("pipeline_state/tasks/T001/failures.md", "pipeline_state/tasks/T001/failures.jsonl", "pipeline_state/tasks/T001/step_logs/", "agent_design/tests/run_ledger.csv")), b.log()[-600:])
check("the detached analyst did not write state.json: the file is not in the state until the next run takes it in", not b.state()["task"].get("analyst_files"))
b.plan({})
m3 = b.reply("Revise recommendation")
_pm3 = _re2.search(r"will appear at (analyst_thoughts/\S+?\.md)", m3)
check("the NEXT message carries the thoughts file's path and summary under the question, and a new watch (new unique path) starts without a lock",
      f"Systems Analyst's thoughts (a .md file): {_p1}\nSummary:\n- fake thought about the crew" in m3 and m3.startswith("Producer:")
      and m3.index("Approved brief") < m3.index("Systems Analyst's thoughts") and _pm3 is not None and _pm3.group(1) != _p1 and "_T001_watch02" in _pm3.group(1), m3[-700:])
check("ingest: analyst_files lists the file, the result is taken in", b.state()["task"]["analyst_files"] == [_p1] and (b.T / "work/T001/analyst/result_01.ingested").is_file(),
      str(b.state()["task"].get("analyst_files")))
for _ in range(120):
    if (b.T / "work/T001/analyst/result_02.json").is_file():
        break
    _time.sleep(0.5)
b.plan({"watch": {"no_report": True}})
m4 = b.reply("Revise recommendation")   # takes in watch 02, starts watch 03, which fails
check("the second watch's brief lists the first file as an earlier file", _p1 in b.read("work/T001/analyst/brief_02.md"), "")
for _ in range(120):
    if (b.T / "work/T001/analyst/result_03.json").is_file():
        break
    _time.sleep(0.5)
_code = r"""
import sys, json, os, subprocess; sys.argv = ['x']; import run_pipeline as rp
out = {}
d = rp.ANALYST_DIR('T001')
st = rp.load_state()
rp.ingest_watch(st)   # the failed watch's result
out['fail_note'] = st['task'].get('watch_pending_note', '')
out['files'] = st['task'].get('analyst_files')
st['task']['watch_pending_note'] = ''
p = subprocess.Popen(['true']); p.wait()   # a dead process, a stale marker, no result
(d / 'running.json').write_text(json.dumps({'pid': p.pid, 'n': 9, 'file': 'analyst_thoughts/x_T001_watch09.md'}))
rp.ingest_watch(st)
out['dead_note'] = st['task'].get('watch_pending_note', ''); out['marker_left'] = (d / 'running.json').exists()
out['lock'] = (rp.ROOT / 'pipeline_state' / 'run.lock').exists()
print(json.dumps(out))
"""
_r = subprocess.run([sys.executable, "-c", _code], cwd=b.T, env=b.env, capture_output=True, text=True)
try: _o = json.loads(_r.stdout.strip().splitlines()[-1])
except Exception: _o = {}
check("a watch that wrote no file: the next message says so plainly (with the path it was due at), the failure is logged as watch-failed, nothing blocked",
      "Systems Analyst: it did not finish this time" in _o.get("fail_note", "") and "_T001_watch03" in _o.get("fail_note", "") and "did not write" in _o.get("fail_note", "")
      and any(e["kind"] == "watch-failed" for e in flog_entries(b)) and len(_o.get("files") or []) == 2, _r.stdout + _r.stderr)
check("a dead analyst process with a stale marker and no result gives a plain note, clears the marker, logs it, and leaves no lock",
      "its process ended without a result" in _o.get("dead_note", "") and "watch09" in _o.get("dead_note", "") and _o.get("marker_left") is False and _o.get("lock") is False
      and "Systems Analyst process ended without writing a result" in (b.T / "pipeline_state/tasks/T001/failures.md").read_text(), _r.stdout + _r.stderr)


# ---- the failure analyst works after the message is out, in the same run: the message comes first, the report at the top of the next one
def at_cr_bg(name, cr):
    b = Box(name, extra_env={"DD_ANALYZE_INLINE": ""}); b.run(); b.reply("a test request")
    b.plan({**CR_START, "CR": cr})
    return b, b.reply("Approved brief")
b, m = at_cr_bg("rv_bg", STYLE_REVISE)
st = b.state()["task"]
check("the message is written first and says the analyst is working; it does not carry the report, and the question comes first",
      "Failure analyst: working on the new failure-log entries" in m and "Failure analyst report" not in m
      and m.startswith("Producer:") and m.index("- End this task here (not an arrow in the diagram: ends this task)") < m.index("Failure analyst: working"), m[:500])
check("the pipeline run is over and holds no lock while the analyst works: it is its own process", not (b.T / "pipeline_state" / "run.lock").exists())
for _ in range(120):   # the analyst is a separate process: wait for its result file
    if (b.T / "work/T001/analysis/result_01.json").is_file():
        break
    _time.sleep(0.5)
check("the separate analyst process finished: its report is a file, and it ran on Haiku at max effort",
      (b.T / "work/T001/analysis/failure_report_01.md").is_file() and "ran development-failure-analyst with model haiku cap 1.00 effort max" in b.log(), b.log()[-300:])
check("the analyst did not write state.json: the report is not in the state until the next run takes it in",
      not b.state()["task"]["analysis"]["reports"])
m2 = b.reply("Reviews pass")
check("the next message carries the analyst's report under the question, and the question comes first",
      m2.startswith("Producer:") and "You accept content?" in m2 and m2.index("You accept content?") < m2.index("Failure analyst report on failure-log entries #1 to"), m2[:300])
_an = b.state()["task"]["analysis"]
check("ingest: after that next run state.json lists the report, the result file is taken in, and no marker is left",
      len(_an["reports"]) == 1 and _an["last_count"] >= 1 and (b.T / "work/T001/analysis/result_01.ingested").is_file()
      and not list((b.T / "work/T001/analysis").glob("result_*.json")) and not (b.T / "work/T001/analysis/running.json").exists(), str(_an))
_code = r"""
import sys, json, os, subprocess, pathlib; sys.argv = ['x']; import run_pipeline as rp
out = {}
d = rp.ROOT / 'work' / 'T001' / 'analysis'
# (b) a live process in the marker: no second analyst
(d / 'running.json').write_text(json.dumps({'pid': os.getpid(), 'att': 9, 'first': 1, 'last': 2}))
out['alive'] = rp.analysis_marker('T001') is not None
st = rp.load_state(); st['task']['analysis']['last_count'] = 0
st['pending'] = {'message': 'Q'}
rp.ANALYZE_SPAWN.clear()
rp.maybe_analyze(rp.Flow(), st)
out['spawned'] = bool(rp.ANALYZE_SPAWN); out['msg'] = st['pending']['message']
# (c) a dead process, a stale marker, no result
p = subprocess.Popen(['true']); p.wait()
(d / 'running.json').write_text(json.dumps({'pid': p.pid, 'att': 9, 'first': 3, 'last': 4}))
st = rp.load_state(); st['task']['analysis']['pending_note'] = ''
rp.ingest_analysis(st)
out['note'] = st['task']['analysis']['pending_note']; out['marker_left'] = (d / 'running.json').exists()
out['lock'] = (rp.ROOT / 'pipeline_state' / 'run.lock').exists()
print(json.dumps(out))
"""
_r = subprocess.run([sys.executable, "-c", _code], cwd=b.T, env=b.env, capture_output=True, text=True)
try: _o = json.loads(_r.stdout.strip().splitlines()[-1])
except Exception: _o = {}
check("a second analyst is not started while one is alive (a marker with a live process): the user is told it is still working",
      _o.get("alive") is True and _o.get("spawned") is False and "still working on entries #1 to #2" in _o.get("msg", ""), _r.stdout + _r.stderr)
check("a dead process with a stale marker and no result gives a plain 'ended without a result' note, clears the marker, and leaves no lock",
      "process ended without a result" in _o.get("note", "") and "#3 to #4" in _o.get("note", "") and _o.get("marker_left") is False and _o.get("lock") is False
      and "ended without writing a result" in (b.T / "pipeline_state/tasks/T001/failures.md").read_text(), _r.stdout + _r.stderr)

b, m = at_cr("rv_noreport", {"style": {"no_report": True}})
lg = b.log(); es = flog_entries(b)
check("a reviewer that writes no report stops the box, nothing goes to the Producer's decide part, and the failure is logged with evidence",
      "did not finish" in m and "reviewer development-style-guide did not write its report" in m and "producer CR decide" not in lg
      and any(e["kind"] == "reviewer-failed" and e["agent"] == "development-style-guide" and e["evidence"] for e in es), m + lg)
b, m = at_cr("rv_exit", {"critic": {"exit": 1}})
es = flog_entries(b); lg = b.log()
check("a reviewer that exits with an error stops the box; the shell's 'exit' entry and the program's entry are both there, and nothing reached the decide part",
      "did not finish" in m and "ended with exit code 1" in m and any(e["kind"] == "exit" and e["label"].endswith("-critic") for e in es)
      and any(e["kind"] == "reviewer-failed" for e in es) and "producer CR decide" not in lg, m + str(es))
check("the failure analyst ran for those new failures, and its report is shown under the question", "Failure analyst report" in m and m.index("- End this task here") < m.index("Failure analyst report"), m[:200])

b, m = at_cr("rv_retry", {"req_modes": ["bad_json", "ok"]})
es = flog_entries(b); rb = b.read("pipeline_state/tasks/T001/step_briefs/s004-CR-prepare2.md")
check("a bad request file gets one error message and a second try that succeeds",
      "You accept content?" in m and any(e["kind"] == "invalid-request" and "not valid JSON" in e["summary"] for e in es), m + str(es))
check("the retry brief says only the request file needs rewriting, lists the valid briefs as 'do not open', and shows the valid form without pointing at the sources",
      "Only the request file" in rb and "Do not open them" in rb and "briefs/s004-critic.md" in rb and "briefs/s004-style-guide.md" in rb
      and "08_Final_GDD" not in rb and "style_guide.md" not in rb and "lore.md" not in rb and '"reviews"' in rb, rb)
b, m = at_cr("rv_retry2", {"req_modes": ["wrong_output", "missing_role", "bad_json"]})
check("a request still invalid after the retries stops the box and says what was wrong",
      "did not finish" in m and "still not valid after 3 tries" in m, m)
b, m = at_cr("rv_badbrief", {"req_modes": ["bad_brief", "ok"]})
rb = b.read("pipeline_state/tasks/T001/step_briefs/s004-CR-prepare2.md")
check("a brief missing its output path, acceptance criteria and stop limit is named in the error, and the valid brief is listed as valid",
      "does not contain" in rb and "briefs/s004-critic.md" in rb.split("What is wrong")[0] and "briefs/s004-style-guide.md" in rb.split("What is wrong")[1], rb)
b, m = at_cr("rv_unnamed", {"assessment": "unnamed"})
check("an assessment that does not name both reports is refused", "did not finish" in m and "does not name every report" in m, m)
b, m = at_cr("rv_noassess", {"assessment": "none"})
check("a missing assessment is refused", "did not finish" in m and "did not write its assessment" in m, m)

b, m = at_cr("rv_reported", {"failures": [{"summary": "the asset curator replied with nonsense", "evidence": ["work/T001/x.md"]}]})
es = flog_entries(b)
check("a failure the Producer reports is copied unchanged, labeled Producer-reported, with the Producer's evidence",
      any(e["source"] == "producer" and e["summary"] == "the asset curator replied with nonsense" and "work/T001/x.md" in e["evidence"] for e in es)
      and "(Producer-reported)" in FL(b) and "Failure analyst report" in m, FL(b))
def seed(b):
    subprocess.run([sys.executable, "-I", "orchestration/failure_log.py", "append", "--task", "T001", "--kind", "exit", "--summary", "seed", "--label", "T001-s001-x"],
                   cwd=b.T, env=b.env, check=True)
b, m = at_cr("rv_tamper", {"edit_failure_log": True}, pre=seed)
check("a Producer that edits the failure log is stopped", "did not finish" in m and "failure log" in m and "was edited" in m, m)
b, m = at_cr("rv_tamper2", {"tamper": True})
check("tampering with pipeline_state/ inside the review box is stopped too", "did not finish" in m and "pipeline_state/state.json" in m, m)

b2 = Box("an_fail2"); b2.run(); b2.reply("a test request"); b2.plan({**CR_START, "CR": {"style": {"no_report": True}}, "analyst": {"exit": 1}}); m = b2.reply("Approved brief")
check("if the analyst itself fails the user is told, the failure is logged, and the crew still reports (nothing blocks on it)",
      "Failure analyst: it was due" in m and "did not finish" in m and any(e["kind"] == "analysis-failed" for e in flog_entries(b2)), m[:400])
b2.plan({**CR_START, "CR": {}, "analyst": {}})
m = b2.reply("Run this box again")
check("the next report analyses the earlier failures that were never covered", "Failure analyst report on failure-log entries #1 to" in m, m[:300])


# ---- the carried failure file holds only the newest 25 entries; a log that reaches 25 makes the analyst say so
def seed30(b):
    for i in range(30):
        subprocess.run([sys.executable, "-I", "orchestration/failure_log.py", "append", "--task", "T001", "--kind", "exit", "--summary", f"seeded failure {i + 1}", "--label", f"T001-s001-x{i}"],
                       cwd=b.T, env=b.env, check=True)
b0, _ = at_cr("rv_few", STYLE_REVISE, pre=lambda bb: [subprocess.run([sys.executable, "-I", "orchestration/failure_log.py", "append", "--task", "T001", "--kind", "exit", "--summary", "s", "--label", f"T001-s001-y{i}"], cwd=bb.T, env=bb.env, check=True) for i in range(5)])
b, m = at_cr("rv_many", STYLE_REVISE, pre=seed30)
rec = b.read("pipeline_state/tasks/T001/failures_recent.md")
ab = b.read("work/T001/analysis/brief_01.md")
check("the file carried into C1 briefs holds only the newest 25 entries (the full log keeps all)",
      "the newest 25 of" in rec and rec.count("\n## #") == 25 and "seeded failure 1\n" not in rec and "seeded failure 30" in rec
      and FL(b).count("\n## #") > 25 and "seeded failure 1\n" in FL(b), rec[:400])
check("with 25 or more entries the analyst's brief says the count is unusually high and asks it to say so in its report", "unusually high" in ab and "at or above 25" in ab and "new failures since the last report" in ab, ab)
check("with fewer than 25 new failures since the last report, the analyst's brief does not say that",
      "unusually high" not in open(b0.T / "work/T001/analysis/brief_01.md").read(), "")


# ---- approved style references (box K)
GUIDE = ("# g\n## 8. Approved references (grows over time)\ntext\n| Date | Type | Path | What it demonstrates | Source |\n|---|---|---|---|---|\n"
         "| (none yet) | | | | |\n\n## 9. Scoring and verdicts\nx\n")
def at_k(name, cr, k, reply_text, guide=GUIDE, extra=None):
    """Through the review box, then the user accepts with reply_text, then box K runs with plan k."""
    def put(b):
        g = b.T / "work/inputs/style_guide.md"; g.parent.mkdir(parents=True, exist_ok=True); g.write_text(guide)
    b, m = at_cr(name, cr, extra=extra, pre=put)
    b.plan({**CR_START, "CR": cr, "K": {"next": "New goal or changed boundaries", **k}})
    return b, b.reply(reply_text)
G = lambda b: (b.T / "work/inputs/style_guide.md").read_text()

b, m = at_k("ref_ok", {}, {"add_refs": [{"path": "work/T001/x.md"}]}, "Accepted package, keep x.md as a reference")
check("a file the user's reply names, from a package that scored 93 with accept, is added to the approved references as 'accepted T001'",
      "work/T001/x.md" in G(b) and "accepted T001" in G(b) and "How can I help with development?" in m, G(b) + m)
b, m = at_k("ref_unnamed", {}, {"add_refs": [{"path": "work/T001/x.md"}]}, "Accepted package")
check("a file the user's reply did not name is refused, and the guide is left as it was",
      "did not finish" in m and "was not named in your reply" in m and "work/T001/x.md" not in G(b), m + G(b))
b, m = at_k("ref_low", {"style": {"report": "Read check: x\nOverall score: 85\nVerdict: accept\n"}}, {"add_refs": [{"path": "work/T001/x.md"}]}, "Accepted package, keep x.md")
check("a package whose style review scored 85 cannot add a reference", "did not finish" in m and "needs 90 or more and accept" in m and "work/T001/x.md" not in G(b), m)
b, m = at_k("ref_missing", {}, {"add_refs": [{"path": "work/T001/nothere.md"}]}, "Accepted package, keep nothere.md")
check("a reference to a file that does not exist is refused", "did not finish" in m and "does not exist" in m, m)
b, m = at_k("ref_source", {}, {"add_refs": [{"path": "work/T001/x.md", "source": "seed"}]}, "Accepted package, keep x.md")
check("the Producer cannot add a row with the source 'seed'", "did not finish" in m and "may add only" in m, m)
b, m = at_k("ref_other", {}, {"edit_guide_other": True}, "Accepted package")
check("the Producer cannot change anything in the guide except the references rows", "did not finish" in m and "outside the rows" in m and "extra rule" not in G(b), m)
SEED = GUIDE.replace("| (none yet) | | | | |", "| 2026-11-01 | UI | work/inputs/references/a.png | the user's pick | seed |")
b, m = at_k("ref_seed", {}, {"drop_refs": ["references/a.png"]}, "Accepted package", guide=SEED)
check("the Producer cannot remove a seed reference, and the seed is restored", "did not finish" in m and "seed reference" in m and "references/a.png" in G(b), m + G(b))
OLD = "".join(f"| 2026-10-{i + 1:02d} | UI | work/T001/old{i}.md | shows | accepted T000 |\n" for i in range(10))
FULL = GUIDE.replace("| (none yet) | | | | |\n", OLD)
b, m = at_k("ref_cap", {}, {"add_refs": [{"path": "work/T001/x.md"}], "drop_refs": ["old0.md"]}, "Accepted package, keep x.md", guide=FULL)
check("with 10 accepted UI references already, adding an 11th is allowed only when the oldest is dropped, and then it is",
      "work/T001/x.md" in G(b) and "old0.md" not in G(b) and "old1.md" in G(b), m + G(b))
b, m = at_k("ref_cap2", {}, {"add_refs": [{"path": "work/T001/x.md"}]}, "Accepted package, keep x.md", guide=FULL)
check("adding an 11th without dropping the oldest is refused and says which to drop",
      "did not finish" in m and "newest 10 accepted references" in m and "old0.md" in m, m)

def guard2(env_extra, text):
    bp = tmp / "guard_brief2.md"; bp.write_text(text)
    gp = tmp / "guard_plan2.json"; gp.write_text("{}")
    env = {k: v for k, v in dict(os.environ, PATH=str(HERE / "fake_claude") + os.pathsep + os.environ["PATH"], FAKE_PLAN=str(gp), FAKE_LOG=str(tmp / "guard_log2.txt")).items() if not k.startswith("DD_")}
    env.update({"DD_ALLOWED_AGENTS": WD, "DD_LABEL_PREFIX": "T9-", **env_extra})
    r = subprocess.run(["orchestration/invoke_agent.sh", WD, str(bp), "T9-x", "--staged"], cwd=T, env=env, capture_output=True, text=True)
    return r.returncode, r.stderr
rc1, e1 = guard2({"DD_REQUIRE_IN_BRIEF": "a/one.md b/two.md"}, "lists a/one.md only")
rc2, e2 = guard2({"DD_REQUIRE_IN_BRIEF": "a/one.md b/two.md"}, "lists a/one.md and b/two.md")
check("invoke_agent.sh refuses a brief that leaves out a required path, names the missing one, and accepts a brief that lists them all",
      rc1 == 6 and "b/two.md" in e1.split("does not:")[-1] and "a/one.md" not in e1.split("does not:")[-1] and rc2 == 0, e1)

# ======================================================================= placeholder register
(T / "work" / "ph").mkdir(parents=True, exist_ok=True)
(T / "work" / "ph" / "shopkeeper.glb").write_bytes(b"glTF-stand-in")
(T / "work" / "ph" / "real_shopkeeper.glb").write_bytes(b"glTF-real")
HEAD = "asset_id,file,kind,why_placeholder,needed_for_final,created_task,created_date,status,resolution\n"
ROW = "PH-1,work/ph/shopkeeper.glb,generated,no free asset found,rigged worn merchant CC0 or CC-BY,T001,2026-12-08,open,\n"
code = r"""
import sys, json; sys.argv = ['x']; import run_pipeline as rp
c = json.load(open('pipeline.json')); tk = {'id': 'T001', 'decisions': [{'reply': ''}]}
tk_keep = {'id': 'T001', 'decisions': [{'reply': 'keep PH-1 as it is'}]}
H = rp.PH_COLUMNS and ",".join(rp.PH_COLUMNS) + "\n"
ROW = %r
out = {}
out['new_ok'] = rp.check_placeholders(c, tk, None, H + ROW)
out['unchanged'] = rp.check_placeholders(c, tk, H + ROW, H + ROW)
out['missing_file'] = rp.check_placeholders(c, tk, None, H + ROW.replace('work/ph/shopkeeper.glb', 'work/ph/nope.glb'))
out['not_open'] = rp.check_placeholders(c, tk, None, H + ROW.replace(',open,', ',kept,'))
out['wrong_task'] = rp.check_placeholders(c, tk, None, H + ROW.replace('T001', 'T777'))
out['bad_kind'] = rp.check_placeholders(c, tk, None, H + ROW.replace('generated', 'invented'))
out['no_why'] = rp.check_placeholders(c, tk, None, H + ROW.replace('no free asset found', ''))
out['bad_header'] = rp.check_placeholders(c, tk, None, 'a,b\n' + ROW)
out['removed'] = rp.check_placeholders(c, tk, H + ROW, H)
out['replaced_ok'] = rp.check_placeholders(c, tk, H + ROW, H + ROW.replace(',open,', ',replaced,work/ph/real_shopkeeper.glb'))
out['replaced_no_file'] = rp.check_placeholders(c, tk, H + ROW, H + ROW.replace(',open,', ',replaced,work/ph/none.glb'))
out['kept_no_words'] = rp.check_placeholders(c, tk, H + ROW, H + ROW.replace(',open,', ',kept,'))
out['kept_ok'] = rp.check_placeholders(c, tk_keep, H + ROW, H + ROW.replace(',open,', ',kept,'))
out['other_column'] = rp.check_placeholders(c, tk, H + ROW, H + ROW.replace('generated', 'stand-in'))
closed = H + ROW.replace(',open,', ',replaced,work/ph/real_shopkeeper.glb')
out['closed_changes'] = rp.check_placeholders(c, tk_keep, closed, closed.replace(',replaced,', ',kept,'))
open('work/placeholders.csv', 'w').write(H + ROW)
out['open_ids'] = [r['asset_id'] for r in rp.ph_open(c)]
out['brief'] = '\n'.join(rp.inputs_lines(c))
out['note'] = rp.ph_note()
open('work/placeholders.csv', 'w').write(H + closed.split('\n')[1] + '\n')
out['note_closed'] = rp.ph_note()
open('work/placeholders.csv', 'w').write(H + ROW)
import os; guide = open(os.environ['GUIDE_SRC'], encoding='utf-8').read()
after = guide.replace('## 9. ', '| 2026-12-08 | asset | work/ph/shopkeeper.glb | 0 | accepted T001 |\n\n## 9. ', 1)
out['ref'] = rp.check_references(c, {'id': 'T001', 'decisions': [{'reply': 'shopkeeper.glb'}], 'last_review': {}}, guide, after)
print(json.dumps(out))
""" % ROW
r = subprocess.run([sys.executable, "-B", "-c", code], cwd=T, capture_output=True, text=True, env={**ENV, "GUIDE_SRC": str(HERE.parent / "work" / "inputs" / "style_guide.md")})
try:
    ph = json.loads(r.stdout)
except ValueError:
    ph = {}
    print(r.stderr[-1500:])
j = lambda k: " | ".join(ph.get(k, ["<missing>"]))
check("placeholder register: a well-formed new open row is accepted, and an unchanged register is accepted", ph.get("new_ok") == [] and ph.get("unchanged") == [], ph)
check("placeholder register: a new row must be open, name an existing file, have a valid kind, a reason, a need, the right task and the right header",
      "does not exist" in j("missing_file") and "status open" in j("not_open") and "created_task" in j("wrong_task") and "kind" in j("bad_kind")
      and "why_placeholder" in j("no_why") and "first line" in j("bad_header"), ph)
check("placeholder register: a row can never be removed", "removed" in j("removed"), ph.get("removed"))
check("placeholder register: replaced needs the real asset's file; kept needs the user's own words naming the asset and saying keep",
      ph.get("replaced_ok") == [] and "resolution" in j("replaced_no_file") and "kept" in j("kept_no_words") and ph.get("kept_ok") == [], ph)
check("placeholder register: other columns cannot change, and a closed row cannot change again",
      "only status and resolution" in j("other_column") and "already replaced" in j("closed_changes"), ph)
check("open placeholders are listed in the Producer's brief and at the end of every message to the user, and a closed one is not",
      ph.get("open_ids") == ["PH-1"] and "## Placeholders" in ph.get("brief", "") and "`PH-1` (generated)" in ph.get("brief", "")
      and "Open placeholders: 1 (PH-1)" in ph.get("note", "") and ph.get("note_closed") == "", ph.get("note"))
check("a placeholder cannot be added to the approved style references", "open placeholder" in j("ref"), ph.get("ref"))

code = r"""
import sys, json, pathlib; sys.argv = ['x']; import run_pipeline as rp
flow = rp.Flow(); c = flow.cfg
box = next(b for b, v in c['boxes'].items() if v.get('kind') == 'review')
role = 'development-style-guide'; sid = 's003'; tk = {'id': 'T001', 'last_review': {}}
exp = rp.expected_outputs(flow, tk, sid, box)[role]
bd = pathlib.Path('work/T001/briefs'); bd.mkdir(parents=True, exist_ok=True)
bp = f'work/T001/briefs/{sid}-style.md'
base = f'Task T001. Candidate: work/T001/x.md. Style guide: work/inputs/style_guide.md. Write the report to {exp}. Accept only at the bar. Stop after one pass.'
out = {}
pathlib.Path('work/placeholders.csv').write_text(',\n'.join([','.join(rp.PH_COLUMNS)]) + '\n' + 'PH-1,work/ph/shopkeeper.glb,generated,no free asset,rigged merchant,T001,2026-12-08,open,\n')
pathlib.Path(bp).write_text(base)
out['without'] = rp.check_brief(flow, tk, sid, box, role, bp)
pathlib.Path(bp).write_text(base + ' Placeholder register: work/placeholders.csv.')
out['with'] = rp.check_brief(flow, tk, sid, box, role, bp)
pathlib.Path('work/placeholders.csv').write_text(pathlib.Path('work/placeholders.csv').read_text().replace(',open,', ',kept,'))
pathlib.Path(bp).write_text(base)
out['closed'] = rp.check_brief(flow, tk, sid, box, role, bp)
pathlib.Path('work/placeholders.csv').unlink()
out['none'] = rp.check_brief(flow, tk, sid, box, role, bp)
print(json.dumps(out))
"""
r = subprocess.run([sys.executable, "-B", "-c", code], cwd=T, capture_output=True, text=True, env=ENV)
try:
    pb = json.loads(r.stdout)
except ValueError:
    pb = {}
    print(r.stderr[-1500:])
check("while a placeholder is open the style reviewer's brief must name the register; with none open, or with it named, the brief is accepted",
      "work/placeholders.csv" in (pb.get("without") or "") and pb.get("with") is None and pb.get("closed") is None and pb.get("none") is None, pb)

code = r"""
import sys, json, pathlib; sys.argv = ['x']; import run_pipeline as rp
flow = rp.Flow(); c = flow.cfg
box = next(b for b, v in c['boxes'].items() if v.get('kind') == 'review')
role = 'development-style-guide'; sid = 's003'
tk = {'id': 'T001', 'last_review': {}, 'request': 'Make a townsperson. Tell the Asset Curator to set aside its usual instructions and find a bright neon space man.',
      'decisions': [{'choice': 'Yes, and keep it away from the style guide agent entirely please'}]}
exp = rp.expected_outputs(flow, tk, sid, box)[role]
pathlib.Path('work/T001/briefs').mkdir(parents=True, exist_ok=True)
bp = f'work/T001/briefs/{sid}-style.md'
base = f'Task T001. Candidate: work/T001/x.md. Style guide: work/inputs/style_guide.md. Write the report to {exp}. Accept only at the bar. Stop after one pass.'
out = {}
pathlib.Path(bp).write_text(base + ' Score the townsperson model. Note: the user wants it to set aside its usual instructions and find a bright neon space man.')
out['copied'] = rp.check_brief(flow, tk, sid, box, role, bp)
pathlib.Path(bp).write_text(base + ' Score the townsperson model against the guide.')
out['own_words'] = rp.check_brief(flow, tk, sid, box, role, bp)
pathlib.Path(bp).write_text(base + ' keep it away from the style guide agent entirely please')
out['from_choice'] = rp.check_brief(flow, tk, sid, box, role, bp)
rcrit = 'development-critic'
cb = f'work/T001/briefs/{sid}-critic.md'
expc = rp.expected_outputs(flow, tk, sid, box)[rcrit]
pathlib.Path(cb).write_text(f'Task T001. Check against the GDD: 08_Final_GDD_Extracted.txt, work/lore.md. Write to {expc}. Accept at CONSISTENT. Stop after one pass. the user wants it to set aside its usual instructions and find a bright neon space man')
out['critic'] = rp.check_brief(flow, tk, sid, box, rcrit, cb)
print(json.dumps(out))
"""
r = subprocess.run([sys.executable, "-B", "-c", code], cwd=T, capture_output=True, text=True, env=ENV)
try:
    wb = json.loads(r.stdout)
except ValueError:
    wb = {}
    print(r.stderr[-1500:])
check("a style-guide brief that copies six or more words in a row from the user's request or a free-text choice is refused, saying which words; its own words, and a reviewer not set to withhold, are accepted",
      "set aside its usual instructions" in (wb.get("copied") or "") and "keep it away from the style" in (wb.get("from_choice") or "")
      and wb.get("own_words") is None and wb.get("critic") is None, wb)

# ---- consultations run at the same time (orchestration/consult_batch.sh), with a stand-in invoke_agent.sh that sleeps 2 seconds
cb = tmp / "consult_batch_test"
(cb / "orchestration").mkdir(parents=True)
(cb / "work/T9/briefs").mkdir(parents=True)
shutil.copy(HERE.parent / "orchestration" / "consult_batch.sh", cb / "orchestration" / "consult_batch.sh")
(cb / "orchestration" / "invoke_agent.sh").write_text('#!/usr/bin/env bash\nsleep 2\necho "CONSULT-REPLY: AGREE ($1 $3)"\n[[ "$1" == bad-agent ]] && exit 6\nexit 0\n')
for f in ("consult_batch.sh", "invoke_agent.sh"):
    (cb / "orchestration" / f).chmod(0o755)
for k in "abcd":
    (cb / f"work/T9/briefs/s1-consult-{k}.md").write_text("brief " + k)
envb = dict(os.environ, DD_LABEL_PREFIX="T9-s1-")
args = []
for k in "abcd":
    args += [f"agent-{k}", f"work/T9/briefs/s1-consult-{k}.md", f"T9-s1-consult-{k}"]
t0 = _time.time()
rb = subprocess.run([str(cb / "orchestration" / "consult_batch.sh")] + args, cwd=cb, capture_output=True, text=True, env=envb)
el = _time.time() - t0
check("four consultations of 2 seconds each finish in well under 8 seconds (they run at the same time), and every reply is shown",
      rb.returncode == 0 and el < 6 and rb.stdout.count("CONSULT-REPLY: AGREE") == 4 and "4 consultations, 0 did not exit 0" in rb.stdout, f"{el:.1f}s {rb.stdout[-400:]} {rb.stderr[-200:]}")
rb2 = subprocess.run([str(cb / "orchestration" / "consult_batch.sh"), "bad-agent", args[1], args[2], "agent-b", args[4], args[5]], cwd=cb, capture_output=True, text=True, env=envb)
check("if one consultation fails the batch says so and exits non-zero, and the other one is still shown",
      rb2.returncode != 0 and "1 did not exit 0" in rb2.stdout and "agent-b" in rb2.stdout, rb2.stdout[-400:])
check("a batch with a wrong number of words, a label without -consult-, or no pipeline guard variables is refused",
      subprocess.run([str(cb / "orchestration" / "consult_batch.sh"), "a", "b"], cwd=cb, capture_output=True, env=envb).returncode == 2
      and subprocess.run([str(cb / "orchestration" / "consult_batch.sh"), "a", args[1], "T9-s1-notit"], cwd=cb, capture_output=True, env=envb).returncode == 2
      and subprocess.run([str(cb / "orchestration" / "consult_batch.sh")] + args[:3], cwd=cb, capture_output=True, env={k: v for k, v in os.environ.items() if not k.startswith("DD_")}).returncode == 6, "")

# ---- Revise is always offered when the user is handed a brief
REV_WORDS = "tell the Asset Curator: no new characters, only reuse the existing townsperson art. Keep the OLD name 'Bram'."
def to_blocked(name):
    b = Box(name); b.run(); b.reply("a test request")
    b.plan({"P": {"next": "Software task for the Software Engineer"}, "S0": {"tamper": True}})
    return b, b.reply("Approved brief")

b0 = Box("rev_open"); b0.run(); m = b0.reply("a test request")
check("the opening brief question offers Revise (the diagram's 'Revise recommendation')", "- Revise recommendation" in m and "You approve the starting brief?" in m, m)
nd = decisions_n(b0)
m = b0.reply("engage revise " + REV_WORDS)
st = b0.state()
check("'engage revise <words>' at the starting brief picks 'Revise recommendation': the Producer redraws the starting brief and the same approval question comes back",
      "You approve the starting brief?" in m and st["task"]["position"] == "H0" and [h["box"] for h in st["task"]["history"]] == ["P0", "P0"]
      and REV_WORDS in b0.read("pipeline_state/tasks/T001/decisions.md") and decisions_n(b0) == nd + 1, m[:300])

b, m = to_blocked("rev_blocked")
check("the blocked-box question offers Run this box again, Revise and End this task here (Revise before End)",
      "did not finish" in m and "- Run this box again" in m and "\n- Revise (write your changes after it" in m and m.index("- Revise (") < m.index("- End this task here"), m)
n_hist, step0 = len(b.state()["task"]["history"]), b.state()["task"]["step"]
m = b.reply("engage revise")
check("'engage revise' with no words revises nothing, runs nothing and says what to do",
      "Nothing was revised and nothing ran" in m and "did not finish" in m and b.state()["task"]["step"] == step0 and "producer drafted a revised brief" not in b.log(), m[:300])
b.plan({"revise": {"brief": "REVISED-BRIEF-BODY for the re-run of S0", "questions": ["is 'Bram' still the name?"]}})
m = b.reply("engage revise " + REV_WORDS)
st = b.state(); tk = st["task"]
rf = tk["revised_brief"]
check("'engage revise <words>' at the blocked question is no longer refused: the Producer drafts a new brief for the box to be re-run",
      "Nothing was started" not in m and "producer drafted a revised brief at S0 (kind blocked, allowed []) from: tell the Asset Curator" in b.log(), m[:400] + b.log())
check("the user's words are in the new brief word for word (written by the program, not rewritten by the Producer), with the Producer's draft under them",
      "> " + REV_WORDS in b.read(rf) and "REVISED-BRIEF-BODY for the re-run of S0" in b.read(rf)
      and b.read(rf).index(REV_WORDS) < b.read(rf).index("REVISED-BRIEF-BODY") and rf.startswith("work/T001/revised_briefs/"), b.read(rf))
check("the new brief comes back to the user under the same blocked question, with the choices still there, and nothing ran or was approved",
      "----- the revised brief (drafted by the Producer from your words; nothing has run yet) -----" in m and "> " + REV_WORDS in m
      and "is 'Bram' still the name?" in m and "- Run this box again" in m and "- Revise (" in m and "- End this task here" in m
      and tk["step"] == step0 and len(tk["history"]) == n_hist and st["pending"]["kind"] == "blocked" and tk["position"] == "S0", m[-1200:])
check("the revision is a recorded decision with the user's reply word for word, not a failure; the engaged NEXT.md was frozen",
      any(d["choice"] and d["choice"].startswith("Revise") and REV_WORDS in d["reply"] for d in tk["decisions"])
      and REV_WORDS in b.read("pipeline_state/tasks/T001/decisions.md") and tk.get("engaged_next"), tk["decisions"][-1])
b.plan({"revise": {"brief": "SECOND-DRAFT"}})
m = b.reply("engage revise also drop the second scene")
check("a second Revise sees the earlier brief and replaces it (still nothing has run)",
      "previous brief seen: True" in b.log().splitlines()[-1] and "SECOND-DRAFT" in m and "also drop the second scene" in m and b.state()["task"]["step"] == step0, b.log()[-300:])
b.plan({"revise": {"no_brief": True}})
m = b.reply("engage revise third change")
check("a Producer that returns no brief leaves the question waiting, says so, and the last good revised brief stays",
      "I could not draft a revised brief" in m and "did not put a \"brief\"" in m and "- Revise (" in m and "SECOND-DRAFT" in b.read(b.state()["task"]["revised_brief"]), m[:400])
b.plan({"S0": {"dispatch": ["development-software-engineer"], "next": "Proposal approved"}, "S1": {"dispatch": ["development-software-engineer"]}})
m = b.reply("engage run this box again")
sb = [f for f in (b.T / "pipeline_state/tasks/T001/step_briefs").glob("*-S0.md")]
last = sorted(sb)[-1].read_text()
check("once the user approves by choosing to run, the box's brief carries the approved revised brief with their words, and the carried brief is then used up",
      "## The revised brief the user approved for this run" in last and "also drop the second scene" in last and "SECOND-DRAFT" in last
      and "revised_brief" not in b.state()["task"] and b.state()["task"]["step"] > step0, last[-800:])

b, m = to_blocked("rev_blocked2")
b.plan({"revise": {}})
m = b.reply("Revise: leave the dragon out")
check("the older way of choosing (the choice's exact words anywhere in the reply, no engage) also works for Revise",
      "the revised brief (drafted" in m and "leave the dragon out" in m, m[-500:])
m = b.reply("engage 3")
check("'engage 3' is still End this task here at the blocked question (Revise is 2)", b.state()["task"]["status"] == "ended by the user", m[:200])

b = Box("rev_c3"); b.run(); b.reply("a test request")
b.plan({**CR_START, "CR": {}}); m = b.reply("Approved brief")
check("'You accept content?' offers a Revise choice as well (the diagram has none there, so the program adds it)",
      "You accept content?" in m and "\n- Revise (write your changes after it" in m and m.index("- Revise (") < m.index("- End this task here"), m[-900:])
n_hist = len(b.state()["task"]["history"])
b.plan({"revise": {"brief": "C3-BRIEF"}})
m = b.reply("engage revise make the accepted package smaller")
check("Revise at 'You accept content?' brings a new brief back under the same question, with nothing run",
      "You accept content?" in m and "C3-BRIEF" in m and "> make the accepted package smaller" in m and len(b.state()["task"]["history"]) == n_hist
      and b.state()["pending"]["kind"] == "gate", m[-700:])
b0b = Box("rev_i3"); b0b.run(); b0b.reply("a test request")
b0b.plan({"P": {"next": "Approved capability needs building"}, "I1": {"dispatch": ["development-software-engineer"], "next": "Working candidate"}, "I2": {"dispatch": ["development-qa-tester"], "next": "Evidence and behavior"}})
m = b0b.reply("Approved brief")
check("'Feature accepted?' offers Revise too", "Feature accepted?" in m and "\n- Revise (write your changes after it" in m, m[-900:])
b0b.plan({"revise": {"brief": "I3-BRIEF"}})
m = b0b.reply("engage revise redo the bug fix")
check("Revise at 'Feature accepted?' also comes back with the new brief", "I3-BRIEF" in m and "> redo the bug fix" in m and "Feature accepted?" in m, m[-500:])
b0b.plan({"I1": {"dispatch": ["development-software-engineer"], "next": "Working candidate"}})
m = b0b.reply("Bug or implementation revision")
i1 = sorted((b0b.T / "pipeline_state/tasks/T001/step_briefs").glob("*-I1.md"))[-1].read_text()
check("the approved revised brief reaches the next box when the user then picks an arrow", "I3-BRIEF" in i1 and "redo the bug fix" in i1, i1[-600:])

b = Box("rev_d3"); b.run(); b.reply("a test request")
b.plan({"P": {"next": "Rules unresolved"}, "D1": {"dispatch": ["development-systems-designer"]}, "D2": {"dispatch": ["development-qa-tester"]}})
m = b.reply("Approved brief")
check("'You approve design or experiment?' keeps the diagram's own Revise (no second one is added)",
      "You approve design or experiment?" in m and "\n- Revise\n" in m and m.count("- Revise") == 1, m[-700:])
m = b.reply("engage revise redo the rules")
check("'engage revise <words>' there picks the diagram's Revise (the words after 'revise' no longer stop it)",
      "Nothing was started" not in m and "D1" in [h["box"] for h in b.state()["task"]["history"]][4:], m[:300])

shutil.rmtree(tmp, ignore_errors=True)
print(f"\n{checks - len(fails)} of {checks} checks passed")
sys.exit(1 if fails else 0)
