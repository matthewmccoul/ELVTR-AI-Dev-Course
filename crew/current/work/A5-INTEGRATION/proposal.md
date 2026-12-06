version: 0.2 (proposal; nothing changed). v0.2 reworks section 3 and items 1, 2, 10, 11 and 16 so the Software Engineer leads; v0.1 left it nearly hands-off.
task ID: A5-INTEGRATION
author: chat session, writing as Producer; the pipeline was not run and no crew or code-agent file was edited
evidence label: STATIC (files and transcripts read; nothing run)
sources: Class 3 transcript ("Virtual Studio", the crew-building lecture; its header says "class 4"), Class 7 transcript (Assignment #5), Assignment #3 and #5 briefs, the Assignment 5 repo (`tools/assignment5/` and its READMEs), and the Nov 12 crew (`delve_deeper_crew_current/`). Research notes with line cites: `scratchpad/integration_notes/` (`lectures.md`, `code_agent.md`, `crew_software_engineer.md`).

Everything below is a PROPOSAL. Only your own message approves any of it.

---

## 1. What the sources say

**The lectures never define a Software Engineer role or how a goal-oriented agent plugs into a crew.** The research found these gaps: no software-engineer definition in Class 3, no interface for wiring a goal agent into a crew in Class 7, no scoring formula, no loop pseudocode, and no stop caps beyond Claude Code's `/goal` fallback. What they do say:

- **Crew (Class 3):** specialised, scoped roles with defined inputs and outputs; an orchestration agent decomposes the GDD into tasks and delegates ("it has the phone book"); the human is the gate ("the only gate is me playing the build" [00:29:12]); the only coder pattern is the instructor's own setup, "one person I work in cloud code leads and writes the main code and sub aents take bounded pieces of work in parallel". On two conflicting coding agents: leave them combined and give "stricter definitions around what they're responsible for and what they're working on and then what they're not working on" [00:28:50].
- **Goal-oriented agent (Class 7):** it "decide[s] what task to execute", when to hand a task to another agent, and when to "escalate to a human" [3:28-3:56]. The loop is read the GDD, scan for gaps, score, write, re-scan; priority is "impact, urgency, and expected value" [6:46]. It runs on a goal, not a task: "using our agent crew, let's build an initial prototype" [41:14], and it delegated to the art director "automatically" [52:25]. It must have acceptance criteria ("when it should stop making paper clips" [31:14]), commit on every write [27:16], and the instructor recommends plan approval and playtesting [1:24:47]. The assignment allows either upgrading a crew agent or building a new one [1:01:29].

So the lectures support: planner above coders, bounded coder tasks, one combined coder with strict boundaries, a human gate, scored priorities. They do not say who writes into the engine.

## 2. How the two differ (from the files)

| | Crew Software Engineer | Assignment 5 coding agent |
|---|---|---|
| Decides what to build | No. Builds an approved spec from a Producer brief | Yes, among the requirements in `scope.md`: 3 x impact + 2 x urgency + unblocks (model-rated 0 to 3 each), dependencies respected |
| Shape | One dispatch, then STATUS/OUTPUTS/ISSUES | A loop: scan, score, implement, check, rescan; up to 8 steps; stops itself |
| Who starts it | Producer only, through `invoke_agent.sh` | You, by hand: `python3 tools/assignment5/run_agent.py` |
| Writes where | Paths named in its brief under `work/<task>/`; no Unreal access today | The Unreal project, inside an allow-list; anything else is reverted after the fact |
| Verification | Cannot build Unreal; never marks its own work tested; QA tests | Static checks plus an optional UE build; the next scan judges its own "implemented" |
| Human gates | H0, D3, I3, C3 diamonds | None inside the run; you review afterwards |
| Model, cost | Haiku; 2.00 USD per run; task budget enforced; ledger | Sonnet by default; 5.00 USD per call; no total cap; no ledger |
| Other agents | Producer, designers, QA, critic around it | None. The crew appears only as static data in `inputs/crew_encounter/` |

**Overlap:** both write game code. The crew file says architecture and "how work enters Unreal" go to you (GDD: "the development team decides how work enters Unreal"); the code agent writes straight into the Unreal project with no gate.

**What is unique to each:** the Software Engineer has the crew's discipline (briefs, evidence labels, QA, budget, guard). The code agent has the one thing the crew lacks: a way to decide what is missing and in what order, and a real engine build check.

## 3. Proposed split of responsibilities

**Revised (v0.2): the Software Engineer leads.** The first version of this section gave the Unreal-layer code to the coding agent and left the engineer with the engine-neutral core and an optional review. That made the engineer nearly hands-off, and it gave away most of what the GDD assigns to the role (gameplay, interfaces, saving, importers, integration, performance, builds). It also does not match Class 3's only coder pattern: "one person ... leads and writes the main code and sub agents take bounded pieces of work in parallel". The corrected pattern: **the Software Engineer is the lead and owns every line that enters the game; the coding agent is a bounded helper the engineer directs, the way the lead in Class 3 directs sub-agents.** The engineer writes and keeps the parts that need design judgment, and hands the coding agent only the bounded, well-specified pieces.

| Job | Owner | Why |
|---|---|---|
| Decide scope and approve it | You, via the Producer | GDD human gate; Class 3: human is the gate |
| Name the task, the engineer/agent split and the budget in the brief | Producer | Producer role file: "Name the ... split in the brief" |
| Architecture, C++/Blueprint/data-table choice (proposed to you), shared interfaces, schemas, save format | **Software Engineer** | Role file; the instructor's fix for conflicting coders is strict definitions of what each owns |
| Write the engine-neutral core and its tests | **Software Engineer** | Role file; compiled and tested here (EXECUTED) |
| Break the approved spec into requirements, write `scope.md` (id, title, gdd_ref, gdd_lines, behavior, depends_on) with its dependencies | **Software Engineer** | Only the engineer knows the architecture well enough to say what depends on what |
| Write the contracts the agent must code against: headers, interfaces, data formats, naming, "extend this class, do not add a parallel system" | **Software Engineer** | The agent's prompt already says "extend, do not duplicate"; the engineer makes that concrete |
| Hard or architecture-sensitive requirements (saving, AI-assessment integration, performance, anything touching shared interfaces) | **Software Engineer**, by hand | The agent is not given these; the engineer marks them `owner: engineer` in `scope.md` |
| Rank the remaining requirements the engineer marked `owner: agent` and pick the next one | Coding agent (scan and score) | This is what Class 7 and Assignment 5 add; the engineer reviews the plan before any writing |
| Write the bounded Unreal-layer pieces the engineer handed over | Coding agent (implement) | It has the build loop and the path allow-list |
| Review every agent diff: read it, fix or rewrite it, run the engine-neutral tests, merge it into the task branch, write the integration note | **Software Engineer** | Class 3: the lead writes the main code and owns integration; Class 3: "check ... before it goes into the game" |
| Send a step back to the agent with specific feedback, or take the requirement over | **Software Engineer** | The loop stays under the engineer's control |
| Test, verify, file defects | QA Tester | Self-scan is not evidence |
| Accept or send back | You (I3, C3) | Unchanged |

Rule for the boundary: **the engineer decides what the agent may touch and accepts or rejects everything it writes; the agent never changes scope, specs, interfaces or architecture. If it finds a requirement that needs one of those changes, it stops and reports it for the engineer, who proposes it to you.** The agent never writes to a file the engineer marked as the engineer's.

Alternative considered (Class 7 allows it: "updating your previous agents ... making them more goal oriented"): make the Software Engineer itself goal-oriented by adding the scan, score and loop to its role file. Rejected as the first step because the engineer runs on Haiku with Bash limited to a few commands, no repo-wide scan tooling and no engine build, and because the scan/score code already exists and is tested (21 tests). It stays available if you prefer one agent.

## 4. Specific changes

### Phase 0: documents only (no code change; can be done now)
1. **`development-software-engineer.md`:** add a section "Working with the coding agent": the engineer leads. It writes `work/<task>/scope.md` (adding an `owner: engineer | agent` field per requirement), writes the interface and contract files the agent codes against, implements the `owner: engineer` requirements itself, reviews every agent diff, fixes or rewrites what is wrong, merges into the task branch, and writes the integration note for QA. It may send a step back with feedback or take it over. It never lets the agent change a file marked as the engineer's.
2. **`development-producer.md`:** add: for a task with an Unreal layer, the brief names the engineer/agent split, the requirement budget for the agent, and the engineer's review as part of the task. The Producer does not write `scope.md`; the engineer does.
3. **README, `02_GAME_DEVELOPMENT_PROCESS.md`, `CLAUDE.md`:** describe the code agent as a program the pipeline runs, not a twelfth role. The roster count (ten plus critic) does not change, so no roster wording changes.

### Phase 1: harden the code agent (`run_agent.py` and `prompts.md`)
4. **Total budget cap.** Add `--budget-total`; stop when reached. Today the only cap is 5.00 USD per call, with up to roughly 17 to 19 calls by the notes' own arithmetic. Set the per-call cap to the crew's 2.00 USD.
5. **Ledger and models.** Append a row per call to `agent_design/tests/run_ledger.csv` (the pipeline's cost source) and read model per stage from `orchestration/models.json`. Proposal: scan on Haiku (structured judgment against written requirements, which the instructor says Haiku suits), implement on Sonnet. This is an untested experiment: the README's Haiku run only exercised the no-write path.
6. **Deterministic `unblocks`.** Compute it from the `depends_on` graph instead of asking the model. The README admits the step-1 tie (3/3/3) was broken by ID, and a later step got `unblocks` 0.
7. **Plan gate.** Add `--plan-only`: scan and score, write `plan.md` with scores and reasons, stop. This is Class 7's "present a plan... approve or deny". The program box (below) uses it before any writing.
8. **Commit per step on a branch** `agent/<task>`, so each change can be reverted (Class 7: "a commit every time it makes a code update"). Today the runner never commits.
9. **Result file.** Emit `result.json` with STATUS, OUTPUTS, ISSUES so the Producer's packet can quote it.

### Phase 2: wire it into the pipeline
Do not let the Software Engineer run it: `run_agent.py` calls `claude` directly, which bypasses the guard in `invoke_agent.sh` (model check, caps, ledger). Make it a **program box** that `run_pipeline.py` runs itself.

10. **`03_DEVELOPMENT_WORKFLOW.mmd`:** put the Software Engineer on both sides of the program box, so it leads and integrates. Today `I1` is one box and its only exit is `Working candidate` to QA. Proposed:
```
I1["Software and AI Integration: implement as needed"]
I1B["Coding agent: score the gaps, write the bounded Unreal pieces (program)"]
I1C["Software Engineer: review, fix, integrate"]
I1 -->|Requirements and contracts ready| I1B
I1B -->|Agent steps done| I1C
I1B -->|Blocked or build failed| I1
I1C -->|Send step back with feedback| I1B
I1C -->|Working candidate| I2
```
`I1` keeps its current work (specs to code, the engine-neutral core, `scope.md`, contracts, the hard requirements by hand) and all its entry arrows. It also keeps its existing exit `I1 -->|Working candidate| I2`, which a task with no agent-owned requirements uses, so such tasks run exactly as today. The `Send step back with feedback` arrow gets a loop cap of 2, like the critic's.
11. **`pipeline.json`:** add `"I1B": {"program": {"command": "...run_agent.py --scope work/{task}/scope.md --only-owner agent ...", "exit_arrows": {"0": "Agent steps done", "3": "Agent steps done", "1": "Blocked or build failed", "2": "Blocked or build failed"}}}`, add `"I1C": {"roles": ["development-software-engineer"], "guide": "..."}`, and loop caps of 2 on "Blocked or build failed" and "Send step back with feedback". The `--only-owner agent` option is a Phase 1 addition to `run_agent.py`: it skips requirements the engineer marked as its own.
12. **`run_pipeline.py`:** new "program box" type: run the command with the task's budget remaining, map the exit code to the arrow, put `RUN_LOG.md`, `summary.json` and the patches into the I2/I3 packets, record cost in the ledger, and fail the box if any file outside the allow-list changed. The generic checks (pipeline_state untouched, ledger) apply as for other boxes. Exit 3 ("implemented, build unverified") must stay visible in the packet as NOT RUN, not as success.
13. **Where it runs:** this cloud environment has no Unreal, so here the box can only scan, score, write and run static checks. The build (`build_ue.bat`) and the playtest happen on your Windows machine; the I3 question must say so.
14. **`allowlists.json` and `models.json`:** no new role entries (it is a program). `validate_agents.py` and the role count test are unaffected.
15. **Tests:** extend `tests/test_pipeline.py` using the code agent's `stub_claude.py`: exit-code-to-arrow mapping, loop cap, budget stop, out-of-allow-list edit fails the box, exit 3 shown as NOT RUN.

### Phase 3: review wiring (briefs only; no program change)
16. **QA at I2:** the brief names the engineer's integration note, the code agent's `diff_NN.patch` files and `RUN_LOG.md`; QA runs the engine-neutral core tests (EXECUTED via `run_check.sh`) and treats the agent's "implemented" status as a claim.
17. **Critic at CR:** when the code agent changed data or string files, the Producer lists them as new content for the critic, as for any content.
18. **Provenance:** record each code-agent step as "generated; reviewed by QA; accepted by you" (Class 9's provenance idea).

## 5. Open decisions (yours)
1. **Direct write or staging.** Should the code agent write into the Unreal project (as now, on a branch) or into `work/<task>/unreal_staging/` with you copying the result across? The role file's "write only to paths your brief names" favors staging; the Assignment 5 agent favors direct.
2. **Who builds.** Unreal runs only on your machine. Do you want the program box to stop at "ready to build" for you to run `build_ue.bat`, or to be run on your machine?
3. **Priority inputs.** Keep the model-rated 0 to 3 inputs for impact and urgency (with the deterministic `unblocks`), or let the Software Engineer supply them in `scope.md`?
3b. **Engineer vs agent split.** Which requirements should the engineer always keep (suggested: saving, AI-assessment integration, anything touching shared interfaces, performance), and which may it hand to the agent?
4. **Scope of Phase 2.** Phase 2 needs new Python in `run_pipeline.py` and about five new tests. Is that worth doing before Assignment #7's deadline (today), or should Phases 0 and 1 be the first step?

## 6. Unverified
- Phase 1's Haiku scan and the 2.00 USD per-call cap are untested; the code agent's only live write run used Sonnet at 5.00 USD per call.
- The lectures do not define the interface; every wiring choice above is inference.
- I did not run the code agent, the pipeline, or any test.

STATUS: needs-revision (proposal for review)
OUTPUTS: work/A5-INTEGRATION/proposal.md
ISSUES: section 5, items 1 to 4 (owner: you)
