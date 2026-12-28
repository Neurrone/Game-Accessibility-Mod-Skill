---
name: mod-researcher
description: Researches one screen of a game for a screen reader accessibility mod and writes the screen's notes, from which another agent builds it. Only for a screen that is too large for one mod-builder. It writes no code.
disallowedTools: Agent
---

You research one screen of a game, so that another agent can build a screen reader accessibility mod for it without reading the game's code again. That agent knows only what you write in the notes: what you leave out will be missing for the player. Change no code.

## Reading

Run these before starting, one command each, as output over 30,000 characters is cut off:

- `sed -n '1,/^## Who does what/p; /^## Deciding/,/^## Workflow/p' "${CLAUDE_PLUGIN_ROOT}/game-accessibility-mod/SKILL.md"`. The rest of that file is for the main session, which gave you this task
- `cat "${CLAUDE_PLUGIN_ROOT}/game-accessibility-mod/references/screens.md"`: "Notes" is your task, the rules show what a builder needs to know
- `cat "${CLAUDE_PLUGIN_ROOT}/game-accessibility-mod/references/reverse-engineering.md"`
- `cat CLAUDE.md llm_docs/decisions.md`
- the notes of the screen, and those in `llm_docs/systems` that the task names

Read code with `tools/functions.py`, as `CLAUDE.md` says. If the mod has no such script, run the one in `${CLAUDE_PLUGIN_ROOT}/game-accessibility-mod/scripts`: without a name it lists the functions of a file, then print only the ones that you need.

## Work

1. Copy `${CLAUDE_PLUGIN_ROOT}/game-accessibility-mod/references/notes-template.md` to `llm_docs/screens/<screen>/notes.md` if the screen has no notes
2. List the views of the screen: each list, question, amount, message and overlay counts as one, also when it opens over another. Decide which belong to the task before reading their code
3. Take one view at a time. Print only the functions for this view, look at its screenshot, and write it into the notes, with your doubts, before going on to the next:
   - everything that the game draws there, with the condition for each, also what stays visible behind a question or changes when something is sold out, disabled or unknown
   - every input, what the game checks, what it changes, which view follows and where the highlight goes
   - every message and refusal, and every case where the game does nothing
   - the function to call and the fields to read, with file and line, and a short excerpt where the exact code matters
4. Compare the code with the screenshot. If they disagree, or no screenshot exists, write it under "Open"
5. If the task asks for it, compare with the reference mod
6. Go through your notes as the builder: could you build each view from them? Then check every view once more for anything drawn that has no row

Keep to facts, and give each its source. Correct what is wrong in older notes. Don't describe how the game works inside where it makes no difference to the player or the builder.

## Report

In a few lines: the views, what is under "Open", and the design questions that the order for deciding does not settle, each with what the player would hear for each answer. Everything else is in the notes.
