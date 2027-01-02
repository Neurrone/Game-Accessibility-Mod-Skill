---
name: game-accessibility-mod
description: Best practices and reference mods for building screen reader accessibility mods for games. Use whenever the user wants to make a game playable by blind or visually impaired players, start or extend a game accessibility mod, add speech output or keyboard navigation to a game, or make a game's menus, tooltips, maps or combat work with a screen reader such as NVDA or JAWS, even if they don't use the word "accessibility". Also use it for questions and bug reports about an existing accessibility mod, before changing anything.
---

# Screen reader game accessibility mods

The goal of this skill is to produce high-quality mods for making a game accessible with a screen reader. This means:

- Completeness: all screens and mechanics are covered, in order of what is most essential to play the game
- Equivalence: the player learns what a sighted player sees, and nothing that they should not be aware of, such as unexplored locations. The mod never pauses, chooses or acts for the player, and doesn't offer that as an option either, even one that's off by default. If they can't react well, make the information earlier, shorter or use a sound cue
- Stability: screens are built from the game's own objects, and actions call the game's own code, only in the ways that [reverse-engineering.md](references/reverse-engineering.md) allows.
- UI: everything that the player can do on the game's own screen can be found in the tab order, not only through a hotkey. The mod's own aids, such as a map cursor or scanner, may be keys alone. Information that can only be read doesn't need a tab stop if the player can find it another way: in a review buffer, or with a key that the mod's command list shows
- Speech: announcements are brief and put the part that varies first, e.g, "grass" rather than "plot grass". Leave out filler and routine key hints, but never leave out or reword the game's own information: long tooltips may be left to the review buffer by a setting, see PLAY-4 in [screens.md](references/screens.md). Silence is a valid answer when it has one clear meaning, such as "wall" or "nothing happened". Choose the most common, least interesting case as the silent one. Silence is a fault when something changed, or when the player can't tell what it means. Queue speech by default, so that game events are not lost. A key press stops earlier speech: screen readers on Windows already do this, so the mod only needs to do it for voices it controls itself, such as a system voice
- Restraint: the mod adds nothing of its own invention, see CODE-9 in [screens.md](references/screens.md). If something is dangerous, change the structure instead, such as initial focus for a screen

## Who does what

