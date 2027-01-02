# <Mod name>

This is a screen reader accessibility mod for <game>, <genre, single player or multiplayer>. <Engine and language of the game, language of the mod>

## How to work here

Before the first change, even if the session began as a question, and after every compaction, load the skill `game-accessibility:game-accessibility-mod`, and read every reference file whose "Read when" in it applies to the task. After a compaction, also read its `SKILL.md` again from disk, as the loaded text may be outdated. If the skill does not exist, the plugin is not installed: tell the user. In summaries of a session, don't restate the skill's rules: write "read SKILL.md again" and each screen's current step.

- The main session briefs, checks and talks to the user. Subagents of the types `game-accessibility:mod-builder`, `mod-tester` and `mod-reviewer` build, test and review screens, one after the other. "How much to check" in the skill says what needs a review
- <Only for a mod that was started without the skill, otherwise remove this line:> This mod was started without the skill. Before every fix, new screen or audit, read "How much to do" in the skill's `references/existing-mods.md`
- What is done and what is next, and which screens are reviewed: `docs/roadmap.md`
- What the user decided, in their own words: `llm_docs/decisions.md`. It wins over the notes, the skill and the reference mods
- Questions that were answered by assumption, only while the user said to work without them: `llm_docs/questions.md`. They are not agreed: when the user is back, ask them first
- Mistakes of earlier sessions and how to avoid them: `llm_docs/mistakes.md`. Read it before starting
- What is known about each screen: `llm_docs/screens/<screen>/notes.md`. Things that several screens share: `llm_docs/systems`
- States for testing: `tools/states.txt`, with the saves described in `llm_docs/saves/readme.md`. Use one instead of staging the state again, and add one when a state took effort to reach
- Recorded speech of tests: `test-output/<screen>.md`
- Player's guide: `docs_src/`
- Commit as needed, without asking and without pushing for them

## Reference mods

<Fill in from "Which mod for what" in the skill's `references/example-mods.md`>

- Code and architecture: <mod>
- Shared interface, announcements and sounds: <mod>
- Map and genre features, including their keys: <mod>

## Commands

- <Decompiling: script, where the source is. The game's folder is in `game.props`. Neither is committed>
- <Test run: launch script with `start --enable-sandbox --muted`, `stop` and `restart`. Tests may run in the installation that the player starts, but leave nothing behind that changes how it starts: the launch script removes its settings as soon as the game has read them, and `stop` removes them if a start was interrupted. `--disable-sandbox` uses the player's own saves and account, only when the user asks for it>
- <Dev server: address, the ten ports reserved for this mod, and routes>
- <Driving the game: `tools/driver.py`, with an example>
- Development tools: <which of those in the skill's `references/onboarding.md` work, which are missing and why, and which the user declined, with the date>
- Reading code: `python tools/functions.py <file>` lists its functions, `<file> <name>` prints one, `<folder> "find:<text>"` says in which functions a text is. List first, then print only the functions that you need. Of one over 250 lines it prints an outline: read only the parts that matter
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

- A screen's `notes.md`: read it before changing the screen, correct what turned out to be wrong, and mark what is only known from the code as "not seen". What is odd, not tried or put off goes under "Open" at once. Facts that several screens share go in `llm_docs/systems`
- `docs/roadmap.md`: a change that needs its own review, see "Reviews" in the skill, sets the screen back to "built" until it is done
- `llm_docs/decisions.md`: the user's words when they decide something. Remove the question from `llm_docs/questions.md`
- `llm_docs/mistakes.md`: a rule when the user corrects you, or a wrong assumption cost time
