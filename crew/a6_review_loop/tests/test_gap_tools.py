#!/usr/bin/env python3
"""Free test of orchestration/gap_tools.py (evidence verification and priority scoring). Standard library only.
Usage: python3 tests/test_gap_tools.py     Exit 0 only if every check passes."""
import json, os, pathlib, subprocess, sys, tempfile

HERE = pathlib.Path(__file__).resolve().parent
TOOL = HERE.parent / "orchestration" / "gap_tools.py"
fails, checks = [], 0


def check(name, cond, detail=""):
    global checks
    checks += 1
    print(("PASS  " if cond else "FAIL  ") + name + ("" if cond else f"   <- {detail}"))
    if not cond:
        fails.append(name)


root = pathlib.Path(tempfile.mkdtemp(prefix="gap_test_"))
(root / "code").mkdir()
(root / "code" / "gold.cpp").write_text("class AGoldPurse {};\nvoid AddGold(int n) {}\n")
(root / "agent_design" / "tests").mkdir(parents=True)
(root / "agent_design" / "tests" / "x.txt").write_text("AGoldPurse")
ENV = dict(os.environ, GAP_ROOT=str(root))


def gap(i, status, impact=1, urgency=1, deps=(), ev=(), **kw):
    return dict(id=i, title="t " + i, gdd_ref="ref", behavior="b", status=status, impact=impact, urgency=urgency,
                depends_on=list(deps), evidence=list(ev), score_reason="r " + i, **kw)


def run(cmd, gaps, extra=()):
    f = root / "gaps.json"
    f.write_text(json.dumps(gaps if isinstance(gaps, str) else {"goal": "g", "gaps": gaps}))
    return subprocess.run([sys.executable, "-I", str(TOOL), cmd, str(f), *extra], env=ENV, capture_output=True, text=True)


good = {"path": "code/gold.cpp", "symbol": "AGoldPurse"}
r = run("score", [gap("G1", "implemented", ev=[good]), gap("G2", "missing", 3, 3, deps=["G1"]), gap("G3", "missing", 1, 1)])
check("score runs and lists the ready order", r.returncode == 0 and "Ready order:" in r.stdout, r.stdout + r.stderr)
check("a gap whose dependency is implemented is eligible; the implemented gap is not scored", "| G2 |" in r.stdout and "| G1 |" not in r.stdout)

r = run("score", [gap("G1", "missing", 2, 2), gap("G2", "missing", 3, 1, deps=["G1"])])
check("a gap waits until what it depends on is implemented", "G2 (waiting on G1)" in r.stdout and "Selected next: G1" in r.stdout, r.stdout)
check("unblocks is computed from depends_on, not rated (G1 unblocks G2, so score is 3x2 + 2x2 + 1 = 11)", "| G1 | missing | 2 | 2 | 1 | 11 |" in r.stdout, r.stdout)

r = run("score", [gap("B", "missing", 2, 2), gap("A", "missing", 2, 2)])
check("equal scores go to the lower id", "Selected next: A" in r.stdout, r.stdout)

bad = {"path": "code/gold.cpp", "symbol": "NoSuchSymbol"}
r = run("score", [gap("G1", "implemented", ev=[bad]), gap("G2", "missing")])
check("'implemented' with no verified evidence is scored as partial", "| G1 | partial |" in r.stdout and "Downgraded:" in r.stdout, r.stdout)
r = run("verify", [gap("G1", "implemented", ev=[bad])], ["--strict"])
check("verify --strict exits 1 and names the unverified evidence", r.returncode == 1 and "UNVERIFIED code/gold.cpp :: NoSuchSymbol" in r.stdout, r.stdout)
r = run("verify", [gap("G1", "implemented", ev=[good])], ["--strict"])
check("verified evidence passes --strict", r.returncode == 0 and "0 unverified" in r.stdout, r.stdout)

