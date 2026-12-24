---
name: game-accessibility-mod
description: Best practices and reference mods for building screen reader accessibility mods for games. Use whenever the user wants to make a game playable by blind or visually impaired players, start or extend a game accessibility mod, add speech output or keyboard navigation to a game, or make a game's menus, tooltips, maps or combat work with a screen reader such as NVDA or JAWS, even if they don't use the word "accessibility".
---

# Screen reader game accessibility mods

The goal of this skill is to produce high-quality mods for making a game accessible with a screen reader. This means:

- completeness: all screens and mechanics are covered, in order of what is most essential to play the game
- Equivalence: the experience of playing the game matches what a sighted player gets. This also means that the mod does not expose info that the player should not be aware of, such as unexplored locations. Before working on a map or anything else with hidden information, write down the game's visibility rules in `llm_docs/systems`: what the player sees now, what they remember from earlier, and what is never shown. The mod never plays the game for the player. If the player can’t react well, make the information earlier, shorter or easier to repeat. Never pause, choose or act for them, and don’t offer that as an option, even one that’s off by default.
- Stability: actual game's code is used whenever possible, e.g when activating a menu item or reading combat events. Call the same entry point as the player's click or key press. If that entry point can't be used, e.g, because it depends on the mouse position, reproduce everything it does before and after the action. No workarounds like pointing the cursor to specific positions on the screen and clicking in hope that element is the right one are allowed
- UI: screen modelling that avoids unneeded reliance of functions that can only be triggered via hotkeys. Most functionality discoverable in the tab order. Ensure the mod doesn't cache UI state across frames that could cause staleness bugs
- Speech: Decide what to say from what a sighted player sees. announcements are brief and put the part that varies first, e.g, "grass" rather than "plot grass". Leave out filler and routine key hints, but never leave out or reword the game's own information. Silence is a valid answer when it has one clear meaning, such as “wall” or “nothing happened”. Choose the most common, least interesting case as the silent one. Silence is a fault when something changed, or when the player can’t tell what it means. Queue speech by default, so that game events are not lost. A key press stops earlier speech: screen readers on Windows already do this, so the mod only needs to do it for voices it controls itself, such as a system voice
- Visual feedback: as the mod's focused element changes, ensure that it is always visible on-screen and if there are tooltips that the mod reads for it, ensure those tooltips are also visible. When in the game map, ensure a cursor is drawn to indicate the location of the accessibility cursor as it moves.
- Multiplayer-ready: if the game supports multiplayer, the mod does not hard-code assumptions that would make it difficult to introduce multiplayer support
- Engineering best practices: unit tests, avoiding long source code files that are difficult to maintain, duplication that causes the same type of thing to be implemented multiple times leading to divergence

## Workflow

Because making a screen accessible requires reading many files and images which bloats context, do so in subagents and not the parent conversation. A subagent may work on multiple related screens.

