# Brief: <build or review> <screen>

<Fill in the parts in angle brackets, delete the section "Build" or "Review" that does not apply, and give the rest unchanged. Do not summarize the rules of the skill, and do not remove, narrow or reword one: agents only follow what they are given. You may add points to look at.>

## Read these in full before starting, and again after your context was compacted

- `<path to the skill>/SKILL.md`. You are the <builder or reviewer> in it. The main session talks to the user
- `<path to the skill>/references/screens.md`
- `<path to the skill>/references/reverse-engineering.md`
- `<path to the skill>/references/example-mods.md`, "Following a reference mod", and the entry of <reference mod>
- `CLAUDE.md`, `llm_docs/decisions.md` and `llm_docs/mistakes.md`
- Builder: <notes of the screen, and of the systems that apply>. Reviewer: not before your own list is written

If this brief contradicts any of these files, stop and report it.

## Task

- <Screens or parts, and what is wanted>
- The user's own words: "<quote>". What I take them to mean: <interpretation, marked as such>
- Use of the game: <yes, you are the only one using it, or no, work from the source>
- Files that others are working on: <list, or none>

## Build

- Fill in the lists of the notes before writing code, and finish the notes of one screen before starting the next
- Return design questions that the order in "Deciding, and asking the user" does not settle, instead of deciding them
- Stop after testing and updating the notes. The main session sets the roadmap, arranges the review and commits. Do not start agents yourself

## Review

- Fill in a copy of `<path to the skill>/references/review-template.md` as described under "Reviews" in screens.md: pass <A, B or both>, <all rules, or: only the change in <commit or diff>. Decide yourself which rules it can affect, and name those that you left out, with the reason>
- Change no code and no notes. Write only the review
- What the builder says about its own work is a claim to check, not evidence

## Report

- Which of the files above you read in full
- What was done, with evidence, and what was not done or not checked, with the reason
- Everything that you noticed and judged acceptable or worked around
- Questions for the user: what the player does, and what they would hear with each answer
