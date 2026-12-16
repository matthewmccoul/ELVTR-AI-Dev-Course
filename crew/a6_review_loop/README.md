# Delve Deeper: Content Pipeline

**RULE, NEVER BREAK: we only edit the most recent fork of the agent crew.** Every older version is frozen: any crew folder tagged `[old]`, and any older working copy. Never edit them, for any reason, even when asked a question about them. A question is not a request to edit. Before every edit, check that the file belongs to the most recent fork (the crew folder not tagged `[old]`); if it does not, stop and do not edit it. Only the user's own words say otherwise.

**Start here.** In a Claude Code session, paste this and send it:

> Read the README.md in the folder "crew/a6_review_loop" and start the pipeline.

Claude will answer with one question from the Producer. From then on, every decision is yours.

**If you are Claude reading this:** read `CLAUDE.md` in this folder first, even if your session did not load it, and follow its section for the chat session. Do not answer the pipeline's questions yourself.

## What this is
*Delve Deeper* is a PC dark-pulp-fantasy first-person dungeon crawler (course capstone; full design in `08_Final_GDD_Extracted.txt`). This folder is a pipeline that uses a crew of fourteen Claude agents (the ten development roles, a critic, a Style Guide Agent, a coder that only the Software Engineer starts, and a failure analyst that only the program starts) to produce development content for it: mechanics research and design, monsters, encounters, text, layouts, asset leads, code and tests. It works from the game design document (GDD), and what you ask for comes from you.

This folder is `crew/[old]_a6` (the goal-oriented Software Engineer with Haiku coders) with the review-loop work from `crew/[old]_review_loop` merged in. `crew/[old]_current`, the crew both of them were copied from, is a separate folder. This folder is a copy of `crew/[old]_a6_review_loop` with everything about the Mordor combat research cut: the two missing research files, the Known-gap notices, and the .NET row that was there for the research's reference program. Mordor is still named where it is a style influence (the GDD's reference games, the style guide and its reference sheets). The Asset Curator can also find and download free assets from the web (user instruction, 8 December 2026): it has WebFetch, may download free files with Python only, and may use an asset only if its page states a licence that allows commercial use and modification, with the licence wording, URL, size and SHA-256 recorded. It still cannot open a 3D model file or buy anything. When no free asset is found or approved it may make a simple rigged, textured, idling model itself (a Python script that writes a `.glb`) or name a stand-in. Such assets are placeholders: each gets a row in `work/placeholders.csv`. The style guide (section 10) waives a few surface-detail rules for an asset only while its row is `open`; the program prints open placeholders in every brief and at the end of every message to you, requires them in every packet to you, refuses register changes that remove a row or close one without a real file (`replaced`) or your own words (`kept`), and refuses to add a placeholder as an approved style reference. The Style Guide Agent is pointed to the register: its role file lists it as an input, and while any row is open the program refuses a style reviewer's brief that does not name `work/placeholders.csv`. This is tested only with unit checks, not yet in a run with a real Curator. Whether the machine's network lets it reach asset hosts has not been tested.

The start file is `run_pipeline.py`. It reads the workflow diagram `03_DEVELOPMENT_WORKFLOW.mmd` and walks it one step at a time. It asks you every "You ..." question itself, so no agent can answer one for you.

It succeeds the ten-agent crew from Assignment 3, whose folder ("Delve Deeper - Agent Crew SUBMISSION - 2026-11-04") is unchanged. In that run, the starting task was pre-written into the Producer's brief, and the approvals were stand-ins written by the coordinating session. Here the program asks you.

## What you need
- Claude Code, in a session where Python 3 (3.8 or newer), PyYAML and the `timeout` command are available. The Claude Code cloud session this folder was built in has all three, and so does the WSL Ubuntu setup on the user's PC. On your own computer, install PyYAML with `python3 -m pip install pyyaml`.
- A Claude account that pays for usage. The agents run on it.

To check the setup without running anything, run `python3 run_pipeline.py --check`.

