#!/usr/bin/env python3
"""gap_tools.py: evidence checks and priority scoring for the goal-oriented Software Engineer.

Ported from the Assignment 5 coding agent (tools/assignment5/run_agent.py: priority_score, select_next,
verify_evidence). The Software Engineer writes a gaps file; this program (not a model) checks the evidence
and does the arithmetic, so the ranking can be reproduced and the reason for each choice is on record.

Usage (run from the project folder):
  python3 orchestration/gap_tools.py verify work/<task>/goal/gaps.json [--strict]
  python3 orchestration/gap_tools.py score  work/<task>/goal/gaps.json [--out work/<task>/goal/scores.md]

gaps.json:
  {"goal": "...", "acceptance": ["observable finish line", ...],
   "gaps": [{"id": "G1", "title": "...", "gdd_ref": "Boss Encounter", "gdd_lines": [[385, 390]],
             "behavior": "what must be true when done",
             "depends_on": ["G0"],
             "status": "implemented | partial | missing | blocked",
             "evidence": [{"path": "work/T001/code/x.cpp", "symbol": "ABoss", "note": "where the behaviour lives"}],
             "impact": 0-3, "urgency": 0-3, "score_reason": "why these ratings"}]}

Rules (same as the Assignment 5 agent):
  - "implemented" counts only if at least one evidence item is verified: the file exists inside this folder and
    the symbol appears literally in it. Otherwise the gap is scored as "partial".
  - score = 3 x impact + 2 x urgency + unblocks. impact and urgency are the engineer's 0..3 ratings;
    unblocks is computed here: the number of not-yet-implemented gaps that list this one in depends_on (capped at 3).
  - A gap is eligible only when every gap it depends_on is implemented. Ties go to the lower id.
Exit codes: 0 ok; 1 verify --strict found unverified evidence; 2 the file is not valid.
"""
import json
import os
import pathlib
import sys

ROOT = pathlib.Path(os.environ.get("GAP_ROOT") or pathlib.Path(__file__).resolve().parents[1]).resolve()
STATUSES = ("implemented", "partial", "missing", "blocked")
OPEN = ("missing", "partial")
EXCLUDED = ("pipeline_state", ".git", "agent_design/tests", "__pycache__", "Binaries", "Intermediate", "Saved",
            "DerivedDataCache")
W_IMPACT, W_URGENCY, W_UNBLOCKS = 3, 2, 1


def priority_score(impact, urgency, unblocks):
    for name, v in (("impact", impact), ("urgency", urgency), ("unblocks", unblocks)):
        if isinstance(v, bool) or not isinstance(v, int) or not 0 <= v <= 3:
            raise ValueError(f"{name} must be an integer 0..3, got {v!r}")
    return W_IMPACT * impact + W_URGENCY * urgency + W_UNBLOCKS * unblocks


def load(path):
    """Return (data, gaps, errors)."""
    try:
        data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        return None, [], [f"cannot read {path}: {e}"]
    errs = []
    if not isinstance(data, dict) or not isinstance(data.get("gaps"), list) or not data["gaps"]:
        return data, [], ["the file must be a JSON object with a non-empty \"gaps\" list"]
    gaps, seen = data["gaps"], set()
    for i, g in enumerate(gaps):
        if not isinstance(g, dict):
            errs.append(f"gap #{i + 1} is not an object")
            continue
        for k in ("id", "title", "gdd_ref", "behavior", "status"):
            if not isinstance(g.get(k), str) or not g[k].strip():
                errs.append(f"gap #{i + 1} ({g.get('id')}): \"{k}\" is missing or empty")
        if g.get("id") in seen:
            errs.append(f"duplicate id {g.get('id')}")
        seen.add(g.get("id"))
        if g.get("status") not in STATUSES:
            errs.append(f"{g.get('id')}: status must be one of {', '.join(STATUSES)}")
        if not isinstance(g.get("depends_on", []), list):
            errs.append(f"{g.get('id')}: depends_on must be a list")
        for k in ("impact", "urgency"):
            v = g.get(k)
            if isinstance(v, bool) or not isinstance(v, int) or not 0 <= v <= 3:
                errs.append(f"{g.get('id')}: {k} must be an integer 0..3")
        if not isinstance(g.get("evidence", []), list):
            errs.append(f"{g.get('id')}: evidence must be a list")
    for g in gaps:
        if isinstance(g, dict):
            for d in g.get("depends_on", []) if isinstance(g.get("depends_on", []), list) else []:
                if d not in seen:
                    errs.append(f"{g.get('id')}: depends_on names unknown id {d}")
    return data, gaps, errs


def verify_evidence(ev):
    """(ok, reason). The file must exist inside this folder and contain the symbol literally."""
    if not isinstance(ev, dict) or not ev.get("path") or not ev.get("symbol"):
        return False, "evidence needs a path and a symbol"
    p = (ROOT / str(ev["path"])).resolve()
    if ROOT not in p.parents:
        return False, "path is outside the project folder"
    rel = p.relative_to(ROOT).as_posix()
    if any(rel == x or rel.startswith(x + "/") or ("/" + x + "/") in ("/" + rel) for x in EXCLUDED):
        return False, "path is in an excluded folder"
    if not p.is_file():
        return False, "file does not exist"
    try:
        text = p.read_text(encoding="utf-8", errors="replace")
    except OSError as e:
        return False, f"cannot read file: {e}"
    return (True, "") if str(ev["symbol"]) in text else (False, "symbol not found in the file")


