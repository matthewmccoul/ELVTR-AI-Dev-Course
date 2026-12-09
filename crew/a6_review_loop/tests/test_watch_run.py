#!/usr/bin/env python3
"""Tests of orchestration/watch_run.py with a fake output file and a fake long-running "run_pipeline.py" process.
Free: no pipeline, no claude. Run: python3 tests/test_watch_run.py"""
import os, pathlib, shutil, subprocess, sys, tempfile, time

HERE = pathlib.Path(__file__).resolve().parent.parent
WATCH = HERE / "orchestration" / "watch_run.py"
tmp = pathlib.Path(tempfile.mkdtemp(prefix="watch_test_"))
checks, fails = 0, []


def check(name, ok, detail=""):
    global checks
    checks += 1
    print(("ok   " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)
        print("     ", detail)


# a stand-in process whose command line looks like the real one: python3 <dir>/run_pipeline.py
fake_dir = tmp / "fake"
fake_dir.mkdir()
(fake_dir / "run_pipeline.py").write_text("import time\ntime.sleep(600)\n")
worker = None


def start_fake(*extra):
    return subprocess.Popen([sys.executable, str(fake_dir / "run_pipeline.py"), *extra])


def start_watch(out, **env):
    e = dict(os.environ, WATCH_POLL_SECONDS="0.1", **{k: str(v) for k, v in env.items()})
    return subprocess.Popen([sys.executable, str(WATCH), str(out)], stdout=subprocess.PIPE, text=True, env=e)


def wait(p, secs):
    try:
        return p.wait(timeout=secs)
    except subprocess.TimeoutExpired:
        return None


# 1. lines appear as written; noise filtered; the process ending ends the watcher within a couple of seconds
out = tmp / "out1.txt"
out.write_text("[2026-01-01 00:00:00 UTC] step one\nnoise line\n")
proc = start_fake()
w = start_watch(out)
time.sleep(1)
with open(out, "a") as f:
    f.write("more noise\n[2026-01-01 00:00:01 UTC] step two\n")
    f.flush()
    time.sleep(1)
    f.write("==== message for the user ====\nTraceback (most recent call last):\n")
check("watcher is still running while the process runs", w.poll() is None)
proc.kill(); proc.wait()
t = time.time()
rc = wait(w, 5)
took = time.time() - t
lines = w.stdout.read().splitlines() if rc is not None else []
check("exits by itself within 2 seconds after the process ended", rc == 0 and took < 2, (rc, took))
check("printed the progress lines, marker and error, and nothing else, none lost",
      lines == ["[2026-01-01 00:00:00 UTC] step one", "[2026-01-01 00:00:01 UTC] step two",
                "==== message for the user ====", "Traceback (most recent call last):"], lines)
if rc is None:
    w.kill()

# 2. the final line "run finished" ends it at once, even though the process is still alive; the analyst is not waited for
out = tmp / "out2.txt"
out.write_text("[2026-01-01 00:00:00 UTC] step one\n")
proc = start_fake()
analyst = start_fake("--analyze-worker", "x.json")
w = start_watch(out)
time.sleep(0.7)
with open(out, "a") as f:
    f.write("message for the user\n[2026-01-01 00:00:09 UTC] run finished\n")
rc = wait(w, 3)
lines = w.stdout.read().splitlines() if rc is not None else []
check("exits promptly on the 'run finished' line, printing it as the last line", rc == 0 and lines[-1].endswith("run finished"), (rc, lines))
proc.kill(); proc.wait(); analyst.kill(); analyst.wait()
if rc is None:
    w.kill()

# 3. only the analyst worker is running: it does not count as the run
out = tmp / "out3.txt"
out.write_text("[2026-01-01 00:00:00 UTC] step one\n")
analyst = start_fake("--analyze-worker", "x.json")
w = start_watch(out, WATCH_NO_PROCESS_SECONDS=1)
rc = wait(w, 4)
check("the detached failure analyst is not waited for (no pipeline process: exits after the grace period)", rc == 0, rc)
analyst.kill(); analyst.wait()
if rc is None:
    w.kill()

# 3b. the same for the detached Systems Analyst (--watch-worker)
out = tmp / "out3b.txt"
out.write_text("[2026-01-01 00:00:00 UTC] step one\n")
analyst = start_fake("--watch-worker", "x.json")
w = start_watch(out, WATCH_NO_PROCESS_SECONDS=1)
rc = wait(w, 4)
check("the detached Systems Analyst is not waited for either (no pipeline process: exits after the grace period)", rc == 0, rc)
analyst.kill(); analyst.wait()
if rc is None:
    w.kill()

# 4. no process ever (fallback) and a missing file: exits after the grace period without hanging
w = start_watch(tmp / "missing.txt", WATCH_NO_PROCESS_SECONDS=1)
check("fallback: no run process for N seconds ends the watcher, even if the file does not exist", wait(w, 4) == 0)
if w.poll() is None:
    w.kill()

# 5. hard maximum lifetime with a process that never ends
out = tmp / "out5.txt"
out.write_text("")
proc = start_fake()
w = start_watch(out, WATCH_MAX_SECONDS=1.5)
rc = wait(w, 5)
check("hard maximum lifetime ends the watcher", rc == 0, rc)
check("the watcher never killed the process it watched", proc.poll() is None)
proc.kill(); proc.wait()
if rc is None:
    w.kill()

# 6. the real program prints the final line for a normal run only (the --check run has none)
r = subprocess.run([sys.executable, "-B", str(HERE / "run_pipeline.py"), "--check"], capture_output=True, text=True, cwd=HERE)
check("--check does not print the finished line", "run finished" not in r.stdout, r.stdout[-300:])

print(f"\n{checks - len(fails)} of {checks} checks passed")
shutil.rmtree(tmp, ignore_errors=True)
sys.exit(1 if fails else 0)
