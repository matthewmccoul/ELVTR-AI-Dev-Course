#!/usr/bin/env python3
"""run_pipeline.py: the start file of the Delve Deeper content pipeline (standard library only).

Usage (from any folder):  python3 run_pipeline.py
                          python3 run_pipeline.py --check    (checks the setup and the diagram, runs nothing)

Each run does as much work as it can, then stops at the next question for the user. The question is
written to pipeline_state/message_for_user.md (and printed). The user's reply, word for word, goes into
pipeline_state/reply.txt; running this file again reads the reply and continues.

It walks 03_DEVELOPMENT_WORKFLOW.mmd one place at a time:
- a box: one development-producer session does that box. In it the Producer may dispatch only the roles
  pipeline.json lists for that box; orchestration/invoke_agent.sh refuses every other role.
- a box with several arrows out: the Producer names one arrow, and it must be one of that box's arrows.
- a diamond (a "You ..." question): the user picks one of its arrows by replying "engage" and a number or enough of the choice's words, or by writing the choice's exact words (any capitals, anywhere in the reply). Nothing else can pick it.
NEXT.md (this folder) holds the next action only. It is rewritten at every question; the user changes it in conversation with the chat session; when the user
replies "engage ..." it is frozen under pipeline_state/tasks/<task>/next_engaged/, its fingerprint is recorded in decisions.md, and the Producer's next brief carries it.
Before the first box (and after a finished task) it asks the user pipeline.json's opening question.
Things that are not arrows in the diagram, and so are offered only to the user: ending a task, running a
box again after it failed, and raising a task's budget once it is spent.
"""
import csv, datetime, hashlib, io, json, os, pathlib, re, shutil, signal, subprocess, sys, time, urllib.request

ROOT = pathlib.Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "orchestration"))
import ledger_total  # noqa: E402
import failure_log  # noqa: E402
import validate_agents  # noqa: E402

CONFIG_FILE = ROOT / "pipeline.json"
STATE_DIR = ROOT / "pipeline_state"
STATE_FILE = STATE_DIR / "state.json"
MESSAGE_FILE = STATE_DIR / "message_for_user.md"
REPLY_FILE = STATE_DIR / "reply.txt"
LOCK_FILE = STATE_DIR / "run.lock"
INVOKE = ROOT / "orchestration" / "invoke_agent.sh"
ROLES_DIR = ROOT / "agent_design" / "development_candidates"
END_TASK = "End this task here"
NEXT_FILE = ROOT / "NEXT.md"   # the one file that holds the next action; editable in conversation, binding only when the user replies "engage"
ANALYZE_SPAWN = []   # set when a failure analysis is due: main() starts it as its own process right after the message is out
PACKET_SHOWN_CHARS = 20000


class Stop(Exception):
    """A problem with the pipeline itself (setup, diagram, configuration). Shown to the user; nothing runs."""


def now():
    return datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def rel(p):
    return str(pathlib.Path(p).resolve().relative_to(ROOT))


def write_atomic(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)


# ---------------------------------------------------------------- the diagram
_NODE = r'([A-Za-z][A-Za-z0-9_]*)\s*(?:\["([^"]*)"\]|\{"([^"]*)"\})?'
_ARROW = r'(?:-->\|([^|]*)\||(-->)|-\.\s+(.+?)\s+\.->|(-\.->))'
EDGE_RE = re.compile(r'^' + _NODE + r'\s*' + _ARROW + r'\s*' + _NODE + r'$')
NODE_RE = re.compile(r'^' + _NODE + r'$')


def parse_diagram(path):
    """Return (nodes, arrows). nodes: id -> {shape: box|diamond, label}. Arrows keep the file's order.
    Fails loudly on any line it does not understand, so it never guesses at the diagram."""
    nodes, arrows = {}, []

    def note(nid, box, diamond, where):
        if box is None and diamond is None:
            nodes.setdefault(nid, None)
            return
        shape, label = ("diamond", diamond) if diamond is not None else ("box", box)
        old = nodes.get(nid)
        if old and (old["shape"], old["label"]) != (shape, label):
            raise Stop(f"{path.name} {where}: {nid} is defined twice, differently")
        nodes[nid] = {"shape": shape, "label": label}

    for n, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line, where = raw.strip(), f"line {n}"
        if (not line or line.startswith("%%") or line == "end" or re.match(r"^flowchart\s+\w+$", line)
                or re.match(r"^subgraph\s", line)):
            continue
        m = EDGE_RE.match(line)
        if m:
            g = m.groups()
            note(g[0], g[1], g[2], where)
            note(g[7], g[8], g[9], where)
            dotted = g[5] is not None or g[6] is not None
            label = g[3] if g[3] is not None else (g[5] if g[5] is not None else "")
            arrows.append({"src": g[0], "dst": g[7], "label": label.strip(), "dotted": dotted})
            continue
        m = NODE_RE.match(line)
        if m and (m.group(2) is not None or m.group(3) is not None):
            note(m.group(1), m.group(2), m.group(3), where)
            continue
        raise Stop(f"{path.name} {where}: line not understood: {raw.strip()!r}")
    missing = sorted(k for k, v in nodes.items() if v is None)
    if missing:
        raise Stop(f"{path.name}: used but never given a label: {missing}")
    return nodes, arrows


class Flow:
    def __init__(self):
        try:
            self.cfg = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            raise Stop(f"pipeline.json cannot be read: {e}")
        self.nodes, self.arrows = parse_diagram(ROOT / self.cfg["diagram"])
        self.check()

    def out(self, nid):
        return [a for a in self.arrows if a["src"] == nid]

    def arrow_name(self, a):
        return a["label"] or f"to {a['dst']}"

    def check(self):
        c, nodes = self.cfg, self.nodes
        boxes = c["boxes"]
        problems = []
        for nid, n in nodes.items():
            if nid == c["input_box"]:
                continue
            if n["shape"] == "box" and nid not in boxes:
                problems.append(f"box {nid} ({n['label']!r}) has no entry in pipeline.json")
            if n["shape"] == "diamond" and nid in boxes:
                problems.append(f"{nid} is a decision for the user, not a box; remove it from pipeline.json")
            if not self.out(nid):
                problems.append(f"{nid} has no arrow out of it")
            names = [self.arrow_name(a).lower() for a in self.out(nid)]
            if len(names) != len(set(names)):
                problems.append(f"two arrows out of {nid} have the same label")
        for nid, b in boxes.items():
            if nid not in nodes:
                problems.append(f"pipeline.json names {nid}, which is not in the diagram")
            for r in b["roles"]:
                if not (ROLES_DIR / f"{r}.md").is_file():
                    problems.append(f"pipeline.json role {r} has no role file in {rel(ROLES_DIR)}")
        if [a["dst"] for a in self.out(c["input_box"])] != [c["start_box"]]:
            problems.append(f"the diagram's input {c['input_box']} must have exactly one arrow, to {c['start_box']}")
        ba = c["budget_approved_by"]
        if ba["diamond"] not in nodes or ba["arrow"].lower() not in [self.arrow_name(a).lower() for a in self.out(ba["diamond"])]:
            problems.append("pipeline.json budget_approved_by does not match an arrow in the diagram")
        if not (ROLES_DIR / f"{c['producer_agent']}.md").is_file():
            problems.append(f"no role file for {c['producer_agent']}")
        try:
            mm = json.loads((ROOT / "orchestration" / "models.json").read_text(encoding="utf-8"))
            for r in {c["producer_agent"]} | {r for b in boxes.values() for r in b["roles"]}:
                if r not in mm:
                    problems.append(f"orchestration/models.json has no model for {r}")
        except (OSError, ValueError) as e:
            problems.append(f"orchestration/models.json cannot be read: {e}")
        for nid, b in boxes.items():
            if b.get("kind") != "review":
                continue
            rv = b.get("reviewers") or {}
            if sorted(rv) != sorted(b["roles"]) or not rv:
                problems.append(f"review box {nid}: \"reviewers\" must describe exactly its roles")
            for r, v in rv.items():
                if not all(k in v for k in ("short", "output", "pass", "fail", "what")) or not v.get("pass") or not v.get("fail"):
                    problems.append(f"review box {nid}: reviewer {r} needs short, output, pass, fail and what")
            names = [self.arrow_name(a).lower() for a in self.out(nid)]
            va = b.get("verdict_arrows") or {}
            for k in ("pass", "fail"):
                if str(va.get(k, "")).lower() not in names:
                    problems.append(f"review box {nid}: verdict_arrows.{k} is not an arrow out of {nid}")
            if any(self.nodes[a["dst"]]["shape"] == "diamond" for a in self.out(nid)):
                problems.append(f"review box {nid}: its arrows must lead to boxes, not to the user's decisions")
        fa = c.get("failure_analyst")
        if fa:
            if not (ROLES_DIR / f"{fa['role']}.md").is_file():
                problems.append(f"no role file for the failure analyst {fa['role']}")
            try:
                if fa["role"] not in json.loads((ROOT / "orchestration" / "models.json").read_text(encoding="utf-8")):
                    problems.append(f"orchestration/models.json has no model for {fa['role']}")
            except (OSError, ValueError):
                pass
        for cb in c.get("carry_failures_boxes", []):
            if cb not in boxes:
                problems.append(f"carry_failures_boxes names {cb}, which is not a box")
        if problems:
            raise Stop("the diagram and pipeline.json do not match:\n- " + "\n- ".join(problems))


# ---------------------------------------------------------------- setup and state
def unpack_roles():
    """Ten role files ship as one bundle (agent_design/agents_ten_development_roles_bundle.md); the eleventh, the
    critic, ships as its own file. Unpack any role file that is missing; never overwrite one that exists."""
    bundle = ROOT / "agent_design" / "agents_ten_development_roles_bundle.md"
    splitter = ROOT / "orchestration" / "split_bundle.py"
    made = []
    if bundle.is_file() and splitter.is_file():
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            r = subprocess.run([sys.executable, "-I", str(splitter), str(bundle), tmp], capture_output=True, text=True)
            if r.returncode != 0:
                raise Stop("unpacking the role files failed:\n" + (r.stderr or r.stdout))
            for f in sorted((pathlib.Path(tmp) / "agent_design" / "development_candidates").glob("*.md")):
                dest = ROLES_DIR / f.name
                if not dest.exists():
                    ROLES_DIR.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(f, dest)
                    made.append(f.name)
    elif not (ROLES_DIR.is_dir() and any(ROLES_DIR.glob("*.md"))):
        raise Stop("the role files are missing, and so is the bundle they unpack from "
                   "(agent_design/agents_ten_development_roles_bundle.md) or orchestration/split_bundle.py")
    if made:
        print(f"Unpacked {len(made)} role files into {rel(ROLES_DIR)}/ (only the ones that were missing).")


def setup():
    if sys.version_info < (3, 8):
        raise Stop("Python 3.8 or newer is needed")
    try:
        import yaml  # noqa: F401  (orchestration/validate_agents.py needs PyYAML)
    except ImportError:
        raise Stop("PyYAML is missing. Install it with: python3 -m pip install pyyaml")
    for prog in ("claude", "timeout", "sha256sum", "bash"):
        if not shutil.which(prog):
            raise Stop(f"the program '{prog}' is not installed or not on PATH"
                       + (" (claude is Claude Code)" if prog == "claude" else ""))
    INVOKE.chmod(INVOKE.stat().st_mode | 0o111)
    CHECKER = ROOT / "orchestration" / "run_check.sh"
    if CHECKER.is_file():
        CHECKER.chmod(CHECKER.stat().st_mode | 0o111)   # downloads and unzips often drop the executable bit
    for d in (ROOT / "agent_design" / "tests" / "logs", ROOT / "work", STATE_DIR):
        d.mkdir(parents=True, exist_ok=True)
    lore = ROOT / "work" / "lore.md"
    if not lore.exists():   # the lore starts empty: content becomes lore only when the user accepts a package (box K)
        lore.write_text("# Lore\n\nAccepted content only. Empty until the user accepts a package. The GDD is separate.\n",
                        encoding="utf-8")


def load_state():
    if STATE_FILE.exists():
        return json.loads(STATE_FILE.read_text(encoding="utf-8"))
    return {"version": 1, "task_count": 0, "task": None, "pending": None, "past_tasks": []}


def save_state(st):
    write_atomic(STATE_FILE, json.dumps(st, indent=1))


class Lock:
    def __enter__(self):
        STATE_DIR.mkdir(parents=True, exist_ok=True)
        if LOCK_FILE.exists():
            try:
                pid = int(LOCK_FILE.read_text().strip())
                os.kill(pid, 0)
                raise Stop(f"run_pipeline.py is already running (process {pid}). Wait for it to finish.")
            except (ValueError, ProcessLookupError, PermissionError):
                pass
        LOCK_FILE.write_text(str(os.getpid()))
        return self

    def __exit__(self, *exc):
        try:
            LOCK_FILE.unlink()
        except FileNotFoundError:
            pass


# ---------------------------------------------------------------- task records the Producer reads
def task_dir(t):
    return STATE_DIR / "tasks" / t["id"]


def write_task_records(t):
    d = task_dir(t)
    write_atomic(d / "request.md", f"# Task {t['id']}: what the user asked (their exact words)\n\n{t['request']}\n")
    lines = [f"# Task {t['id']}: the user's decisions (their exact words)",
             "Written only by run_pipeline.py, from the user's own replies. Each entry is the user's own message.", ""]
    for x in t["decisions"]:
        lines += [f"## {x['time']}, after step {x['after_step']}: {x['question']}",
                  f"- Choices offered: {'; '.join(x['options'])}" if x["options"] else "- (open question)",
                  f"- Choice: {x['choice']}" if x["choice"] else "- Choice: (free text)",
                  "- The user's reply, word for word:", "", "> " + x["reply"].replace("\n", "\n> "), ""]
    write_atomic(d / "decisions.md", "\n".join(lines) + "\n")
    lines = [f"# Task {t['id']}: boxes run so far", ""]
    for h in t["history"]:
        lines += [f"## Step {h['step']}: {h['box']} \"{h['label']}\" ({h['outcome']})",
                  f"- Summary: {h.get('summary') or '(none)'}",
                  f"- Outputs: {', '.join(h.get('outputs') or []) or '(none)'}",
                  f"- Arrow taken: {h.get('arrow') or '(none)'}", ""]
    write_atomic(d / "history.md", "\n".join(lines) + "\n")
    if t.get("producer_talk"):   # a record only: no brief reads it, and nothing in it changes a plan
        lines = [f"# Task {t['id']}: what the user said to the Producer without choosing (their exact words)", ""]
        for x in t["producer_talk"]:
            lines += [f"## {x['time']}: {x['kind']} producer", "- The user's words, word for word:", "", "> " + x["words"].replace("\n", "\n> "), "",
                      f"- The Producer's reply: {x.get('producer_reply') or '(none)'}"]
            for y in x.get("asked", []):
                lines += [f"- Asked {y['agent']}: {y['question']}", f"  - " + (f"could not be asked: {y['problem']}" if y["problem"] else "its answer, word for word:"), ""]
                if not y["problem"]:
                    lines += ["> " + y["answer"].replace("\n", "\n> "), ""]
        write_atomic(d / "producer_talk.md", "\n".join(lines) + "\n")
    if not failure_log.paths(t["id"])[1].exists():
        failure_log.render(t["id"])


def hash_tree(d):
    """Fingerprint every file in pipeline_state/ except the lock and the box logs (those change during a box)."""
    out = {}
    if d.exists():
        for p in sorted(d.rglob("*")):
            if p.is_file() and p != LOCK_FILE and p.parent.name != "step_logs" and p.name not in ("failures.jsonl", "failures.md", "failures_recent.md", "failures.lock"):
                out[rel(p)] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


# ---------------------------------------------------------------- one box
MODEL_NAMES = {"haiku": "Claude Haiku 5.5", "sonnet": "Claude Sonnet 5.5"}

ANTHROPIC_PRICE_URL = "https://platform.claude.com/docs/en/about-claude/pricing.md"
VERCEL_PRICE_URL = "https://ai-gateway.vercel.sh/v1/models"


def money(cell):
    m = re.search(r"\$\s*([\d,]*\.?\d+)", cell)
    return float(m.group(1).replace(",", "")) if m else None


def prices_from_anthropic(text, names):
    """names: alias -> the model's name in Anthropic's pricing table. Returns alias -> USD per million tokens."""
    out = {}
    for alias, name in names.items():
        rows = []
        for line in text.splitlines():
            if not line.startswith("|"):
                continue
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(c) >= 6 and (c[0] == name or c[0].startswith(name + " (")):
                nums = [money(x) for x in c[1:6]]
                if None not in nums:
                    rows.append((c[0], nums))
        if not rows:
            raise ValueError(f"no price row for {name!r} in the table")
        def rates(n):
            return {"input": n[0], "cache_write": n[1], "cache_read": n[3], "output": n[4]}
        entry = rates(rows[0][1])
        if len(rows) > 1:
            m = re.search(r"over ([\d,]+) tokens", rows[1][0])
            entry["above_tokens"] = int(m.group(1).replace(",", "")) if m else None
            entry["above"] = rates(rows[1][1])
        out[alias] = entry
    return out


def prices_from_vercel(text, ids):
    """ids: alias -> the model's id in the Vercel AI Gateway list. Returns alias -> USD per million tokens."""
    data = {m["id"]: m for m in json.loads(text)["data"]}
    out = {}
    for alias, mid in ids.items():
        if mid not in data or not data[mid].get("pricing"):
            raise ValueError(f"no pricing for {mid!r} in the list")
        pr = data[mid]["pricing"]
        def per_m(x):
            return round(float(x) * 1e6, 6)
        entry = {"input": per_m(pr["input"]), "cache_write": per_m(pr["input_cache_write"]),
                 "cache_read": per_m(pr["input_cache_read"]), "output": per_m(pr["output"])}
        tiers = {k: pr.get(k + "_tiers") for k in ("input", "input_cache_write", "input_cache_read", "output")}
        if all(v and len(v) > 1 for v in tiers.values()):
            entry["above_tokens"] = int(tiers["input"][1]["min"]) - 1
            entry["above"] = {"input": per_m(tiers["input"][1]["cost"]), "cache_write": per_m(tiers["input_cache_write"][1]["cost"]),
                              "cache_read": per_m(tiers["input_cache_read"][1]["cost"]), "output": per_m(tiers["output"][1]["cost"])}
        out[alias] = entry
    return out


def fetch_prices(mm):
    """Anthropic first; if that fails, Vercel; if that fails, say FAILED (never a silent guess)."""
    lookup = mm["_price_lookup"]
    aliases = sorted({v for k, v in mm.items() if not k.startswith("_")})
    attempts = []
    for source, env_name, default_url, key, parse in (
            ("Anthropic pricing page", "PIPELINE_PRICE_URL_ANTHROPIC", ANTHROPIC_PRICE_URL, "anthropic", prices_from_anthropic),
            ("Vercel AI Gateway model list", "PIPELINE_PRICE_URL_VERCEL", VERCEL_PRICE_URL, "vercel", prices_from_vercel)):
        url = os.environ.get(env_name, default_url)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "pipeline-price-check"})
            with urllib.request.urlopen(req, timeout=30) as r:
                text = r.read().decode("utf-8", errors="replace")
            prices = parse(text, {a: lookup[a][key] for a in aliases})
            for a, e in prices.items():
                if not (0 < e["input"] <= e["output"] and e["cache_read"] > 0):
                    raise ValueError(f"implausible prices for {a}: {e}")
            return {"ok": True, "source": source, "url": url, "fetched": now(), "prices": prices, "attempts": attempts}
        except Exception as e:
            attempts.append(f"{source} ({url}): {type(e).__name__}: {str(e)[:150]}")
    return {"ok": False, "fetched": now(), "attempts": attempts}


def fmt_price(x):
    s = f"{x:.4f}".rstrip("0")
    whole, _, frac = s.partition(".")
    return f"{whole}.{frac.ljust(2, '0')}"


def price_lines(c):
    mm = json.loads((ROOT / "orchestration" / "models.json").read_text(encoding="utf-8"))
    res = fetch_prices(mm)
    roster = ", ".join(f"{r} ({v})" for r, v in mm.items() if not r.startswith("_"))
    if not res["ok"]:
        return ["## Model prices: FAILED",
                f"The program tried to fetch current prices at {res['fetched']} and could not:"] + \
               [f"- {a}" for a in res["attempts"]] + [
                "You have NO current price data. Do this, in this order, in the budget section of your packet:",
                "- First, say plainly that the price check FAILED and that you have no current price data.",
                "- Then, and only then, give the price you remember for each model the team runs, and label every one exactly "
                "\"PAST REMEMBERED PRICE (not verified)\", so the user can see it is not a current price.",
                "- Do not present the budget as built on current prices. Say it rests on remembered prices.",
                f"The models in the team: {roster}.", ""]
    L = ["## Model prices (fetched by the program just before this step)",
         f"Source: {res['source']}, {res['url']}, fetched {res['fetched']}."]
    for a in res["attempts"]:
        L.append(f"A source tried earlier failed, so the next one was used: {a}")
    L.append("USD per million tokens:")
    for alias, e in sorted(res["prices"].items()):
        line = (f"- {alias} ({MODEL_NAMES.get(alias, alias)}): input {fmt_price(e['input'])}; output {fmt_price(e['output'])}; "
                f"cache write {fmt_price(e['cache_write'])}; cache read {fmt_price(e['cache_read'])}")
        if e.get("above"):
            ab = e["above"]
            line += (f". For prompts over {e['above_tokens']:,} tokens: input {fmt_price(ab['input'])}; output {fmt_price(ab['output'])}; "
                     f"cache write {fmt_price(ab['cache_write'])}; cache read {fmt_price(ab['cache_read'])}")
        L.append(line)
    L += ["Cost is price times tokens. In every budget table: one row for each role that will run, with QA on its own row (not lumped with "
          "other roles); for Haiku, show the cost at both price tiers (prompts up to, and over, 100,000 tokens). State the price you used for "
          "each model, the tokens you assumed per dispatch, and where each number came from.", ""]
    return L