def evaluate(gaps):
    """id -> {status (effective), claimed, checks: [(evidence, ok, reason)], note}"""
    out = {}
    for g in gaps:
        checks = [(ev, *verify_evidence(ev)) for ev in g.get("evidence", [])]
        verified = sum(1 for _, ok, _ in checks if ok)
        status, note = g["status"], ""
        if status == "implemented" and verified == 0:
            status, note = "partial", "claimed implemented, but no evidence item was verified; scored as partial"
        out[g["id"]] = {"status": status, "claimed": g["status"], "checks": checks, "note": note, "verified": verified}
    return out


def select(gaps, eff):
    """Return (rows, waiting, ready) where ready is the eligible gaps in order (best first)."""
    open_ids = {g["id"] for g in gaps if eff[g["id"]]["status"] != "implemented"}
    rows, waiting = [], []
    for g in gaps:
        gid, st = g["id"], eff[g["id"]]["status"]
        if st == "implemented":
            continue
        unblocks = min(3, sum(1 for h in gaps if h["id"] in open_ids and gid in h.get("depends_on", [])))
        score = priority_score(g["impact"], g["urgency"], unblocks)
        pending = [d for d in g.get("depends_on", []) if eff[d]["status"] != "implemented"]
        row = dict(id=gid, title=g["title"], status=st, impact=g["impact"], urgency=g["urgency"], unblocks=unblocks,
                   score=score, reason=g.get("score_reason", ""), eligible=False)
        if st == "blocked":
            waiting.append((gid, "blocked"))
        elif pending:
            waiting.append((gid, "waiting on " + ", ".join(pending)))
        else:
            row["eligible"] = True
        rows.append(row)
    ready = sorted((r for r in rows if r["eligible"]), key=lambda r: (-r["score"], r["id"]))
    return rows, waiting, ready


def report(data, gaps, eff):
    rows, waiting, ready = select(gaps, eff)
    L = [f"# Gap scores", "",
         f"Goal: {data.get('goal', '(none given)')}", "",
         "Score = 3 x impact + 2 x urgency + unblocks. impact and urgency are the engineer's 0 to 3 ratings; unblocks is "
         "computed from depends_on (open gaps that directly depend on this one, capped at 3). Ties go to the lower id. "
         "A gap is eligible only when everything it depends on is implemented.", ""]
    done = [g["id"] for g in gaps if eff[g["id"]]["status"] == "implemented"]
    L += ["| id | status | impact | urgency | unblocks | score | eligible | title |", "|---|---|---|---|---|---|---|---|"]
    for r in sorted(rows, key=lambda r: (-r["score"], r["id"])):
        L.append(f"| {r['id']} | {r['status']} | {r['impact']} | {r['urgency']} | {r['unblocks']} | {r['score']} | "
                 f"{'yes' if r['eligible'] else 'no'} | {r['title']} |")
    L += ["", f"Implemented (evidence verified): {', '.join(done) if done else 'none'}"]
    notes = [f"- {gid}: {e['note']}" for gid, e in eff.items() if e["note"]]
    if notes:
        L += ["", "Downgraded:"] + notes
    L += ["", "Waiting: " + ("; ".join(f"{gid} ({why})" for gid, why in waiting) if waiting else "none"), ""]
    if not rows:
        L.append("ALL REQUIREMENTS MET (every gap is implemented with verified evidence).")
    elif not ready:
        L.append("NOTHING ELIGIBLE: every open gap is blocked or waiting. Report this as a blocker.")
    else:
        L.append("Ready order: " + ", ".join(f"{r['id']} ({r['score']})" for r in ready))
        top = ready[0]
        L += ["", f"Selected next: {top['id']} \"{top['title']}\" (score {top['score']}).",
              f"Reason from the gaps file: {top['reason'] or '(none given)'}"]
    return "\n".join(L) + "\n"


def cmd_verify(path, strict):
    data, gaps, errs = load(path)
    if errs:
        print("INVALID:\n- " + "\n- ".join(errs))
        return 2
    eff = evaluate(gaps)
    bad = 0
    for g in gaps:
        e = eff[g["id"]]
        print(f"{g['id']}: claimed {e['claimed']}, scored as {e['status']}, {e['verified']} of {len(e['checks'])} evidence verified")
        for ev, ok, why in e["checks"]:
            if not ok:
                bad += 1
                print(f"    UNVERIFIED {ev.get('path')} :: {ev.get('symbol')}  ({why})")
        if e["note"]:
            print(f"    {e['note']}")
    print(f"{bad} unverified evidence item(s)")
    return 1 if (strict and bad) else 0


def cmd_score(path, out):
    data, gaps, errs = load(path)
    if errs:
        print("INVALID:\n- " + "\n- ".join(errs))
        return 2
    text = report(data, gaps, evaluate(gaps))
    if out:
        o = pathlib.Path(out)
        o.parent.mkdir(parents=True, exist_ok=True)
        o.write_text(text, encoding="utf-8")
    print(text)
    return 0


def main(argv):
    if len(argv) >= 3 and argv[1] in ("verify", "score"):
        if argv[1] == "verify":
            return cmd_verify(argv[2], "--strict" in argv[3:])
        out = argv[argv.index("--out") + 1] if "--out" in argv[3:] and argv.index("--out") + 1 < len(argv) else None
        return cmd_score(argv[2], out)
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
