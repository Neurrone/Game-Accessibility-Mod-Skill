# <Mod name>

This is a screen reader accessibility mod for <game>, <genre, single player or multiplayer>. <Engine and language of the game, language of the mod>

## How to work here

Before the first change, even if the session began as a question, and after every compaction, load the skill `game-accessibility:game-accessibility-mod`, and read the reference file for the current step. After a compaction, also read its `SKILL.md` again from disk, as the loaded text may be outdated. If the skill does not exist, the plugin is not installed: tell the user. In summaries of a session, don't restate the skill's rules: write "read SKILL.md again" and each screen's current step.

- The main session briefs, checks, commits and talks to the user. Subagents of the types `game-accessibility:mod-builder` and `game-accessibility:mod-reviewer` build and review screens
- What is done and what is next, and which screens are reviewed: `docs/roadmap.md`
- What the user decided, in their own words: `llm_docs/decisions.md`. It wins over the notes, the skill and the reference mods
- Questions that were answered by assumption, only while the user said to work without them: `llm_docs/questions.md`. They are not agreed: when the user is back, ask them first
- Mistakes of earlier sessions and how to avoid them: `llm_docs/mistakes.md`. Read it before starting
- What is known about each screen: `llm_docs/screens/<screen>/notes.md`. Things that several screens share: `llm_docs/systems`
- Saves for testing: `llm_docs/saves/readme.md`. Load one instead of staging the state again
- Player's guide: `docs_src/`
- Commit as needed, without asking and without pushing. Changes to the skill are never committed, and only made if the user asks for them

## Reference mods

<Fill in from "Which mod for what" in the skill's `references/example-mods.md`>

- Code and architecture: <mod>
- Shared interface, announcements and sounds: <mod>
- Map and genre features, including their keys: <mod>

## Commands

- <Decompiling: script, where the source is. `decompiled` and `.env` are never committed>
- <Test run: launch script, muted, with the sandbox>
- <Dev server: address, routes, and the key helper that names the control that must have focus>
- <Unit tests>
- <Installing the mod for playing. Do this yourself after testing>
- A running game can be live reloaded without asking. <How. When a restart is needed instead>
- <Building the guide>
- Instances of the game: one, <or what the user allowed, and how to start them>

## Structure

<Folders and main files of the mod, one line each>

## Rules of the user

<Only what the user said and what holds for the whole mod>

## Rules added by a session

<Each with the reason. They may not contradict the skill: if one seems to, the skill applies, and the user is asked>

## Never do this in tests

- <Controls that open web pages or a store, buy, post or send something>

## Keeping the documents up to date

In the same commit as the change:

- Read a screen's `notes.md` before changing it. Update its lists and situations, and check the rows again that the change can affect
- A change to what the player hears or presses sets the screen back to "built" in the roadmap, until a reviewer has checked the affected rules
- Facts about a screen go in its notes, facts that several screens share in `llm_docs/systems`. Correct notes that turned out to be wrong, and mark what is only known from the code as "not seen"
- When the user decides something, add their words to `llm_docs/decisions.md` and remove the question from `llm_docs/questions.md`
- When the user corrects you, or a wrong assumption cost time, add the rule to `llm_docs/mistakes.md`
- When a state took effort to reach, save it in `llm_docs/saves`