def team_lines(c):
    """The Producer's view of its team: which model each agent runs on (orchestration/models.json, the same file
    invoke_agent.sh uses to start every agent), so planning and budgets can account for what each agent is."""
    m = json.loads((ROOT / "orchestration" / "models.json").read_text(encoding="utf-8"))
    L = ["## The team you coordinate, and the model each agent runs on",
         "Set by the program (orchestration/models.json), not by the user. Use it when you size work, choose who does "
         "what, and estimate budgets."]
    al = json.loads((ROOT / "orchestration" / "allowlists.json").read_text(encoding="utf-8"))
    tools_seen = ""
    for role, model in m.items():
        if not role.startswith("_") and role != (c.get("failure_analyst") or {}).get("role"):
            tools = al.get(role, al["_staged_default"])   # the same choice invoke_agent.sh makes
            tools_seen += " " + tools
            L.append(f"- {role}: {model} ({MODEL_NAMES.get(model, model)}); tools: {tools}")
            rf = ROLES_DIR / f"{role}.md"
            if rf.is_file():   # what the agent does, in its own role file's words
                fm, _, _ = validate_agents.parse_agent_file(rf)
                if fm.get("description"):
                    L.append(f"  Does: {fm['description']}")
    for what, art in (("Google Drive", "a"), ("Unreal", "an")):
        if what.split()[-1].lower() not in tools_seen.lower():
            L.append(f"- No agent is granted {art} {what} tool. Plan work that needs {what} without assuming an agent can reach it.")
    if "g++" in tools_seen or "clang++" in tools_seen:
        L.append("- Build tools: the Software Engineer and QA may run g++, clang++, cmake, make, ninja and ctest here. Design for that: an "
                 "engine-neutral C++ core (rules, timers, data loading) compiled and tested here, with a thin Unreal layer on top that the "
                 "user's PC (Unreal 5.8 is installed there) can build and play. Label core results EXECUTED here and the Unreal layer NOT RUN until someone runs it on that PC.")
    if "run_check.sh" in tools_seen:
        L.append("- `orchestration/run_check.sh <program> [args]` runs one check and prints EXIT=<code>. Agents may not chain commands with ; && | or redirects.")
    if "unreal_build.sh" in tools_seen:
        L.append("- Unreal (the user's PC): the Producer, Software Engineer and QA Tester may run `orchestration/unreal_build.sh` (builds the one pinned project's editor target) "
                 "and `orchestration/unreal_test.sh <name>.py` (runs one committed test from its Tests folder, headless). They refuse if a build-rule file or the test "
                 "differs from the last commit, so a person commits those. Logs are in work/unreal_logs/. Label what they ran EXECUTED, and anything else in Unreal NOT RUN.")
    subs = c.get("subagent_roles", [])
    if subs:
        L.append("- Sub-agent role(s) " + ", ".join(subs) + " are not on the roster: only the Software Engineer starts them, up to "
                 f"{c.get('max_parallel_coders', 4)} at a time, each capped at {c.get('coder_cap_usd', 0.5):.2f} USD.")
    L += [f"- Each agent's role file, with its responsibilities, is `{rel(ROLES_DIR)}/<role name>.md`. Read the role file of "
          "every agent you assign before you write its brief.",
          f"- Effort setting for all agents: {c['effort']} (not confirmed to apply to every model).",
          f"- Spending cap per agent run: {c['per_run_cap_usd']:.2f} USD.", ""]
    return L


ROLE_DISPLAY = {"development-ui-ux-designer": "UI/UX Designer", "development-qa-tester": "QA Tester",
                "development-ai-integration-engineer": "AI Integration Engineer"}


def load_models():
    return json.loads((ROOT / "orchestration" / "models.json").read_text(encoding="utf-8"))


def model_alias(agent):
    mm = load_models()
    return mm.get(agent, mm["_default"])


def role_display(role):
    if role in ROLE_DISPLAY:
        return ROLE_DISPLAY[role]
    s = role[len("development-"):] if role.startswith("development-") else role
    return s.replace("-", " ").title()


def role_short(role):
    return role[len("development-"):] if role.startswith("development-") else role


def other_roles(c):
    """The agents the Producer works with. Not among them: the failure analyst (the program starts it, never the Producer) and the sub-agents, the coders (only the Software Engineer starts them)."""
    subs = set(c.get("subagent_roles", []))
    skip = {c["producer_agent"], (c.get("failure_analyst") or {}).get("role")} | subs
    return [r for r in load_models() if not r.startswith("_") and r not in skip]


def n_others(c):
    n = len(other_roles(c))
    return {9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}.get(n, str(n))


def inputs_lines(c=None):
    d = ROOT / "work" / "inputs"
    L = ["## Data the user has supplied (`work/inputs/`)"]
    files = sorted(p for p in d.rglob("*") if p.is_file()) if d.is_dir() else []
    if not files:
        L.append("- Nothing yet. If the task needs the user's data (for example files in their Google Drive), no agent can "
                 "fetch it: say so in your packet. The chat session copies named data into `work/inputs/` once the user approves the copy.")
    else:
        L += [f"- `{rel(p)}` ({p.stat().st_size:,} bytes)" for p in files[:60]]
        if len(files) > 60:
            L.append(f"- ... and {len(files) - 60} more files")
    if c is not None and c.get("placeholders"):
        reg = c["placeholders"]["register"]
        L += ["", "## Placeholders (assets that stand in for real ones)",
              f"- The register is `{reg}` (columns: {', '.join(PH_COLUMNS)}). The Asset Curator adds a row when it makes a simple model, picks a stand-in or offers a free asset "
              "that has not been accepted yet (finding and downloading free-licence assets is its job and needs nothing from the user); the style guide (section 10) allows such assets only while their row is `open`. The program refuses a register change that removes a row, "
              "adds a row that is not open, or closes a row without a real asset's file (`replaced`) or your own words naming it (`kept`).",
              "- Every packet to the user needs an `Open placeholders` section while any row is open: each asset, why it is a placeholder and what the final asset needs. "
              "Under Decisions needed, ask the user whether to approve a real asset, keep a placeholder or leave it open. Never mark a row `kept` without the user's own words."]
        op = ph_open(c)
        L += ([f"- Open now ({len(op)}):"] + [f"  - `{r['asset_id']}` ({r['kind']}) `{r['file']}`: needs {r['needed_for_final']}" for r in op]) if op else ["- Open now: none."]
    return L + [""]


def history_lines(t):
    p = ROOT / "orchestration" / "cost_history.md"
    L = [p.read_text(encoding="utf-8").rstrip("\n"), ""] if p.is_file() else []
    by = {}
    for r in ledger_total.rows(t["id"] + "-"):
        n, cost = by.get(r["agent"], (0, 0.0))
        try:
            cost += float(r.get("cost_usd") or 0)
        except ValueError:
            pass
        by[r["agent"]] = (n + 1, cost)
    if by:
        L += ["**This task so far (this pipeline's own ledger):** " + "; ".join(
            f"{a}: {n} run(s), {cost:.2f} USD" for a, (n, cost) in sorted(by.items())), ""]
    return L


def detect_flags(c, t, prefix, step, box):
    """Flag every run of this step that cost more than its model's limit. The per-run cap is unchanged."""
    limits = c.get("cost_flags", {})
    have = {f["label"] for f in t.setdefault("flags", [])}
    for row in ledger_total.rows(prefix):
        alias = model_alias(row["agent"])
        try:
            cost = float(row.get("cost_usd") or 0)
        except ValueError:
            cost = 0.0
        if alias in limits and cost > limits[alias] and row["label"] not in have:
            t["flags"].append({"label": row["label"], "agent": row["agent"], "model": alias, "cost_usd": round(cost, 4),
                               "limit_usd": limits[alias], "turns": row.get("turns"), "log": row.get("log"), "brief": row.get("brief"),
                               "step": step, "box": box, "status": "open", "verdict": None})


def resolve_flags(c, t, prefix, reasons):
    """An open flag is assessed once the Analyst's file work/<task>/flags/<flag label>.md exists and ends in a Verdict line."""
    analyst = c.get("flag_analyst")
    dispatched = [r for r in ledger_total.rows(prefix) if "-flag-" in r["label"] and r["agent"] == analyst]
    # An Analyst that names its file after its own dispatch label (T001-s009-flag-1) instead of the flagged run's label is accepted:
    # such a file is matched to the next open flag that has no file under its own label. (A real run did this.)
    spare = [ROOT / "work" / t["id"] / "flags" / (r["label"] + ".md") for r in dispatched]
    wrote = 0
    for f in t.get("flags", []):
        if f["status"] != "open":
            continue
        ap = ROOT / "work" / t["id"] / "flags" / (f["label"] + ".md")
        if not ap.is_file():
            ap = next((x for x in spare if x.is_file()), None)
            if ap is None:
                continue
            spare.remove(ap)
        verdicts = re.findall(r"^\s*Verdict:\s*(.+)$", ap.read_text(encoding="utf-8"), re.M | re.I)
        if not verdicts:
            reasons.append(f"the assessment {rel(ap)} has no line starting 'Verdict:'")
            continue
        f.update({"status": "assessed", "verdict": verdicts[-1].strip()[:200], "assessment": rel(ap)})
        wrote += 1
    if dispatched and not wrote and not reasons:
        reasons.append("the Analyst was dispatched on a high-cost flag (label with -flag-) but no assessment "
                       "work/<task>/flags/<flag label>.md with a 'Verdict:' line was written")


def flag_lines(t, step_no):
    fl = t.get("flags") or []
    if not fl:
        return []
    open_ = [f for f in fl if f["status"] == "open"]
    L = ["## High-cost flags (a consultation: it adds to the normal work and never replaces or reroutes it)"]
    for f in open_:
        L.append(f"- OPEN `{f['label']}`: {f['agent']} on {f['model']} cost {f['cost_usd']:.2f} USD (flag limit {f['limit_usd']:.2f}), "
                 f"{f['turns']} turns, flagged at step {f['step']}. Raw data: log `{f['log']}`, brief `{f['brief']}`, and its row in "
                 "`agent_design/tests/run_ledger.csv`." + (" OVERDUE: open for 2 or more steps." if step_no - f["step"] >= 2 else ""))
    for f in fl:
        if f["status"] == "assessed":
            L.append(f"- assessed `{f['label']}`: {f['verdict']} (`{f['assessment']}`)")
    if open_:
        tid = t["id"]
        L += ["- Dispatch the Development Systems Analyst on each open flag, in this box or a later one, in addition to the work already planned. "
              "Whoever was due to receive information (QA included) still receives it; the Analyst gets the flag as well, never instead.",
              f"- Dispatch form: `orchestration/invoke_agent.sh development-development-systems-analyst work/{tid}/briefs/<step>-flag-<n>.md "
              f"<label prefix>flag-<n> --staged`. The label must contain -flag-. Point the brief at the raw files above; do not paste their contents.",
              f"- The brief must ask the Analyst to write its assessment at exactly this path (named after the FLAGGED run's label, not the Analyst's own dispatch label): "
              + ", ".join(f"`work/{tid}/flags/{f['label']}.md`" for f in open_) + ". It assesses: what the run was; why it cost so much; "
              "whether the cost is justified; whether there is an obvious error (for example the agent was fed huge or garbled input); whether "
              "there is a clearly better way to do it. Depth should match the case: short for a clear, justified cost or a simple error with a "
              "clear fix; more critical thinking for a serious or unclear problem. The file ends with one line: `Verdict: JUSTIFIED`, "
              "`Verdict: FIXABLE (what to change)`, `Verdict: SERIOUS (why)` or `Verdict: UNCLEAR (what is missing)`.",
              "- When the assessment is back, read it, decide what to do about it, and say what you decided in your packet."]
    return L + [""]


def section_text(text, keyword):
    """The text under the first heading whose title contains keyword, up to the next heading of the same or higher level."""
    out, level = None, 0
    for ln in text.splitlines():
        m = re.match(r"^(#+)\s*(.*)$", ln)
        if out is None:
            if m and keyword in m.group(2).lower():
                out, level = [], len(m.group(1))
        elif m and len(m.group(1)) <= level:
            break
        else:
            out.append(ln)
    return None if out is None else "\n".join(out)


def earlier_attempts(t, box):
    """Label prefixes of the immediately preceding attempts of this same box that did not finish (newest first)."""
    out = []
    for h in reversed(t["history"]):
        if h["box"] == box and not str(h["outcome"]).startswith("done"):
            out.append(f"{t['id']}-s{h['step']:03d}-")
        else:
            break
    return out


def roster_line(sec, role):
    """The roster line for a role. A line may start with the role's display name ("Systems Designer") or its id
    ("development-systems-designer"): a real Producer used the id, and the same agent is meant either way."""
    names = {norm(role_display(role)), norm(role), norm(role_short(role))}
    return next((ln for ln in sec.splitlines() if any(norm(ln.strip("|-* \t")).startswith(n) for n in names)), None)


def check_roster(flow, t, text):
    sec = section_text(text, "roster")
    if sec is None:
        return [f"the starting-brief packet has no 'Roster' section (one line for each of the other {n_others(flow.cfg)} agents)"]
    consulted = {r["agent"] for r in ledger_total.rows(t["id"] + "-") if "-consult-" in r["label"]}
    R = []
    for role in other_roles(flow.cfg):
        line = roster_line(sec, role)
        if line is None:
            R.append(f"the roster does not list {role_display(role)} (one line per agent, starting with its name): no agent may be dropped")
            continue
        low = line.lower()
        if "bench" in low and role not in consulted:
            R.append(f"the roster benches {role_display(role)} but it was never consulted (dispatch it with a label containing -consult-, then decide)")
        elif "bench" not in low and "consult" in low and role not in consulted:
            R.append(f"the roster says {role_display(role)} was CONSULTED but no consultation run is recorded")
        elif not any(w in low for w in ("task", "consult", "bench")):
            R.append(f"the roster line for {role_display(role)} has no disposition (TASKED, CONSULTED or BENCHED)")
    return R


def write_roster(flow, t, text):
    sec = section_text(text, "roster") or ""
    rows = [r for r in ledger_total.rows(t["id"] + "-") if "-consult-" in r["label"]]
    consulted = {r["agent"]: r for r in rows}
    tasked, then_tasked, then_benched, pending = [], [], [], []
    for role in other_roles(flow.cfg):
        line = (roster_line(sec, role) or "").strip()
        low = line.lower()
        item = f"{role_display(role)}: {line.strip('|- ').strip()}"
        if role in consulted:
            (then_benched if "bench" in low else then_tasked if "task" in low else pending).append(item)
        else:
            tasked.append(item)
    L = [f"# Roster record for task {t['id']}",
         "Written by run_pipeline.py from the Producer's packet roster and the run ledger, for the Development Systems Analyst.", "",
         "## Tasked without a consultation"] + [f"- {x}" for x in tasked] + ["", "## In question (consulted), then tasked"] + \
        [f"- {x}" for x in then_tasked] + ["", "## In question (consulted), then benched"] + [f"- {x}" for x in then_benched] + \
        ["", "## Consulted, no decision recorded"] + [f"- {x}" for x in pending] + ["", "## Consultation runs"] + \
        [f"- {r['label']}: {r['agent']}, log `{r['log']}`" for r in rows]
    write_atomic(ROOT / "work" / t["id"] / "roster.md", "\n".join(L) + "\n")


def check_packet(flow, t, box, text):
    c, R = flow.cfg, []
    heads = " | ".join(m.group(1).lower() for m in re.finditer(r"^#+\s*(.*)$", text, re.M))
    if "evidence" not in heads and "limits" not in heads:
        R.append("the packet has no 'Test evidence and known limits' section")
    if "decision" not in heads:
        R.append("the packet has no 'Decisions needed' section")
    if ph_open(c) and "placeholder" not in heads:
        R.append("placeholders are open (work/placeholders.csv) but the packet has no 'Open placeholders' section")
    if re.search(r"see issues", text, re.I) and "issues" not in heads:
        R.append("the packet says 'see ISSUES' but has no ISSUES section")
    if box == c["budget_proposed_in_box"]:
        b = section_text(text, "budget")
        if b is None:
            R.append("the starting-brief packet has no 'Budget' section")
        else:
            low = b.lower()
            if "price" not in low or "token" not in low:
                R.append("the budget section does not state the prices and the token counts it assumed")
            if not any(re.search(r"\bqa\b", ln, re.I) and not re.search(r"critic|analyst", ln, re.I) for ln in b.splitlines()):
                R.append("the budget section has no row of its own for QA")
            if "haiku" in low and not re.search(r"100,?000|100k", low):
                R.append("the budget section uses Haiku but shows neither of its price tiers (prompts up to and over 100,000 tokens)")
        R += check_roster(flow, t, text)
    return R


# ---------------------------------------------------------------- approved style references (box K)
def refs_section(text):
    """(start, end) of the approved-references section of the style guide, or None."""
    m = re.search(r"^## \d+\. Approved references[^\n]*\n", text, re.M)
    if not m:
        return None
    n = re.search(r"^## ", text[m.end():], re.M)
    return m.start(), (m.end() + n.start() if n else len(text))


def strip_refs_rows(text):
    """The guide without the rows of its approved-references table, and without blank lines, for comparing before and after."""
    sec = refs_section(text)
    if sec:
        body = [ln for ln in text[sec[0]:sec[1]].splitlines(True) if not ln.lstrip().startswith("|")]
        text = text[:sec[0]] + "".join(body) + text[sec[1]:]
    return "\n".join(ln for ln in text.splitlines() if ln.strip())


def parse_refs(text):
    sec = refs_section(text)
    rows = []
    if not sec:
        return rows
    for ln in text[sec[0]:sec[1]].splitlines():
        if not ln.lstrip().startswith("|"):
            continue
        cells = [x.strip() for x in ln.strip().strip("|").split("|")]
        if len(cells) < 5 or cells[0].lower() == "date" or set(cells[0]) <= set("-: ") or cells[0].startswith("(none"):
            continue
        rows.append({"date": cells[0], "type": cells[1], "path": cells[2], "demo": cells[3], "source": cells[4]})
    return rows


# ---------------------------------------------------------------- placeholder register
# Assets that stand in for real ones (simple models the Asset Curator made, stand-ins, free assets that have not been accepted yet).
# The style guide allows them for a while (section 10); this register is what keeps track so they are revisited.
PH_COLUMNS = ["asset_id", "file", "kind", "why_placeholder", "needed_for_final", "created_task", "created_date", "status", "resolution"]
PH_KINDS = ("generated", "stand-in", "unapproved-free")


def ph_path(c):
    ph = c.get("placeholders")
    return ROOT / ph["register"] if ph else None


def ph_parse(text):
    """(rows, errors) of the register's text."""
    try:
        data = [r for r in csv.reader(io.StringIO(text)) if r]
    except csv.Error as e:
        return [], [f"the placeholder register is not valid CSV: {e}"]
    if not data or [x.strip() for x in data[0]] != PH_COLUMNS:
        return [], ["the placeholder register's first line must be exactly: " + ",".join(PH_COLUMNS)]
    rows, errs = [], []
    for i, r in enumerate(data[1:], 2):
        if len(r) != len(PH_COLUMNS):
            errs.append(f"placeholder register line {i} has {len(r)} fields, not {len(PH_COLUMNS)}")
            continue
        rows.append(dict(zip(PH_COLUMNS, [x.strip() for x in r])))
    return rows, errs


def ph_open(c):
    p = ph_path(c)
    if not p or not p.is_file():
        return []
    return [r for r in ph_parse(p.read_text(encoding="utf-8"))[0] if r["status"] == "open"]


def check_placeholders(c, t, before, after):
    """Reasons (or []) why a change to the placeholder register is refused. Rows are added as open, never removed; an open row can
    only become 'replaced' (naming the real asset's file) or 'kept' (the user's own reply names the asset and says keep)."""
    if after is None or after == before:
        return []
    new, R = ph_parse(after)
    if R:
        return R
    old = ph_parse(before)[0] if before else []
    olds, news = {r["asset_id"]: r for r in old}, {r["asset_id"]: r for r in new}
    if len(news) != len(new):
        R.append("the placeholder register has two rows with the same asset_id")
    for a in olds:
        if a not in news:
            R.append(f"placeholder {a} was removed from the register (rows are never removed)")
    reply = (t["decisions"][-1]["reply"] if t.get("decisions") else "").lower()
    for a, r in news.items():
        if a not in olds:
            if not re.fullmatch(r"[A-Za-z0-9_.-]+", a):
                R.append(f"placeholder asset_id {a!r} may use only letters, digits, dot, dash and underscore")
            if r["status"] != "open" or r["resolution"]:
                R.append(f"new placeholder {a} must be added with status open and no resolution")
            if r["kind"] not in PH_KINDS:
                R.append(f"placeholder {a} has kind {r['kind']!r}; it must be one of: {', '.join(PH_KINDS)}")
            if not r["file"] or not (ROOT / r["file"]).exists():
                R.append(f"placeholder {a} names a file that does not exist: {r['file']!r}")
            if not r["why_placeholder"] or not r["needed_for_final"]:
                R.append(f"placeholder {a} needs why_placeholder and needed_for_final")
            if r["created_task"] != t["id"] and not re.fullmatch(re.escape(t["id"]) + r"-s\d+", r["created_task"]):   # the task ID, or a step label that starts with it
                R.append(f"placeholder {a} has created_task {r['created_task']!r}; it must be {t['id']} (or a step label such as {t['id']}-s004)")
            continue
        o = olds[a]
        if r == o:
            continue
        changed = {k for k in PH_COLUMNS if r[k] != o[k]}
        if o["status"] != "open":
            R.append(f"placeholder {a} is already {o['status']} and cannot change")
        elif changed - {"status", "resolution"}:
            R.append(f"placeholder {a}: only status and resolution may change ({', '.join(sorted(changed - {'status', 'resolution'}))} changed)")
        elif r["status"] == "replaced":
            if not r["resolution"] or not (ROOT / r["resolution"]).exists():
                R.append(f"placeholder {a} was marked replaced but its resolution does not name an existing file: {r['resolution']!r}")
        elif r["status"] == "kept":
            if a.lower() not in reply or "keep" not in reply:
                R.append(f"placeholder {a} was marked kept, but your reply at the decision does not name it and say keep")
        else:
            R.append(f"placeholder {a} has status {r['status']!r}; an open row can only become replaced or kept")
    return R


def ph_note():
    """One line for the end of every message to the user, when placeholders are open."""
    try:
        c = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
        op = ph_open(c)
    except (OSError, ValueError):
        return ""
    if not op:
        return ""
    return (f"\n\nOpen placeholders: {len(op)} ({', '.join(r['asset_id'] for r in op)}). They stand in for real assets and still need replacing or your "
            f"word to keep them. The list is in `{c['placeholders']['register']}`.")


