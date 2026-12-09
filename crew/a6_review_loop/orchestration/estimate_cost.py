#!/usr/bin/env python3
"""Cost estimate for a route through the diagram, from what this pipeline's own runs actually cost.

  orchestration/estimate_cost.py history            what each kind of run has cost so far
  orchestration/estimate_cost.py route P0 P C1:asset-curator CR K [--rounds N]
                                                               the cost of walking those boxes, with N extra revision rounds.
                                                               "C1:asset-curator" means only that role runs in C1 (names without the
                                                               "development-" prefix, comma-separated); a bare "C1" counts every role of the box.

Data: every run ledger this project has: the live one (agent_design/tests/run_ledger.csv) and the archived ones
(run_archive_*/ledger_and_logs/run_ledger.csv at the repository root). Read-only. Costs are Claude Code's own estimates.

What a box costs here, as the program runs it:
  every box   the Producer is started once for the box (one run);
  P0          plus one short consultation of each of the eleven other agents (Haiku);
  a box with roles in pipeline.json   plus one run of each of its roles (a review box CR also costs the Producer a second run, to read the reports);
  every message to the user   the Systems Analyst runs once before the choice (one per box), and the failure analyst once if there are new failures.
A revision round repeats every box after P0 once more. Every message to the user also costs one run of the Development Systems Analyst
(Haiku, started by the program before the choice), counted once per box. "Typical" is the sum of the average measured cost of each run.
"Budget to propose" is twice the typical total (100% above the estimate). Propose the budget, not the typical figure.
"""
import csv, glob, json, pathlib, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FALLBACK = {"sonnet": 0.35, "haiku": 0.08}   # used only for a kind of run with no measured example


def ledgers():
    paths = [ROOT / "agent_design" / "tests" / "run_ledger.csv"]
    paths += [pathlib.Path(p) for p in glob.glob(str(ROOT.parent.parent / "run_archive_*" / "ledger_and_logs" / "run_ledger.csv"))]
    return [p for p in paths if p.is_file()]


def kind_of(row):
    a, lab = row["agent"], row["label"]
    if "-consult-" in lab:
        return "consultation (Haiku)"
    if "-watch" in lab and a.endswith("systems-analyst"):
        return "systems analyst watch (Haiku)"
    if a.endswith("producer"):
        return "producer"
    if a.endswith("failure-analyst"):
        return "failure analyst"
    return a


def load():
    by = {}
    for p in ledgers():
        for r in csv.DictReader(p.open(encoding="utf-8")):
            try:
                c = float(r.get("cost_usd") or 0)
            except ValueError:
                continue
            by.setdefault(kind_of(r), []).append(c)
    return by


def stats(by, kind, model_hint="sonnet"):
    v = by.get(kind)
    if v:
        return sum(v) / len(v), max(v), len(v)
    return FALLBACK[model_hint], FALLBACK[model_hint] * 1.5, 0


def model_for(agent):
    m = json.loads((ROOT / "orchestration" / "models.json").read_text(encoding="utf-8"))
    return m.get(agent, m["_default"])


def main(a):
    by = load()
    if not a or a[0] == "history":
        print("Measured cost per run, from %d ledgers (USD): kind, runs, average, dearest" % len(ledgers()))
        for k in sorted(by):
            v = by[k]
            print(f"- {k}: {len(v)} runs, {sum(v)/len(v):.2f} average, {max(v):.2f} dearest")
        return 0
    if a[0] != "route" or len(a) < 2:
        print(__doc__)
        return 2
    rounds = 0
    args = a[1:]
    if "--rounds" in args:
        i = args.index("--rounds")
        rounds = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    cfg = json.loads((ROOT / "pipeline.json").read_text(encoding="utf-8"))
    boxes = cfg["boxes"]
    only = {}
    clean = []
    for x in args:
        b, _, rs = x.partition(":")
        clean.append(b)
        if rs:
            only[b] = ["development-" + r.strip().replace("development-", "") for r in rs.split(",")]
    args = clean
    bad = [b for b in args if b not in boxes]
    if bad:
        print("unknown box: " + ", ".join(bad) + "; boxes are " + ", ".join(boxes))
        return 2
    others = 11   # the roles consulted at P0 (every agent except the Producer, Critic's and Style Guide's included)
    runs = []   # (what, count, kind[, count at the cap])
    seq = list(args) + [b for b in args if b != "P0"] * rounds
    for b in seq:
        runs.append((f"Producer for box {b}", 1, "producer"))
        runs.append((f"Systems Analyst before the choice after box {b}", 1, "systems analyst watch (Haiku)"))
        if b == "P0":
            runs.append(("consultations of the other agents", others, "consultation (Haiku)"))
        if b == "CR":
            runs.append(("Producer reads the review reports", 1, "producer"))
        for role in (only.get(b) or boxes[b]["roles"]):
            runs.append((f"{role.replace('development-', '')} in box {b}", 1, role))
    runs.append(("failure analyst (when there are new failures)", 1, "failure analyst"))
    typ = 0.0
    print(f"Route: {' '.join(args)}" + (f" with {rounds} revision round(s)" if rounds else ""))
    for what, n, kind in runs:
        mean, mx, seen = stats(by, kind, "haiku" if "Haiku" in kind or model_for(kind) == "haiku" else "sonnet")
        typ += n * mean
        print(f"- {what}: {n} x {mean:.2f}" + ("" if seen else "  [no measured run yet: a guess]") + f" ({seen} measured)")
    print(f"Typical total (the estimate): {typ:.2f} USD. Budget to propose (2 x the estimate): {typ * 2:.2f} USD.")
    print("Propose the budget. The program stops a task at its approved budget, even before the Producer can report.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
