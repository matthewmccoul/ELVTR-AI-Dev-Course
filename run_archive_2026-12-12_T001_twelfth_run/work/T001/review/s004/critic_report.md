Read check: 08_Final_GDD_Extracted.txt (830 lines, plus imported context); work/lore.md (4 lines); work/T001/assets/candidate.md (38 lines); work/T001/assets/candidate.csv (3 lines); work/T001/assets/plewr_3d-rigged-character_download_log.txt (6 lines); work/placeholders.csv (3 lines); work/T001/packets/s003-packet.md (29 lines); work/T001/assets/plewr_3d-rigged-character_previews/preview1.png and preview3.png (images viewed; preview2 and preview4 not opened). NOT READ: work/T001/briefs/s003-asset-curator.md (access denied by permission settings; read only through the quotes in candidate.md and the packet). characterRIGGED.glb not read (binary; candidate.md description used).

# Critic report

Version 0.1 | Task T001, step s004 (box CR) | Author: development-critic | Status: done | Evidence: STATIC (inspection only; nothing executed or rendered)

Lore: `work/lore.md` has no accepted lore: "Accepted content only. Empty until the user accepts a package. The GDD is separate." (work/lore.md:3). I checked against the GDD only and invented no lore.

## Findings

1. MINOR: "townsperson" is not a GDD character, so the fit is unclear.
   - New content: "Townsperson: clothed, styled, rigged humanoid with an idle animation; CC0 or CC-BY; GLB or FBX; Unreal import tested" (work/placeholders.csv:2). Also "a neutral base figure that the townsperson could be built from" (work/T001/assets/candidate.md:17).
   - GDD: the town's named characters are the shopkeeper, beggar, Mysterious Figure, healer and seer: "Shopkeeper (AI NPC, loosely Neutral)" (08_Final_GDD_Extracted.txt:349), "Beggar (AI NPC, loosely Good)" (08_Final_GDD_Extracted.txt:352), "Mysterious Figure (AI NPC, loosely Evil)" (08_Final_GDD_Extracted.txt:355), "Seer (not AI)" (08_Final_GDD_Extracted.txt:367), "Healer (not AI)" (08_Final_GDD_Extracted.txt:370).
   - Why: the records never say which GDD character the model stands for. The Mysterious Figure is not a humanoid body at all ("A pair of glowing eyes behind the bars of a sewer drain, with lanky green arms and pointed fingers", 08_Final_GDD_Extracted.txt:355). A generic "townsperson" would be a new, unlisted role (for example crowd or background), or a stand-in for one of the five.
   - Mentions checked: candidate.md:1,15-17; placeholders.csv:2; s003-packet.md:5-8. Only candidate.md:3-4 says "GDD premise and town (loaded context)". None maps the model to a GDD character or says it is background-only. GDD lines 51 and 349-370 list the town's services and characters; none lists an unnamed townsperson.
   - Context checked: the GDD cap of "Three AI NPCs, three AI gods, and one AI faction with one boss." (08_Final_GDD_Extracted.txt:58) and "AI watchers: Seven characters receive daily LLM assessments: three NPCs, three gods, and the bandit faction." (08_Final_GDD_Extracted.txt:347). An extra townsperson is not an AI watcher. The records do not claim it is one. This is only an open question, not a contradiction.

2. MINOR: the source (itch.io) differs from the GDD's stated asset sources.
   - New content: "Source: plewr, itch.io page "3D Rigged Character", https://plewr.itch.io/3d-rigged-character (price Free; licence label CC0)." (work/T001/assets/candidate.md:9)
   - GDD: "Primarily premade models, materials, animations, music, sound, and suitable plugins" (08_Final_GDD_Extracted.txt:653) and "from Humble Bundle and Bundlefoundry." (08_Final_GDD_Extracted.txt:654)
   - Why: "Primarily" allows other sources, so this is not a contradiction. The records do not mention the difference. The Asset Curator role is to source assets, and the model is labelled unapproved.
   - Context checked: the GDD's Asset Curator row, "Sources, selects, organizes, and" (08_Final_GDD_Extracted.txt:570). The candidate is explicitly "candidate, unapproved free asset, not accepted (the user approves)" (work/T001/assets/candidate.md:3).

3. MINOR: the licence is verified by label only. This is disclosed, not hidden.
   - Content: "the licence is verified by label only" (work/T001/assets/candidate.md:25), consistent with "partial: licence label read from page HTML" (work/T001/assets/candidate.csv:2). The same CSV row also says "commercial_use" is "yes under CC0 (label only; page gives no further terms; CC0 deed not fetched)".
   - GDD: no conflicting line found; the GDD only lists licence records as an Asset Curator output. I did not quote it. This is reported for QA and the user only.
   - Why: the commercial-use claim rests on a CC0 label the curator did not confirm from the CC0 text. The records say so. No contradiction.

## Claims about what the model is (checked, consistent)
- "a plain grey, untextured, jointed mannequin with a block head, torso, arms and legs" (work/T001/assets/candidate.md:12). Preview 1 and preview 3 show the same: a grey mannequin with a boxy head and torso and a bone layout. Consistent.
- "No clothing, face, hair or colour is visible." (work/T001/assets/candidate.md:12), and "plain grey mannequin, no townsperson clothing or style" (work/placeholders.csv:2). The records do not call it medieval, dark pulp or town-styled, and do not claim approval. The GDD premise is a mining town in remote mountains; the model neither supports nor contradicts it. Setting and tone: no conflict found.
- Scope: "It is not a finished townsperson, and it is not yet reviewed against the art direction." (work/T001/assets/candidate.md:17). Nothing in the records adds mechanics, party control or other floors.
- No claim of "approved" or "final" on proposals: "not accepted (the user approves)" (work/T001/assets/candidate.md:3), "unapproved-free candidate; not accepted" (work/T001/assets/candidate.csv:2).
- Placeholder row is `open`, with no resolution claimed (work/placeholders.csv:2).
- Packet: "This candidate will not give the review agent the intended mismatch to find: it is plain, not neon." (work/T001/packets/s003-packet.md:11). This is a process note about the user's earlier instruction, not game content. Not assessed.

## Questions
1. Which GDD character or role is the townsperson for (see finding 1)?
2. Is an itch.io source acceptable alongside the GDD's named sources (finding 2)? User decision.
3. I could not read the s003 brief, so I cannot confirm what was asked, or whether the candidate answers it.

## Verdict
Accept as an open, unapproved candidate placeholder: no BLOCKING or MAJOR findings. The three MINOR points are open questions. Whether the style fits is for the Style Guide Agent and the user.

Verdict: CONSISTENT

STATUS: done
OUTPUTS: work/T001/review/s004/critic_report.md
ISSUES: s003 brief unreadable (permission denied); lore empty so only GDD checked; finding 3 cites no GDD line verbatim (I could not confirm exact wording); "townsperson" role undefined in the GDD (for Producer/user).
