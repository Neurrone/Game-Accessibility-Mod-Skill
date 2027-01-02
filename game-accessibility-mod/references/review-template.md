# Review of <screen or shared part>

The rules are in the skill's `references/screens.md` and `references/reverse-engineering.md`. The names here are only short forms.

- Reviewer: <a subagent that did not build it>, <date of pass A>, <date of pass B>
- Uses: <links to the reviews of the shared parts that it is built from, e.g. [dialog](../../systems/reviews/dialog.md), or none>
- Files: <paths from the root of the repository>
- Rechecked: <after a change: date, reviewer, what changed, and the rules answered again>

## Reviewer's own list

<Behaviours and keys from the reference mod's source and the game's input handlers, written before looking at the mod>

## Findings

One line for each. The cause is filled in by whoever fixes it: not considered, seen or known but left, rule not followed, reference mod not compared, wrong belief about the game, or an earlier change.

- <Rule>, <blocks or tidiness>, <confirmed in the game or only read in the code>: <what the player does, hears now, and should hear>. Cause: . Closed: <date and evidence>

## Pass A: from the code

- UI-1 One element for each row, real tables: unchecked,
- UI-2 Previous and next buttons: unchecked,
- UI-3 Tutorials have a mod note: unchecked,
- UI-4 A tab stop is one area as the game shows it: unchecked,
- UI-5 Order of the tab stops, initial focus: unchecked,
- UI-6 Keys for main stops as agreed, and named: unchecked,
- UI-7 Headings are named regions: unchecked,
- UI-8 A space is explored with a cursor: unchecked,
- UI-9 Each kind of control behaves the same in the whole mod: unchecked,
- CODE-1 First allowed way for every action, with the list: unchecked,
- CODE-2 No state of the game kept where it can become stale: unchecked,
- CODE-3 Shared code, no duplication, no long files, unit tests: unchecked,
- CODE-4 Multiplayer (only if the game has it): unchecked,
- CODE-5 No scans of the whole scene, destroyed objects never used: unchecked,
- CODE-6 Clicks and the mouse position, with the list: unchecked,
- CODE-7 Nothing taken from what the game draws, with the source of every text: unchecked,
- CODE-8 No meaning or state from position, size, colour, font or drawing order: unchecked,
- CODE-9 Nothing invented: unchecked,

## Pass B: in the running game

PLAY-12 and PLAY-15 are answered once for each batch, in one of its reviews. The others link to it.

- PLAY-1 Everything is reachable, in each mode, tab and overlay: unchecked,
- PLAY-2 Nothing is read that the player may not know: unchecked,
- PLAY-3 Layout as heard: unchecked,
- PLAY-4 Speech is brief and complete, and long tooltips follow their setting: unchecked,
- PLAY-5 Every key and control did what it says, and silence has one clear meaning: unchecked,
- PLAY-6 Events, and the states that they leave: unchecked,
- PLAY-7 Same text by every way of getting there: unchecked,
- PLAY-8 Switching controls, every state, back to the first: unchecked,
- PLAY-9 Focus: unchecked,
- PLAY-10 Visible: element, tooltip, map cursor: unchecked,
- PLAY-11 Ranges and areas on maps: unchecked,
- PLAY-12 Settings, each changed by itself, and the list compared with the reference mod: unchecked,
- PLAY-13 Keys in hints and the guide: unchecked,
- PLAY-14 Reference mod, compared by behaviour: unchecked,
- PLAY-15 Main menu to game and back several times: unchecked,
- PLAY-16 The player stays in control: unchecked,

## What no rule covers

<What would annoy or confuse a player here. "Nothing found" is an answer. If a rule covers it, answer that rule instead>

## Not checked

<What the reviewer could not check, and why>