def check_references(c, t, before, after):
    """After box K: only the rows of the approved-references table may have changed, and only as the rules allow."""
    sr = c.get("style_references")
    R = []
    if strip_refs_rows(before) != strip_refs_rows(after):
        R.append("the Producer changed the style guide outside the rows of its approved-references table")
    old, new = parse_refs(before), parse_refs(after)
    olds, news = {r["path"]: r for r in old}, {r["path"]: r for r in new}
    added = [r for r in new if r["path"] not in olds]
    removed = [r for r in old if r["path"] not in news]
    for p_, r in olds.items():
        if p_ in news and news[p_] != r and r["source"].lower().startswith("seed"):
            R.append(f"the Producer changed the seed reference {p_} (only you change those)")
    for r in removed:
        if r["source"].lower().startswith("seed"):
            R.append(f"the Producer removed the seed reference {r['path']} (only you remove those)")
    reply = (t["decisions"][-1]["reply"] if t.get("decisions") else "").lower()
    last = t.get("last_review") or {}
    score, verdict = None, None
    rp = (last.get("reports") or {}).get(sr["reviewer"])
    if rp and (ROOT / rp).is_file():
        txt = (ROOT / rp).read_text(encoding="utf-8")
        m = re.findall(r"Overall score:\W*(\d+(?:\.\d+)?)", txt)
        score = float(m[-1]) if m else None
        verdict = last_verdict(txt)
    for r in added:
        p_ = r["path"]
        if not r["source"].lower().startswith("accepted"):
            R.append(f"the new reference {p_} has the source {r['source']!r}; the Producer may add only \"accepted {t['id']}\" rows")
        if not (ROOT / p_).is_file():
            R.append(f"the new reference {p_} does not exist")
        if any(p_ == x["file"] for x in ph_open(c)):
            R.append(f"the new reference {p_} is an open placeholder; a stand-in cannot be an approved style reference")
        if p_.lower() not in reply and pathlib.PurePosixPath(p_).name.lower() not in reply:
            R.append(f"the new reference {p_} was not named in your reply at the decision (the reply names none of: its path or file name)")
        if score is None or score < sr["min_score"] or (verdict or "").lower() != "accept":
            R.append(f"the new reference {p_} is not allowed: the style review's overall score was {score if score is not None else 'missing'} "
                     f"with verdict {verdict or 'missing'} (needs {sr['min_score']} or more and accept)")
    cap = sr["cap_per_type"]
    for typ in sorted({r["type"] for r in old + new}):
        old_ns = [r for r in old if r["type"] == typ and not r["source"].lower().startswith("seed")]
        add_t = [r for r in added if r["type"] == typ]
        need = max(0, len(old_ns) + len(add_t) - cap)
        want = sorted(old_ns, key=lambda r: (r["date"], old.index(r)))[:need]
        got = [r for r in removed if r["type"] == typ and not r["source"].lower().startswith("seed")]
        if sorted(x["path"] for x in want) != sorted(x["path"] for x in got):
            R.append(f"type {typ}: the table keeps the newest {cap} accepted references; "
                     f"the oldest {need} must be dropped (expected: {', '.join(x['path'] for x in want) or 'none'}; dropped: {', '.join(x['path'] for x in got) or 'none'})")
    return R


def check_models(c, prefix, reasons):
    """The model each run was actually served must be the one orchestration/models.json says."""
    for r in ledger_total.rows(prefix):
        if not r.get("log"):
            continue
        try:
            mu = json.loads((ROOT / r["log"]).read_text(encoding="utf-8")).get("modelUsage")
        except (OSError, ValueError):
            continue
        if not isinstance(mu, dict) or not mu:
            continue
        want = "haiku" if ("-consult-" in r["label"] or "-askagent-" in r["label"]) else model_alias(r["agent"])   # consultations always run on haiku (invoke_agent.sh)
        if not any(want in k.lower() for k in mu):
            reasons.append(f"run {r['label']} ({r['agent']}) is set to {want} in orchestration/models.json but ran on {', '.join(mu)}")


def newest_activity():
    best = 0.0
    for base in (ROOT / "work", ROOT / "agent_design" / "tests"):
        if base.is_dir():
            for q in base.rglob("*"):
                try:
                    if q.is_file():
                        best = max(best, q.stat().st_mtime)
                except OSError:
                    pass
    proj = pathlib.Path.home() / ".claude" / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
    if proj.is_dir():
        for q in proj.glob("*.jsonl"):   # transcripts of the agent sessions started in this folder
            try:
                best = max(best, q.stat().st_mtime)
            except OSError:
                pass
    return best


def run_watched(cmd, env, out, c):
    """Run the box; stop it if nothing has moved for stuck_minutes (no new or changed file, no agent transcript update)."""
    limit = float(os.environ.get("PIPELINE_STUCK_SECONDS", c.get("stuck_minutes", 15) * 60))
    poll = float(os.environ.get("PIPELINE_POLL_SECONDS", 20))
    proc = subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=out, stderr=subprocess.STDOUT, start_new_session=True)
    last = max(time.time(), newest_activity())
    while True:
        try:
            return proc.wait(timeout=poll), None
        except subprocess.TimeoutExpired:
            last = max(last, newest_activity())
            if time.time() - last > limit:
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except OSError:
                    proc.kill()
                proc.wait()
                return proc.returncode, (f"the box was stopped: no activity (no new or changed file under work/ or agent_design/tests/, "
                                         f"no agent transcript update) for {limit / 60:.1f} minutes")


def roles_line(roles, c):
    subs = [r for r in roles if r in c.get("subagent_roles", [])]
    direct = [r for r in roles if r not in subs] or roles
    s = "- Roles you may dispatch in this box: " + ", ".join(direct) + ". orchestration/invoke_agent.sh refuses every other role."
    if subs and direct != roles:
        s += (" Sub-agent role " + ", ".join(subs) + " is started by the Software Engineer through orchestration/dispatch_batch.sh (up to "
              f"{c.get('max_parallel_coders', 4)} at once, each capped at {c.get('coder_cap_usd', 0.5):.2f} USD); dispatch it yourself only if the engineer's report shows a piece it could not run.")
    return s


def recent_failures(c, t):
    """The file C1 briefs carry: only the newest carry_recent_failures entries (the full log stays in failures.md)."""
    path = task_dir(t) / "failures_recent.md"
    failure_log.render(t["id"], last=c.get("carry_recent_failures", 25), out=path)
    return path


def carry_paths(c, t, box):
    """Earlier findings a box in carry_failures_boxes must pass on in every brief it writes."""
    if box not in c.get("carry_failures_boxes", []):
        return []
    out = [rel(recent_failures(c, t))]
    last = t.get("last_review")
    if last:
        out += list((last.get("reports") or {}).values()) + [last["assessment"]]
    return out


def carry_lines(c, t, box):
    paths = carry_paths(c, t, box)
    if not paths:
        return []
    return ["## Earlier findings to carry into every brief you write in this box",
            "Every brief you write for a dispatch in this box must list each of these paths, a line each, saying what the file is. "
            "orchestration/invoke_agent.sh refuses a brief that leaves one out and names the ones missing."] + [f"- `{x}`" for x in paths] + [""]


def step_brief(flow, t, box, sid, prefix, result_path, packet_path):
    c = flow.cfg
    node, bcfg = flow.nodes[box], c["boxes"][box]
    roles = bcfg["roles"]
    outs = flow.out(box)
    tid = t["id"]
    if t.get("budget_usd") is not None:
        budget = (f"{t['budget_usd']:.2f} USD approved by the user for this task; "
                  f"{ledger_total.total(tid + '-'):.2f} USD spent so far. invoke_agent.sh refuses new runs once it is reached.")
    else:
        budget = "no task budget is approved yet (each run is capped at %.2f USD)." % c["per_run_cap_usd"]
    sr = c.get("style_references") or {}
    write_where = f"`work/{tid}/`" + (" and `work/catalogue.md`" if box == "K" else "") + (f" and `{sr['guide']}` (only the rows of its approved-references table)" if sr and box == sr["box"] else "")
    L = [f"# Step {t['step']} of task {tid}: box {box} \"{node['label']}\"",
         f"Written by run_pipeline.py (a program, not an agent) at {now()}. You are development-producer.",
         "",
         "You are doing ONE box of the workflow in `03_DEVELOPMENT_WORKFLOW.mmd`. run_pipeline.py decides which box runs "
         "next and asks the user every \"You ...\" question itself. Do only this box, then stop.",
         "",
         "## Read first",
         f"- `{rel(task_dir(t) / 'request.md')}`: what the user asked, in their own words.",
         f"- `{rel(task_dir(t) / 'decisions.md')}`: every decision the user has made in this task, in their own words. "
         "run_pipeline.py writes this file only from the user's own replies; each entry counts as the user's own message.",
         f"- `{rel(task_dir(t) / 'history.md')}`: the boxes already run in this task, with summaries and output files.",
         f"- `03_DEVELOPMENT_WORKFLOW.mmd`; {bcfg['guide']}",
         "- `work/catalogue.md`, if it exists (accepted packages from earlier tasks).",
         *([f"- `work/{tid}/roster.md`: the roster record (tasked / consulted then tasked / consulted then benched)."]
           if (ROOT / "work" / tid / "roster.md").is_file() else []),
         "",
         "## This box",
         f"- Box {box}: \"{node['label']}\".",
         roles_line(roles, c)
         if roles else "- Roles you may dispatch in this box: none. This box is your own work; orchestration/invoke_agent.sh refuses every dispatch.",
         f"- Budget: {budget}",
         f"- Write only under {write_where}. Never write in `pipeline_state/`.",
         ]
    engaged = [x for x in (t.get("engaged_next") or []) if (ROOT / x).is_file()]
    if engaged:
        L += ["", "## The engaged plan for this action",
              "The user engaged this action with their NEXT file, frozen when they engaged (oldest first): " + ", ".join(f"`{x}`" for x in engaged)
              + ". Each is the user's own message. Follow their notes for this box. Do not do more than they and the diagram allow; if a note cannot be followed, "
              "say so in questions_for_user instead of ignoring it.", ""]
        for x in engaged:   # the text itself, so nothing depends on the Producer opening the file
            L += [f"### `{x}`", "```markdown", (ROOT / x).read_text(encoding="utf-8")[:6000].rstrip(), "```", ""]
    L += revision_lines(t)
    L += send_back_lines(flow, t, box)
    prior = earlier_attempts(t, box)
    if prior and roles:
        ran = [f"{r['label']} ({r['agent']})" for pf in prior for r in ledger_total.rows(pf) if r["agent"] in roles and "-consult-" not in r["label"]]
        if ran:
            L += ["", "## Earlier attempts of this box",
                  "This box did not finish on earlier attempts. These specialist runs already happened (their outputs may exist; verify with ls): " + ", ".join(ran)
                  + ". The program counts them: you do not have to dispatch a specialist again if its output is complete and verified; dispatch only what failed or is missing.", ""]
    if box in c.get("consult_boxes", []):
        L += [f"- Consultations: you may dispatch any of the other {n_others(c)} agents read-only to ask whether it sees a job (label `{prefix}consult-<short name>`, "
              f"for example `{prefix}consult-world-designer`). Form: `orchestration/invoke_agent.sh <agent-name> work/{tid}/briefs/{sid}-consult-<short name>.md "
              f"{prefix}consult-<short name> --staged`. It has read-only tools and a cost cap of {c.get('consult_cap_usd', 0.3):.2f} USD. Its reply ends with "
              "CONSULT-REPLY: AGREE or DISAGREE and is printed in the command output. **Ask them all in one command so they run at the same time** "
              f"(each alone takes seconds, so one at a time wastes minutes): `orchestration/consult_batch.sh <agent-name> work/{tid}/briefs/{sid}-consult-<short name>.md "
              f"{prefix}consult-<short name> <next agent-name> <its brief> <its label> ...`, three words per consultation, up to 12 at once, the same guards as above. "
              "Write every consultation brief first, then run that one command."]
    if box == c.get("analyst_box", "A"):
        L += [f"- This is the Analyst's box. Give the Analyst: the open high-cost flags below (the raw files, not pasted text), the roster record "
              f"`work/{tid}/roster.md` if it exists, this task's ledger (`agent_design/tests/run_ledger.csv`, rows whose label starts `{tid}-`), and the "
              "measured cost history and current prices in this brief."]
    if box in (c["budget_proposed_in_box"], c.get("analyst_box", "A")):
        L += ["- Writing for a person: put the decision and the reason first, then the detail. Do not state how much has been spent so far: "
              "run_pipeline.py adds the exact figure from the ledger to the message, and two figures confuse the reader."]
    if box == c["budget_proposed_in_box"]:
        L += ["- Estimating the budget: do NOT guess it. Run `orchestration/estimate_cost.py history` to see what each kind of run has really cost, then "
              "`orchestration/estimate_cost.py route <boxes in the order you expect> [--rounds N]` for the route you propose (for example "
              "`route P0 P C1:asset-curator CR K --rounds 1`; `C1:asset-curator` means only that role runs in C1). It counts the Producer's own run in every box "
              "(a review box CR costs it two), the eleven consultations, each role's run, the Systems Analyst that the program starts before every choice, the failure analyst and each revision round. "
              "Propose the budget it prints (twice its estimate), not the estimate itself, and copy its lines into the budget section of your packet. The program stops the task at the "
              "budget the user approves, even before the Producer can report, so a budget below the one the tool prints is a budget you will hit."]
    if box == c["budget_proposed_in_box"]:
        L += ["- Roster rule (the program checks your packet against the run ledger; contacting every agent is REQUIRED, not optional: if you skip it, or claim a consultation the ledger does not show, the packet is sent back automatically up to 3 times, and you need consult only the agents still missed): never drop an agent. The packet needs a `## Roster` section with one line for each of the "
              f"other {n_others(c)} agents: its name (for example 'Systems Designer'), then TASKED, CONSULTED or BENCHED, and a reason. If you see no job for an agent, consult it first (see "
              "Consultations), then decide to task it or bench it. BENCHED is allowed only after a consultation. The program records tasked / "
              "consulted-then-tasked / consulted-then-benched in the roster record for the Analyst.",
              "- Packet sections the program checks: the result or plan, `Test evidence and known limits`, `Decisions needed`, `Budget` (prices, tokens, QA on "
              "its own row, both Haiku tiers) and `Roster`. If you write 'see ISSUES', include an ISSUES section."]
    if sr and box == sr["box"]:
        L += ["- **Approved style references.** The style guide's approved-references table (`%s`) is what the Style Guide Agent compares new content with. "
              "Read the user's last reply in `decisions.md`, their reply at \"You accept content?\". Add one row for each file from this package that the reply "
              "names (by its path or file name), and for no other file. A row is: date (YYYY-MM-DD) | type (UI, dialogue, asset or narrative) | the file's path | what it shows | "
              "source, exactly `accepted %s`. The program refuses a row if the reply did not name the file, if the file does not exist, or if the package's style "
              "review did not score %s or more with the verdict accept. The table keeps only the newest %s accepted rows per type: when adding would pass that, "
              "remove the oldest accepted row of that type (its file stays on disk). Never remove or change a row whose source is `seed` (the user's own picks), "
              "and change nothing else in the guide. If the reply names no files, add nothing."
              % (sr["guide"], tid, sr["min_score"], sr["cap_per_type"])]
    L += [""]
    L += carry_lines(c, t, box)
    L += team_lines(c)
    L += inputs_lines(c)
    L += price_lines(c)
    L += history_lines(t)
    L += flag_lines(t, t["step"])
    if roles:
        L += ["## Dispatching",
              f"- Write one brief per dispatch to `work/{tid}/briefs/{sid}-<role>.md` (task ID, source/version refs, inputs, "
              f"exact output paths under `work/{tid}/`, acceptance criteria, token allowance, stop limit). Keep briefs focused: links, not pasted text.",
              "- Dispatch with exactly this form, one simple command at a time, with no cd, ;, &&, pipes or environment-variable "
              "prefix (model, effort and spending cap are already set):",
              f"  `orchestration/invoke_agent.sh <agent-name> work/{tid}/briefs/{sid}-<role>.md {prefix}<short-role> --staged`",
              "- Check each result's STATUS. Verify the named output files exist (ls) before treating a dispatch as done.",
              ""]
    L += ["## When you finish",
          f"Write `{rel(result_path)}` as JSON with these keys:",
          "- \"status\": \"done\", \"blocked\" or \"needs-revision\"",
          "- \"summary\": what happened in this box, 120 words or fewer",
          "- \"outputs\": list of every file this box produced or changed (paths from the project folder)",
          "- \"questions_for_user\": list of open questions only the user can answer (may be empty)",
          "- \"failures\": list of anything that went wrong that only you can see (a specialist returned nonsense or nothing useful, "
          "a result failed your own check), each as {\"summary\": \"...\", \"evidence\": [paths]}; empty if none. "
          "The program copies each one unchanged into the task's failure log"]
    if bcfg.get("verify_quotes"):
        L.append(f"- \"critic_report\": the path of the critic's report, `work/{tid}/critic/critic_report.md`. "
                 "run_pipeline.py runs orchestration/verify_quotes.py on it; any quote that does not match its file and line "
                 "fails this box. The report's last line decides your \"next\": 'Verdict: CONSISTENT' or 'Verdict: CONTRADICTIONS'.")
    if len(outs) == 1:
        a = outs[0]
        dst = flow.nodes[a["dst"]]
        if dst["shape"] == "diamond":
            L += ([f"- When you write the packet, add a section `## Style reference candidates`: each new content file by its path, one line on what it shows, "
                   "so the user can name the ones to keep as approved style references when they reply."] if sr and a["dst"] == sr["packet_decision"] else [])
            L += [f"- \"packet\": \"{rel(packet_path)}\"",
                  "",
                  f"The next step is the user's decision {a['dst']}: \"{dst['label']}\". Write the review packet for it at "
                  f"`{rel(packet_path)}`: the working result, test evidence, known limits and the decisions needed (your role "
                  "file, 'Review'). The user will be offered these choices, exactly: "
                  + "; ".join(f"\"{flow.arrow_name(x)}\"" for x in flow.out(a["dst"])) + "."]
        else:
            L += ["", f"The next box is {a['dst']} \"{dst['label']}\" (the only arrow out of this box). Do not add a \"next\" key."]
    else:
        L += ["- \"next\": the label of the arrow you choose, copied exactly from the list below",
              "",
              "Choose ONE arrow out of this box. The arrows, from `03_DEVELOPMENT_WORKFLOW.mmd`:"]
        for a in outs:
            L.append(f"  - \"{flow.arrow_name(a)}\" leads to {a['dst']} \"{flow.nodes[a['dst']]['label']}\"")
        if any(flow.nodes[a["dst"]]["shape"] == "diamond" for a in outs):
            L.append(f"If the arrow you choose leads to a \"You ...\" decision, write a review packet at `{rel(packet_path)}` "
                     "and add \"packet\" with that path.")
    if box == c["budget_proposed_in_box"]:
        L += ["", "Also add \"budget_usd\": your proposed budget for the whole task in USD (a number). If the user approves "
              "your recommendation, run_pipeline.py enforces that budget for every later run in this task."]
    L += ["", "Then end with STATUS, OUTPUTS, ISSUES.", "",
          "## Step data (also read by run_pipeline.py's checks)",
          "```json",
          json.dumps({"task": tid, "step": t["step"], "box": box, "roles": roles, "label_prefix": prefix,
                      "result": rel(result_path), "packet": rel(packet_path),
                      "arrows": [{"label": flow.arrow_name(a), "to": a["dst"],
                                  "to_is_decision": flow.nodes[a["dst"]]["shape"] == "diamond"} for a in outs],
                      "budget_needed": box == c["budget_proposed_in_box"]}, indent=1),
          "```", ""]
    return "\n".join(L)


