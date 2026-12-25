---
name: game-accessibility-mod
description: Best practices and reference mods for building screen reader accessibility mods for games. Use whenever the user wants to make a game playable by blind or visually impaired players, start or extend a game accessibility mod, add speech output or keyboard navigation to a game, or make a game's menus, tooltips, maps or combat work with a screen reader such as NVDA or JAWS, even if they don't use the word "accessibility". Also use it for questions and bug reports about an existing accessibility mod, before changing anything.
---

# Screen reader game accessibility mods

The goal of this skill is to produce high-quality mods for making a game accessible with a screen reader. This means:

- Completeness: all screens and mechanics are covered, in order of what is most essential to play the game
- Equivalence: the experience of playing the game matches what a sighted player gets. The mod does not expose what the player should not be aware of, such as unexplored locations. It never plays the game for the player: if they can't react well, make the information earlier, shorter or easier to repeat. Never pause, choose or act for them, and don't offer that as an option, even one that's off by default
- Stability: screens are built from the game's own objects, and actions call the game's own code, in the ways that [reverse-engineering.md](references/reverse-engineering.md) allows. The mod never takes text or state from what the game draws, never clicks at a position that does not come from the item's own object, and never clicks to find out what is there. If no allowed way works, ask the user
- UI: everything that the player can do on the game's own screen can be found in the tab order, not only through a hotkey. The mod's own aids, such as a map cursor or scanner, may be keys alone. Information that can only be read doesn't need a tab stop if the player can find it another way: in a review buffer, or with a key that the mod's command list shows
- Speech: decide what to say from what a sighted player sees. Announcements are brief and put the part that varies first, e.g, "grass" rather than "plot grass". Leave out filler and routine key hints, but never leave out or reword the game's own information. Silence is a valid answer when it has one clear meaning, such as "wall" or "nothing happened". Choose the most common, least interesting case as the silent one. Silence is a fault when something changed, or when the player can't tell what it means. Queue speech by default, so that game events are not lost. A key press stops earlier speech: screen readers on Windows already do this, so the mod only needs to do it for voices it controls itself, such as a system voice
- Visual feedback: the focused element is always visible on the screen, with the tooltip that the mod reads for it. On a map, a cursor is drawn where the accessibility cursor is
- Restraint: add no setting, confirmation, warning, delay, key or text of the mod's own invention, see CODE-9 in [screens.md](references/screens.md). If something is dangerous, change the structure instead, such as where focus starts
- Multiplayer-ready: if the game supports multiplayer, nothing is hard-coded that would make it difficult to support
- Engineering: unit tests, no long source files that are difficult to maintain, and no duplication that lets the same thing be implemented in several ways

## Who does what

Building a screen means reading many files and images. Done in the main session, this fills its context, and rules are lost when it is compacted.

- The main session briefs, checks, commits and talks to the user. It does not build screens, nor the base of the mod in onboarding. It may change one behaviour of one existing screen directly, and hands over when that grows or needs more research than a few files
- A builder is a subagent of the type `game-accessibility:mod-builder`. It gets one screen, or two or three that share code, and writes the notes after each one. If it has open questions, it builds what does not depend on them and returns; continue the same builder after the answers. If the approach changes, start a new one
- A reviewer is a subagent of the type `game-accessibility:mod-reviewer`, always a new one that did not build what it reviews
- Both have their own instructions and read the rules themselves. Don't repeat, summarize or narrow the rules in a brief. It only has:
  - the screens or parts, and what is wanted. For a review, also pass A, B or both, and whether it is everything or only a change, with the commit or diff
  - the user's own words, quoted, with your interpretation marked as such
  - the notes in `llm_docs/systems` that apply, and the reference mod
  - whether it may use the game, and which files others are working on
