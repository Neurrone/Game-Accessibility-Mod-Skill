---
name: game-accessibility-mod
description: Best practices and reference mods for building screen reader accessibility mods for games. Use whenever the user wants to make a game playable by blind or visually impaired players, start or extend a game accessibility mod, add speech output or keyboard navigation to a game, or make a game's menus, tooltips, maps or combat work with a screen reader such as NVDA or JAWS, even if they don't use the word "accessibility".
---

# Screen reader game accessibility mods

The goal of this skill is to produce high-quality mods for making a game accessible with a screen reader. This means:

- completeness: all screens and mechanics are covered, in order of what is most essential to play the game
- Equivalence: the experience of playing the game matches what a sighted player gets. This also means that the mod does not expose info that the player should not be aware of, such as unexplored locations. The mod never plays the game for the player
- Stability: actual game's code is used whenever possible, e.g when activating a menu item or reading combat events. No workarounds like pointing the cursor to specific positions on the screen and clicking in hope that element is the right one are allowed
- UI: screen modelling that avoids unneeded reliance of functions that can only be triggered via hotkeys. Most functionality discoverable in the tab order. Ensure the mod doesn't cache UI state across frames that could cause staleness bugs
- Speech: announcements are brief and put the part that varies first, e.g, "grass" rather than "plot grass". Leave out filler and routine key hints, but never leave out or reword the game's own information. Queue speech by default, so that game events are not lost. A key press stops earlier speech: screen readers on Windows already do this, so the mod only needs to do it for voices it controls itself, such as a system voice
- Visual feedback: as the mod's focused element changes, ensure that it is always visible on-screen and if there are tooltips that the mod reads for it, ensure those tooltips are also visible. When in the game map, ensure a cursor is drawn to indicate the location of the accessibility cursor as it moves.
- Multiplayer-ready: if the game supports multiplayer, the mod does not hard-code assumptions that would make it difficult to introduce multiplayer support
- Engineering best practices: unit tests, avoiding long source code files that are difficult to maintain

## Workflow

1. Onboarding: this is something that the user will explicitly ask you to do
2. The user prompts you to make screens or specific mechanics accessible, or may ask you to work from the roadmap.
3. You perform any needed research and ask any clarifying questions
4. The process of making each screen or mechanic accessible:

- Research the screen and decompiled code for it, and write notes in `llm_docs/screens/<screen>` (e.g, `screens/main_menu` for the main menu screen), ensure you have an actual screenshot(s) to work from, if not see next item
- Launch the game and using the dev server, navigate to that screen, using the REPL or a saved game
- Take screenshots of the screen and save them to `llm_docs/screens/<screen>` if needed
- Together with the decompiled code if available, Model the screen, ensure every element of information on that screen is accessible to the user in tab order or a buffer or there is a hotkey to get that information. For events, ensure they are narrated, using the reference mods as examples. If the screen has multiple modes, tabs or overlays, ensure they are all accessible as well
- For a game that has problems similar to an existing reference mod, that mod should be the reference on how something is done and what features exist. For example, for a game with hex grids and tile-based combat on the world, refer to `Civ-V-Access` or if it has elements of Heroes of Might and Magic, refer to `soc-access`. This includes the strings for text to be spoken to the user, adapted for the context of the game; prefer using similar terminology to existing mods for familiarity. If the functionality taken from the mod has tests, ensure those tests are also replicated
- Implement the model without waiting for the user's approval. Ask first only if the screen is complex and there is genuine doubt about how to approach it
- Hot reload, then verify using the dev server. The screen is done when:
  - Every element in the screenshot and decompiled code is reachable, including each mode, tab and overlay
  - The speech log shows the right text for moving through the screen, activating controls and any events, with nothing repeated or missing
  - Actions changed the actual game state, not only what was spoken
  - Opening, closing and reopening the screen leaves focus in a sensible place, with no errors in the log
  - When a reference mod already solves a similar problem, the same solution is used unless it isn't applicable
  - Unit tests pass, with new tests for logic that doesn't depend on the game
- Review the changes adversarially with a separate subagent focusing on the above rules. Reviews may be done in batches of multiple screens at once if there are multiple screens being worked on
- Update the screen's notes and the roadmap
- Give the user a short list of steps to try with their screen reader, and say what you could not verify

### Multiple Instances

By default, run one instance of the game and offer to run more than one to speed up verification if it would be helpful. Only proceed if the user gives permission, as the system may not be capable of running multiple instances of the game. For example, when delegating a large number of screens that need to be made available to multiple subagents and having each run its own copy of the game. Most games only allow a single-instance to run, so workarounds may be required.

## References

Read only the files relevant to the current task.

| File                                          | Read when                                                 |
| --------------------------------------------- | --------------------------------------------------------- |
| [onboarding.md](references/onboarding.md)     | onboarding users: initial research and setting up the mod |
| [example-mods.md](references/example-mods.md) | Looking for how an existing mod solved a similar problem  |

## Common mistakes

- Avoid putting multiple elements on the same row in the graph UI so the user doesn't need to press left / right unnecessarily. The only exceptions are in places where it is expected, mainly real tables (which should be represented by a real table), or a row of tabs.
- Full-scene scans every frame, e.g, Unity's `FindObjectsOfType`. They cause stutter in both the game and speech. Instead, get objects from the game's own managers, or hook the events or methods that run when they are created, shown or destroyed. Keeping a reference to an object is fine, but read its current values when they are needed