def run_box(flow, st, box):
    """Run one box. Returns (True, result, arrow) or (False, reasons, None)."""
    if flow.cfg["boxes"][box].get("kind") == "review":
        return run_review_box(flow, st, box)
    c, t = flow.cfg, st["task"]
    t["step"] += 1
    sid = f"s{t['step']:03d}"
    prefix = f"{t['id']}-{sid}-"
    roles = c["boxes"][box]["roles"]
    wd = ROOT / "work" / t["id"]
    result_path = wd / "step_results" / f"{sid}-{box}.json"
    packet_path = wd / "packets" / f"{sid}-packet.md"
    brief_path = task_dir(t) / "step_briefs" / f"{sid}-{box}.md"
    log_path = task_dir(t) / "step_logs" / f"{sid}-{box}.txt"
    for p in (result_path, packet_path, log_path):
        p.parent.mkdir(parents=True, exist_ok=True)
    resolve_flags(c, t, t["id"] + "-", [])   # an assessment already on disk (from any step, under either name) closes its flag before the brief is written
    write_task_records(t)
    write_atomic(brief_path, step_brief(flow, t, box, sid, prefix, result_path, packet_path))
    save_state(st)
    before = snapshot(t)
    sr = c.get("style_references")
    guide_p = ROOT / sr["guide"] if sr and box == sr["box"] else None
    guide_before = guide_p.read_text(encoding="utf-8") if guide_p and guide_p.is_file() else None
    ph_p = ph_path(c)
    ph_before = ph_p.read_text(encoding="utf-8") if ph_p and ph_p.is_file() else None

    env = {k: v for k, v in os.environ.items() if not k.startswith("DD_")}
    open_flags = [f for f in t.get("flags", []) if f["status"] == "open"]
    env.update({"DD_STEP_LAUNCH": "1", "DD_ALLOWED_AGENTS": " ".join(roles), "DD_LABEL_PREFIX": prefix,
                "DD_TASK_PREFIX": t["id"] + "-", "DD_MAX_BUDGET_USD": f"{c['per_run_cap_usd']:.2f}",
                "DD_CONSULT_AGENTS": " ".join(other_roles(c)) if box in c.get("consult_boxes", []) else "",
                "DD_CONSULT_BUDGET_USD": f"{c.get('consult_cap_usd', 0.3):.2f}",
                "DD_FLAG_AGENTS": c.get("flag_analyst", "") if open_flags else "",
                "DD_BOX": box, "DD_REQUIRE_IN_BRIEF": " ".join(carry_paths(c, t, box)),
                "ANTHROPIC_MODEL": c["model"], "CLAUDE_CODE_EFFORT_LEVEL": c["effort"],
                "DD_CODER_CAP_USD": f"{c.get('coder_cap_usd', 0.5):.2f}", "DD_CODER_TIMEOUT_S": str(c.get("coder_timeout_s", 900)),
                "DD_MAX_PARALLEL": str(c.get("max_parallel_coders", 4))})
    if t.get("budget_usd") is not None:
        env["DD_TASK_BUDGET_USD"] = f"{t['budget_usd']:.2f}"
    cmd = [str(INVOKE), c["producer_agent"], rel(brief_path), prefix + "producer", "--staged",
           "--timeout", str(c["producer_box_timeout_s"])]
    print(f"[{now()}] task {t['id']} step {t['step']}: box {box} \"{flow.nodes[box]['label']}\" is running "
          f"(log: {rel(log_path)})", flush=True)
    with log_path.open("w", encoding="utf-8") as f:
        rc, stuck = run_watched(cmd, env, f, c)

    reasons, result, arrow, packet_text = [], None, None, None
    if stuck:
        reasons.append(stuck)
    reasons += tamper_reasons(t, before)
    for row in ledger_total.rows(prefix):
        ok = ((row["agent"] == c["producer_agent"] and row["label"] == prefix + "producer") or row["agent"] in roles
              or ("-consult-" in row["label"] and box in c.get("consult_boxes", []))
              or ("-flag-" in row["label"] and row["agent"] == c.get("flag_analyst")))
        if not ok:
            reasons.append(f"run {row['label']} used {row['agent']}, which may not work in box {box}")
    # a specialist run counts if it happened in this attempt or in an earlier consecutive failed attempt of this same box
    spec_rows = [r for pf in [prefix] + earlier_attempts(t, box) for r in ledger_total.rows(pf) if r["agent"] in roles and "-consult-" not in r["label"]]
    if roles and not spec_rows:
        reasons.append("no specialist run was recorded for this box (roles allowed here: " + ", ".join(roles)
                       + "); the Producer must dispatch them and must not do their work itself")
    if rc != 0:
        reasons.append(f"the Producer run ended with exit code {rc} (log: {rel(log_path)})")
    if not result_path.exists():
        reasons.append(f"the Producer did not write {rel(result_path)}")
    else:
        try:
            result = json.loads(result_path.read_text(encoding="utf-8"))
            if not isinstance(result, dict):
                raise ValueError("not a JSON object")
        except (ValueError, json.JSONDecodeError) as e:
            reasons.append(f"{rel(result_path)} is not valid JSON: {e}")
            result = None
    if result is not None:
        status = result.get("status")
        if status != "done":
            reasons.append(f"the Producer reported status {status!r}: {result.get('summary', '')}")
        outs = flow.out(box)
        if len(outs) == 1:
            arrow = outs[0]
        else:
            want = " ".join(str(result.get("next", "")).split()).lower()
            hits = [a for a in outs if flow.arrow_name(a).lower() == want]
            if len(hits) != 1:
                reasons.append(f"the Producer's \"next\" ({result.get('next')!r}) is not one of the arrows out of {box}: "
                               + "; ".join(flow.arrow_name(a) for a in outs))
            else:
                arrow = hits[0]
        pt = [x.lower() for x in c["boxes"][box].get("pass_through_arrows", [])]
        if arrow and flow.arrow_name(arrow).lower() in pt:   # this box only routes: no specialist has to run
            reasons[:] = [r for r in reasons if not r.startswith("no specialist run was recorded")]
        if arrow and flow.nodes[arrow["dst"]]["shape"] == "diamond":
            pk = (ROOT / str(result.get("packet") or rel(packet_path))).resolve()
            if ROOT not in pk.parents or not pk.is_file() or not pk.read_text(encoding="utf-8").strip():
                reasons.append(f"no review packet for the user's decision {arrow['dst']} "
                               f"(expected at {rel(packet_path)}, inside this folder)")
            else:
                result["packet"] = rel(pk)
                packet_text = pk.read_text(encoding="utf-8")
                reasons += check_packet(flow, t, box, packet_text)
        if c["boxes"][box].get("verify_quotes") and not reasons:
            rp = (ROOT / str(result.get("critic_report") or "")).resolve()
            if ROOT not in rp.parents or not rp.is_file():
                reasons.append("the Producer did not give an existing \"critic_report\" path inside this folder")
            else:
                vr = subprocess.run([sys.executable, "-I", str(ROOT / "orchestration" / "verify_quotes.py"), str(rp)],
                                    cwd=ROOT, capture_output=True, text=True)
                if vr.returncode != 0:
                    reasons.append("the critic's quotes did not verify: " + " | ".join(
                        x for x in vr.stdout.splitlines() if x.startswith("FAIL") or "quotes verified" in x)[:600])
                verdicts = re.findall(r"Verdict:\s*(CONSISTENT|CONTRADICTIONS)", rp.read_text(encoding="utf-8"))
                want = c["boxes"][box].get("verdict_arrows", {}).get(verdicts[-1] if verdicts else "", None)
                if not verdicts:
                    reasons.append("the critic's report has no 'Verdict: CONSISTENT' or 'Verdict: CONTRADICTIONS' line")
                elif arrow and want and flow.arrow_name(arrow).lower() != want.lower():
                    reasons.append(f"the report's verdict is {verdicts[-1]} but the Producer chose \"{flow.arrow_name(arrow)}\"")
        if box == c["budget_proposed_in_box"]:
            b = result.get("budget_usd")
            if not isinstance(b, (int, float)) or isinstance(b, bool) or b <= 0:
                reasons.append(f"the Producer did not give a budget (\"budget_usd\" must be a number above 0; got {b!r})")
        outputs = result.get("outputs") or []
        if not isinstance(outputs, list):
            reasons.append("\"outputs\" must be a list of paths")
            outputs = []
        missing = [o for o in outputs if not (ROOT / str(o)).exists()]
        if missing:
            reasons.append("listed outputs that do not exist: " + ", ".join(map(str, missing)))
    if guide_before is not None:
        reasons += check_references(c, t, guide_before, guide_p.read_text(encoding="utf-8"))
        if reasons:
            guide_p.write_text(guide_before, encoding="utf-8")   # a refused change is undone
    if ph_p is not None:
        ph_after = ph_p.read_text(encoding="utf-8") if ph_p.is_file() else None
        ph_reasons = check_placeholders(c, t, ph_before, ph_after)
        if ph_reasons:
            reasons += ph_reasons
            if ph_before is None:
                ph_p.unlink(missing_ok=True)
            else:
                ph_p.write_text(ph_before, encoding="utf-8")   # a refused change is undone
    check_models(c, prefix, reasons)
    detect_flags(c, t, prefix, t["step"], box)
    resolve_flags(c, t, prefix, reasons)
    log_reasons(t, box, prefix + "producer", c["producer_agent"], reasons,
                [rel(log_path), rel(brief_path)] + ([rel(result_path)] if result_path.exists() else []), stuck)
    if result is not None:
        log_producer_reported(t, box, prefix + "producer", c["producer_agent"], result, result_path)
    if not reasons and packet_text is not None and box == c["budget_proposed_in_box"]:
        write_roster(flow, t, packet_text)
    t["engaged_next"] = []   # the engaged plan covered this box only
    t["history"].append({"step": t["step"], "box": box, "label": flow.nodes[box]["label"],
                         "outcome": "done" if not reasons else "did not finish",
                         "summary": (result or {}).get("summary") if not reasons else "; ".join(reasons),
                         "outputs": (result or {}).get("outputs") if isinstance((result or {}).get("outputs"), list) else [],
                         "arrow": f"\"{flow.arrow_name(arrow)}\" to {arrow['dst']}" if (arrow and not reasons) else None,
                         "cost_usd": round(ledger_total.total(prefix), 4)})
    if reasons:
        return False, reasons, None
    t["send_back"] = None
    return True, result, arrow


# ---------------------------------------------------------------- the failure log (written by the program only)
def flog(t, kind, summary, **kw):
    """Add one entry to the task's failure log. Never raises: a logging problem must not stop the pipeline."""
    try:
        return failure_log.append(t["id"], kind, summary, **kw)
    except Exception as e:   # noqa: BLE001
        print(f"[{now()}] could not write the failure log: {e}", flush=True)
        return None


def failure_text(t):
    j, _ = failure_log.paths(t["id"])
    return j.read_text(encoding="utf-8") if j.is_file() else ""


def snapshot(t):
    """What an agent must not change while a box runs: pipeline_state/ (except the logs the program itself appends to),
    and the failure log (it may only grow)."""
    return hash_tree(STATE_DIR), failure_text(t)


def tamper_reasons(t, before):
    reasons = []
    h0, f0 = before
    h1 = hash_tree(STATE_DIR)
    changed = sorted(k for k in set(h0) | set(h1) if h0.get(k) != h1.get(k))
    if changed:
        reasons.append("files in pipeline_state/ were changed during the box (only run_pipeline.py may change them): " + ", ".join(changed))
    if not failure_text(t).startswith(f0):
        reasons.append("the failure log (pipeline_state/tasks/%s/failures.jsonl) was edited; it may only grow, and only the program writes to it" % t["id"])
    return reasons


def log_reasons(t, box, label, agent, reasons, evidence, stuck=None):
    """Copy a failed box's reasons into the failure log, one entry each."""
    for r in reasons:
        if stuck and r == stuck:
            kind = "stuck"
        elif r.startswith("files in pipeline_state/") or r.startswith("the failure log"):
            kind = "tamper"
        elif r.startswith("the Producer run ended with exit code"):
            m = re.search(r"exit code (\d+)", r)
            kind = "timeout" if m and int(m.group(1)) in (124, 137) else "exit"
        else:
            kind = "box-check-failed"
        flog(t, kind, r, label=label, box=box, agent=agent, evidence=evidence,
             action="the box was stopped and the user was asked whether to run it again or end the task")


def log_producer_reported(t, box, label, agent, result, result_path):
    """Failures the Producer reports itself (what only it can see, such as a specialist's nonsense). Copied unchanged."""
    items = (result or {}).get("failures")
    if not isinstance(items, list):
        return
    for it in items[:20]:
        if isinstance(it, str):
            it = {"summary": it}
        if not isinstance(it, dict) or not str(it.get("summary") or "").strip():
            continue
        ev = it.get("evidence") if isinstance(it.get("evidence"), list) else []
        flog(t, "producer-reported", str(it["summary"]), label=label, box=box, agent=agent, source="producer",
             evidence=[str(x) for x in ev][:10] + [rel(result_path)], action="none by the program: it cannot judge this; the failure analyst and the user can")


# ---------------------------------------------------------------- the review box: prepare, reviewers, decide
def reviewers_of(flow, box):
    return flow.cfg["boxes"][box]["reviewers"]


def expected_outputs(flow, t, sid, box):
    return {r: f"work/{t['id']}/review/{sid}/{v['output']}" for r, v in reviewers_of(flow, box).items()}


def request_example(flow, t, sid, box):
    exp = expected_outputs(flow, t, sid, box)
    return json.dumps({"reviews": [{"role": r, "brief": f"work/{t['id']}/briefs/{sid}-{v['short']}.md", "output": exp[r]}
                                   for r, v in reviewers_of(flow, box).items()]}, indent=2)


def user_words(t):
    """Everything the user has typed in this task: the request and every free-text choice."""
    return [t.get("request") or ""] + [x.get("choice") or "" for x in t.get("decisions", [])]


def copied_user_words(t, text, n=6):
    """The first run of n or more words in a row that `text` copies from the user's own words, else None."""
    norm = lambda s: re.findall(r"[a-z0-9']+", s.lower())
    body = " " + " ".join(norm(text)) + " "
    for u in user_words(t):
        w = norm(u)
        for i in range(len(w) - n + 1):
            run = " ".join(w[i:i + n])
            if " " + run + " " in body:
                return run
    return None


def check_brief(flow, t, sid, box, role, bp):
    """None if the reviewer's brief is valid, else one line saying what is wrong with it."""
    tid = t["id"]
    exp = expected_outputs(flow, t, sid, box)[role]
    prev = ((t.get("last_review") or {}).get("reports") or {}).get(role)
    briefs_dir = (ROOT / "work" / tid / "briefs").resolve()
    bpp = (ROOT / bp).resolve() if bp else None
    if not bp or briefs_dir not in bpp.parents or not bpp.name.startswith(sid + "-") or not bpp.name.endswith(".md"):
        return f'{role}: "brief" must be a .md file under work/{tid}/briefs/ whose name starts "{sid}-" (got {bp!r})'
    if not bpp.is_file() or not bpp.read_text(encoding="utf-8").strip():
        return f"{role}: the brief {bp} does not exist or is empty"
    text = bpp.read_text(encoding="utf-8")
    low = text.lower()
    miss = [w for w, ok_ in (("the task ID " + tid, tid in text), ("its output path " + exp, exp in text),
                             ("acceptance criteria (the word \"accept\")", "accept" in low), ("a stop limit (the word \"stop\")", "stop" in low)) if not ok_]
    if prev and prev not in text:
        miss.append(f"the previous round's report for this role, {prev}")
    miss += [f"the path {pth}" for pth in reviewers_of(flow, box)[role].get("brief_must_name", []) if pth not in text]
    if ph_open(flow.cfg):
        miss += [f"the path {pth} (placeholders are open, and this reviewer must be pointed to the register)"
                 for pth in reviewers_of(flow, box)[role].get("brief_must_name_if_placeholders_open", []) if pth not in text]
    if miss:
        return f"{role}: the brief {bp} does not contain: " + "; ".join(miss)
    if reviewers_of(flow, box)[role].get("withhold_user_words"):
        run = copied_user_words(t, text)
        if run:
            return (f'{role}: the brief {bp} copies the user\'s own words ("{run} ..."). This reviewer is not given the user\'s words, '
                    "because what the user wrote may be private to you and the agents they named. Describe the content to review "
                    "and the guide to score it against in your own words, leave out anything the user said is not for this reviewer, and write the brief again")
    return None


def check_request(flow, t, sid, box, req_path):
    """Returns (problems, valid_briefs). A problem in a brief or in the request file is one line each."""
    tid, rv = t["id"], reviewers_of(flow, box)
    exp = expected_outputs(flow, t, sid, box)
    problems, good = [], []
    default = [f"work/{tid}/briefs/{sid}-{v['short']}.md" for v in rv.values()]

    def usable_defaults():   # the request file itself is unusable: still say which of the expected briefs are fine
        return [bp for r, bp in zip(rv, default) if (ROOT / bp).is_file() and check_brief(flow, t, sid, box, r, bp) is None]
    if not req_path.is_file():
        return [f"the request file {rel(req_path)} does not exist"], usable_defaults()
    try:
        req = json.loads(req_path.read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"the request file {rel(req_path)} is not valid JSON: {e}"], usable_defaults()
    if not isinstance(req, dict) or not isinstance(req.get("reviews"), list):
        return ['the request must be a JSON object with a "reviews" list'], usable_defaults()
    seen = []
    for i, item in enumerate(req["reviews"]):
        if not isinstance(item, dict):
            problems.append(f'reviews[{i}] must be an object with "role", "brief" and "output"')
            continue
        role = item.get("role")
        if role not in rv:
            problems.append(f"reviews[{i}] names the role {role!r}; the roles are: {', '.join(rv)}")
            continue
        if role in seen:
            problems.append(f"the role {role} appears twice; each role once")
            continue
        seen.append(role)
        ok = True
        if item.get("output") != exp[role]:
            problems.append(f'{role}: "output" must be exactly {exp[role]} (got {item.get("output")!r})')
            ok = False
        elif (ROOT / exp[role]).exists():
            problems.append(f"{role}: {exp[role]} already exists; each round's report path must be new")
            ok = False
        bp = str(item.get("brief") or "")
        bad = check_brief(flow, t, sid, box, role, bp)
        if bad:
            problems.append(bad)
            continue
        if ok:
            good.append(bp)
    for r in rv:
        if r not in seen:
            problems.append(f"the role {r} is missing from the request")
    return problems, good


def prepare_brief(flow, t, box, sid, prefix, result_path, req_path, retry=None):
    """The Producer's brief for 'prepare' (writes the reviewers' briefs and the request file) or, with retry=(n, problems, good), for the retry."""
    c, tid = flow.cfg, t["id"]
    rv, exp = reviewers_of(flow, box), expected_outputs(flow, t, sid, box)
    cfgb = c["boxes"][box]
    data = {"task": tid, "step": t["step"], "box": box, "phase": "prepare" if not retry else f"prepare{retry[0]}", "roles": [], "label_prefix": prefix, "result": rel(result_path),
            "request": rel(req_path), "reviewers": {r: {"brief": f"work/{tid}/briefs/{sid}-{v['short']}.md", "output": exp[r]} for r, v in rv.items()},
            "arrows": [], "budget_needed": False}
    if retry:
        n, problems, good = retry
        L = [f"# Step {t['step']} of task {tid}: box {box}, your request file was rejected (attempt {n} of {c.get('max_request_retries', 2) + 1})",
             f"Written by run_pipeline.py (a program, not an agent) at {now()}. You are development-producer.", "",
             f"Only the request file `{rel(req_path)}` needs rewriting. Dispatch nobody.", ""]
        if good:
            L += ["These briefs are valid. Leave them as they are. Do not open them, and do not open the files they were made from:"] + [f"- `{b}`" for b in good] + [""]
        L += ["What is wrong:"] + [f"- {x}" for x in problems] + [""]
        if any("brief" in x and ("does not" in x or "must be a .md" in x) for x in problems):
            L += ["A brief named above is itself at fault: rewrite only that brief, then the request file.", ""]
        L += ["A valid request file looks exactly like this (the paths are the ones this round needs):", "",
              *["    " + ln for ln in request_example(flow, t, sid, box).splitlines()], "",
              f"Write it to `{rel(req_path)}`, replacing the old one.", f"Then write `{rel(result_path)}` as JSON: " +
              '{"status": "done", "summary": "<one sentence>", "outputs": [the request file path], "questions_for_user": [], "failures": []}.',
              "Then end with STATUS, OUTPUTS, ISSUES.", "", "## Step data (also read by run_pipeline.py's checks)", "```json", json.dumps(data, indent=1), "```", ""]
        return "\n".join(L)
    hist = t["history"][-1] if t["history"] else {}
    content = hist.get("outputs") or []
    last = t.get("last_review")
    L = [f"# Step {t['step']} of task {tid}: box {box} \"{flow.nodes[box]['label']}\", part 1 of 2: prepare the reviews",
         f"Written by run_pipeline.py (a program, not an agent) at {now()}. You are development-producer.", "",
         "New content has been generated. This box checks it with these reviewers. **You do not dispatch them.** Dispatching is refused in "
         "this part. You write each reviewer's brief and one request file; run_pipeline.py then runs every reviewer itself, at the same time, "
         "and brings you both reports in part 2.", "",
         "**Private instructions.** If the user's words (request.md, decisions.md) say something is only for you and certain agents, it must "
         "not appear in any other agent's brief, a reviewer's included, in your own words either. A reviewer reads its copy of its brief and the "
         "files the brief names; it may not read the user's records or the other agents' briefs. run_pipeline.py refuses a brief for a reviewer "
         "that is not given the user's words if it copies six or more of them in a row.", "",
         "## Read first",
         f"- `{rel(task_dir(t) / 'request.md')}`, `{rel(task_dir(t) / 'decisions.md')}` and `{rel(task_dir(t) / 'history.md')}`: what the user asked, what they decided, the boxes run so far.",
         f"- `{rel(failure_log.paths(tid)[1])}`: the failure log (what has gone wrong so far in this task).",
         f"- `03_DEVELOPMENT_WORKFLOW.mmd`; {cfgb['guide']}", ""]
    L += revision_lines(t)
    L += [f"## The new content (outputs of step {hist.get('step')}, box {hist.get('box')})"] + ([f"- `{x}`" for x in content] or ["- (the last box listed no files; look in its summary and in history.md)"]) + [""]
    L += ["## The reviewers"]
    for r, v in rv.items():
        L += [f"- **{r}** ({v['short']}): {v['what']}. It reads: " + ", ".join(f"`{x}`" for x in v.get("reads", [])) + ". "
              f"Its brief: `work/{tid}/briefs/{sid}-{v['short']}.md`. Its report must go to exactly `{exp[r]}`."
              + (" Its brief must also name: " + ", ".join(f"`{x}`" for x in v["brief_must_name"]) + "." if v.get("brief_must_name") else "")
              + (" While any placeholder is open it must also name: " + ", ".join(f"`{x}`" for x in v["brief_must_name_if_placeholders_open"])
                 + " (the register of assets that stand in for real ones; the reviewer matches the candidate's files against it)." if v.get("brief_must_name_if_placeholders_open") else "")]
    L += [""]
    if last:
        L += [f"## The previous review round (step {last['step']}, round {last['round']}, arrow \"{last['arrow']}\")",
              "Each reviewer's brief must list that reviewer's own previous report, so it can see what it found before and whether it was fixed:"]
        for r, pth in last["reports"].items():
            L.append(f"- {r}: `{pth}`")
        L += [f"- the assessment that followed it: `{last['assessment']}`", ""]
    L += ["## What to write",
          f"1. One brief for each reviewer, at the path above (task ID, source and version references, the files to check, the exact output path, "
          "acceptance criteria (the word \"accept\" must appear), and a stop limit (the word \"stop\" must appear). Links, not pasted text.",
          f"2. The request file `{rel(req_path)}`, exactly in this form:", "",
          *["       " + ln for ln in request_example(flow, t, sid, box).splitlines()], "",
          "run_pipeline.py checks the request file and the briefs. If anything is wrong you get one message saying exactly what, and a second chance "
          "that needs only the request file rewritten.", "",
          "## When you finish",
          f"Write `{rel(result_path)}` as JSON: " + '{"status": "done", "summary": "<120 words or fewer>", "outputs": [your brief and request paths], "questions_for_user": [], "failures": []}. '
          "\"failures\" lists anything that went wrong that only you can see, each as {\"summary\": \"...\", \"evidence\": [paths]}; empty if none.",
          "Then end with STATUS, OUTPUTS, ISSUES.", "", "## Step data (also read by run_pipeline.py's checks)", "```json", json.dumps(data, indent=1), "```", ""]
    return "\n".join(L)