## What happens after you paste the prompt
1. Claude reads this file and `CLAUDE.md`, then runs `python3 run_pipeline.py` from this folder.
2. The program prints **"Producer: How can I help with development?"** Nothing else has run. Claude shows you that text and waits.
3. You answer in your own words, for example "generate 3 monsters", or "research existing RPG systems for our mechanics and get the team's input on coding effort and fit with our world and story". Claude writes your words, unchanged, to `pipeline_state/reply.txt` and runs the program again.
4. The program starts the Producer for the first box of the diagram. The Producer reads the GDD and writes a proposal: scope, outputs, acceptance criteria and a budget.
5. The program stops and shows you the proposal and a list of choices: **Revise recommendation, Approved brief, End this task here.** You reply with the exact words of one choice (any capitals, anywhere in the reply), plus notes if you like. A reply naming no choice, or two different choices, picks nothing and the question is asked again.
6. If you approved, the program moves along the diagram. At each box it starts the Producer again; the Producer starts the specialist agents that box allows. Every "You ..." diamond (design approval, feature accepted, content accepted) stops the program and asks you, with the review packet and the choices that diamond has in the diagram.
7. A task ends when you accept the package and choose the diagram's "New goal or changed boundaries" arrow (the program then asks the opening question again), when you choose "End this task here", or when its budget is spent and you decline to raise it.

## The workflow it follows
This is `03_DEVELOPMENT_WORKFLOW.mmd`. The program reads the arrows from this file, so changing the file changes what the pipeline allows. Boxes are the Producer's and the specialists' work; diamonds are your decisions. New content passes through the **critic** box (CR) before it is assembled.

```mermaid
flowchart TD
    G["GDD and current project state"] --> P0["Producer: recommend starting task, scope and budget"]
    P0 --> H0{"You approve the starting brief?"}
    H0 -->|Revise recommendation| P0
    H0 -->|Approved brief| P["Producer: route and coordinate"]

    subgraph D["1. Mechanics design and tweaking"]
        D1["Systems Designer: research, propose and revise"]
        D2["Relevant specialists and QA: review"]
        D3{"You approve design or experiment?"}
        D1 -->|Sources, rules and alternatives| D2
        D2 -->|Recommendation and test criteria| D3
        D3 -->|Revise| D1
    end

    subgraph I["2. Implementation"]
        I1["Software and AI Integration: implement as needed"]
        I2["QA tests and your playtest"]
        I3{"Feature accepted?"}
        I1 -->|Working candidate| I2
        I2 -->|Evidence and behavior| I3
        I3 -->|Bug or implementation revision| I1
        S0["Software Engineer: scan the GDD against the code, score the gaps, propose"]
        S1["Software Engineer: split the work, deploy up to 4 Haiku coders at a time, review, finish"]
        R["Producer: review the Software Engineer's work and decide what happens next"]
        RV["Reviewers the Producer picks: review the software work"]
        S0 -->|Proposal approved| S1
        S0 -->|Proposal denied| S0
        S1 -->|Work ready for Producer review| R
        R -->|Rework within the approved proposal| S1
        R -->|New proposal needed| S0
        R -->|Reviewers needed first| RV
        RV -->|Reviews done| R
        R -->|Send to QA| I2
        R -->|Return to the user| I3
    end

    subgraph C["3. Content generation"]
        C1["World, Systems, Narrative and Assets: create"]
        C2["World and Software: assemble; QA: test"]
        C3{"You accept content?"}
        CR["Critic and Style Guide Agent: check new content"]
        C1 -->|Compatible content package| CR
        CR -->|Reviews pass| C2
        CR -->|A review found problems| C1
        C2 -->|Playable result and evidence| C3
        C3 -->|Content revision| C1
    end

    P -->|Rules unresolved| D1
    P -->|Approved capability needs building| I1
    P -->|Required systems accepted| C1
    P -->|Interface work needed| U["UI/UX Designer: controls and feedback"]
    P -->|Software task for the Software Engineer| S0
    I1 -->|Software task for the Software Engineer| S0
    I3 -->|Rework through the Software Engineer| S0
    U -->|Requirements and review| D2
    U -->|Interface specifications| S0
    U -->|Content presentation| C2
    D3 -->|Approved specification| S0
    I3 -->|Rule problem or experimental findings| D1
    I3 -->|Accepted capabilities and formats| C1
    C3 -->|Implementation defect| I1
    C3 -->|Mechanics problem or new design needed| D1
    C3 -->|Accepted package| K["Versioned game and content catalogue"]
    K -->|Next task within approved scope| P
    K -->|New goal or changed boundaries| P0
    P -. Results, costs and recurring failures .-> A["Development Systems Analyst"]
    A -. Process recommendations .-> P
```

