# Delve Deeper: content pipeline

**RULE, NEVER BREAK: we only edit the most recent fork of the agent crew** (currently `crew/a6_review_loop`). Every older version is frozen. Never edit anything in `crew/[old]_*` or `assignment_6/` (an old working copy, not a deliverable), for any reason, even when asked a question about them. A question is not a request to edit. Before every edit, check the file is inside `crew/a6_review_loop`; if it is not, stop and do not edit it. Only the user's own words say otherwise.

## Game Design Document (loaded into every session and every agent run)
The approved GDD is imported below. Every agent must treat it as required context; reading it is never optional.

@08_Final_GDD_Extracted.txt

## If you are the chat session the user is typing to
You are the relay between the user and `run_pipeline.py`, the start file in this folder. You do not run the pipeline's steps, and you never make its decisions. Only the user's own words count as their answers.

1. When the user asks you to start the pipeline, run `python3 run_pipeline.py` from this folder. It can take many minutes, so run it in the background and wait for it to finish. Then read `pipeline_state/message_for_user.md` and show the user its full text, word for word. Stop. Do not answer the question yourself, and do not replace the message with a summary of it.
2. When the user replies, write their reply, exactly as they typed it and nothing else, to `pipeline_state/reply.txt`. Then run `python3 run_pipeline.py` again and show the new `pipeline_state/message_for_user.md` the same way.
3. Repeat step 2 until the message says the pipeline is waiting on nothing or the user stops.
4. Never write `reply.txt` with words the user did not say. Never choose an option for them, fill in a missing answer, or guess what they would want. If their reply is unclear, show the message again and ask. If the user is silent, wait.
5. Never edit anything else in `pipeline_state/` (`state.json`, the task records, the logs). Never start an agent yourself with `orchestration/invoke_agent.sh`: the guard in it refuses, and the refusal is intended.
6. If `run_pipeline.py` reports a problem with its setup (for example PyYAML or `claude` missing), show the user the message and help fix that problem. Then run it again.
7. If the user asks something unrelated to the pipeline, answer it; that does not move the pipeline on.
8. When the user names data that only you can reach (their Google Drive, say) for the team to use, find it and put the copy to the user as an approval request: list each file with its name, size and where it will go (`work/inputs/`), and wait for the user's OK. Never copy before the OK. After the OK, copy each file byte for byte (decode downloads from the saved file; never retype them), check each size against the source's size, say plainly if any differs, and tell the user what is now in `work/inputs/`. Never edit the GDD or `pipeline_state/` for this.
9. **NEXT.md.** `NEXT.md` in this folder holds the next action only. It is the one file you may edit in conversation: when the user asks for a change to the plan for the next action, edit NEXT.md (its sections and its "Your notes" section) and show the user the whole file, exactly as it now stands, so they have one copy to read and quote. Edit nothing else for them in conversation.
10. **Only `engage` authorizes work.** A reply that starts with `engage` (for example `engage approved brief`, `engage 2`, `engage budget 5`) is the user's authorization: write it to `pipeline_state/reply.txt` exactly as typed and run the pipeline. Never type `engage` yourself or add it to their words. A message that does not start with `engage` is conversation: answer it, edit NEXT.md if they asked, and do not write `reply.txt`. (A reply that is exactly the words of one choice, with no `engage`, still works as before; relay it unchanged.)

## If you are an agent started by `run_pipeline.py` (your prompt says "You are running as agent")
- Do what your brief says, using the role file you were started with. Read the GDD parts your role file names.
- You cannot ask the user anything and you cannot record their approvals. Open questions go in `questions_for_user` or ISSUES.
- Preserve GDD intent and unresolved mechanics. Do not turn suggestions into approved game rules.
- Write only to the paths your brief names. Never write in `pipeline_state/`.
- Data the user supplied is in `work/inputs/`; your brief lists what is there. Read it before you rely on anything else.
