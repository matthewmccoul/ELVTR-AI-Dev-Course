# Long-term direction of the agent crew

**RULE, NEVER BREAK: we only edit the most recent fork of the agent crew** (currently `crew/a6_review_loop`). Every older version is frozen. Never edit anything in `crew/[old]_*` or `assignment_6/` (an old working copy, not a deliverable), for any reason, even when asked a question about them. A question is not a request to edit. Before every edit, check the file is inside `crew/a6_review_loop`; if it is not, stop and do not edit it. Only the user's own words say otherwise.

Status: a direction the user has stated. It is NOT being actualized now. No agent, pipeline or file is to be changed because of this note unless the user's own message says so.

## Direction (the user's words, summarized)
Eventually the whole crew should be game agnostic. Titles and rules specific to this project (Delve Deeper) are to be replaced with calls to files that provide that information, so the same team can work on any game by being pointed at that game's files.

## What this means in practice (to be done later)
- Agent role files hold only the role, its method and its rules of conduct.
- Everything about a particular game lives in files the brief names: the GDD, the style guide, and similar project documents.
- An agent works on the game it is given because its instructions tell it to read the files it is pointed at.
- Crew-specific titles and assumptions (for example, a fixed set of roles, or an agent that assumes a critic exists) would be replaced with references to files or the brief.

## First example already started
The Style Guide Agent (Assignment #6) follows this pattern: the rules, weights, threshold and verdict rules live in the style guide, and the agent file holds the ID convention and the scoring arithmetic. Some game-specific wording is still in that agent file and was left as is for now by the user.