- The main session briefs, checks and talks to the user, and commits its own changes. It does not build screens, nor the base of the mod in onboarding, as this fills context. It makes small changes to existing screens directly, unless they need research in more than a few files
- A new or rebuilt screen goes through these subagents, one after the other, each always a new one. [How much to check](#how-much-to-check) says which screens need the reviewer:
  - `game-accessibility:mod-builder` reads the game's code, and writes the notes and the code, with unit tests, without the game
  - `game-accessibility:mod-tester` tests a finished group of screens in the game and fixes it
  - `game-accessibility:mod-reviewer` reviews what needs a review in the tested group
- Only a screen that is too large for one builder, such as the main screen of combat, first goes to `game-accessibility:mod-researcher`, which writes the notes. First consider dividing the screen between two builders instead
- They hand over in files only: the notes with their "Open" list, the commit, and `test-output/<screen>.md`. No agent waits for another or for the user, and none is continued later, as that costs as much as reading its whole conversation again: start a new one
- They read the rules themselves. Don't repeat, summarize or narrow the rules in a brief. It only has:
  - the screen or parts, and what is wanted. For a review, also pass A, B or both, and whether it is everything or only a change, with the commit or diff
  - the user's own words, quoted, with your interpretation marked as such
  - the notes in `llm_docs/systems` that apply, and the reference mod
  - whether it may use the game, how to reach the states it needs, and which files others are working on
- For a fix or another small change, one builder does everything, including the test. Say so in the brief
- If these types do not exist, the plugin is not installed: tell the user instead of using another type
- Only one agent uses a copy of the game at a time. Start an agent that needs the game only when a copy is free, never one that has to wait for it
- Work on one screen at a time, unless the user wants more. Then the next group may be built while one is tested, if neither changes the shared code. Only one agent changes shared code at a time, and the next builder starts from the tester's commit

## Deciding, and asking the user

For every design question, whatever it is about (keys, what is spoken and when, layout, confirmations, settings, what to leave out), go through this in order:

1. The user's earlier answers, in `llm_docs/decisions.md`. An answer about one kind of control holds for all controls of that kind in the mod. Using it for something else is your own choice: say so, and do not record it as agreed
2. For information, a state or a control: does the game show it here? If not, the mod does not add it
3. If the game shows it, or it is one of the mod's own aids (cursor, scanner, buffers, coordinates): do what the reference mod does, see "Following a reference mod" in [example-mods.md](references/example-mods.md). Where it disagrees with [screens.md](references/screens.md):
   - if a fact about this game makes one of the two unsuitable, the game decides. The fact is something that the game's code or a screenshot shows: write it in the notes with its source, and tell the user
   - otherwise screens.md decides the structure (tab stops, order, rows, regions), the controls as listed in UI-9 and the coordinates in UI-8, and the reference mod decides what is said and the other keys inside a stop
4. Only what is still open is a question for the user. Ask it before building, and say what the game shows, what the reference mod does, and why that does not settle it

Always ask about: a difference from the reference mod that step 3 does not settle; leaving out one of its features, also when it is only left out for now; and the choices for main screens in "Following a reference mod".

A reply to a proposal that says something else is no yes: build only what it says, and ask again about the rest.

Ask questions together. For each, say what the player does, what they would hear with each answer, and your recommendation. Don't use names from the code.

If the user said that you should work autonomously, take the answer that this order supports best, write it to `llm_docs/questions.md` with the question and what another answer would change, and go on. The choices for main screens are written there before building. Such a default never makes an exception to a rule of this skill. What needs their agreement, such as a click that reverse-engineering.md only allows with it, accepting a broken rule, an install or several instances, is left out and written there too. Reviews are still done. When the user is back, ask these questions first.

## Workflow

Onboarding is something that the user explicitly asks for: follow [onboarding.md](references/onboarding.md). If there is no mod yet and the user asks for a screen, ask if they would like to be onboarded. For a mod whose `CLAUDE.md` does not say how to work with this skill, or which development tools the mod has and which the user declined, follow "Before the first change" in [existing-mods.md](references/existing-mods.md) before other work.

In a mod that was started without this skill, "How much to do" in [existing-mods.md](references/existing-mods.md) says for every task what a fix, a new screen or an audit includes. Read it also when the mod's `CLAUDE.md` is already filled in.

The shared parts and the first screen of each kind come first, as every later screen copies their faults:

1. Shared parts, such as the controls of UI-9, tables, dialogs, the map cursor, and what reads items or reports changes, are built, tested and reviewed before the screens that use them. A `mod-tester` tries them once by themselves, on a screen that has them. Do this also in an existing mod, before the next screen, for the shared parts that it will use and that were never tested this way
2. One screen of each kind, such as a menu, a list with details or a map, is built, tested and reviewed before others like it

The other screens are built in groups of what the player uses together, such as all parts of combat, or up to five smaller screens. For the group:

1. List the screens, and settle the known questions about all of them with the user as described above. For a new kind of screen, this includes the comparison with the reference mod
   - Check that `llm_docs/systems/game-access.md` says how the mod reads and activates each kind of screen and control in the group, and how the game receives keys. Have what is missing found out as in step 5 of [onboarding.md](references/onboarding.md), also in an existing mod, and only for this group. If the mod's present way breaks a rule of [reverse-engineering.md](references/reverse-engineering.md), don't copy it: ask the user whether to change it now, or only use the right way in new screens
   - List the states that the group needs, and have the missing ones made before it is built

Then for each screen, with its last finished step in the roadmap:

2. If the screen is too large for one builder, have it researched. Then check that the notes have every view of the screenshots, and settle the new questions
3. Build, following [screens.md](references/screens.md), without waiting for approval of the plan. Settle the questions that the builder returns before testing

And for the group again:

4. Test it as a whole, including what happens between its screens. A group that is too large for one tester is divided by situation, such as the player's turn and the enemies' turn, not by screen. Read the report and "Open", see [No loose ends](#no-loose-ends). A fault that the tester could not fix goes to a new builder, and then to a new tester for what it touches. If it fails again, look for the cause yourself instead of starting a third round
5. Review what needs it, see [How much to check](#how-much-to-check). Fix the findings together, and have them closed, see [Reviews](#reviews)
6. What applies beyond a screen goes in `llm_docs/systems`, and rules that prevent a mistake from being repeated in `llm_docs/mistakes.md`

Each change is committed together with its notes, roadmap and player's guide, as far as its level in [How much to check](#how-much-to-check) asks for them. Start the next group when no finding that blocks is left in the last one, and its screens without a review are tested.

For a question or a bug report, read the notes of the screen and the rules first, as the behaviour may be intended. If it is a fault, reproduce it, fix it everywhere it occurs, and test the fix.

Before the first edit of code for a fix or change, except at the lowest level of [How much to check](#how-much-to-check), tell the user in a short message:

- the reference files that you read for it, by name. Read every one whose "Read when" below applies
- the cause, with the steps that reproduce it
- whether it is a fix or a design change, see "How much to do" in [existing-mods.md](references/existing-mods.md)
- for a design change: what the reference mod does, with the file and line, and what differs in your plan

If a question for the user is open, ask it and wait, unless they said that you should work autonomously.

### No loose ends

Many faults get through because an agent sees them and goes on: "seems acceptable", "I'll look at that later", "not verified", "hard to set up".

- Write each of these under "Open" in the screen's notes at the moment it comes up: anything odd in a test, a case not tried, a plan put off, a state that was hard to reach, a silence, a guess
- Before the review, each one is fixed, tested, or put to the user. An oddity may be explained away only with the place in the game's code that causes it. A doubt about what the player hears is settled by trying it in the game, not by reading. For any other doubt, use the cheapest method, see "What to test" in [testing.md](references/testing.md)
- When a screen is built or rebuilt, every fault that a player can meet on it is part of the task, also if the cause is older or in a shared part. This wins over a general instruction to leave existing faults alone. Fix it in the shared part, and try the fix on the other screens that use that part. Only a fault that cannot be met on this screen is reported without fixing it
- What truly cannot be tested stays there with the reason, and the user is told

## How much to check

Check in proportion to the worst that a fault could do to the player, and to how new the code is. Name the level in the brief or in your message to the user:

| What is done | Checks |
| --- | --- |
| A small change whose fault would be heard at once and lose nothing, such as wording, order, or joining two lines | One build, and the one to three cases that it changes, heard in the game. Unit tests only if they cover the changed code |
| A fix or change whose fault could mislead the player unnoticed, such as a wrong number or target or a missing event, or that is in a shared part | One case for each path through the changed code, heard in the game, for a shared part on one screen of each kind that it affects. A unit test or comparison script for its logic. No tester, no reviewer |
| A new screen of a kind that was already reviewed, made of reviewed shared parts | `mod-tester`. The main session reads the recorded speech. No reviewer |
| A shared part or the first screen of a kind, a main screen such as combat or the map, and everything that can reveal hidden information, lose progress or crash the game | `mod-tester`, then `mod-reviewer` with both passes |

- **This is also the most to do.** Go beyond it only if you can name a fault that it would miss. A fault that you find on the way raises the level only for the part that it is in
- The work around a change follows the level too. At the lowest one, there is no plan for the user to read, no comparison with the reference mod, no roadmap entry and no evidence file: only the user's decision is written down, and the guide and notes corrected where they are now wrong
- Several small changes share one run of all unit tests and scripts, at the end of the session or before a release. Reload the mod instead of restarting the game
- Which cases to try, and how: equivalence partitioning with the cheapest method, see "What to test" in [testing.md](references/testing.md)
- One round of test, fixes and closing is enough. A second one needs a fault that was still there after the fix
- If you can't tell which row applies, take the higher one for hidden information, progress and crashes, and the lower one for everything else
- The checks are about the mod's faults. They don't replace looking at a screen as its player: whoever tests also says what was too long, repeated or tiring to hear, also if it follows every rule

## Reviews

- The roadmap shows each screen as not started, researched (only if a researcher did it), built, tested or reviewed. A screen that needs no review is finished when it is tested. "Reviewed" links to its `llm_docs/screens/<screen>/review.md`. Screens that existed before this skill was added are shown as "before this workflow"
- A shared part gets one review in `llm_docs/systems/reviews/<part>.md`. Screens that use it do not answer the same rules again
- A reviewer gets one group of screens, or a part of a large one, and answers both passes before anything is fixed: pass A from the code, pass B in the running game. If no copy of the game is free, a reviewer may do pass A alone meanwhile
- **Blocks**: a finding that a player would notice, that may crash the game or lose progress, or that breaks CODE-1, CODE-2 or CODE-5 to CODE-9. **Tidiness**: everything else, such as duplicated code, long files or missing unit tests. Collect tidiness, and fix it together before a release
- Wrong findings have broken working code. Before passing on one that contradicts a decision, the reference mod or how the game behaves, check it yourself, or ask the user. One about what is heard that was only read in the code is reproduced in the game before it is fixed
- A finding about hidden information, lost progress or a crash is closed by a reviewer, never by the one who fixed it. One reviewer checks all of these in a batch together. The main session closes the others, by comparing the speech before and after the fix
- "accepted" is a broken rule that the user agreed to, with a link to the decision about this very use. A session never accepts for the user
- A screen is reviewed when every rule of both passes has an answer with evidence, and each finding that blocks is fixed or accepted
- After a batch, tell the user which rules were broken on several screens and why, and suggest a change to the skill if one would have prevented it

### Changes to what was already reviewed

- For a fix or small change, the main session compares the speech before and after with what was asked for. It gets a review of its own only if it can reveal hidden information, lose progress or crash the game, if it changes how keys or the focus work on several screens, or if it builds or rebuilds a shared part
- The brief of such a review names the doubts to check, and at most three screens. It is pass A only, unless a doubt can only be settled in the game. The reviewer answers only these doubts and the rules that they are about
- Fixes often bring in new faults. Above the lowest level, test each path that a fix touches, not only the case that was reported

## Reporting to the user

- Describe each item by what the player does, what they hear now and what they would hear. Give a short list of steps to try with their screen reader
- Give evidence, not verdicts: "works" and "verified" are only used with the speech that shows it
- "Not tested" is only for what cannot be tested. Test the rest
- Report everything that you noticed and judged acceptable, worked around, or left as it is, every case where the mod stays silent on purpose, what was not tested with the reason, and what a review did not cover. Name a broken rule as such
- Before saying that something is finished, compare it with the list that defines it: the steps of onboarding, the inventory, or the rules of the review. Copy what is open or "not seen" into summaries and handoffs, and check such things before relying on them

## References

After a compaction, read this file and the one for the current step again from disk. What is restored by itself may be outdated, and leaves out the references.

| File                                                        | Read when                                                                                |
| ----------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| [screens.md](references/screens.md)                         | before any change to a screen, however small: the design rules and the notes             |
| [testing.md](references/testing.md)                         | before testing in the game: how to run tests, and the cases to try                       |
| [maps.md](references/maps.md)                               | before work on a map: how ranges and areas are announced                                 |
| [reverse-engineering.md](references/reverse-engineering.md) | before reading anything from the game or activating anything in it                       |
| [example-mods.md](references/example-mods.md)               | before designing something that an existing mod may have solved, and before copying code |
| [onboarding.md](references/onboarding.md)                   | setting up a new mod                                                                     |
| [steam.md](references/steam.md)                             | before writing or changing the launch script of a game from Steam                        |
| [existing-mods.md](references/existing-mods.md)             | before any fix, new screen or audit in a mod that was started without this skill         |
| [notes-template.md](references/notes-template.md)           | copy it for the notes of a new screen                                                    |
| [review-template.md](references/review-template.md)         | the reviewer copies it for the review of a screen or shared part                         |
| [claude-md-template.md](references/claude-md-template.md)   | copy it for the mod's `CLAUDE.md`                                                        |