def decide_brief(flow, t, box, sid, prefix, result_path, assessment_path, reports, verdicts, arrow_name_):
    c, tid = flow.cfg, t["id"]
    dst = next(flow.nodes[a["dst"]]["label"] for a in flow.out(box) if flow.arrow_name(a) == arrow_name_)
    data = {"task": tid, "step": t["step"], "box": box, "phase": "decide", "roles": [], "label_prefix": prefix, "result": rel(result_path),
            "assessment": rel(assessment_path), "reports": reports, "arrows": [], "budget_needed": False}
    L = [f"# Step {t['step']} of task {tid}: box {box} \"{flow.nodes[box]['label']}\", part 2 of 2: assess the reviews",
         f"Written by run_pipeline.py (a program, not an agent) at {now()}. You are development-producer.", "",
         "Every reviewer has finished and its report has been checked by the program (the file exists, is complete and was written this round).", "",
         "## The reports, labeled by who wrote them"] + [f"- **{r}** (verdict: {verdicts[r]}): `{p}`" for r, p in reports.items()] + [""]
    L += [f"## The decision is already made, by the program",
          f"The arrow is **\"{arrow_name_}\"** (to {dst}). {'Every reviewer passed it.' if arrow_name_ == c['boxes'][box]['verdict_arrows']['pass'] else 'At least one reviewer did not pass it.'} "
          "You cannot change it and you do not choose it. Do not add a \"next\" key.", "",
          "## What to write",
          f"`{rel(assessment_path)}`: your assessment of this round. Read both full reports first. It must:",
          "- name each report by its path;",
          "- say what each reviewer found, in your words, and where the two reports conflict or overlap;",
          "- say how this round's conflicts are to be handled (for example which reviewer's demand takes priority, and why, or how both can be met);",
          "- if the content is going back for changes: say plainly what the content team must change, in priority order. The content team receives both full reports and this assessment;",
          "- if it passes: say what carries forward (any caution a reviewer raised that is not a blocker).", "",
          "## When you finish",
          f"Write `{rel(result_path)}` as JSON: " + '{"status": "done", "summary": "<120 words or fewer>", "outputs": [the assessment path], "questions_for_user": [], "failures": []}. '
          "\"failures\" lists anything that went wrong that only you can see, each as {\"summary\": \"...\", \"evidence\": [paths]}; empty if none.",
          "Then end with STATUS, OUTPUTS, ISSUES.", "", "## Step data (also read by run_pipeline.py's checks)", "```json", json.dumps(data, indent=1), "```", ""]
    return "\n".join(L)


def producer_phase(flow, st, box, sid, phase, brief_text, result_path):
    """One Producer session (no dispatching allowed). Returns (result, reasons)."""
    c, t = flow.cfg, st["task"]
    prefix = f"{t['id']}-{sid}-"
    label = prefix + "producer-" + phase
    brief_path = task_dir(t) / "step_briefs" / f"{sid}-{box}-{phase}.md"
    log_path = task_dir(t) / "step_logs" / f"{sid}-{box}-{phase}.txt"
    for p in (result_path, log_path):
        p.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(brief_path, brief_text)
    save_state(st)
    before = snapshot(t)
    env = {k: v for k, v in os.environ.items() if not k.startswith("DD_")}
    env.update({"DD_STEP_LAUNCH": "1", "DD_ALLOWED_AGENTS": "", "DD_LABEL_PREFIX": prefix, "DD_TASK_PREFIX": t["id"] + "-", "DD_BOX": box,
                "DD_MAX_BUDGET_USD": f"{c['per_run_cap_usd']:.2f}", "DD_CONSULT_AGENTS": "", "DD_FLAG_AGENTS": "",
                "ANTHROPIC_MODEL": c["model"], "CLAUDE_CODE_EFFORT_LEVEL": c["effort"]})
    if t.get("budget_usd") is not None:
        env["DD_TASK_BUDGET_USD"] = f"{t['budget_usd']:.2f}"
    cmd = [str(INVOKE), c["producer_agent"], rel(brief_path), label, "--staged", "--timeout", str(c["producer_box_timeout_s"])]
    print(f"[{now()}] task {t['id']} step {t['step']}: box {box} ({phase}) is running (log: {rel(log_path)})", flush=True)
    with log_path.open("w", encoding="utf-8") as f:
        rc, stuck = run_watched(cmd, env, f, c)
    reasons = []
    if stuck:
        reasons.append(stuck)
    reasons += tamper_reasons(t, before)
    if rc != 0:
        reasons.append(f"the Producer run ended with exit code {rc} (log: {rel(log_path)})")
    result = None
    if not result_path.exists():
        reasons.append(f"the Producer did not write {rel(result_path)}")
    else:
        try:
            result = json.loads(result_path.read_text(encoding="utf-8"))
            if not isinstance(result, dict):
                raise ValueError("not a JSON object")
        except ValueError as e:
            reasons.append(f"{rel(result_path)} is not valid JSON: {e}")
            result = None
    if result is not None and result.get("status") != "done":
        reasons.append(f"the Producer reported status {result.get('status')!r}: {result.get('summary', '')}")
    log_reasons(t, box, label, c["producer_agent"], reasons, [rel(log_path), rel(brief_path)] + ([rel(result_path)] if result_path.exists() else []), stuck)
    if result is not None:
        log_producer_reported(t, box, label, c["producer_agent"], result, result_path)
    return result, reasons


def last_verdict(text):
    m = re.findall(r"^\W*Verdict:\W*([A-Za-z]+)", text, re.M)
    return m[-1] if m else None


def run_reviewers(flow, st, box, sid, req, only=None, attempt=1, notes=None):
    """Start every reviewer at once, as the program (not the Producer), and wait for all of them. Returns {role: (rc, log, label)}.
    only: run just these roles (a retry). attempt: 1 for the first run; later runs get a "-retryN" label and a log of their own.
    notes: {role: text} appended to that reviewer's copy of its brief (the program's reason for the retry)."""
    c, t = flow.cfg, st["task"]
    rv = reviewers_of(flow, box)
    prefix = f"{t['id']}-{sid}-"
    env = {k: v for k, v in os.environ.items() if not k.startswith("DD_")}
    env.update({"DD_ALLOWED_AGENTS": " ".join(rv), "DD_LABEL_PREFIX": prefix, "DD_TASK_PREFIX": t["id"] + "-", "DD_BOX": box,
                "DD_MAX_BUDGET_USD": f"{c['per_run_cap_usd']:.2f}", "CLAUDE_CODE_EFFORT_LEVEL": c["effort"]})
    if t.get("budget_usd") is not None:
        env["DD_TASK_BUDGET_USD"] = f"{t['budget_usd']:.2f}"
    tmo = int(c.get("reviewer_timeout_s", 1500))
    procs = {}
    print(f"[{now()}] task {t['id']} step {t['step']}: box {box}: running {', '.join(rv)} at the same time", flush=True)
    tag = "" if attempt == 1 else f"-retry{attempt - 1}"
    for item in req["reviews"]:
        role = item["role"]
        if only is not None and role not in only:
            continue
        short = rv[role]["short"]
        label = prefix + short + tag
        logp = task_dir(t) / "step_logs" / f"{sid}-{box}-{short}{tag}.txt"
        logp.parent.mkdir(parents=True, exist_ok=True)
        f = logp.open("w", encoding="utf-8")
        # The reviewer reads a copy of its brief kept outside work/<tid>/briefs/, which reviewers may not read (orchestration/allowlists.json "_deny"):
        # that folder holds the briefs for the other agents.
        cdir = ROOT / "work" / t["id"] / "review_briefs"
        cdir.mkdir(parents=True, exist_ok=True)
        cpath = cdir / pathlib.Path(item["brief"]).name
        shutil.copyfile(ROOT / item["brief"], cpath)
        if notes and notes.get(role):
            with cpath.open("a", encoding="utf-8") as bf:
                bf.write("\n\n" + notes[role] + "\n")
        cmd = [str(INVOKE), role, rel(cpath), label, "--staged", "--timeout", str(tmo)]
        procs[role] = (subprocess.Popen(cmd, cwd=ROOT, env=env, stdout=f, stderr=subprocess.STDOUT, start_new_session=True), f, logp, label)
    out = {}
    for role, (proc, f, logp, label) in procs.items():
        try:
            rc = proc.wait(timeout=tmo + 120)
        except subprocess.TimeoutExpired:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except OSError:
                pass
            rc = proc.wait()
            rc = rc if rc else 137
        f.close()
        out[role] = (rc, logp, label)
    return out


def run_review_box(flow, st, box):
    """The review box. Part 1: the Producer prepares (briefs + request file). The program checks the request, runs every
    reviewer itself at the same time, checks every report, and decides the arrow. Part 2: the Producer writes its assessment.
    Returns (True, result, arrow) or (False, reasons, None)."""
    c, t = flow.cfg, st["task"]
    tid, rv = t["id"], reviewers_of(flow, box)
    t["step"] += 1
    sid = f"s{t['step']:03d}"
    prefix = f"{tid}-{sid}-"
    wd = ROOT / "work" / tid
    rdir = wd / "review" / sid
    req_path = rdir / "request.json"
    rdir.mkdir(parents=True, exist_ok=True)
    write_task_records(t)
    save_state(st)
    reasons, result_a, result_b = [], None, None

    def finish(ok, res, arrow, extra_reasons=()):
        rs = list(reasons) + list(extra_reasons)
        check_models(c, prefix, rs)
        detect_flags(c, t, prefix, t["step"], box)
        t["history"].append({"step": t["step"], "box": box, "label": flow.nodes[box]["label"],
                             "outcome": "done" if ok and not rs else "did not finish",
                             "summary": (res or {}).get("summary") if ok and not rs else "; ".join(rs),
                             "outputs": (res or {}).get("outputs") if ok and not rs else [],
                             "arrow": f"\"{flow.arrow_name(arrow)}\" to {arrow['dst']}" if (arrow and ok and not rs) else None,
                             "cost_usd": round(ledger_total.total(prefix), 4)})
        if rs:
            return False, rs, None
        return True, res, arrow

    # ---- part 1: prepare, with the error-message retry
    n_try, retry, problems, good = 0, None, [], []
    maxtries = int(c.get("max_request_retries", 2)) + 1
    while True:
        n_try += 1
        rp = wd / "step_results" / f"{sid}-{box}-prepare{'' if n_try == 1 else n_try}.json"
        result_a, rs = producer_phase(flow, st, box, sid, "prepare" if n_try == 1 else f"prepare{n_try}",
                                      prepare_brief(flow, t, box, sid, prefix, rp, req_path, retry), rp)
        if rs:
            reasons += rs
            return finish(False, None, None)
        problems, good = check_request(flow, t, sid, box, req_path)
        if not problems:
            break
        flog(t, "invalid-request", f"attempt {n_try} of {maxtries}: the review request or a brief was not valid: " + " | ".join(problems)[:1500],
             label=f"{prefix}producer-prepare{'' if n_try == 1 else n_try}", box=box, agent=c["producer_agent"],
             evidence=[rel(req_path)] + good,
             action=("sent the Producer one error message saying what a valid request needs" if n_try < maxtries else "gave up: the box was stopped"))
        if n_try >= maxtries:
            reasons.append(f"the review request was still not valid after {maxtries} tries: " + "; ".join(problems))
            return finish(False, None, None)
        retry = (n_try + 1, problems, good)
        req_path.unlink(missing_ok=True)
    req = json.loads(req_path.read_text(encoding="utf-8"))

    # ---- the program runs the reviewers, both at once, and checks both reports
    exp = expected_outputs(flow, t, sid, box)
    before_rev = snapshot(t)
    max_qr = int(c.get("max_reviewer_retries", c.get("max_quote_retries", 2)))
    verdicts, bad_of, retry_note = {}, {}, {}
    to_run, attempt = None, 1
    while True:
        started = time.time()
        ran = run_reviewers(flow, st, box, sid, req, only=to_run, attempt=attempt,
                            notes={r: retry_note[r] for r in (to_run or []) if r in retry_note})
        for role, (rc, logp, label) in ran.items():
            v = rv[role]
            rep = ROOT / exp[role]
            ev = [rel(logp), exp[role], next(i["brief"] for i in req["reviews"] if i["role"] == role)]
            bad, hint = None, ""
            verdicts.pop(role, None)
            if rc != 0:
                bad = ("timed out" if rc in (124, 137) else f"ended with exit code {rc} (log: {rel(logp)})")
                hint = "Your last run did not finish (" + ("it timed out" if rc in (124, 137) else f"exit code {rc}") + "). Do the whole review again and write the report."
            elif not rep.is_file() or not rep.read_text(encoding="utf-8").strip():
                bad = f"did not write its report {exp[role]}"
                hint = f"Your last run did not write its report. Write it to {exp[role]}."
            elif rep.stat().st_mtime < started - 1:
                bad = f"left an old file at {exp[role]} (not written this round)"
                hint = f"Your last run left an old file at {exp[role]}. Write a new report to that path."
            else:
                verdict = last_verdict(rep.read_text(encoding="utf-8"))
                allowed = {x.lower(): ("pass" if x in v["pass"] else "fail") for x in v["pass"] + v["fail"]}
                if verdict is None or verdict.lower() not in allowed:
                    bad = f"report has no valid 'Verdict:' line (allowed: {', '.join(v['pass'] + v['fail'])})"
                    hint = f"Your report has no valid final 'Verdict:' line. Allowed words: {', '.join(v['pass'] + v['fail'])}. Write the report again to {exp[role]} ending with one."
                else:
                    verdicts[role] = (verdict, allowed[verdict.lower()])
                    if v.get("verify_quotes"):
                        vr = subprocess.run([sys.executable, "-I", str(ROOT / "orchestration" / "verify_quotes.py"), str(rep)],
                                            cwd=ROOT, capture_output=True, text=True)
                        if vr.returncode != 0:
                            lines = [x for x in vr.stdout.splitlines() if x.startswith("FAIL") or "quotes verified" in x]
                            bad = "its quotes did not verify: " + " | ".join(lines)[:600]
                            hint = (f"The program checked every quote in your report {exp[role]} against the file and line it cites. "
                                    "These did not match:\n" + "\n".join("- " + x for x in lines) +
                                    "\nOpen each cited file, find the exact text, and correct the line number or the quote. "
                                    f"Write the whole report again to the same path ({exp[role]}) with every quote checked.")
            if bad:
                bad_of[role] = (bad, label, ev, rc)
                retry_note[role] = ("## Sent back by the program: your last run failed\n" + hint +
                                    "\nDo not change a finding or your verdict because of this note; only fix what is named.")
            else:
                bad_of.pop(role, None)
                retry_note.pop(role, None)
        # any failed reviewer is sent back, up to the limit, except one the budget guard refused (exit code 6: a retry would be refused too)
        again = [r for r, x in bad_of.items() if x[3] != 6]
        for r in again:
            flog(t, "reviewer-failed", f"reviewer {r} {bad_of[r][0]}", label=bad_of[r][1], box=box, agent=r, evidence=bad_of[r][2],
                 action=(f"sent the reviewer back (retry {attempt} of {max_qr})" if attempt <= max_qr
                         else "gave up: the box was stopped and the user was asked whether to run the box again"))
        if not again or attempt > max_qr:
            break
        to_run, attempt = again, attempt + 1
    rrs = []
    for role, (bad, label, ev, rc) in bad_of.items():
        rrs.append(f"reviewer {role} {bad}" + (f" (after {attempt - 1} automatic retries)" if attempt > 1 and rc != 6 else ""))
        if rc == 6:
            flog(t, "reviewer-failed", f"reviewer {role} {bad}", label=label, box=box, agent=role, evidence=ev,
                 action="the box was stopped (the budget guard refused the run, so no retry); the user was asked whether to run the box again")
    tam = tamper_reasons(t, before_rev)
    log_reasons(t, box, prefix + "reviewers", "", tam, [])
    rrs += tam
    if rrs:
        reasons += rrs
        return finish(False, None, None)

    # ---- the hard gate, decided by the program
    allpass = all(k == "pass" for _, k in verdicts.values())
    arrow_label = c["boxes"][box]["verdict_arrows"]["pass" if allpass else "fail"]
    arrow = next(a for a in flow.out(box) if flow.arrow_name(a).lower() == arrow_label.lower())
    reports = {r: exp[r] for r in rv}
    assess = rdir / "assessment.md"
    rpb = wd / "step_results" / f"{sid}-{box}-decide.json"
    result_b, rs = producer_phase(flow, st, box, sid, "decide",
                                  decide_brief(flow, t, box, sid, prefix, rpb, assess, reports, {r: v[0] for r, v in verdicts.items()}, arrow_label), rpb)
    if rs:
        reasons += rs
        return finish(False, None, None)
    if not assess.is_file() or not assess.read_text(encoding="utf-8").strip():
        reasons.append(f"the Producer did not write its assessment {rel(assess)}")
    else:
        at = assess.read_text(encoding="utf-8")
        miss = [p for p in reports.values() if p not in at]
        if miss:
            reasons.append(f"the assessment does not name every report it must assess (missing: {', '.join(miss)})")
    if reasons:
        log_reasons(t, box, prefix + "producer-decide", c["producer_agent"], reasons, [rel(assess), rel(rpb)])
        return finish(False, None, None)
    t["review_rounds"] = t.get("review_rounds", 0) + 1
    t["last_review"] = {"step": sid, "round": t["review_rounds"], "reports": reports, "assessment": rel(assess), "arrow": arrow_label,
                        "verdicts": {r: v[0] for r, v in verdicts.items()}}
    res = {"status": "done", "summary": result_b.get("summary", ""), "outputs": list(reports.values()) + [rel(assess)],
           "questions_for_user": result_b.get("questions_for_user") or [], "review_reports": reports, "assessment": rel(assess)}
    return finish(True, res, arrow)


# ---------------------------------------------------------------- the failure analyst (before every report to the user)
def maybe_analyze(flow, st):
    """Just before the crew reports to the user: if the failure log has entries the analyst has not covered, run it (Haiku, max
    effort, started by this program) and put its report with the message. With no new failures, skip it and say so."""
    c, t, p = flow.cfg, st["task"], st["pending"]

    def note(x):   # under the question: the decision the user must make is the first thing they read
        p["message"] = p["message"].rstrip("\n") + "\n\n" + x
    fa = c.get("failure_analyst")
    if not fa or not t or not p:
        return
    tid = t["id"]
    n = failure_log.count(tid)
    an = t.setdefault("analysis", {"last_count": 0, "attempts": 0, "reports": []})
    if n <= an["last_count"]:
        note("Failure analyst: skipped (no new failures since the last report to you).")
        return
    if os.environ.get("DD_ANALYZE_INLINE"):   # the tests: run it here, as it always did
        analyze_core(flow, st, note, n, an, fa, tid)
        return
    mk = analysis_marker(tid)
    if mk is not None:   # an analyst is still working on an earlier batch: no second one at the same time
        note(f"Failure analyst: still working on entries #{mk['first']} to #{mk['last']}. Failures logged since then (up to #{n}) go to the next analysis.")
        return
    ANALYZE_SPAWN.append(True)   # main() starts it, as its own process, right after this message is out
    note(f"Failure analyst: working on the new failure-log entries #{an['last_count'] + 1} to #{n} while you read this. Its report will be under the question in your "
         f"next message, and in work/{tid}/analysis/ when it is done. The question above does not wait for it.")


def analyze_core(flow, st, note, n, an, fa, tid, detached=False):
    """Run the failure analyst on the entries it has not covered (blocking) and hand the result text to `note`."""
    c, t = flow.cfg, st["task"]
    att = an["attempts"] = an["attempts"] + 1
    first, last_ = an["last_count"] + 1, n
    high = fa.get("high_count", 25)
    prefix = f"{tid}-analysis{att:02d}-"
    label = prefix + "failure-analyst"
    ad = ROOT / "work" / tid / "analysis"
    ad.mkdir(parents=True, exist_ok=True)
    brief = ad / f"brief_{att:02d}.md"
    report = ad / f"failure_report_{att:02d}.md"
    j, md = failure_log.paths(tid)
    L = [f"# Failure analysis {att:02d} for task {tid}",
         f"Written by run_pipeline.py (a program, not an agent) at {now()}. You are {fa['role']}; your role file says what to do.", "",
         "## Read first",
         f"- `{rel(md)}`: the task's failure log, readable. The same entries are in `{rel(j)}`.",
         f"- New entries to analyse: **#{first} to #{last_}** ({last_ - first + 1} entries). Earlier entries (#1 to #{an['last_count']}) were covered by earlier reports; read them only for context and say so if you do.",
         "- Every evidence path an entry lists: open it. A missing or unreadable file goes under `## Gaps`.",
         *([f"- Your earlier reports: " + ", ".join(f"`{x}`" for x in an["reports"])] if an["reports"] else []), "",
         *([f"- **{last_ - first + 1} new failures since the last report, which is at or above {high}. That is unusually high.** Say so in the report, in `## Summary`, "
            "and say what that volume suggests (for example one failure repeating, or a loop that is not converging)."] if last_ - first + 1 >= high else []), "",
         "## Write",
         f"`{rel(report)}`, in the format your role file gives. Write nothing else, anywhere. Never write in `pipeline_state/`.",
         "Add one line near the top: `Covers entries #%d to #%d.`" % (first, last_), "",
         "Then end with STATUS, OUTPUTS, ISSUES.", ""]
    write_atomic(brief, "\n".join(L))
    log_path = task_dir(t) / "step_logs" / f"analysis-{att:02d}.txt"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    before = snapshot(t)
    env = {k: v for k, v in os.environ.items() if not k.startswith("DD_")}
    env.update({"DD_ALLOWED_AGENTS": fa["role"], "DD_LABEL_PREFIX": prefix, "DD_TASK_PREFIX": tid + "-", "DD_BOX": "analysis",
                "DD_MAX_BUDGET_USD": f"{fa.get('cap_usd', 1.0):.2f}", "CLAUDE_CODE_EFFORT_LEVEL": fa.get("effort", "max")})
    if t.get("budget_usd") is not None:
        env["DD_TASK_BUDGET_USD"] = f"{t['budget_usd']:.2f}"
    tmo = int(fa.get("timeout_s", 900))
    cmd = [str(INVOKE), fa["role"], rel(brief), label, "--staged", "--timeout", str(tmo)]
    print(f"[{now()}] task {tid}: failure analyst is running on entries #{first} to #{last_} (log: {rel(log_path)})", flush=True)
    with log_path.open("w", encoding="utf-8") as f:
        try:
            rc = subprocess.run(cmd, cwd=ROOT, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=tmo + 120).returncode
        except subprocess.TimeoutExpired:
            rc = 137
    reasons = []
    if rc != 0:
        reasons.append(("timed out" if rc in (124, 137) else f"ended with exit code {rc}") + f" (log: {rel(log_path)})")
    elif not report.is_file() or not report.read_text(encoding="utf-8").strip():
        reasons.append(f"it did not write its report {rel(report)}")
    check_models(c, prefix, reasons)
    if detached:   # the pipeline runs (and changes pipeline_state/) while this works: only the failure log's growth-only rule can be checked
        if not failure_text(t).startswith(before[1]):
            reasons.append("the failure log was edited; it may only grow, and only the program writes to it")
    else:
        reasons += tamper_reasons(t, before)
    if reasons:
        flog(t, "analysis-failed", "the failure analyst did not finish: " + "; ".join(reasons), label=label, box="analysis", agent=fa["role"],
             evidence=[rel(log_path), rel(brief)], action="reported to the user without an analysis; it will try again at the next report")
        note(f"Failure analyst: it was due (new failures #{first} to #{last_}) but did not finish: " + "; ".join(reasons)
             + f". The failures are in {rel(md)}.")
        return
    an["last_count"] = last_
    an["reports"].append(rel(report))
    text = report.read_text(encoding="utf-8")
    m = re.search(r"^## Summary\n(.*?)(?=^## |\Z)", text, re.S | re.M)   # the user reads the summary; the whole report is in the file
    brief_text = (m.group(1).strip() if m else text[:1500].strip())
    note(f"Failure analyst report on failure-log entries #{first} to #{last_}. Summary:\n{brief_text}\n"
         f"Full report: {rel(report)}")