1. Onboarding: this is something that the user will explicitly ask you to do. If the mod already exists but has no `llm_docs/screens`, and its `CLAUDE.md` does not say where the notes on screens are, follow "Repositories without this workflow" instead
2. The user prompts you to make screens or specific mechanics accessible, or may ask you to work from the roadmap.
3. You perform any needed research and ask any clarifying questions. Every design point that is genuinely unclear goes to the user before you build it, whatever it is about: keys, what is spoken and when, how a screen is laid out, confirmations, settings, or what to leave out. Do not settle it yourself and mention it afterwards. The same goes for every difference from the reference mod, see [Following the reference mod](#following-the-reference-mod). Ask such questions together, each with what the player would notice and your recommendation. Do not ask about what the reference mod, the game or the user's earlier answers already settle
4. The process of making each screen or mechanic accessible:

- Copy [notes-template.md](references/notes-template.md) to `llm_docs/screens/<screen>/notes.md` (e.g, `screens/main_menu` for the main menu screen) and fill it in during the steps below, as described in [screens.md](references/screens.md). If the screen already has notes, read them first, and add what they lack from the template
- Research the screen and decompiled code for it, and add what you find to the notes. Ensure you have an actual screenshot(s) to work from, if not see next item
- Launch the game and using the dev server, navigate to that screen, using the REPL or a saved game in `llm_docs/saves`
- Take screenshots of the screen and save them to `llm_docs/screens/<screen>` if needed
- If a reference mod has something similar, list and compare what it does before designing yours, as described in [Following the reference mod](#following-the-reference-mod)
- Together with the decompiled code if available, Model the screen, ensure every element of information on that screen is accessible to the user in tab order or a buffer or there is a hotkey to get that information. For events, ensure they are narrated, using the reference mods as examples. If the screen has multiple modes, tabs or overlays, ensure they are all accessible as well
- A mod option may depend on another only if that is clear to the player: say so in its label or tooltip, or make it unavailable while it has no effect. When adding to an existing setting, reconsider the whole setting instead of adding another option beside it
- Implement the model without waiting for the user's approval, except for the points in step 3. If a new one comes up while you work, ask then
- Fill in what is expected in each situation, then hot reload and verify using the dev server. The screen is done when:
  - Every requirement in the checks is done or not applicable, with what shows it, and no situation is unchecked. If only a part of the screen was worked on, this goes for that part. What cannot be checked is named to the user
  - Every element in the screenshot and decompiled code is reachable, including each mode, tab and overlay. Elements that the game shows only in some situations are reachable whenever it shows them, and not otherwise
  - The speech log shows the right text for moving through the screen, activating controls and any events, with nothing repeated or missing. If activating a control says nothing, the test has failed, even if the action worked
  - Every switching control was activated until it was back at its first state, with the control and with the game's key for it, and each state was spoken
  - Every key named in a hint, tutorial note or guide was pressed in the running game and did what the text says. A key in the game's input map may have no code that handles it. If a key does nothing in the game, do not mention it, and do not add it as a command of the mod without asking
  - The same thing is read the same way however the player gets to it: by moving, jumping, Tab and Shift+Tab, and closing a menu over it. Use one function for the text, and compare the speech of each way after every change to it
  - Actions changed the actual game state, not only what was spoken
  - Each new or changed mod setting was changed by itself from the defaults, in the options screen with the keyboard, and its effect was heard. Turning on several settings together from a script hides the ones that do nothing by themselves
  - Opening, closing and reopening the screen leaves focus in a sensible place, with no errors in the log
  - If the change affects how the mod holds or hooks game objects, going from the main menu into a game and back several times causes no crash or errors. Do this through the game's own menus with the keyboard, and at least once with the mod installed as a player would have it, without the dev server
  - Every item on the list of the reference mod's features behaves the same way, cannot apply to this game (with the reason in the notes), or differs in a way that the user agreed to. This includes differences that a reviewer found
  - Unit tests pass, with new tests for logic that doesn't depend on the game
- Review the changes adversarially with a separate subagent focusing on the above rules, and looking at the reference mods to see which missing features are applicable. The reviewer first makes their own list of behaviours from the reference mod's source and the game's input handlers, with a table of all keys, and only then looks at this mod and its notes, including whether the checks have everything on their own list, whether each requirement marked as done has something to show for it, and whether some of the rows are true in the running game, as reviewing the code alone does not show what is missing. They report what works differently as well as what is missing. Give them the rules, not your conclusions. A comparison with a reference mod is complete only after this, not when every item of your own list is done. Reviews may be done in batches of multiple screens at once if there are multiple screens being worked on
- Update the screen's notes and the roadmap. Keep the rows of what was fixed, as the next change is tested against them. Record findings that apply beyond this screen, such as the causes of crashes, engine quirks and approaches that failed, in `llm_docs/systems`. Put rules that must be followed to avoid them in `CLAUDE.md` or a document it points to, such as `llm_docs/mistakes.md`, so that future sessions see them. Copy anything marked as unchecked or not seen into handoffs and summaries with that mark, and check it before relying on it
- Give the user a short list of steps to try with their screen reader, and say what you could not verify. List every exception that you wrote into the code, such as a case where something is not announced, with what the player will not hear

## Repositories without this workflow

When this skill is added to a mod that already exists, do not run the onboarding or rearrange its documents. Before the first change:

1. Read `CLAUDE.md`, `AGENTS.md`, the documentation and recent commits. Find where the repository already keeps the same knowledge, such as a list of keys, decisions of the owner, notes about the game, a roadmap, or a list of known issues
2. Find out how to build, install, start and test the mod, whether there is a dev server or another way to send keys and read what was spoken, and whether tests can run without touching the player's saves
3. Tell the user in a short summary what you found, what is missing for this workflow, and what you suggest. Ask about these together:
   - where the notes go. Suggest `llm_docs/screens/<screen>/notes.md`, unless the repository has its own place for notes about screens
   - what to add from [onboarding.md](references/onboarding.md), such as a dev server or a muted launch
   - which reference mod to compare with, if the repository does not say
4. Add a pointer to `CLAUDE.md` that says where the notes are and to read this file, so that later sessions find them

Then treat every screen as one without checks, and create its notes when you first work on it. Link to existing documents instead of copying them: if there is already a table of keys or a list of decisions, "From" can name it, and "Decisions" is a link. Where a document and the running mod disagree, tell the user. Decisions of the owner in existing documents count as the user's decisions.

If the repository's own rules conflict with this skill, follow the repository's rules, and tell the user about the conflict.

## Multiple Instances

By default, run one instance of the game and offer to run more than one to speed up verification if it would be helpful. Only use multiple instances if the user gives permission, as the system may not be capable of running multiple instances of the game. For example, when delegating a large number of screens that need to be made available to multiple subagents and having each run its own copy of the game. Most games only allow a single-instance to run, so workarounds may be required. If the user has agreed to run multiple instances, update CLAUDE.md to mention this as well as how to launch multiple instances.

## Following the reference mod

Use the existing mod whose problems are most similar as the reference for how something is done and what features exist. For example, for a game with hex grids and tile-based combat on the world, refer to `Civ-V-Access`, or if it has elements of Heroes of Might and Magic, refer to `soc-access`. Players know its keys, wording and behaviour, so follow it unless this game gives a reason to differ and the user agrees. Do not judge alone whether a difference matters: differences are easily missed because they look like improvements. "Easier to remember", "simpler to implement" and "minor" are not reasons. Every case where this mod stays silent and the reference mod speaks is a difference to ask about too: "goes without saying", "redundant" and "it is said on the next move" are not reasons either.

1. List what the reference mod has in the area you are working on, from its source and docs, in the checks of the screen's notes: features, confirmations, settings with their choices, spoken texts, tests, and a table of every key beside this mod's, including keys it leaves unused on purpose, such as the arrow keys on a hex grid. Mark each item as include, not applicable (with the reason) or ask the user
2. Compare behaviour, not names. For each item, write down what the reference mod does in each situation, with its source file and line, and beside it what this mod does or will do. Situations include: nothing there, one thing, several things in the same place, an enemy, something already selected, nothing selected, a repeated press and the limits. For example, "Enter: implemented" is not an answer, while "Enter on a tile with a city and a unit: opens a list of both (file:line)" is. "Already covered" needs the same evidence
3. Ask the user before building about every difference in keys, behaviour, texts or settings, and every feature you would leave out. If a key clashes with the game or with this mod, propose a change to only that key, not the related keys. Record what was agreed and why under "Decisions" in the screen's notes; a note there or in the roadmap does not replace asking. Features that cannot apply to this game only need the reason in the notes, and replacing the reference mod's terms with this game's own terms is not a difference
4. For a map or another main screen that the player uses all the time, also show the user:
   - the table of keys, with every difference and clash
   - the kinds of things on the map, how many types of each there are, and the questions a player needs to ask about them, with the key, scanner category or survey that answers each. A question that needs several lists, or has no answer, shows what is missing
   - the categories and subcategories of a scanner or similar list beside the reference mod's, in order, with what each is grouped by
   - the order of the tab stops, with a reason for each position, see [ui.md](references/ui.md)
5. Reuse its texts, adapted to this game, and replicate its tests for the functionality you take

## Testing

- Use a separate profile or save folder for testing if possible, so that the player's saves and settings are not changed. Otherwise, let the player know that their current save files will be used; this is likely fine if the mod is in its early stages since no real gameplay would have occured
- Before activating controls from a script, check in the code what they do. Do not activate ones with effects outside the game, such as opening a store page, wishlisting, buying, posting or sending feedback, unless the user agrees. Check what the code behind them does instead
- Check what has focus before sending each key, rather than sending a fixed sequence that may land on the wrong control

## References

Read only the files relevant to the current task.

| File                                              | Read when                                                 |
| ------------------------------------------------- | --------------------------------------------------------- |
| [onboarding.md](references/onboarding.md)         | onboarding users: initial research and setting up the mod |
| [example-mods.md](references/example-mods.md)     | Looking for how an existing mod solved a similar problem  |
| [ui.md](references/ui.md)                         | how to model the game's screens                           |
| [screens.md](references/screens.md)               | before working on any screen                              |
| [notes-template.md](references/notes-template.md) | copy it for the notes of a new screen                     |

## Common mistakes

- Full-scene scans every frame, e.g, Unity's `FindObjectsOfType`. They cause stutter in both the game and speech. Instead, get objects from the game's own managers, or hook the events or methods that run when they are created, shown or destroyed. Keeping a reference to an object is fine, but read its current values when they are needed, and check that it still exists first
- Using objects that the game has destroyed, which can crash it. Leaving a game or changing scene destroys many at once, sometimes in the middle of the mod's own handler for the key press that caused it. After calling the game, check objects again before using them, and remove destroyed ones from the mod's lists
- For new mod commands, ensure that they can be activated without a numpad, since most laptops don't have one
