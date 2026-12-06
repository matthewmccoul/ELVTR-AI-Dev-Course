# Class 9: Generating Content—Maintaining the Human Touch

The lecture focuses on **preserving your creative direction while using AI to produce and evaluate game content**. It includes a guest talk about music, guidance on asset selection and consistency, a style guide workshop, and the explanation of Assignment #6.

[Complete lecture transcript](https://chatgpt.com/library?file_id=libfile_81f033d82e8c8191bff3d9272978370c&account_id=personal)

## 1. Guest Talk: Music, Taste, and Human Collaboration
*Approximately 2:00–42:00*

### Creative judgment gives a game its identity

Composer **Michael Sutherland** argues that a game’s identity develops through deliberate choices and repeated refinement. Mechanics, visuals, and sound need to support the same vision.

He emphasizes **taste**: deciding which result fits the game, recognizing what feels wrong, and understanding why a change improves the experience. His argument is that fast generation still leaves those decisions to the developer.

### Generating music and refining music are different problems

Michael describes AI music as useful for placeholders and proofs of concept. He identifies several difficulties with using generated tracks in a finished soundtrack:

- Making a small correction while preserving everything else.
- Maintaining a consistent musical identity across tracks.
- Reusing recognizable themes and motifs.
- Producing clean loops and transitions.
- Coordinating music with changing gameplay.

He also raises concerns about audio artifacts and uncertainty around training data and rights. These concerns form part of his case for involving human audio professionals.

### A game soundtrack can be an interconnected system

Music may need to change as the player explores, encounters enemies, or wins a battle.

Michael explains two common arrangements:

- **Separate sections:** an introduction plays once, a main section loops, and an ending plays when the encounter finishes.
- **Layered music:** ambient instruments continue playing while percussion or other instruments fade in during combat.

These arrangements require compatible timing, harmony, and transitions. A composer can design those relationships across the soundtrack.

### Preparing to work with a composer

A useful brief identifies the intended mood, musical style, approximate duration, and gameplay purpose of each track.

Reference music helps communicate preferences. Examples of music you dislike can also narrow the direction. Michael recommends preserving your creative vision and using collaboration to develop it.

## 2. Choosing Where to Use AI Assets
*Approximately 42:00–51:40*

### Match the production method to the asset’s importance

Joshua describes AI generation as particularly useful for producing large amounts of supporting material, such as background foliage, generic NPC remarks, icons, and prototype assets.

He recommends giving stronger human attention to content that carries the game’s identity: major characters, emotional moments, central narrative, and other prominent player experiences.

The decision should account for how much the asset matters, how consistent it must remain, and how much revision it will need.

### Existing assets can save substantial work

Joshua explains that suitable asset packs can be faster and less expensive than repeatedly generating new material. Existing packs may already provide consistent proportions, textures, animation, and technical preparation.

He also discusses the cleanup that generated assets can require. For example, a generated 3D model may look acceptable while containing geometry that causes performance problems.

### AI can help find and organize assets

An agent can use a style guide to search for suitable assets and present candidates for human review.

Joshua also introduces **semantic search**: finding assets by their meaning or appearance rather than relying entirely on exact tags. A search for “spooky furniture,” for example, should be able to retrieve relevant objects tagged with related terms.

If an agent repeatedly suggests unsuitable assets, the style documentation may need clearer descriptions or better references.

## 3. Case Studies: Consistency, Trust, and Iteration
*Approximately 51:40–1:03:00*

### Codex Mortis: maintaining consistency as content expands

Joshua presents *Codex Mortis* as a case for examining extensive AI generation.

The question is whether a production process can preserve its quality as developers add characters, animations, and other content. Producing an acceptable initial set does not establish that future additions will fit easily.

Repeated generation and rejection can also make the actual cost much higher than the cost of one generation.

### Call of Duty: quality and audience trust

Joshua uses controversy around AI assets in *Call of Duty* to discuss the relationship between production savings, visible quality problems, and player expectations.

His lesson is that poor assets and unclear communication can damage trust. Developers should understand how their content was made and stand behind the quality they release.

### Rust: procedural content still requires design work

Joshua uses *Rust* to illustrate sustained iteration. Procedural generation operates within rules that developers establish and improve over time.

A successful generator therefore needs continuing attention: adjusting constraints, improving the resulting experiences, and adding features deliberately.

### Track where content comes from

Joshua recommends recording whether content was generated, created by a human, and reviewed by a human.

He suggests a provenance agent to maintain those records. This makes it easier to explain the game’s production process and verify that someone deliberately approved each addition.

## 4. Player Value and Project Scope
*Approximately 1:02:00–1:07:15*

### Judge content by the experience it creates

Joshua warns against expanding content simply because generation makes expansion possible.

Thousands of repetitive quests can reproduce the same weak experience thousands of times. A small set of enemies with distinct abilities and behavior can provide more value than a huge collection with little meaningful difference.

His emphasis for the capstone is **quality per scene**: whether each encounter, interaction, or section is enjoyable.

### Build a strong example before multiplying it

Develop one useful enemy, asset, or encounter and refine it until it works. Then use that success to guide additional content.

Players mainly experience the game’s results. The complexity of the agent architecture contributes value when it helps produce a better game.

## 5. Workshop: Building a Style Guide Agent
*Approximately 1:07:15–1:14:50*

### Define concrete aesthetic rules

The style guide should describe the game’s intended identity clearly enough to guide production and evaluation.

Joshua discusses parameters including:

- Color palettes and fonts.
- UI appearance.
- Animation and visual effects.
- Materials, textures, and environmental details.
- Narrative tone and character personalities.

A broad label such as “dark fantasy” provides a starting point. More specific descriptions establish what that means for this particular game.

### Evaluate content against those rules

An evaluator agent checks proposed content against the documented aesthetic parameters.

Joshua recommends **scores accompanied by reasons**. A useful evaluation explains which qualities fit, which rules were violated, and what needs improvement.

This can filter out unsuitable results before the developer spends time reviewing them.

### Provide an approval and rejection process

Joshua suggests an approval queue where the developer can inspect candidates, compare them, reject unsuitable content, and request revisions.

Automated evaluation helps reduce the review burden. Human selection continues to shape the game’s creative direction.

### Use approved work as reference material

Approved assets can become part of the style guide itself.

For example, an approved button provides a concrete reference for future buttons and icons. This gradually gives the pipeline a growing collection of examples that demonstrate the intended style.

### Apply the same process to dialogue

For dialogue, define a character’s personality, perspective, and manner of speaking. Generate candidates, evaluate them, and revise or select individual lines.

Joshua encourages the developer to introduce specific creative details during revision instead of automatically accepting the first response.

## 6. Assignment #6: Style Guide Agent
*Approximately 1:14:50–1:19:30*

### Purpose of the assignment

As explained in the lecture, the assignment asks you to build a style guide agent that **encodes aesthetic rules for your capstone game and enforces those rules against generated content**.

The guide can exist in a separate document referenced by the agent or be included directly in the agent’s instructions.

### The evaluation and refinement loop

Joshua describes the following responsibilities:

| Part | Responsibility |
|---|---|
| Style guide | Defines the game’s specific aesthetic rules and references. |
| Content generation | Produces content using those rules. |
| Evaluation | Scores the output and explains violations. |
| Refinement | Uses the feedback to improve the output and evaluates it again. |

He discusses automatically repeating the process until content reaches a chosen quality level, and displaying evaluation scores alongside candidates for human approval.

### An existing Art Director agent can perform this role

During Q&A, Joshua explicitly confirms that an **Art Director agent can serve as the Style Guide Agent**.

The relevant behavior must be demonstrated in the homework: the agent needs to apply stylistic constraints, beyond checking technical requirements.

## 7. Q&A: Editing Assets and Combining Asset Packs
*Approximately 1:19:50–1:28:15*

### Small generative edits can alter unrelated features

Joshua cautions that asking for one change may produce additional changes elsewhere in the image.

Approved assets can guide later generations, but repeated generation does not guarantee a steady improvement. Developers still need to inspect the results and decide whether another approach or manual editing would help.

### Multiple asset packs can work together

A game does not need to use one pack exclusively.

Joshua recommends choosing assets that already work reasonably well together, then strengthening consistency through shared filters, texture treatment, effects, and other deliberate modifications.

Those modifications also help establish an identity distinct from other games using the same packs.

## 8. Q&A: Agent Costs and Model Selection
*Approximately 1:28:15–1:35:25*

### Control how much context each agent receives

Joshua identifies duplicated context as a major source of token costs. Passing the entire conversation to every specialist can consume substantial tokens before useful work begins.

He recommends giving each agent the information required for its particular task and building that practice into the orchestration process.

He also suggests reviewing the system for unnecessary agents and other avoidable costs.

### Choose models according to their tasks

Joshua discusses using different models for different roles and considering smaller or local models for evaluation against clearly defined criteria.

He mentions orchestration tools, including Paperclip, for coordinating multiple models. He also notes that additional orchestration has its own token overhead, which needs to justify its cost.

## 9. Q&A: Developing a Game UI
*Approximately 1:35:25–1:41:25*

### Use generated layouts as a starting point

Joshua describes using Claude Design to explore layouts, colors, positioning, and some animation.

He then refines those layouts through repeated iteration, custom graphics, and manual adjustments. The initial generated interface often needs substantial work to reach the intended game aesthetic.

### Build reusable UI components

A successful button, panel, or other component should become part of the game’s shared design system.

Reusing approved components helps maintain consistency across screens and reduces repeated work.

### Direct the information design

Joshua warns that generated interfaces can contain excessive text and insufficient simplification.

Developers need to direct the use of icons, reduce clutter, and refine presentation. He emphasizes UI because players encounter it immediately and repeatedly throughout the game.
