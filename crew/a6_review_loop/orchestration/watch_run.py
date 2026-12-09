#!/usr/bin/env python3
"""Progress watcher for one run of run_pipeline.py. It ends by itself when the run is finished.

    python3 orchestration/watch_run.py <output file of the run>

It prints, as they appear, the lines of the output file that a person needs: progress lines (start with "[20"),
the "message for the user" marker, Traceback / Error lines and "already running". Same filter as
    tail -n +1 -f <out> | grep --line-buffered -E "^\\[20|message for the user|Traceback|Error|already running"
The run is finished when the first of these happens:
  1. the output file has the line "[<timestamp>] run finished" (run_pipeline.py prints it when a normal run ends);
  2. a run_pipeline.py process was seen and is now gone (also covers a run that was killed or crashed hard);
  3. no run_pipeline.py process has existed for NO_PROCESS_SECONDS (default 20) since the watcher started or since the last one was seen;
  4. the hard maximum lifetime MAX_SECONDS (default 1800) is over.
It exits right after the last lines are printed. The failure analyst and the Systems Analyst (run_pipeline.py --analyze-worker / --watch-worker) are separate
detached processes and is never waited for. The watcher only reads: it starts, signals and kills nothing.
Environment overrides (for tests): WATCH_NO_PROCESS_SECONDS, WATCH_MAX_SECONDS, WATCH_POLL_SECONDS.
"""
import os, re, sys, time

SHOW = re.compile(r"^\[20|message for the user|Traceback|Error|already running")
FINISHED = re.compile(r"^\[20[^\]]*\] run finished\s*$")
NO_PROCESS_SECONDS = float(os.environ.get("WATCH_NO_PROCESS_SECONDS", "20"))
MAX_SECONDS = float(os.environ.get("WATCH_MAX_SECONDS", "1800"))
POLL = float(os.environ.get("WATCH_POLL_SECONDS", "0.3"))


def pipeline_pids():
    """Pids of running pipeline processes (python ... run_pipeline.py, not an analyst worker, not --check)."""
    out = set()
    try:
        names = os.listdir("/proc")
    except OSError:
        return out
    me = os.getpid()
    for n in names:
        if not n.isdigit() or int(n) == me:
            continue
        try:
            with open(f"/proc/{n}/cmdline", "rb") as f:
                argv = f.read().decode("utf-8", "replace").split("\0")
            with open(f"/proc/{n}/stat", "rb") as f:
                if f.read().rsplit(b")", 1)[1].split()[0] == b"Z":   # a zombie has already ended
                    continue
        except (OSError, IndexError):
            continue
        if not argv or "python" not in os.path.basename(argv[0]):
            continue
        if any(os.path.basename(a) == "run_pipeline.py" for a in argv[1:3]) and "--analyze-worker" not in argv and "--watch-worker" not in argv and "--check" not in argv:
            out.add(int(n))
    return out


def main(path):
    start = time.monotonic()
    last_seen = start
    seen = False
    pos = 0
    buf = b""

    def drain(final=False):
        """Print the new lines; return True when the finished line was printed."""
        nonlocal pos, buf
        try:
            with open(path, "rb") as f:
                f.seek(pos)
                data = f.read()
        except OSError:
            return False
        pos += len(data)
        buf += data
        lines = buf.split(b"\n")
        buf = lines.pop()          # an unfinished last line waits for its newline
        if final and buf:
            lines.append(buf)
            buf = b""
        done = False
        for raw in lines:
            line = raw.decode("utf-8", "replace").rstrip("\r")
            if SHOW.search(line):
                print(line, flush=True)
            if FINISHED.match(line):
                done = True
                break
        return done

    while True:
        if drain():
            return 0
        now = time.monotonic()
        if now - start >= MAX_SECONDS:
            drain(True)
            print("watcher: stopped after the maximum lifetime", flush=True)
            return 0
        if pipeline_pids():
            seen = True
            last_seen = now
        elif seen or now - last_seen >= NO_PROCESS_SECONDS:
            drain(True)            # the process is gone: everything it wrote is in the file already
            return 0
        time.sleep(POLL)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__.split("\n\n")[0], file=sys.stderr)
        sys.exit(2)
    try:
        sys.exit(main(sys.argv[1]))
    except KeyboardInterrupt:
        sys.exit(0)