r = run("verify", [gap("G1", "implemented", ev=[{"path": "../outside.cpp", "symbol": "x"}])])
check("evidence outside the project folder is refused", "outside the project folder" in r.stdout, r.stdout)
r = run("verify", [gap("G1", "implemented", ev=[{"path": "agent_design/tests/x.txt", "symbol": "AGoldPurse"}])])
check("evidence in an excluded folder (run logs and ledger) is refused", "excluded folder" in r.stdout, r.stdout)

r = run("score", [gap("G1", "implemented", ev=[good])])
check("when every gap is implemented the report says all requirements are met", "ALL REQUIREMENTS MET" in r.stdout, r.stdout)
r = run("score", [gap("G1", "blocked"), gap("G2", "missing", deps=["G1"])])
check("when nothing is eligible the report says so", "NOTHING ELIGIBLE" in r.stdout, r.stdout)

r = run("score", [gap("G1", "missing", deps=["G9"])])
check("an unknown dependency makes the file invalid (exit 2)", r.returncode == 2 and "unknown id G9" in r.stdout, r.stdout)
r = run("score", [gap("G1", "missing", impact=4)])
check("a rating outside 0..3 makes the file invalid", r.returncode == 2 and "impact must be an integer 0..3" in r.stdout, r.stdout)
r = run("score", [gap("G1", "missing"), gap("G1", "missing")])
check("a duplicate id makes the file invalid", r.returncode == 2 and "duplicate id G1" in r.stdout, r.stdout)
r = run("score", "not json")
check("an unreadable file exits 2", r.returncode == 2, r.stdout + r.stderr)

out = root / "goal" / "scores.md"
r = run("score", [gap("G1", "missing")], ["--out", str(out)])
check("--out writes the report to a file", out.is_file() and "Selected next: G1" in out.read_text(), r.stdout)

# ---- orchestration/estimate_cost.py: the Producer's cost estimate for a route
EST = HERE.parent / "orchestration" / "estimate_cost.py"
r = subprocess.run([sys.executable, "-I", str(EST), "route", "P0", "P", "C1:asset-curator", "CR", "--rounds", "1"], capture_output=True, text=True)
check("the cost estimate prices a route: Producer in every box (two in CR), consultations, the named role only, a revision round, a Systems Analyst run for each choice, and prints the estimate and a budget of twice that",
      r.returncode == 0 and "Producer reads the review reports" in r.stdout and "consultations of the other agents: 11" in r.stdout
      and "asset-curator in box C1" in r.stdout and "world-designer in box C1" not in r.stdout and "Systems Analyst before the choice after box CR" in r.stdout and "Typical total (the estimate):" in r.stdout and "Budget to propose (2 x the estimate):" in r.stdout, r.stdout + r.stderr)
r0 = subprocess.run([sys.executable, "-I", str(EST), "route", "P0", "P", "CR"], capture_output=True, text=True)
r1 = subprocess.run([sys.executable, "-I", str(EST), "route", "P0", "P", "CR", "--rounds", "1"], capture_output=True, text=True)
cap = lambda o: float(o.split("Budget to propose (2 x the estimate): ")[1].split(" USD")[0])
check("a revision round raises the budget, and the budget is twice the estimate", r0.returncode == 0 and r1.returncode == 0 and cap(r1.stdout) > cap(r0.stdout) and abs(cap(r0.stdout) - 2 * float(r0.stdout.split("(the estimate): ")[1].split(" USD")[0])) < 0.02, r0.stdout[-200:] + r1.stdout[-200:])
r = subprocess.run([sys.executable, "-I", str(EST), "route", "P0", "NOSUCH"], capture_output=True, text=True)
check("an unknown box is refused (exit 2) and the boxes are listed", r.returncode == 2 and "unknown box: NOSUCH" in r.stdout, r.stdout)
check("the Producer is allowed to run the estimate tool", "Bash(orchestration/estimate_cost.py:*)" in json.loads((HERE.parent / "orchestration" / "allowlists.json").read_text())["development-producer"], "")

print(f"\n{checks - len(fails)} of {checks} checks passed")
sys.exit(1 if fails else 0)
