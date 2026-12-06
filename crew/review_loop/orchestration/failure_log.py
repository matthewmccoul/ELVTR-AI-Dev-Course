#!/usr/bin/env python3
"""failure_log.py: the task's failure log (standard library only).

Every error and failure of a task is one entry in pipeline_state/tasks/<task>/failures.jsonl (append-only, the
program's own record) and is shown in failures.md next to it (rebuilt from the jsonl on every append).
Each entry says what happened, where the evidence is, what the program did next, and whether the PROGRAM detected
it or the Producer REPORTED it (the program cannot tell that a well-formed reply is nonsense; only a reviewer can).

Written by run_pipeline.py and, for refusals and exit codes, by orchestration/invoke_agent.sh. Agents never write it.

Library:  append(task, ...) -> entry number (None when it repeats an exit/timeout already logged for that run)
          entries(task) -> list of dicts          count(task) -> int
CLI:      python3 -I orchestration/failure_log.py append --task T001 --label T001-s003-critic --box CR --agent A
              --kind guard-refusal --summary "..." [--evidence PATH ...] [--action "..."] [--source program|producer]
Kinds the program writes: guard-refusal, exit, timeout, stuck, box-check-failed, invalid-request, reviewer-failed,
          blocked, send-back, loop-cap, budget, analysis-failed, tamper, producer-reported.
"""
import argparse, datetime, fcntl, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPEATABLE_ONCE = {"exit", "timeout"}   # the shell and the program can both see these; log each run's once


def task_dir(task):
    return ROOT / "pipeline_state" / "tasks" / task


def paths(task):
    d = task_dir(task)
    return d / "failures.jsonl", d / "failures.md"


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def entries(task):
    j, _ = paths(task)
    out = []
    if j.is_file():
        for line in j.read_text(encoding="utf-8").splitlines():
            if line.strip():
                try:
                    out.append(json.loads(line))
                except ValueError:
                    out.append({"n": len(out) + 1, "kind": "unreadable-entry", "summary": line[:200], "source": "program"})
    return out


def count(task):
    return len(entries(task))


def render(task, last=None, out=None):
    """Rebuild failures.md (every entry). With last=N and out=PATH, write only the newest N entries to PATH instead."""
    md = out or paths(task)[1]
    es = entries(task)
    shown = es[-last:] if last else es
    head = f"# Task {task}: failure log" + (f" (the newest {len(shown)} of {len(es)} entries; the full log is failures.md)" if last else "")
    L = [head, "",
         "Every error and failure of this task, oldest first. Written only by the program (run_pipeline.py and "
         "orchestration/invoke_agent.sh); agents cannot edit it. `program-detected` means the program saw it happen; "
         "`Producer-reported` means the Producer reported it and the program copied it here unchanged.", ""]
    if not shown:
        L.append("(no failures recorded)")
    for e in shown:
        where = " · ".join(x for x in (f"step {e['step']}" if e.get("step") else "", f"box {e['box']}" if e.get("box") else "",
                                       e.get("agent") or "") if x)
        who = "program-detected" if e.get("source", "program") == "program" else "Producer-reported"
        L += [f"## #{e.get('n')} · {e.get('time', '')} · {where or 'task'} · {e.get('kind')} ({who})",
              f"- What: {e.get('summary', '')}"]
        if e.get("evidence"):
            L.append("- Evidence: " + ", ".join(f"`{p}`" for p in e["evidence"]))
        if e.get("action"):
            L.append(f"- What the program did next: {e['action']}")
        L.append("")
    md.write_text("\n".join(L) + "\n", encoding="utf-8")


def append(task, kind, summary, *, label="", box="", agent="", step=None, evidence=(), action="", source="program"):
    j, md = paths(task)
    j.parent.mkdir(parents=True, exist_ok=True)
    if step is None:
        m = re.search(r"-s(\d+)-", label or "")
        step = int(m.group(1)) if m else None
    with open(j.parent / "failures.lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        old = entries(task)
        if kind in REPEATABLE_ONCE and label and any(e.get("label") == label and e.get("kind") == kind for e in old):
            return None
        n = len(old) + 1
        entry = {"n": n, "time": now(), "task": task, "step": step, "box": box, "agent": agent, "label": label,
                 "kind": kind, "source": source, "summary": str(summary)[:2000],
                 "evidence": [str(p) for p in evidence if p], "action": action}
        with j.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry) + "\n")
        render(task)
    return n


def main(argv):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("append")
    a.add_argument("--task", required=True)
    a.add_argument("--kind", required=True)
    a.add_argument("--summary", required=True)
    a.add_argument("--label", default="")
    a.add_argument("--box", default="")
    a.add_argument("--agent", default="")
    a.add_argument("--evidence", nargs="*", default=[])
    a.add_argument("--action", default="")
    a.add_argument("--source", default="program")
    args = ap.parse_args(argv)
    append(args.task, args.kind, args.summary, label=args.label, box=args.box, agent=args.agent,
           evidence=args.evidence, action=args.action, source=args.source)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