- If these types do not exist, the plugin is not installed: tell the user instead of using another type
- Only one agent at a time uses the game, unless the user allowed [several instances](#testing). This is no reason to build in the main session: work that only needs source, such as pass A of a review, comparing with the reference mod or listing the game's input handlers, runs in parallel meanwhile

## Deciding, and asking the user

For every design question, whatever it is about (keys, what is spoken and when, layout, confirmations, settings, what to leave out), go through this in order:

1. The user's earlier answers, in `llm_docs/decisions.md`. An answer about one kind of control holds for all controls of that kind in the mod. Using it for something else is your own choice: say so, and do not record it as agreed
2. For information, a state or a control: does the game show it here? If not, the mod does not add it
3. If the game shows it, or it is one of the mod's own aids (cursor, scanner, buffers, coordinates): do what the reference mod does, see "Following a reference mod" in [example-mods.md](references/example-mods.md). Where it disagrees with [screens.md](references/screens.md):
   - if a fact about this game makes one of the two unsuitable, the game decides. The fact is something that the game's code or a screenshot shows: write it in the notes with its source, and tell the user
   - otherwise screens.md decides the structure (tab stops, order, rows, regions), the controls as listed in UI-9 and the coordinates in UI-8, and the reference mod decides what is said and the other keys inside a stop
4. Only what is still open is a question for the user. Ask it before building, and say what the game shows, what the reference mod does, and why that does not settle it

Always ask about: a difference from the reference mod that step 3 does not settle; leaving out one of its features, also when it is only left out for now; how each range is announced; and the choices for main screens in "Following a reference mod".

Ask questions together. For each, say what the player does, what they would hear with each answer, and your recommendation. Don't use names from the code.

If the user said that you should work autonomously, take the answer that this order supports best, write it to `llm_docs/questions.md` with the question and what another answer would change, and go on. The choices for main screens are written there before building. Such a default never makes an exception to a rule of this skill, and does not count as agreed by the user. What needs their agreement, such as a click that reverse-engineering.md only allows with it, accepting a broken rule, an install or several instances, is left out and written there too. Reviews are still done. When the user is back, ask these questions first.

## Workflow

Onboarding is something that the user explicitly asks for: follow [onboarding.md](references/onboarding.md). If there is no mod yet and the user asks for a screen, say that onboarding comes first, and ask. For a mod whose `CLAUDE.md` does not say how to work with this skill, follow "Mods that already exist" there.

Before building a batch of screens, five at most, check in the roadmap that every built screen is reviewed. If not, review those first, until each broken rule is fixed or accepted by the user. A screen whose `review.md` is missing or has open rules counts as built, whatever the roadmap says. Research for the next screens may go on meanwhile.

Then, for each screen or mechanic that the user names, or that is next in the roadmap:

1. Research: the builder copies [notes-template.md](references/notes-template.md) to `llm_docs/screens/<screen>/notes.md`, or reads the notes that exist and adds what they lack, and fills in the lists from screenshots, the game's code and the reference mod. New screenshots are saved beside the notes. Use the dev server and the saves in `llm_docs/saves` to get to the screen
2. Plan the layout from the rules in [screens.md](references/screens.md), and settle the questions as described above
3. Build it without waiting for approval of the plan, except for open questions. If a new one comes up, ask then
4. Test it in the running game: fill in what is expected in each situation before testing, then what was observed. Run the unit tests as well. If something fails only in the test setup, fix the setup, not the mod, and tell the user
5. The main session sets the screen to "built" in the roadmap, and has it reviewed, see [Reviews](#reviews)
6. Update the notes, the roadmap and the player's guide in the same commit as the change. What applies beyond this screen goes in `llm_docs/systems`, and rules that prevent a mistake from being repeated in `llm_docs/mistakes.md`

Every change to what the player hears or presses is reviewed, whatever its size. For a small one, the reviewer only answers the rules that it can affect.

For a question or a bug report, read the notes of the screen and the rules first, as the behaviour may be intended. If it is a fault, add a row for it to the notes, fix it, test it, and have the change reviewed like any other.

## Reviews

- The roadmap shows each screen as not started, built or reviewed. "Reviewed" links to its `llm_docs/screens/<screen>/review.md`. Screens that existed before this skill was added are shown as "before this workflow". They do not hold up new screens, but the parts that a change touches are reviewed like any other change, and the roadmap names them
- Parts that many screens are built from, such as a dialog, a table or a list of items, get one review each in `llm_docs/systems/reviews/<part>.md`
- Pass A is answered from the code, and may run while another agent uses the game. Pass B is answered in the running game, after the findings of pass A are fixed. Pass A alone never makes a screen reviewed
- "accepted" is a broken rule that the user agreed to, with a link to the decision about this very use. A session never accepts for the user
- A finding is closed by a reviewer, never by the one who fixed it
- A screen is reviewed when every rule has an answer with evidence, and each broken one is fixed or accepted
- A change to a reviewed screen sets it back to "built", until a reviewer has answered the rules that the change can affect again. When a shared part changes, its own review is checked again, and the screens that use it are looked at for what the change can affect

## Reporting to the user

- Describe each item by what the player does, what they hear now and what they would hear. Give a short list of steps to try with their screen reader
- "Not tested" is only for what cannot be tested, with the reason. Test the rest
- Report everything that you noticed and judged acceptable, worked around, or left as it is, and every case where the mod stays silent on purpose
- Name a broken rule as such, and say what a review did not cover
- Before saying that something is finished, compare it with the list that defines it: the steps of onboarding, the inventory, or the rules of the review. Copy "unchecked" and "not seen" into summaries and handoffs, and check such things before relying on them

## Testing

- Use a separate profile or save folder if possible, so that the player's saves and settings are not changed. Otherwise, tell the player that their current saves will be used
- Test runs have no effects outside the game. Achievements, statistics and cloud saves are cut off. Before activating a control from a script, check in the code what it does, and do not activate ones that open a store page, buy, post or send something, unless the user agrees
- Send keys with the dev server's helper that names the control that must have focus, and that refuses to press if another one has it
- Run one instance of the game. Several speed up testing, but may not work or may be too much for the system, so they need the user's permission: ask once when testing holds up the work, and write the answer in `CLAUDE.md`, with how to start them

## References

After a compaction, read this file and the one for the current step again from disk. What is restored by itself may be outdated, and leaves out the references.

| File                                                        | Read when                                                                                                   |
| ----------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------- |
| [screens.md](references/screens.md)                         | before any change to a screen, however small: the design rules and the notes                                |
| [reverse-engineering.md](references/reverse-engineering.md) | before reading anything from the game or activating anything in it                                          |
| [example-mods.md](references/example-mods.md)               | before designing something that an existing mod may have solved, and before copying code                    |
| [onboarding.md](references/onboarding.md)                   | setting up a new mod, or using this skill in a mod that already exists                                      |
| [notes-template.md](references/notes-template.md)           | copy it for the notes of a new screen                                                                       |
| [review-template.md](references/review-template.md)         | the reviewer copies it for the review of a screen or shared part                                            |
| [claude-md-template.md](references/claude-md-template.md)   | copy it for the mod's `CLAUDE.md`                                                                           |