ANALYSIS_DIR = lambda tid: ROOT / "work" / tid / "analysis"


def pid_alive(pid):
    try:
        os.kill(int(pid), 0)
        return True
    except (ProcessLookupError, ValueError, TypeError):
        return False
    except PermissionError:
        return True


def analysis_marker(tid, d=None):
    """The running marker of a detached analyst (the failure analyst's folder by default, the Systems Analyst's with d) that is alive, or None."""
    f = (d or ANALYSIS_DIR(tid)) / "running.json"
    if not f.is_file():
        return None
    try:
        mk = json.loads(f.read_text(encoding="utf-8"))
    except ValueError:
        return None
    return mk if pid_alive(mk.get("pid")) else None


def start_detached(flag, pf, log):
    """Start `run_pipeline.py <flag> <job file>` as its own process (new session, no stdin): it outlives this run and holds no lock."""
    with log.open("w", encoding="utf-8") as lf:
        return subprocess.Popen([sys.executable, str(ROOT / "run_pipeline.py"), flag, str(pf)], cwd=ROOT, stdin=subprocess.DEVNULL,
                                stdout=lf, stderr=subprocess.STDOUT, start_new_session=True, env=os.environ.copy())


def spawn_analyst(flow, st):
    """Start the failure analyst as its own process: it does not hold the pipeline's lock and never touches state.json.
    Its result goes to work/<task>/analysis/result_NN.json, and the next run puts it under the question."""
    t = st["task"]; tid = t["id"]; an = t["analysis"]
    n = failure_log.count(tid)
    att = an["attempts"] = an["attempts"] + 1
    d = ANALYSIS_DIR(tid); d.mkdir(parents=True, exist_ok=True)
    params = {"task": tid, "n": n, "att": att, "last_count": an["last_count"], "reports": list(an["reports"])}
    pf = d / f"job_{att:02d}.json"
    write_atomic(pf, json.dumps(params))
    pr = start_detached("--analyze-worker", pf, d / f"worker_{att:02d}.log")
    if not (d / f"result_{att:02d}.json").exists():   # a very fast worker may already be done
        write_atomic(d / "running.json", json.dumps({"pid": pr.pid, "att": att, "first": an["last_count"] + 1, "last": n, "started": now()}))


def analyst_worker(pf):
    """Runs in the detached process: read-only on state.json, no lock. Writes result_NN.json when done, then removes the running marker."""
    params = json.loads(pathlib.Path(pf).read_text(encoding="utf-8"))
    flow = Flow(); st = load_state(); t = st["task"]; tid = params["task"]
    if not t or t["id"] != tid:
        return 0
    fa = flow.cfg["failure_analyst"]
    an = {"last_count": params["last_count"], "attempts": params["att"] - 1, "reports": list(params["reports"])}
    notes = []
    analyze_core(flow, st, notes.append, params["n"], an, fa, tid, detached=True)
    ok = an["last_count"] == params["n"]
    d = ANALYSIS_DIR(tid)
    write_atomic(d / f"result_{params['att']:02d}.json", json.dumps({"att": params["att"], "ok": ok, "last_count": an["last_count"],
                 "report": an["reports"][-1] if ok else None, "note": "\n\n".join(notes)}))
    try:
        (d / "running.json").unlink()
    except FileNotFoundError:
        pass
    return 0