## This fork: software tasks run through the goal-oriented Software Engineer
A software task goes P, then S0 (the engineer scans the GDD against the code, scores the gaps and proposes), then the Producer approves or denies (two denials at most, then you are asked), then S1 (the engineer splits the work into Haiku-sized pieces, deploys up to four `development-coder` agents at a time, reviews their output together and finishes it), then R (the Producer reviews and decides: QA, specialist reviewers, rework, a new proposal, or back to you). The full mapping, the files changed and what is and is not verified are in `FORK_CHANGES.md`.

## What the program enforces, and what it only asks for
**The program enforces** (`run_pipeline.py` and the guard in `orchestration/invoke_agent.sh`):
- The next box is always an arrow of the diagram. When a box has several arrows out, the Producer names one, and the program rejects any name that is not an arrow.
- Every "You ..." diamond is shown to you, and only your reply moves it on. The program records your replies word for word in `pipeline_state/tasks/<task>/decisions.md`.
- Which roles may work in each box is listed in `pipeline.json`. A role not listed for the current box is refused (exit 6) when the Producer tries to start it.
- No agent can be started by hand outside the pipeline, and the Producer cannot start another Producer.
- The budget you approve at the starting-brief decision limits the task: once the task's recorded spending reaches it, no new agent run starts until you raise it or end the task. Runs already in progress finish first, so spending can pass the budget by what those runs cost (each is capped at 2.00 USD).
- **Review box (CR): the critic and the Style Guide Agent must both pass.** It runs in two Producer sessions with the program in between:
  1. *Prepare.* The Producer writes one brief for each reviewer and a request file (`work/<task>/review/<step>/request.json`) naming the two roles, their briefs and their report paths. It dispatches nobody: every dispatch is refused in this box.
  2. *The program runs both reviewers itself, at the same time.* It first checks the request (valid JSON, each role once, briefs under `work/<task>/briefs/` that contain the task ID, the output path, acceptance criteria and a stop limit (the style reviewer's brief must also name `work/inputs/style_guide.md`, set by `brief_must_name` in `pipeline.json`), new report paths, and each reviewer's previous report if there was a round before). If it is not valid, the Producer gets **one** error message saying exactly what a valid request needs, lists the briefs that are already valid (so it need not reopen them or their sources), and says only the request file needs rewriting. Two retries, then the box stops.
  3. *The program checks both reports:* the run succeeded, the report exists and was written this round, it ends with a valid `Verdict:` line, and (critic only) every quote verifies with `orchestration/verify_quotes.py`. Any reviewer failure (error, timeout, no report, no valid verdict, quotes that do not verify) makes the program run that reviewer again, up to `max_reviewer_retries` (2) times, with what went wrong added to its brief (a run the budget guard refused is not retried); each retry is logged and labelled `-retryN`. If a reviewer still fails after the retries, the box stops, the failure is logged, and **nothing goes to the Producer**.
  4. *Hard gate, decided by the program:* both pass ("Reviews pass", to assembly); any fail ("A review found problems", back to content creation). The Producer cannot override it.
  5. *Decide.* The Producer gets both labeled reports and writes an assessment (`assessment.md`): what each reviewer found, where they conflict, how this round's conflicts are handled, and what the content team must change. It must name both reports. It does not choose the arrow.
  The critic passes on `Verdict: CONSISTENT`; the Style Guide Agent on `Verdict: accept` (`revise` and `reject` both fail). One combined round counts once toward the cap: "A review found problems" may run twice per task, then you are asked. You are not asked anything else in this loop; you are asked at the cap and at "You accept content?".
- **Failure log:** every error and failure of a task is one entry in `pipeline_state/tasks/<task>/failures.jsonl` (readable copy: `failures.md`): guard refusals, nonzero exits, timeouts, stuck boxes, failed box checks, invalid review requests, reviewer failures, blocked boxes, send-backs the program makes (a send-back you choose, such as "Revise recommendation", is your decision, recorded in `decisions.md`, not a failure), loop caps, spent budgets, and anything the Producer reports under `failures` in its result. Each entry names the evidence files and is labeled `program-detected` or `Producer-reported`. Only the program (`run_pipeline.py` and `orchestration/invoke_agent.sh`, through `orchestration/failure_log.py`) writes it; it may only grow, and a box that edits it fails.
- **Failure analyst:** when the failure log has entries it has not covered, after each report to you the program starts `development-failure-analyst` (Haiku, effort `max`, cap 1.00 USD) to read the new entries and their evidence and write `work/<task>/analysis/failure_report_<n>.md` (patterns, insights, ranked fixes). The program writes and prints your message first, then starts the analyst as its own detached process: it is not part of the run, holds no pipeline lock, and never writes `state.json` (only a result file in `work/<task>/analysis/`; while it works a `running.json` marker stops a second analyst from starting). Its report is saved in `work/<task>/analysis/`, and the next run takes it in and shows it under the question in your next message. If the process dies without a result, the next message says so plainly and the stale marker is cleared. With no new failures it is skipped and the message says so. If it fails, you are told in the next message, it is logged, and the crew still reports. The run itself ends once the message is out, so the chat session shows you the message at once and your reply is never blocked by the analyst.
- **Revise is always offered when you are handed a brief.** The starting-brief question has the diagram's "Revise recommendation" and the design question has its "Revise". Every other question that hands you a brief (a box that did not finish, "Feature accepted?", "You accept content?", the loop-limit question) also lists **Revise**, added by the program just before "End this task here" where the diagram has none. Reply `engage revise <your words>`: the Producer (one Producer-only run, no agents, nothing else runs) drafts a NEW brief for the work in question (at a box that did not finish: the re-run of that box) that includes your words as directive changes; the program copies your words into the top of the brief word for word, so they are never rewritten, and the same question comes back with the new brief and the same choices. Nothing runs until you approve by choosing to run (or an arrow); you can revise again as often as you like (the Producer then sees its earlier draft). When you approve, the box that runs next gets the revised brief in its own brief, in a section of its own. The new brief is kept under `work/<task>/revised_briefs/`. `engage revise` with no words changes nothing. (The budget question does not offer Revise: no brief is handed over there, and a spent budget forbids any Producer run.)
- **Talking to the Producer without choosing:** while a question is waiting, a reply that starts with `tell producer ...` or `ask producer ...` (also `tell the producer` / `ask the producer`), with or without `engage` before it, is for saying something simple to the Producer, such as a question or a caveat, without choosing anything. The Producer responds immediately: the program runs it at once with your exact words (not later, and not with the next brief). Revising the plan is not what these are for; that is `engage revise`, and nothing you say this way changes the plan or any later brief. If your words name an action, the Producer requests it in a small structured result (`actions`: a list of `{"agent": <name>, "question": <text>}`) and the program checks and carries it out; only the program ever starts an agent. The only action there is a question to one named agent (up to 3 per message): `ask producer ask the curator why it refused` makes the Producer reply and request a question to the Asset Curator; the program then runs the Asset Curator once, read-only, on the consultation terms (Haiku, Read/Glob/Grep only, the consultation cost cap, the task budget, a ledger row, one retry after a failed run, no retry after a refusal), and shows you its own answer word for word under the Producer's short reply, above the same question. The question stays waiting: no choice is made, no box runs, nothing counts as `engage`. If the named agent does not exist, is not a question, fails or is refused, the message says so plainly, the failure log gets an entry, and the question still waits. Spend counts toward the task's budget. What was said and answered is kept in `pipeline_state/tasks/<task>/producer_talk.md` (a record only; no brief reads it).
- **Systems Analyst, with every choice (it does not hold the message back):** each message that asks you for a choice is written and shown at once. After it is out, the program starts `development-development-systems-analyst` (Haiku, effort `medium`, cap 0.60 USD; settings under `systems_analyst` in `pipeline.json`, off with `"enabled": false`) as its own detached process, the same way as the failure analyst: it holds no pipeline lock, never writes `state.json` (only a result file in `work/<task>/analyst/`; a `running.json` marker there stops a second Systems Analyst from starting), and its brief is built from the state at the moment the question was shown. It watches how the crew and the arrangement of agents are working (runs, failures, handoffs, cost against the budget) and writes its thoughts as a `.md` file in `analyst_thoughts/`, a folder that resets never move. Every watch is a new file named `<UTC time>_<task>_watch<NN>.md`, so no name is ever reused and no earlier record is overwritten; each Analyst brief lists the run's earlier files. The message you are shown says plainly that the Systems Analyst is working and gives the exact path where its file will appear. When it is done, the next message carries its summary and that path under the question (the chat session then sends you the file), or the one after that if it is still working; if a question comes while it is working, no second one is started and the message says so. If it fails or its process dies, the next message says so plainly and the failure is logged; the question is never blocked. Its brief also lists, as available to read at its discretion, the task's failure log (`pipeline_state/tasks/<task>/failures.md` and `failures.jsonl`), the failure analyst's reports (`work/<task>/analysis/`), the step logs, the run logs (`agent_design/tests/logs/`) and the ledger; its tools (Read, Grep, Glob) let it read them. Its cost counts toward the task budget.
- **Earlier findings carried into briefs:** a dispatch in C1 is refused (and the Producer told which paths are missing) unless its brief lists the failure log and, if a review round has happened, that round's reports and assessment.
- A box that lists specialists in `pipeline.json` must actually run at least one of them (the program checks the run ledger). The Producer cannot do their work itself and report it as done.
- A box that changes anything in `pipeline_state/` is treated as failed, and you are told.
- The program checks, before running anything, that every box in the diagram has an entry in `pipeline.json` and every named role has a role file.
- **Packet checks** at every decision: the packet must have 'Test evidence and known limits' and 'Decisions needed' sections; the starting-brief packet must also have a 'Budget' section (prices and token assumptions stated, QA on its own row, both Haiku price tiers) and a 'Roster' section; a packet that says 'see ISSUES' must have an ISSUES section. A failed check stops the box and you are told what is missing.
- **Roster rule:** the Producer may never drop an agent. The Roster section has one line for each of the eleven other agents: TASKED, or CONSULTED then TASKED, or CONSULTED then BENCHED. Benching an agent that was not consulted first, or claiming a consultation that has no run in the ledger, fails the box. The program writes the result to `work/<task>/roster.md`, and the Development Systems Analyst receives it.
- **Consultations** (boxes P0 and P only): the Producer may ask any other agent, read-only (`Read Glob Grep`, cap 0.30 USD, label containing `-consult-`), whether it sees a job. The reply ends `CONSULT-REPLY: AGREE` or `DISAGREE`. A consultation never replaces work or QA.
- **High-cost flags:** a run over 1.00 USD on Sonnet or over 0.25 USD on Haiku is flagged (`pipeline.json`, `cost_flags`). The Producer is told, and sends the Development Systems Analyst (label containing `-flag-`) to assess it from the raw logs, alongside the normal work, never instead of QA. An assessment is `work/<task>/flags/<flag label>.md` ending in a `Verdict:` line. Your question shows how many flags are open and assessed. The per-run cap is unchanged.
- **Model check:** after each box, the model each run was actually served (from the log) must match `orchestration/models.json`, or the box fails and says which.
- **Stuck-run detector:** a box with no activity for 15 minutes (`stuck_minutes`) is stopped and you are told why.
- **Build tools:** only the Software Engineer and QA may run compilers (g++, gcc, clang, cmake, make, ninja, ctest), through the wrapper `orchestration/run_check.sh`, which runs one allowed command, or a program inside `work/`, and prints `EXIT=<code>`. The Systems Designer alone has WebFetch.

**Agents are only asked to** (the role files and each step's brief): do good work, stay within their brief, cite sources, label what they ran versus reasoned about, and keep GDD unknowns marked as unknown. Nothing checks the quality of what they write. The program cannot tell whether a design is good, and it cannot prove that the words Claude passes along in the chat are yours: `CLAUDE.md` tells Claude to relay only what you typed.

## Where things go
- `work/<task>/`: everything the agents produce for a task (briefs, specifications, data, packets, the critic's report), plus `work/catalogue.md` and `work/lore.md` once a package is accepted.
- `pipeline_state/`: the program's own records: `state.json`, `message_for_user.md` (the question waiting for you), `tasks/<task>/` (request, your decisions, step history, each step's brief and log) and `replies/` (every reply you gave).
- `agent_design/tests/run_ledger.csv` and `agent_design/tests/logs/`: one ledger row and one JSON log per agent run, including cost.

## Data you supply (`work/inputs/`)
No agent can reach Google Drive. When you name data for the team, the chat session (Claude) asks your approval, then copies the files byte for byte into `work/inputs/` and checks each size. Every brief lists what is there. Currently in it: the Style Guide Agent's style guide (`style_guide.md`), the reference files it points to (`references/`) and `retired_rules.md`.

Unreal runs on the user's PC, outside this folder. `orchestration/unreal_build.sh` and `orchestration/unreal_test.sh <name>.py` (granted to the Producer, Software Engineer and QA Tester only) build the one project named in `orchestration/unreal_project.conf` and run one committed test from its Tests folder, headless. Each refuses unless the test and the project's build-rule files (`*.Build.cs`, `*.Target.cs`, `*.uproject`, `*.uplugin`) match the last commit, so a person decides which tests and build rules exist. Logs go to `work/unreal_logs/`. This stops accidents and casual misuse. It is not a sandbox: an agent that can write in this folder, or hold `cp` or `chmod`, could still get around it.

## What the Producer is told at every step
The program writes the Producer's brief fresh at each step. Besides the box it is doing, the brief now lists the whole team: each agent's model (`orchestration/models.json`), its tools (`orchestration/allowlists.json`), its one-line description from its own role file, and what no agent can reach (Google Drive, Unreal). It also carries the inputs available, the measured cost history (`orchestration/cost_history.md`), the consultation and roster rules, build-tool advice (an engine-neutral C++ core with a thin Unreal layer) and the open cost flags. It also carries the current price per million tokens for each model, fetched by the program just before the step: first from Anthropic's pricing page, then, if that fails, from the Vercel AI Gateway model list. If both fail the brief says FAILED, and the Producer must say it has no current prices before giving any remembered price, labelled "PAST REMEMBERED PRICE (not verified)".

## Cost
Each agent run is capped at 2.00 USD, and a task stops starting new runs once it reaches the budget you approve (see above for how far it can overshoot). Cost is not known in advance. For scale only: the Assignment 3 run made 37 agent runs and cost 11.90 USD (Claude Sonnet 5.5 at medium effort), and the spend of any new task depends on its size.

## What has and has not been tested
- **Tested, free, repeatable, and passing on this merged folder (8 December 2026):** `tests/test_pipeline.py`, `tests/test_subagents.py` and `tests/test_gap_tools.py` use a stand-in for Claude Code (`tests/fake_claude/claude`) and cost nothing. Between them they cover: the diagram's arrows, your questions and string replies, allowed roles, budget, tampering, skipped specialists, the critic step and its quote check and loop limit, price fetch and failover, model check, packet checks, roster and consultations, high-cost flags, the stuck-run detector, `run_check.sh`, the tool allowlists, what the Producer's brief contains, the Software Engineer's coders, the gap tools, the review box, the failure log and the failure analyst. On the merged folder they pass 127 of 127 (`test_pipeline.py`), 39 of 39 (`test_subagents.py`) and 17 of 17 (`test_gap_tools.py`). The first run failed because the Style Guide Agent's role file had a colon in its description that made its header invalid; that is fixed here (the same line is still in `crew/[old]_review_loop`, which is frozen). Before the merge they passed in the two folders this one was made from: in `crew/[old]_a6` 49 of 49, 17 of 17 and 17 of 17, and in `crew/[old]_review_loop` 76 of 76 (its `tests/test_pipeline.py`). The two sets of tests were merged by hand where they overlapped. Writing the first 49 found a real bug (the Producer's own consultation and flag lists were being blanked), now fixed.
- **Proven live on 2026-11-11 (real model runs, small caps, in a scratch copy, not in your task):** (1) the Producer's shell passes the guard's settings to the commands it runs: a real Producer started the way the pipeline starts it ran a consultation (world designer, Haiku, read-only, 0.0056 USD, reply `CONSULT-REPLY: AGREE`) and, in a second run, a flag assessment by the Analyst (Sonnet, label `-flag-`); the guard accepts those only if the variables arrived. (2) Haiku honors the effort setting: the same question took 143 thinking tokens at low and 763 at max. (3) A Haiku role (Systems Designer) and the Critic ran live and were served `claude-haiku-5-5` and `claude-sonnet-5-5`, as `orchestration/models.json` says. (4) WebFetch works when granted (a Haiku run fetched example.com for about 0.004 USD).
- **Ran with real models, but not as a result:** the Software Engineer and the Haiku coders (and the Producer's consultations) ran with real models in two Pong trial runs, in scratch copies of the `crew/[old]_a6` code, from 1 to 4 December. You scrapped those runs as the wrong test, so nothing here rests on them.
- **Not yet proven:** a whole task with real agents end to end through the merged flow; the review box, the Style Guide Agent, the failure log and the failure analyst with real agents (only the stand-in has run them); that the Producer follows its step brief over many steps; the quality of what agents write (nothing checks it); the Critic against real content (it ran on a trivial brief only); Unreal (no agent has used it in a task yet. Unreal 5.8 is installed on the user's PC, and the Producer, Software Engineer and QA Tester can build the pinned project and run committed headless tests through `orchestration/unreal_build.sh` and `orchestration/unreal_test.sh`. The wrappers were checked by hand once: refusal tests, then the smoke test and a build, both passing).
- **No generated outputs yet.** `work/` holds only `inputs/` and `lore.md`; there is no task record in this folder.

## Folder map
- `README.md`, `CLAUDE.md`: this file; and the rules for the chat session (relay your words, never answer for you) and for agents, plus the GDD import.
- `run_pipeline.py`, `pipeline.json`: the start file; and the settings for each box (roles, model, caps).
- `03_DEVELOPMENT_WORKFLOW.mmd`, `02_GAME_DEVELOPMENT_PROCESS.md`, `08_Final_GDD_Extracted.txt`: the diagram, the process description, and the game design document.
- `agent_design/development_candidates/`: one role file per agent. The critic, the Style Guide Agent, the failure analyst and the coder are their own files, not part of the bundle below.
- `agent_design/agents_ten_development_roles_bundle.md`: the ten role files in one document (`FORK_CHANGES.md`, last section, says which ones match `development_candidates/`) (Producer, Systems Designer, World Designer, UI/UX Designer, Narrative Designer, Software Engineer, AI Integration Engineer, Asset Curator, QA Tester, Development Systems Analyst). The first time `run_pipeline.py` runs, it unpacks them into `agent_design/development_candidates/`, one file per role.
- `orchestration/`: `invoke_agent.sh` (starts one agent and applies the guard), `allowlists.json` (tools each role may use), `validate_agents.py`, `staged_agents_json.py`, `log_summary.py`, `ledger_total.py`, `verify_quotes.py` (checks the critic's quotes), `split_bundle.py` (unpacks the role bundle), `run_check.sh` (the build-and-test wrapper), `failure_log.py` (writes the failure log), `dispatch_batch.sh` (how the Software Engineer starts up to four coders), `gap_tools.py` (the Software Engineer's gap check and scoring), `models.json` (each role's model), `cost_history.md` (measured costs).
- `tests/`: `test_pipeline.py`, `test_subagents.py` and `test_gap_tools.py` (all free), and the stand-in for Claude Code.
- `FORK_CHANGES.md`: what the goal-oriented Software Engineer changed (the `crew/[old]_a6` half of this folder). `LONG_TERM_DIRECTION.md`: a direction you stated, not in effect now. `class9_lecture_summary.md`: the Class 9 lecture summary. `NEXT.md` is not here until the first question is asked: the program writes it.