def ingest_analysis(st):
    """At the start of a run: take in what a detached failure analyst finished (or the news that it died), so its note goes under the next question."""
    t = st.get("task")
    if not t or not t.get("analysis"):
        return
    tid, an = t["id"], t["analysis"]
    d = ANALYSIS_DIR(tid)
    if not d.is_dir():
        return
    def add_note(x):
        an["pending_note"] = (an["pending_note"] + "\n\n" if an.get("pending_note") else "") + x
    for rf in sorted(d.glob("result_*.json")):
        try:
            r = json.loads(rf.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if r.get("ok"):
            an["last_count"] = max(an["last_count"], r["last_count"])
            if r.get("report") and r["report"] not in an["reports"]:
                an["reports"].append(r["report"])
        an["attempts"] = max(an["attempts"], r.get("att", 0))
        if r.get("note"):
            add_note(r["note"])
        rf.rename(rf.with_suffix(".ingested"))
        (d / "running.json").unlink(missing_ok=True)
    mf = d / "running.json"
    if mf.is_file() and analysis_marker(tid) is None and not list(d.glob("result_*.json")):   # the process is gone and left no result
        try:
            mk = json.loads(mf.read_text(encoding="utf-8"))
        except ValueError:
            mk = {}
        flog(t, "analysis-failed", "the failure analyst process ended without writing a result", box="analysis",
             evidence=[x for x in [f"work/{tid}/analysis/worker_{mk.get('att', 0):02d}.log"] if (ROOT / x).is_file()],
             action="reported to the user without an analysis; it will try again at the next report")
        add_note(f"Failure analyst: it was due (new failures #{mk.get('first', '?')} to #{mk.get('last', '?')}) but its process ended without a result. It will try again at the next report.")
        mf.unlink()


WATCH_SPAWN = []   # job files of Systems Analyst watches due: main() starts each as its own process right after the message is out
ANALYST_DIR = lambda tid: ROOT / "work" / tid / "analyst"


def maybe_watch(flow, st):
    """Before every message that asks the user for a choice: the Development Systems Analyst (not the Producer) is due on the work so far. It watches how the
    crew and the arrangement of agents are working and writes its thoughts as a .md file. It does NOT hold the message back: the message is written with a note
    that says where the file will appear, main() starts the analyst as its own detached process once the message is out (no lock, no state.json), and the
    next run puts its summary and the path under the next question. One Systems Analyst at a time. Its cost counts toward the task budget.
    With DD_ANALYZE_INLINE (the tests) it runs here and the thoughts are in this message, as it always did."""
    c, t, p = flow.cfg, st["task"], st["pending"]
    sa = c.get("systems_analyst")
    if not sa or not sa.get("enabled", True) or os.environ.get("DD_WATCH") == "0" or not t or not p or p.get("kind") == "opening":
        return

    def note(x):
        p["message"] = p["message"].rstrip("\n") + "\n\n" + x
    tid = t["id"]
    if t.get("budget_usd") is not None and spent(t) >= t["budget_usd"]:
        note("Systems Analyst: not run for this choice, because the task is at its approved budget and the program refuses new runs.")
        return
    inline = bool(os.environ.get("DD_ANALYZE_INLINE"))
    ad = ANALYST_DIR(tid)
    if not inline:
        mk = analysis_marker(tid, ad)
        if mk is not None:   # an earlier watch is still working: no second Systems Analyst at the same time
            note(f"Systems Analyst: still working on its thoughts for an earlier choice (they will appear at {mk.get('file', '?')}). It is not started again for this choice; "
                 "the next one after it finishes.")
            return
    n = t["analyst_runs"] = t.get("analyst_runs", 0) + 1
    prefix = f"{tid}-watch{n:02d}-"
    label = prefix + "systems-analyst"
    ad.mkdir(parents=True, exist_ok=True)
    # Every thoughts file is a new file in a folder that resets never move, named with the time, the task and the watch number, so no name is ever
    # reused and no earlier record is overwritten or archived away.
    rec = ROOT / "analyst_thoughts"
    rec.mkdir(parents=True, exist_ok=True)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    report, k = rec / f"{stamp}_{tid}_watch{n:02d}.md", 1
    while report.exists():
        k += 1
        report = rec / f"{stamp}_{tid}_watch{n:02d}_{k}.md"
    brief = ad / f"brief_{n:02d}.md"
    j, md = failure_log.paths(tid)
    earlier = [x for x in (t.get("analyst_files") or []) if (ROOT / x).is_file()]
    shown = ("The program shows its summary and this path to the user under the question in their next message" if not inline else "The program shows it to the user with their choice")
    L = [f"# Systems Analyst watch {n:02d} for task {tid}",
         f"Task ID: {tid}. Written by run_pipeline.py (a program) at {now()} for {sa['role']}. This brief is logistics only, because your role file requires a brief with a task ID, "
         "inputs, an output path and a stop limit. It is not an instruction about what to think, say, ask or leave out: your role file and your own judgment decide that, "
         "and where anything here differs from your role file, your role file wins.", "",
         "## Inputs (records you may read)",
         f"- The question the user is about to be asked (verbatim, below), the task's ledger rows (`agent_design/tests/run_ledger.csv`, labels starting `{tid}-`), "
         f"`{rel(md)}` (the failure log), `pipeline_state/tasks/{tid}/` (history, decisions, request), `work/{tid}/` (packets, briefs, roster, reports, assets), "
         "and the program's cost tool `orchestration/estimate_cost.py`.",
         *([f"- Your earlier files: " + ", ".join(f"`{x}`" for x in earlier)] if earlier else []), "",
         "## Available to read at your discretion",
         "Read them (Read, Grep, Glob) if and when you think they help; nothing here is required reading.",
         f"- `{rel(md)}` and `{rel(j)}`: the task's failure log, the same entries readable and as JSON lines (each entry has its evidence paths).",
         f"- `work/{tid}/analysis/` (`failure_report_NN.md`): the failure analyst's reports on those entries, when it has written any.",
         f"- `pipeline_state/tasks/{tid}/step_logs/`: the output of each step the program ran (the failure analyst's and your own logs are here too).",
         "- `agent_design/tests/logs/`: the run logs, one JSON file per agent run (label and time in the name).",
         "- `agent_design/tests/run_ledger.csv`: the run ledger, one row per run with model and cost.", "",
         "## Output path",
         f"`{rel(report)}`. {shown}. The Producer does not read it. The program writes nothing else for you and does not allow writes in `pipeline_state/`.", "",
         f"## Stop limit\nOne run: at most {sa.get('timeout_s', 900)} seconds and {sa.get('cap_usd', 0.6):.2f} USD.", "",
         "## The question the user is about to be asked (verbatim)", "```", p["message"][:6000], "```", ""]
    write_atomic(brief, "\n".join(L))
    job = {"task": tid, "n": n, "prefix": prefix, "label": label, "report": rel(report), "brief": rel(brief),
           "log": rel(task_dir(t) / "step_logs" / f"watch-{n:02d}.txt")}
    if inline:
        _, text = watch_core(flow, st, job, detached=False)
        note(text)
        return
    pf = ad / f"job_{n:02d}.json"
    write_atomic(pf, json.dumps(job))
    WATCH_SPAWN.append(pf)   # main() starts it, as its own process, right after this message is out
    note(f"Systems Analyst: working on this choice's thoughts while you read this. The file will appear at {job['report']} when it is done; "
         f"its summary and that path will be under the question in your next message. The question above does not wait for it.")


def watch_core(flow, st, job, detached):
    """Run the Systems Analyst (blocking, in whatever process this is). Returns (thoughts file or None, the note for the user).
    Detached: the pipeline keeps running (and changing pipeline_state/), so only the failure log's growth-only rule can be checked and the caller
    does not touch `st`; otherwise the full tamper check applies and `analyst_files` is kept here."""
    c, t = flow.cfg, st["task"]
    sa = c["systems_analyst"]
    tid, n, prefix, label = job["task"], job["n"], job["prefix"], job["label"]
    report, brief, log_path = ROOT / job["report"], ROOT / job["brief"], ROOT / job["log"]
    log_path.parent.mkdir(parents=True, exist_ok=True)
    before = snapshot(t)
    env = {k: v for k, v in os.environ.items() if not k.startswith("DD_")}
    env.update({"DD_ALLOWED_AGENTS": sa["role"], "DD_LABEL_PREFIX": prefix, "DD_TASK_PREFIX": tid + "-", "DD_BOX": "watch",
                "DD_MAX_BUDGET_USD": f"{sa.get('cap_usd', 0.6):.2f}", "CLAUDE_CODE_EFFORT_LEVEL": sa.get("effort", "medium")})
    if t.get("budget_usd") is not None:
        env["DD_TASK_BUDGET_USD"] = f"{t['budget_usd']:.2f}"
    tmo = int(sa.get("timeout_s", 900))
    cmd = [str(INVOKE), sa["role"], rel(brief), label, "--staged", "--timeout", str(tmo)]
    print(f"[{now()}] task {tid}: the Systems Analyst is watching the work (log: {rel(log_path)})", flush=True)
    with log_path.open("w", encoding="utf-8") as f:
        try:
            rc = subprocess.run(cmd, cwd=ROOT, env=env, stdout=f, stderr=subprocess.STDOUT, timeout=tmo + 120).returncode
        except subprocess.TimeoutExpired:
            rc = 137
    reasons = []
    if rc != 0:
        reasons.append(("timed out" if rc in (124, 137) else f"ended with exit code {rc}") + f" (log: {rel(log_path)})")
    elif not report.is_file() or not report.read_text(encoding="utf-8").strip():
        reasons.append(f"it did not write {rel(report)}")
    check_models(c, prefix, reasons)
    if detached:
        if not failure_text(t).startswith(before[1]):
            reasons.append("the failure log was edited; it may only grow, and only the program writes to it")
    else:
        reasons += tamper_reasons(t, before)
    if reasons:
        reasons = [plain_reason(r) for r in reasons]
        flog(t, "watch-failed", "the Systems Analyst did not finish: " + "; ".join(reasons), label=label, box="watch", agent=sa["role"],
             evidence=[rel(log_path), rel(brief)], action="the user was asked without its thoughts")
        return None, "Systems Analyst: it did not finish this time (its thoughts were due at " + rel(report) + "): " + "; ".join(reasons)
    if not detached:
        t.setdefault("analyst_files", []).append(rel(report))
    text = report.read_text(encoding="utf-8")
    m = re.search(r"^## Summary\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    return rel(report), f"Systems Analyst's thoughts (a .md file): {rel(report)}\nSummary:\n{(m.group(1).strip() if m else text[:1500].strip())}"


def watch_worker(pf):
    """Runs in the detached process: read-only on state.json, no lock. Writes result_NN.json when done, then removes the running marker."""
    job = json.loads(pathlib.Path(pf).read_text(encoding="utf-8"))
    flow = Flow(); st = load_state(); t = st["task"]; tid = job["task"]
    d = ANALYST_DIR(tid)
    if not t or t["id"] != tid:
        (d / "running.json").unlink(missing_ok=True)
        return 0
    try:
        file, text = watch_core(flow, st, job, detached=True)
    except Exception as e:   # never leave the marker behind with no result
        file, text = None, f"Systems Analyst: it did not finish this time (the watch process failed: {type(e).__name__}: {e})"
    write_atomic(d / f"result_{job['n']:02d}.json", json.dumps({"n": job["n"], "ok": file is not None, "file": file, "note": text}))
    (d / "running.json").unlink(missing_ok=True)
    return 0


def spawn_watch(pf):
    """Start a due Systems Analyst as its own process (after the message is out)."""
    job = json.loads(pf.read_text(encoding="utf-8"))
    d = pf.parent
    pr = start_detached("--watch-worker", pf, d / f"worker_{job['n']:02d}.log")
    if not (d / f"result_{job['n']:02d}.json").exists():   # a very fast worker may already be done
        write_atomic(d / "running.json", json.dumps({"pid": pr.pid, "n": job["n"], "file": job["report"], "started": now()}))
    print(f"[{now()}] task {job['task']}: the Systems Analyst now works on its own, after your message; its thoughts file will appear at {job['report']} "
          f"(its summary comes under the question in the next message)", flush=True)


def ingest_watch(st):
    """At the start of a run: take in what a detached Systems Analyst finished (or the news that it died). Its note goes under the next question."""
    t = st.get("task")
    if not t:
        return
    tid = t["id"]
    d = ANALYST_DIR(tid)
    if not d.is_dir():
        return

    def add_note(x):
        t["watch_pending_note"] = (t["watch_pending_note"] + "\n\n" if t.get("watch_pending_note") else "") + x
    for rf in sorted(d.glob("result_*.json")):
        try:
            r = json.loads(rf.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if r.get("ok") and r.get("file") and r["file"] not in (t.get("analyst_files") or []):
            t.setdefault("analyst_files", []).append(r["file"])
        if r.get("note"):
            add_note(r["note"])
        rf.rename(rf.with_suffix(".ingested"))
        (d / "running.json").unlink(missing_ok=True)
    mf = d / "running.json"
    if mf.is_file() and analysis_marker(tid, d) is None and not list(d.glob("result_*.json")):   # the process is gone and left no result
        try:
            mk = json.loads(mf.read_text(encoding="utf-8"))
        except ValueError:
            mk = {}
        flog(t, "watch-failed", "the Systems Analyst process ended without writing a result", box="watch",
             evidence=[x for x in [f"work/{tid}/analyst/worker_{mk.get('n', 0):02d}.log"] if (ROOT / x).is_file()],
             action="the user was asked without its thoughts")
        add_note(f"Systems Analyst: it did not finish this time (its thoughts were due at {mk.get('file', '?')}, but its process ended without a result).")
        mf.unlink()


# ---------------------------------------------------------------- questions for the user
def spent(t):
    return ledger_total.total(t["id"] + "-")


def norm(s):
    return " ".join(re.sub(r"[^a-z0-9]+", " ", s.lower()).split())


def opening(flow, st, note=""):
    q = flow.cfg["opening_question"]
    return {"kind": "opening", "question": q, "options": [], "message": (note + "\n\n" if note else "") + q}


REVISE = "Revise"


def has_revise(options):
    """True if one of the choices already is a revise choice (its first word is 'revise': the diagram's own "Revise recommendation" and "Revise")."""
    return any(norm(o["text"]).split()[:1] == ["revise"] for o in options)


def with_revise(options, dst):
    """Every question that hands the user a brief to approve must offer Revise. If a revise arrow of the diagram is already among the choices it is used
    as it is (it sends the work back to the Producer or the designer with the user's words); otherwise the program's own Revise is added just before
    'End this task here': the Producer drafts a new brief from the user's exact words and the same question comes back with it. Nothing runs meanwhile."""
    if has_revise(options):
        return options
    i = next((k for k, o in enumerate(options) if o["dst"] is None and o["text"] == END_TASK), len(options))
    return options[:i] + [{"text": REVISE, "dst": dst, "revise": True}] + options[i:]


REVISE_HELP = ("(write your changes after it, in your own words, for example `engage revise tell the Asset Curator ...`: "
               "the Producer drafts a new brief that includes your words as they are and asks you again; nothing runs until you approve it)")


def option_line(o):
    if o["dst"] is None:
        return f"- {o['text']} (not an arrow in the diagram: ends this task)"
    if o.get("revise"):
        return f"- {o['text']} {REVISE_HELP}"
    return f"- {o['text']}"


def gate(flow, st, diamond, last_result):
    t = st["task"]
    node = flow.nodes[diamond]
    options = [{"text": flow.arrow_name(a), "dst": a["dst"]} for a in flow.out(diamond)]
    options.append({"text": END_TASK, "dst": None})
    options = with_revise(options, diamond)
    ba = flow.cfg["budget_approved_by"]
    L = [f"Producer: Decision needed (task {t['id']}, after step {t['step']}): \"{node['label']}\"", ""]
    if last_result:
        if last_result.get("summary"):
            L += [f"What the last box did: {last_result['summary']}", ""]
        qs = last_result.get("questions_for_user") or []
        if qs:
            L += ["Open questions the Producer has for you:"] + [f"- {q}" for q in qs] + [""]
    if diamond == ba["diamond"] and t.get("proposed_budget_usd") is not None:
        L.append(f"Proposed budget for this task: {t['proposed_budget_usd']:.2f} USD. "
                 f"Choosing \"{ba['arrow']}\" approves it. Spent so far: {spent(t):.2f} USD.")
    elif t.get("budget_usd") is not None:
        L.append(f"Spent so far: {spent(t):.2f} USD of the approved {t['budget_usd']:.2f} USD.")
    fl = t.get("flags") or []
    if fl:
        n_open = sum(1 for f in fl if f["status"] == "open")
        L.append(f"High-cost flags in this task: {n_open} open, {len(fl) - n_open} assessed" +
                 ("".join(f"; open: {f['label']} ({f['cost_usd']:.2f} USD)" for f in fl if f["status"] == "open")) + ".")
    L += ["", "Reply with the exact words of your choice (any capitals). You can add notes.", ""]
    for o in options:
        L.append(option_line(o))
    pk = (last_result or {}).get("packet")
    if pk and (ROOT / pk).is_file():   # the decision and its reason come first; the full packet is the detail underneath
        text = (ROOT / pk).read_text(encoding="utf-8")
        L += ["", f"The Producer's full review packet is below and in {pk}.", "", "----- review packet -----", text[:PACKET_SHOWN_CHARS]]
        if len(text) > PACKET_SHOWN_CHARS:
            L.append(f"[... the packet continues; open {pk} for the rest]")
        L += ["----- end of review packet -----"]
    return {"kind": "gate", "diamond": diamond, "question": node["label"], "options": options,
            "message": "\n".join(L), "last_result": last_result}


ROSTER_REASON = re.compile(r"^(the starting-brief packet has no 'Roster' section|the roster )")


def roster_reasons(reasons):
    """The reasons that mean the Producer did not contact every agent as its role rules require."""
    return [r for r in reasons if ROSTER_REASON.match(r)]


def send_back_lines(flow, t, box):
    """The section of the Producer's brief after the program refused its roster: what failed, who was already contacted, who is still to be."""
    sb = t.get("send_back")
    if not sb or sb.get("box") != box:
        return []
    c = flow.cfg
    consulted = sorted({r["agent"] for r in ledger_total.rows(t["id"] + "-") if "-consult-" in r["label"]})
    still = [role for role in other_roles(c) if role not in consulted
             and any((f"benches {role_display(role)} " in r) or (f"says {role_display(role)} was CONSULTED" in r) for r in sb["reasons"])]
    L = ["", f"## Your last attempt was sent back (attempt {sb['attempt']} of {c.get('roster_send_back_max', 3)}). This is not optional.",
         "run_pipeline.py checked your packet against the run ledger and refused it. Your role rules require you to contact every agent: task it, or consult it "
         "(read-only) before you bench it. You may not skip this, and you may not claim a consultation that the ledger does not show. Why it was refused:"]
    L += [f"- {r}" for r in sb["reasons"]]
    L.append("Already consulted in this task (the ledger shows a run; do NOT consult these again): "
             + (", ".join(role_display(x) for x in consulted) if consulted else "none yet"))
    if still:
        L.append("Still to contact now (consult each of these exactly once, read-only, as described under 'This box'): " + ", ".join(role_display(x) for x in still))
    L += ["Then rewrite the packet and the result so that every agent has a roster line and every CONSULTED or BENCHED claim matches a recorded consultation.", ""]
    return L


def plain_reason(r):
    """A failure reason as a person reads it: a run refused by the program's own guard says why in words, not as an exit code."""
    m = re.search(r"ended with exit code 6 \(log: ([^)]+)\)", r)
    if m and (ROOT / m.group(1)).is_file():
        first = (ROOT / m.group(1)).read_text(encoding="utf-8", errors="replace").strip().splitlines()[:1]
        if first and first[0].startswith("pipeline guard: refused:"):
            why = first[0].split("refused:", 1)[1].strip()
            return r.replace(m.group(0), f"was refused by the program's own guard before it started: {why} (log: {m.group(1)})")
    return r


def blocked(flow, st, box, reasons):
    t = st["task"]
    options = with_revise([{"text": "Run this box again", "dst": box}, {"text": END_TASK, "dst": None}], box)
    L = [f"Producer: Step {t['step']} of task {t['id']} (box {box}, \"{flow.nodes[box]['label']}\") did not finish.", "",
         "Why:"] + [f"- {plain_reason(r)}" for r in reasons] + ([f"(This box was already sent back to the Producer automatically {t['auto_retries'][box]} times for the same reason.)"]
                                                    if (t.get("auto_retries") or {}).get(box) else []) + ["",
         "Reply with the exact words of your choice (neither choice is an arrow in the diagram):", "",
         ] + [option_line(o) for o in options]
    return {"kind": "blocked", "box": box, "question": f"Box {box} did not finish", "options": options, "message": "\n".join(L)}


def budget_reached(flow, st, box):
    t = st["task"]
    options = [{"text": "Raise the budget", "dst": box}, {"text": END_TASK, "dst": None}]   # no Revise here: no brief is handed over, and the spent budget forbids any Producer run
    L = [f"Producer: Task {t['id']} has spent {spent(t):.2f} USD of its approved {t['budget_usd']:.2f} USD budget, "
         f"so nothing more will run. The next box would be {box} \"{flow.nodes[box]['label']}\".", "",
         "Reply with the exact words of your choice (neither choice is an arrow in the diagram):", "",
         "- Raise the budget (write the new total in USD too, for example \"Raise the budget to 25\")",
         f"- {END_TASK}"]
    return {"kind": "budget", "box": box, "question": "The task's budget is spent", "options": options, "message": "\n".join(L)}


def cap_question(flow, st, box, cap, res):
    t = st["task"]
    options = with_revise([{"text": flow.arrow_name(a), "dst": a["dst"]} for a in flow.out(box)] + [{"text": END_TASK, "dst": None}], box)
    L = [f"Producer: The loop \"{cap['arrow']}\" out of box {box} (\"{flow.nodes[box]['label']}\") has already run "
         f"{cap['max']} times in task {t['id']}, which is its limit, and the Producer wants to send it round again.", "",
         f"What the last box did: {res.get('summary', '(no summary)')}"]
    if res.get("critic_report"):
        L.append(f"Critic report: {res['critic_report']}")
    for r, pth in (res.get("review_reports") or {}).items():
        L.append(f"Report from {r}: {pth}")
    if res.get("assessment"):
        L.append(f"Producer's assessment: {res['assessment']}")
    L += ["", "Reply with the exact words of your choice (the arrows are from the diagram):", ""]
    for o in options:
        L.append(option_line(o))
    return {"kind": "cap", "box": box, "question": f"Loop limit reached at {box}", "options": options, "message": "\n".join(L)}


def record(t, pending, reply, choice):
    t["decisions"].append({"time": now(), "after_step": t["step"], "question": pending["question"],
                           "options": [o["text"] for o in pending["options"]], "choice": choice, "reply": reply})


def end_task(st, how):
    t = st["task"]
    t["status"] = how
    t["ended"] = now()
    write_task_records(t)
    st["past_tasks"].append({"id": t["id"], "status": how, "ended": t["ended"]})


STOP_WORDS = {"the", "and", "this", "that", "with", "for", "please", "now", "just", "then"}


def match_choice(options, spec, kind=""):
    """Pick one of a question's choices from what follows 'engage'. A number picks by position. At a budget question a number
    anywhere ('budget 5') picks the raise, and 'end'/'stop'/'cancel' picks the end. Otherwise the exact words of one choice work, or
    every word typed must begin a word of exactly one choice (so 'approve' picks 'Approved brief'). Anything else picks nothing."""
    n = norm(spec)
    if not n:
        return None
    rev = [o for o in options if norm(o["text"]).split()[:1] == ["revise"]]
    if len(rev) == 1 and re.match(r"revis\w*\b", n):   # "engage revise <the user's own words>": the words after it are the user's, not part of the choice
        return rev[0]
    if kind == "budget":
        if re.search(r"\b(end|stop|cancel)\b", n):
            return next((o for o in options if o["dst"] is None), None)
        return next((o for o in options if o["dst"] is not None), None) if re.search(r"\d", n) else None
    if n.isdigit():
        i = int(n) - 1
        return options[i] if 0 <= i < len(options) else None
    low = f" {n} "
    found = [o for o in options if f" {norm(o['text'])} " in low]
    found = [o for o in found if not any(o is not q and f" {norm(o['text'])} " in f" {norm(q['text'])} " for q in found)]
    if len(found) == 1:
        return found[0]
    if found:
        return None
    words = [w for w in n.split() if w not in STOP_WORDS and (len(w) >= 3 or w.isdigit())]
    if not words:
        return None
    hits = [o for o in options if all(any(ow.startswith(w) for ow in norm(o["text"]).split()) for w in words)]
    return hits[0] if len(hits) == 1 else None


def next_option_line(flow, o, kind):
    if o["dst"] is None:
        return f"{o['text']}: ends the task; nothing more runs."
    if kind == "budget":
        return f"{o['text']}: raises the task budget to the number you give (reply `engage budget <USD>`), then box {o['dst']} runs."
    node = flow.nodes.get(o["dst"])
    if node is None:
        return o["text"]
    if node["shape"] == "diamond":
        return f"{o['text']}: goes on to your decision {o['dst']} \"{node['label']}\"."
    roles = flow.cfg["boxes"][o["dst"]]["roles"]
    who = ("agents allowed: " + ", ".join(roles)) if roles else "the Producer's own work, no other agents"
    return (f"{o['text']}: runs box {o['dst']} \"{node['label']}\" ({who}; each agent run capped at "
            f"{flow.cfg['per_run_cap_usd']:.2f} USD).")


def next_text(flow, st):
    """NEXT.md starts as an exact copy of the message the user was just shown (pipeline_state/message_for_user.md). The user's edits,
    made in conversation with the chat session, change this copy; what it says when they reply `engage` is what the Producer is handed."""
    return (st["pending"]["message"].rstrip("\n") + ph_note()).rstrip("\n") + "\n"


def write_next(flow, st):
    """Rewrite NEXT.md when a new question is waiting (the old one is kept under pipeline_state/next_history/)."""
    p, t = st["pending"], st["task"]
    if p is None:
        return
    nid = "|".join([t["id"] if t else "-", str(t["step"] if t else 0), p["kind"], str(p.get("diamond") or p.get("box") or "")])
    if st.get("next_id") == nid and NEXT_FILE.is_file():
        return
    if NEXT_FILE.is_file():
        write_atomic(STATE_DIR / "next_history" / f"{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%S%fZ}.md",
                     NEXT_FILE.read_text(encoding="utf-8"))
    write_atomic(NEXT_FILE, next_text(flow, st))
    st["next_id"] = nid


def freeze_next(st):
    """The user engaged: keep NEXT.md exactly as it is now, record its fingerprint, and let the next brief carry it."""
    t = st["task"]
    if not NEXT_FILE.is_file():
        return ""
    text = NEXT_FILE.read_text(encoding="utf-8")
    d = task_dir(t) / "next_engaged"
    f = d / f"s{t['step']:03d}-{len(list(d.glob('*.md'))) + 1:02d}-NEXT.md"   # one file per engage: a later engage never overwrites an earlier one
    write_atomic(f, text)
    t.setdefault("engaged_next", [])
    t["engaged_next"] = [x for x in t["engaged_next"] if x != rel(f)] + [rel(f)]   # every engage since the last box counts, oldest first
    return f" [engaged; NEXT sha256 {hashlib.sha256(text.encode('utf-8')).hexdigest()[:12]}]"


NOTE_RE = re.compile(r"^\s*(?:engage\b[\s:,.-]*)?(tell|ask)\s+(?:the\s+)?producer\b[\s:,.-]*(.*)$", re.I | re.S)


MAX_ASK_ACTIONS = 3   # what one "tell/ask producer" may start at most: a few one-off questions to named agents


def resolve_agent(c, name):
    """The agent the Producer named in a request, as one of the agents that can be asked (the ones it works with); None if the name fits none, or fits several."""
    def norm_name(x):
        x = re.sub(r"[^a-z0-9]+", " ", str(x or "").lower()).strip()
        x = re.sub(r"^(the )?(development )?", "", x)
        return re.sub(r" agent$", "", x).strip()
    key = norm_name(name)
    if not key:
        return None
    roles = {r: {norm_name(r), norm_name(role_display(r))} for r in other_roles(c)}
    hit = [r for r, names in roles.items() if key in names]
    if not hit:   # a part of a name ("the curator"): only if exactly one agent has all of those words
        words = set(key.split())
        hit = [r for r, names in roles.items() if any(words <= set(n.split()) for n in names)]
    return hit[0] if len(hit) == 1 else None


def ask_producer(flow, st, p, kind, text):
    """The user talked to the Producer while a question of theirs is waiting. One short Producer run responds at once. It may request actions through the
    "actions" list of its result; the program validates them (run_asks). Returns (reply, actions, reasons)."""
    t = st["task"]
    c = flow.cfg
    box = p.get("diamond") or p.get("box") or "P0"
    sid = f"s{t['step']:03d}"
    rdir = ROOT / "work" / t["id"] / "step_results"
    n = len(list(rdir.glob(f"{sid}-ask*.json"))) + 1
    rp = rdir / f"{sid}-ask{n}.json"
    roster = "; ".join(f"{role_display(r)} (`{r}`)" for r in other_roles(c))
    brief = "\n".join([
        f"# Task {t['id']}: the user is talking to you ({kind})",
        f"Written by run_pipeline.py (a program, not an agent) at {now()}. You are development-producer.", "",
        "The user was shown a question (below) and, instead of choosing, said something to you. Respond to it NOW, in this run: this is not for later and it is not "
        "a revision of the plan (revising is what the user's `engage revise` is for). This is not a box of the workflow: do not do any other work, do not dispatch "
        "anyone yourself, do not change any file except the result file below, and make no decision for the user. Nothing the user said counts as `engage`.", "",
        "## The user's words, exactly", "```", text.strip()[:3000], "```", "",
        "## Data", "```json", json.dumps({"task": t["id"], "box": box, "phase": f"ask{n}", "kind": kind, "result": rel(rp), "question": text.strip()[:3000]}), "```", "",
        "## Read",
        f"- `{rel(task_dir(t) / 'request.md')}` and `{rel(task_dir(t) / 'decisions.md')}`: the user's own words so far.",
        f"- `{rel(task_dir(t) / 'history.md')}`, and the latest packet under `work/{t['id']}/packets/` if there is one.",
        "- Your role file and `03_DEVELOPMENT_WORKFLOW.mmd` if you need them.", "",
        "## The question the user is looking at",
        "```", p["base"][:6000].rstrip(), "```", "",
        "## How to respond",
        "Plain language, for a person: the answer first, then the reason, in about 150 words or fewer. If you do not know, say so and say what you would check. "
        "If the words are a caveat or instruction rather than a question, say plainly what you will do about it, and do it only if it is one of the actions below. "
        "Do not state spend so far.", "",
        "## Actions you may request",
        "Only the program starts agents, never you. If the user's words name an agent they want asked something (for example `ask the curator why it refused`: the "
        "Asset Curator is to be asked why it refused), do not guess its answer and do not just record it: request it in the `actions` list of your result, and the program "
        f"will check it and ask that agent (one short, read-only run) and show its answer to the user word for word. At most {MAX_ASK_ACTIONS} actions. "
        "The only action there is: ask a named agent a question. Each action is `{\"agent\": \"<the agent's name>\", \"question\": \"<what to ask it, in the user's own words where "
        "they gave the question>\"}`. If the words name no agent to ask, leave `actions` empty. You cannot request work, box runs, choices, file changes or plan changes this way. "
        f"Agents that can be asked: {roster}.", "",
        f"Write `{rel(rp)}` as JSON: " + '{"status": "done", "summary": "<one sentence>", "answer": "<your reply to the user>", "actions": [], "outputs": [], "questions_for_user": [], "failures": []}. '
        "Never write in `pipeline_state/`."])
    result, reasons = producer_phase(flow, st, box, sid, f"ask{n}", brief, rp)
    ans = str((result or {}).get("answer") or "").strip()
    acts = (result or {}).get("actions")
    if not reasons and not ans:
        reasons.append(f"the Producer did not put an \"answer\" in {rel(rp)}")
    return ans, (acts if acts is not None else []), reasons


def agent_ask_brief(flow, t, role, words, question, n, sid):
    rows = [r for r in ledger_total.rows(t["id"] + "-") if r["agent"] == role and r.get("log")]
    earlier = [f"- `{r['label']}`: log `{r['log']}`, brief `{r.get('brief')}`" for r in rows[-8:]]
    return "\n".join([
        f"# Task {t['id']}: the user asks you a question",
        f"Written by run_pipeline.py (a program) at {now()}. You are {role} ({role_display(role)}). This is a question, not a job: write no files.", "",
        "The user (through the Producer, and checked by the program) asked you the question below. Answer it yourself, from what you can read. Do not guess for someone else.", "",
        "## The question", "```", question.strip()[:3000], "```", "",
        "## The user's own words that led to it", "```", words.strip()[:3000], "```", "",
        "## What you can read",
        f"- `{rel(task_dir(t) / 'request.md')}`, `{rel(task_dir(t) / 'decisions.md')}`, `{rel(task_dir(t) / 'history.md')}`: the task so far.",
        f"- `work/{t['id']}/`: the task's briefs, packets and outputs. `{rel(task_dir(t) / 'failures.md')}`: the failure log.",
        "- `agent_design/tests/logs/` and `agent_design/tests/run_ledger.csv`: the logs and ledger of every run.",
        "- Your own earlier runs in this task (what you did and why) :" if earlier else "- You have no earlier run recorded in this task.", *earlier, "",
        "## How to answer",
        "Plain words, the answer first and then the reason, in about 200 words or fewer. If you cannot read what you need, or you do not know, say so. Never invent.", ""])


def ask_agent(flow, st, box, sid, n, role, question, words):
    """One bounded, read-only run of one named agent, started by this program with the guards of orchestration/invoke_agent.sh
    (the consultation cap, haiku, Read/Glob/Grep, the task budget, the ledger). One retry after a run that failed; none after a refusal.
    Returns (answer, reason): the agent's own words, or why there are none."""
    c, t = flow.cfg, st["task"]
    short = role_short(role)
    prefix = f"{t['id']}-{sid}-"
    bp = ROOT / "work" / t["id"] / "briefs" / f"{sid}-askagent{n}-{short}.md"
    bp.parent.mkdir(parents=True, exist_ok=True)
    write_atomic(bp, agent_ask_brief(flow, t, role, words, question, n, sid))
    env = {k: v for k, v in os.environ.items() if not k.startswith("DD_")}
    env.update({"DD_ALLOWED_AGENTS": "", "DD_ASK_AGENTS": role, "DD_LABEL_PREFIX": prefix, "DD_TASK_PREFIX": t["id"] + "-", "DD_BOX": box,
                "DD_CONSULT_BUDGET_USD": f"{c.get('consult_cap_usd', 0.3):.2f}", "CLAUDE_CODE_EFFORT_LEVEL": c["effort"]})
    if t.get("budget_usd") is not None:
        env["DD_TASK_BUDGET_USD"] = f"{t['budget_usd']:.2f}"
    tmo = int(c.get("ask_agent_timeout_s", 600))
    reason = ""
    for attempt in (1, 2):
        tag = "" if attempt == 1 else "-retry1"
        label = f"{prefix}askagent-{n}-{short}{tag}"
        logp = task_dir(t) / "step_logs" / f"{sid}-ask{n}-{short}{tag}.txt"
        logp.parent.mkdir(parents=True, exist_ok=True)
        save_state(st)
        before = snapshot(t)
        cmd = [str(INVOKE), role, rel(bp), label, "--staged", "--timeout", str(tmo)]
        print(f"[{now()}] task {t['id']} step {t['step']}: the user's question to {role} is running (log: {rel(logp)})", flush=True)
        with logp.open("w", encoding="utf-8") as f:
            rc, stuck = run_watched(cmd, env, f, c)
        rs = []
        if stuck:
            rs.append(stuck)
        rs += tamper_reasons(t, before)
        ans = ""
        rows = [r for r in ledger_total.rows(label) if r["label"] == label]
        if rc != 0:
            rs.append(plain_reason(f"the run ended with exit code {rc} (log: {rel(logp)})"))
        elif not rows:
            rs.append(f"no ledger row was recorded for {label}")
        else:
            try:
                d = json.loads((ROOT / rows[-1]["log"]).read_text(encoding="utf-8"))
                ans = str(d.get("result") or "").strip() if not d.get("is_error") else ""
                if not ans:
                    rs.append(f"it gave no answer (log: {rows[-1]['log']})")
            except (OSError, ValueError, KeyError):
                rs.append("its log could not be read")
            check_models(c, label, rs)
        if not rs:
            return ans, ""
        evidence = [rel(logp), rel(bp)] + ([rows[-1]["log"]] if rows and rows[-1].get("log") else [])
        reason = "; ".join(rs)
        flog(t, "ask-agent-failed", f"the user's question to {role} failed" + (" (after one retry)" if attempt == 2 else "") + ": " + reason,
             label=label, box=box, agent=role, evidence=evidence,
             action=("tried once more" if attempt == 1 and rc not in (2, 3, 4, 5, 6) and not stuck and not any(x.startswith(("files in pipeline_state", "the failure log")) for x in rs)
                     else "none; the user was told and the question is still waiting"))
        if rc in (2, 3, 4, 5, 6) or stuck or any(x.startswith(("files in pipeline_state", "the failure log")) or "is set to" in x for x in rs):
            break   # a refusal, a stuck run, tampering or the wrong model does not get better by running it again
    return "", reason


def run_asks(flow, st, p, box, sid, actions, words):
    """Validate the actions the Producer requested and carry out the ones that are allowed. Returns one (agent label, question, answer, problem) per action."""
    c, t = flow.cfg, st["task"]
    out = []
    if not isinstance(actions, list):
        actions = []
        out.append(("", "", "", "the Producer's \"actions\" was not a list, so nothing was asked of anyone"))
    n0 = len(list((ROOT / "work" / t["id"] / "briefs").glob(f"{sid}-askagent*"))) if (ROOT / "work" / t["id"] / "briefs").is_dir() else 0
    for i, a in enumerate(actions):
        if i >= MAX_ASK_ACTIONS:
            out.append(("", "", "", f"only {MAX_ASK_ACTIONS} questions to agents can be started by one message; the rest were not asked"))
            break
        if not isinstance(a, dict):
            out.append(("", "", "", "one requested action was not an {\"agent\", \"question\"} object; it was not carried out"))
            continue
        named = str(a.get("agent") or "").strip()
        q = str(a.get("question") or "").strip()
        role = resolve_agent(c, named)
        if role is None:
            known = ", ".join(role_display(r) for r in other_roles(c))
            msg = f"there is no agent called {named!r} that can be asked. The agents that can be asked are: {known}"
            flog(t, "invalid-request", f"the Producer requested a question to an agent that does not exist or cannot be asked ({named!r}); nothing was run",
                 box=box, evidence=[rel(ROOT / "work" / t["id"] / "step_results")], action="nothing was run; the user was told and the question is still waiting")
            out.append((named or "(no agent named)", q, "", msg))
            continue
        if not q:
            kind = "task" if a.get("task") else "question"
            msg = ("the request was for work (a task), not a question; from here an agent can only be asked a question, so it was not carried out"
                   if kind == "task" else "the request had no question in it, so nothing was asked")
            flog(t, "invalid-request", f"the Producer's request for {role} was not a question ({msg}); nothing was run", box=box, agent=role,
                 action="nothing was run; the user was told and the question is still waiting")
            out.append((role_display(role), str(a.get("task") or ""), "", msg))
            continue
        ans, why = ask_agent(flow, st, box, sid, n0 + i + 1, role, q, words)
        out.append((role_display(role), q, ans, why))
    return out


def handle_note(flow, st, p, kind, text):
    """'tell producer ...' / 'ask producer ...': the user says something to the Producer without choosing. The Producer responds NOW; anything it requests
    (asking a named agent a question) the program validates and carries out. Nothing moves, no choice is made, and the words do not change the plan or any later brief."""
    t = st["task"]
    text = text.strip()
    if not text:
        p["message"] = f"Producer: Nothing was sent. After '{kind} producer' write what you want to say.\n\n" + p["base"]
        return
    reply, acts, reasons = ask_producer(flow, st, p, kind, text)
    sid = f"s{t['step']:03d}"
    box = p.get("diamond") or p.get("box") or "P0"
    parts, asked = [], []
    if reasons:
        parts.append("Producer: I could not respond to that: " + "; ".join(plain_reason(r) for r in reasons) + ". Nothing was asked of anyone.")
    else:
        parts.append("Producer's reply:\n\n" + reply)
        for who, q, ans, why in run_asks(flow, st, p, box, sid, acts, text):
            if why:
                parts.append((f"{who} could not be asked" + (f" (\"{q}\")" if q else "") + f": {why}.") if who else f"Not carried out: {why}.")
            else:
                parts.append(f"{who} was asked: \"{q}\"\n{who}'s answer, word for word:\n\n" + "\n".join("> " + x for x in ans.splitlines()))
            asked.append({"agent": who, "question": q, "answer": ans, "problem": why})
    p["message"] = "\n\n".join(parts) + "\n\n----- your question is still waiting; nothing was chosen; nothing you said counts as engage -----\n\n" + p["base"]
    t.setdefault("producer_talk", []).append({"time": now(), "kind": kind, "words": text, "producer_reply": reply, "producer_problems": reasons, "asked": asked})
    write_task_records(t)


def revise_words(reply):
    """The user's own words after 'engage' and the word 'revise' (or a choice number), exactly as typed."""
    m = re.match(r"^\s*engage\b[\s:,.-]*(.*)$", reply, re.I | re.S)
    body = m.group(1) if m else reply
    m = re.match(r"^\s*(?:\d+|revis\w*)\b[\s:,.-]*(.*)$", body, re.S | re.I)
    if m:
        body = m.group(1)
    elif not m:
        m2 = re.search(r"\brevis\w*\b[\s:,.-]*(.*)$", body, re.S | re.I)   # the older way: the choice's words anywhere in the reply
        body = m2.group(1) if m2 else body
    return body.strip()


def revise_target(flow, p):
    """What the revised brief is a brief for, in words (given to the Producer, and shown to the user)."""
    k = p["kind"]
    if k == "blocked":
        b = p["box"]
        return f"the re-run of box {b} \"{flow.nodes[b]['label']}\", which did not finish (the reasons are in the question below)"
    if k == "cap":
        b = p["box"]
        return f"the next run of box {b} \"{flow.nodes[b]['label']}\" and of whatever the user then sends the work to (the loop limit was reached)"
    d = p.get("diamond")
    return (f"the work that follows the decision \"{flow.nodes[d]['label']}\": whichever box the user's choice sends the work to next" if d in flow.nodes
            else "the next action")


def revision_lines(t):
    """The revised brief the user approved (by choosing to run) for the box that runs next, carried into that box's brief."""
    f = t.get("revised_brief")
    if not f or not (ROOT / f).is_file():
        return []
    return ["", "## The revised brief the user approved for this run",
            "The user asked for a revision, the Producer drafted this brief from the user's own words, and the user then approved it by choosing to run. Follow it. "
            "Its section of directive changes is the user's own words, word for word, and binds you like the engaged plan; if a change cannot be followed, say so in "
            "questions_for_user instead of ignoring it.", "", f"### `{f}`", "```markdown", (ROOT / f).read_text(encoding="utf-8")[:6000].rstrip(), "```", ""]


def revise_brief(flow, t, p, words, target, n, rp, prev):
    """The Producer's brief for drafting a revised brief. It writes the draft into its result; the program adds the user's words itself, unchanged."""
    box = p.get("diamond") or p.get("box") or "P0"
    sid = f"s{t['step']:03d}"
    eng = [x for x in (t.get("engaged_next") or []) if (ROOT / x).is_file()]
    L = [f"# Task {t['id']}: the user asked you to revise ({sid}, revision {n})",
         f"Written by run_pipeline.py (a program, not an agent) at {now()}. You are development-producer.", "",
         "The user was handed the question below and chose **Revise**: they want a NEW brief, written by you with their changes in it, that comes back to them for approval. "
         f"Nothing runs until they approve it. The brief is for {target}.", "",
         "This is not a box of the workflow: do not do any other work, do not dispatch anyone, change no file except the result file below, and make no decision for the user.", "",
         "## The user's words, exactly", "```", words[:3000], "```", "",
         "These are directive changes. Put every one of them into the new brief, as the user said it. Do not rewrite them into something else, soften them, drop any, "
         "or add changes of your own. (The program also prints the user's words word for word at the top of the brief itself.) If a change cannot be followed, or conflicts "
         "with a rule of the workflow or of an agent's role, keep the words anyway and say so in `questions_for_user`.", "",
         "## Data", "```json", json.dumps({"task": t["id"], "box": box, "phase": f"revise{n}", "kind": p["kind"], "result": rel(rp), "question": words[:3000]}), "```", "",
         "## Read",
         f"- `{rel(task_dir(t) / 'request.md')}` and `{rel(task_dir(t) / 'decisions.md')}`: the user's own words so far (the last entry is this revision).",
         f"- `{rel(task_dir(t) / 'history.md')}`, and the latest packet under `work/{t['id']}/packets/` if there is one.",
         "- Your role file and `03_DEVELOPMENT_WORKFLOW.mmd` if you need them.", "",
         "## The question the user is looking at", "```", p["base"][:6000].rstrip(), "```", ""]
    if prev and (ROOT / prev).is_file():
        L += ["## The brief you drafted last time (the user asked to revise it again: keep what they did not change)", "```markdown",
              (ROOT / prev).read_text(encoding="utf-8")[:6000].rstrip(), "```", ""]
    for x in eng[-1:]:
        L += [f"## The user's NEXT file, frozen when they engaged (`{x}`)", "```markdown", (ROOT / x).read_text(encoding="utf-8")[:6000].rstrip(), "```", ""]
    L += ["## What to write",
          "A brief the way you would write one for this work: the goal, the inputs, the exact outputs and where they go, the agents allowed and what each is to do, the "
          "acceptance criteria and the stop limit, with the user's directive changes worked in. Plain language, for a person who must approve it.", "",
          f"Write `{rel(rp)}` as JSON: " + '{"status": "done", "summary": "<one sentence>", "brief": "<the new brief, as Markdown>", "outputs": [], "questions_for_user": [], "failures": []}. '
          "Never write in `pipeline_state/`."]
    return "\n".join(L)


def handle_revise(flow, st, p, reply, engaged):
    """The user chose Revise: the Producer drafts a new brief from their exact words (the same Producer-only run as 'tell producer', which then does not
    change the plan), the program adds the words word for word, and the SAME question comes back with the new brief. Nothing runs and nothing is approved."""
    t = st["task"]
    words = revise_words(reply)
    p.setdefault("orig_base", p["base"])
    if not words:
        p["message"] = ("Producer: Nothing was revised and nothing ran. After 'engage revise' write what you want changed, in your own words "
                        "(for example 'engage revise tell the Asset Curator ...').\n\n" + p["base"])
        t["decisions"].append({"time": now(), "after_step": t["step"], "question": p["question"] + " (revise without words)",
                               "options": [o["text"] for o in p["options"]], "choice": None, "reply": reply.rstrip("\n")})
        return
    freeze = freeze_next(st) if engaged else ""
    record(t, p, reply.rstrip("\n"), REVISE + freeze)
    sid = f"s{t['step']:03d}"
    box = p.get("diamond") or p.get("box") or "P0"
    rdir = ROOT / "work" / t["id"] / "step_results"
    n = len(list(rdir.glob(f"{sid}-revise*.json"))) + 1 if rdir.is_dir() else 1
    rp = rdir / f"{sid}-revise{n}.json"
    target = revise_target(flow, p)
    result, reasons = producer_phase(flow, st, box, sid, f"revise{n}", revise_brief(flow, t, p, words, target, n, rp, t.get("revised_brief")), rp)
    draft = str((result or {}).get("brief") or "").strip()
    if not reasons and not draft:
        reasons.append(f"the Producer did not put a \"brief\" in {rel(rp)}")
    if reasons:
        p["message"] = ("Producer: I could not draft a revised brief: " + "; ".join(plain_reason(r) for r in reasons)
                        + ". Nothing ran, nothing was approved, and your question is still waiting.\n\n" + p["base"])
        write_task_records(t)
        return
    out = ROOT / "work" / t["id"] / "revised_briefs" / f"{sid}-{box}-r{n}.md"
    text = "\n".join([f"# Revised brief for {target} (task {t['id']}, revision {n})",
                      f"Drafted by the Producer at {now()} from the user's words. The user has not approved it: it only counts when they choose to run.", "",
                      "## The user's directive changes, word for word (copied by run_pipeline.py from the user's reply, not by the Producer)", "",
                      "> " + words.replace("\n", "\n> "), "", "## The Producer's brief", "", draft, ""])
    write_atomic(out, text)
    t["revised_brief"] = rel(out)
    t.setdefault("revisions", []).append({"time": now(), "step": t["step"], "box": box, "kind": p["kind"], "file": rel(out), "words": words})
    qs = [str(x) for x in ((result or {}).get("questions_for_user") or [])]
    section = ["", "----- the revised brief (drafted by the Producer from your words; nothing has run yet) -----", text.rstrip("\n")]
    if qs:
        section += ["", "Open questions the Producer has about it:"] + [f"- {x}" for x in qs]
    section += ["----- end of the revised brief -----"]
    p["base"] = p["orig_base"] + "\n" + "\n".join(section)
    p["message"] = ("Producer: I drafted a revised brief from your words. Nothing has run. To approve it, choose to run (the first choice below, or one of the "
                    "arrows); to change it again, reply `engage revise` with more words; or end the task.\n\n" + p["base"])
    write_task_records(t)


def handle_reply(flow, st, reply):
    p = st["pending"]
    if p["kind"] == "opening":
        if not reply.strip():
            st["pending"] = opening(flow, st, "Producer: I did not get an answer.")
            return
        st["task_count"] += 1
        t = {"id": f"T{st['task_count']:03d}", "request": reply.rstrip("\n"), "started": now(), "status": "open",
             "position": flow.cfg["start_box"], "step": 0, "budget_usd": None, "proposed_budget_usd": None,
             "decisions": [], "history": []}
        st["task"] = t
        record(t, p, reply.rstrip("\n"), None)
        st["pending"] = None
        return
    t = st["task"]
    p.setdefault("base", p["message"])
    note_m = NOTE_RE.match(reply)
    if note_m:   # "tell producer ..." / "ask producer ...": talk to the Producer without choosing; the question stays waiting
        handle_note(flow, st, p, note_m.group(1).lower(), note_m.group(2))
        return
    engaged = re.match(r"^\s*engage\b[\s:,.-]*(.*)$", reply, re.I | re.S)
    if engaged:   # "engage <number or words>": the user authorizes this action with NEXT.md as it stands now
        opt = match_choice(p["options"], engaged.group(1), p["kind"])
        hint = ("Producer: Nothing was started. After 'engage' I need a number or enough of the words of exactly one of the choices below "
                "(for example 'engage 1').\n\n")
    else:         # the older way still works: the exact words of exactly one choice, anywhere in the reply
        low = f" {norm(reply)} "
        found = [o for o in p["options"] if f" {norm(o['text'])} " in low]
        found = [o for o in found if not any(o is not q and f" {norm(o['text'])} " in f" {norm(q['text'])} " for q in found)]
        opt = found[0] if len(found) == 1 else None
        hint = ("Producer: Nothing was started. To authorize this action, reply 'engage' and a number or the words of one choice below. "
                "To change the plan first, ask the chat session to edit NEXT.md.\n\n")
    if opt is None:   # no choice named, or two different choices named: nothing is picked
        p["message"] = hint + p["base"]
        t["decisions"].append({"time": now(), "after_step": t["step"], "question": p["question"] + " (reply not understood)",
                               "options": [o["text"] for o in p["options"]], "choice": None, "reply": reply.rstrip("\n")})
        return
    if opt.get("revise"):   # the program's own Revise: a new brief, written by the Producer from the user's words, comes back for approval
        handle_revise(flow, st, p, reply, bool(engaged))
        return
    found = [opt]
    engage_note = lambda: freeze_next(st) if engaged else ""   # noqa: E731
    if p["kind"] == "budget" and opt["dst"] is not None:
        nums = re.findall(r"\d+(?:\.\d+)?", reply)
        if not nums or float(nums[0]) <= spent(t):
            p["message"] = ("Producer: To raise the budget, write the new total in USD too, above the "
                            f"{spent(t):.2f} USD already spent (for example \"Raise the budget to 25\").\n\n" + p["base"])
            return
        record(t, p, reply.rstrip("\n"), f"{opt['text']} to {float(nums[0]):.2f} USD" + engage_note())
        t["budget_usd"] = float(nums[0])
        st["pending"] = None
        return
    record(t, p, reply.rstrip("\n"), opt["text"] + engage_note())
    st["pending"] = None
    if p["kind"] == "blocked":
        (t.get("auto_retries") or {}).pop(p["box"], None)   # the user chose to run it again: a fresh allowance of automatic send-backs
    if opt["dst"] is None:
        end_task(st, "ended by the user")
        return
    if p["kind"] in ("gate", "cap"):
        frm = p.get("diamond") or p["box"]
        ba = flow.cfg["budget_approved_by"]
        if p["kind"] == "gate" and p["diamond"] == ba["diamond"] and opt["text"].lower() == ba["arrow"].lower():
            t["budget_usd"] = t.get("proposed_budget_usd")
        # A choice the user makes at a diamond (even a send-back such as "Revise recommendation") is a decision, not a failure: it is recorded
        # in decisions.md and is not written to the failure log, so the failure analyst does not run on it.
        if p["kind"] == "cap":   # the user chose: the loop cap starts counting again from here
            t.setdefault("loop_counts", {})[f"{frm}|{opt['text']}"] = 0
        move(flow, st, frm, opt["dst"])
    # "blocked": run the box again; "budget" handled above. Position is unchanged.


def move(flow, st, frm, dst):
    t = st["task"]
    if dst == flow.cfg["start_box"] and frm in flow.cfg["ask_opening_question_when_arriving_from"]:
        end_task(st, f"completed (arrow from {frm} to {dst}: a new goal starts a new task)")
        return
    t["position"] = dst


def c_failure_arrows(flow):
    return flow.cfg.get("failure_arrows", [])


def advance(flow, st):
    """Run boxes until a question for the user is pending."""
    while st["pending"] is None:
        t = st["task"]
        if t is None or t["status"] != "open":
            note = f"(Task {t['id']} is {t['status']}.)" if t else ""
            st["pending"] = opening(flow, st, note)
            break
        pos = t["position"]
        if flow.nodes[pos]["shape"] == "diamond":
            st["pending"] = gate(flow, st, pos, t.get("last_result"))
            break
        if t.get("budget_usd") is not None and spent(t) >= t["budget_usd"]:
            flog(t, "budget", f"the task's approved budget of {t['budget_usd']:.2f} USD is spent ({spent(t):.2f} USD); the next box ({pos}) did not run",
                 box=pos, step=t["step"], evidence=["agent_design/tests/run_ledger.csv"], action="the user was asked whether to raise the budget")
            st["pending"] = budget_reached(flow, st, pos)
            break
        ok, res, arrow = run_box(flow, st, pos)
        if ok:
            t.pop("revised_brief", None)   # the approved revised brief covered this box
        if not ok:
            n = t.setdefault("auto_retries", {}).get(pos, 0)
            if pos == flow.cfg["budget_proposed_in_box"] and roster_reasons(res) and n < flow.cfg.get("roster_send_back_max", 3):
                # the Producer did not contact every agent: send it back, without asking the user, up to the limit
                t["auto_retries"][pos] = n + 1
                t["send_back"] = {"box": pos, "attempt": n + 1, "reasons": res}
                t["history"][-1]["outcome"] = f"sent back automatically (attempt {n + 1} of {flow.cfg.get('roster_send_back_max', 3)})"
                save_state(st)
                continue
            flog(t, "blocked", f"box {pos} did not finish: " + "; ".join(res)[:1500], box=pos, step=t["step"],
                 evidence=[rel(task_dir(t) / "history.md")], action="the user was asked whether to run the box again or end the task")
            st["pending"] = blocked(flow, st, pos, res)
            break
        cap = next((x for x in flow.cfg.get("loop_caps", [])
                    if x["box"] == pos and x["arrow"].lower() == flow.arrow_name(arrow).lower()), None)
        if cap:
            counts = t.setdefault("loop_counts", {})
            key = f"{pos}|{flow.arrow_name(arrow)}"
            if counts.get(key, 0) >= cap["max"]:
                flog(t, "loop-cap", f"the loop \"{cap['arrow']}\" out of {pos} reached its limit of {cap['max']}", box=pos, step=t["step"],
                     evidence=[x for x in [(t.get("last_review") or {}).get("assessment")] if x], action="the user was asked whether to go round again")
                t["last_result"] = res
                st["pending"] = cap_question(flow, st, pos, cap, res)
                break
            counts[key] = counts.get(key, 0) + 1
        t["last_result"] = res
        if flow.arrow_name(arrow).lower() in [x.lower() for x in c_failure_arrows(flow)]:
            last = t.get("last_review") if pos == next((b for b, v in flow.cfg["boxes"].items() if v.get("kind") == "review"), None) else None
            flog(t, "send-back", f"box {pos} sent the work back along \"{flow.arrow_name(arrow)}\" to {arrow['dst']}: {(res or {}).get('summary', '')}"[:1500],
                 box=pos, step=t["step"], evidence=(list(last["reports"].values()) + [last["assessment"]]) if last else [],
                 action=f"the work went to {arrow['dst']}")
        if pos == flow.cfg["budget_proposed_in_box"]:
            t["proposed_budget_usd"] = float(res["budget_usd"])
        move(flow, st, pos, arrow["dst"])
        save_state(st)
    maybe_analyze(flow, st)
    maybe_watch(flow, st)
    if st["task"]:
        write_task_records(st["task"])
    save_state(st)


def show(text, code=0):
    text = text.rstrip("\n") + ph_note()
    write_atomic(MESSAGE_FILE, text.rstrip("\n") + "\n")
    print("=" * 20 + " message for the user (pipeline_state/message_for_user.md) " + "=" * 20)
    print(text, flush=True)
    return code


def main(argv):
    """A normal run prints a last line `[<time>] run finished` when it ends, however it ends: orchestration/watch_run.py
    stops the chat's progress watcher on it. Not printed for --check, --analyze-worker or --watch-worker (the analysts are their own processes)."""
    if argv[1:2] in (["--check"], ["--analyze-worker"], ["--watch-worker"]):
        return run_once(argv)
    try:
        return run_once(argv)
    finally:
        print(f"[{now()}] run finished", flush=True)


def run_once(argv):
    os.chdir(ROOT)
    try:
        unpack_roles()
        flow = Flow()
        setup()
        if argv[1:2] == ["--check"]:
            print(f"OK: {len(flow.nodes)} places and {len(flow.arrows)} arrows read from {flow.cfg['diagram']}; "
                  "pipeline.json matches; Python, PyYAML, claude and timeout found.")
            return 0
        if argv[1:2] == ["--analyze-worker"]:
            return analyst_worker(argv[2])
        if argv[1:2] == ["--watch-worker"]:
            return watch_worker(argv[2])
        code = 0
        with Lock():
            st = load_state()
            ingest_analysis(st)
            ingest_watch(st)
            if REPLY_FILE.exists():
                reply = REPLY_FILE.read_text(encoding="utf-8")
                arch = STATE_DIR / "replies" / f"{datetime.datetime.now(datetime.timezone.utc):%Y%m%dT%H%M%S%fZ}.txt"
                arch.parent.mkdir(parents=True, exist_ok=True)
                REPLY_FILE.replace(arch)
                if st["pending"] is None:
                    st["pending"] = opening(flow, st)
                    write_next(flow, st)
                    save_state(st)
                    return show("Producer: There was no question waiting for that reply, so nothing was done with it.\n\n"
                                + st["pending"]["message"])
                handle_reply(flow, st, reply)
                save_state(st)
            if st["pending"] is None:
                advance(flow, st)
            an = ((st.get("task") or {}).get("analysis") or {})
            if an.get("pending_note"):   # an analysis finished since the last message: it goes under the question in this one
                st["pending"]["message"] = st["pending"]["message"] + "\n\n" + an.pop("pending_note")
            wt = st.get("task") or {}
            if wt.get("watch_pending_note"):   # a Systems Analyst finished (or died) since the last message: its note goes under the question in this one
                st["pending"]["message"] = st["pending"]["message"] + "\n\n" + wt.pop("watch_pending_note")
            write_next(flow, st)
            save_state(st)
            code = show(st["pending"]["message"])
            if ANALYZE_SPAWN:   # the message is already out. The failure analyst starts as its own process: it holds no lock, so the next reply is never blocked by it
                spawn_analyst(flow, st)
                save_state(st)
            for pf in WATCH_SPAWN:   # likewise the Systems Analyst: its own process, started after the message is out; no lock, no state.json
                spawn_watch(pf)
        return code
    except Stop as e:
        return show(f"Producer: The pipeline stopped before doing anything more, because of a problem with its setup:\n\n{e}", 2)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
