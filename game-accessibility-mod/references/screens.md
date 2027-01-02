# Screens

The design rules for screens, and how to keep notes about them. Reviews are described in `SKILL.md`. The rules apply when planning, building and reviewing. Their ids are those in [review-template.md](review-template.md): a new rule gets an id in both files.

## Layout

- **UI-1** One element for each row, so that the player doesn't need to press left / right when it has no meaning. Exceptions are places where it is expected: tables (which should be represented by a real table), cards in a hand, or a row of tabs
- **UI-2** Screens may have a widget, followed by a previous or next button. If the widget does not consist of multiple components which need to be navigated with the up / down arrows:
  - If it works like a tutorial slideshow (each page is text), do not model the buttons. Model the tab stop as a list of items, where going up and down is the same as pressing previous or next. See `soc-access` for how it handles tutorials. This does not fit pages that cannot go back, or where going on has an effect
  - If it is a selection (e.g, faction choice), model it as a dropdown
- **UI-3** If a tutorial mentions how to do something and the mod has a different way, append a "Mod note: " paragraph with how to do it with the mod. Any mention of mod-specific keys should respect rebound commands
- **UI-4** A tab stop is one area as the game shows it. The length of a list is no reason to split it: its headings become named regions
- **UI-5** Order tab stops by how the player uses them, not only by where they are on the screen. Visual order, top to bottom and left to right, is the default for simple screens such as forms and menus. On a screen with a main area, such as a map or board:
  1. Put the initial focus on the main area (the graph UI allows setting the element that the user starts on), and count every other stop's distance from it in `Tab` or `Shift+Tab` presses
  2. Before it, put what the player consults before acting, with the most needed closest: toolbars, resources, current instructions such as a tutorial
  3. After it, follow one decision: details of what is under the cursor, details of the selected unit, actions on that unit, ending the turn
  4. Keep stops of the same kind together, such as two toolbars
  5. Leave out a stop that the game does not show, or that only repeats what a key already reads, such as a message log, unless something can only be done there. What was said earlier belongs in the review buffers. Tell the user what is left out

  For example, a 4X game's main screen: menus, display options, resources, tutorial, map (initial focus), tile, selected ship, ship actions, notifications, turn controls

- **UI-6** For each main screen, propose to the user which stops get a key to jump to them, with how many presses away each stop is, and, if there are many, whether Escape goes back to the main area first, see UI-9. The name of such a stop includes the key that is bound at that moment: "Galaxy Map (ctrl+g)"
- **UI-7** Named regions in the graph UI allow for quick navigation in a tab stop. When that area of the screen has a heading, it should usually be the label of a named region
- **UI-8** If the screen shows a space, such as a map, let the player explore it with a cursor that keeps its shape. Don't flatten it into a list or a long sentence. This is about places, not about diagrams of how things relate, where a list may be clearer: agree on example wordings with the user first. On a grid, the coordinates are said after the tile. This is on by default, with a mod option to turn it off
- **UI-9** Each kind of control behaves the same in the whole mod, as in the reference mod's graph UI. Where the game's own control of that kind behaves differently, the mod's behaviour wins. In particular:
  - Tab and Shift+Tab wrap, with a sound cue. Lists do not wrap
  - Enter on plain text does nothing and says nothing
  - Enter toggles a checkbox. Enter opens a dropdown or a setting with choices. Left / right change neither
  - Right on a group opens it and moves to its first element in one press. Left on an element inside moves to the group and closes it, also in one press. Left on an open group closes it. An empty group says so
  - A story dialog that the player advances is one button: "<speaker>: <text>", or only the text if the game shows no speaker. The role tells the player that Enter advances, so add no hint. The full text is spoken as soon as the line appears, without waiting for the animation that writes it. One Enter advances, also during that animation: finish it and advance through the game's own handler, without skipping a line. The next line is read by itself, and the focus stays on the button. If the player has to choose an answer, the line is text and each answer is a button
  - A text field starts with the text that is already in it, with the caret at the end, and Escape restores the old text. In a multiline edit field, Enter adds a line, and Escape leaves it and keeps the text
  - When a key is captured for rebinding, Escape cancels and Delete clears it
  - Escape in another tab stop going back to the main area first, instead of doing at once what it does in the game: suggest this to the user for screens with a main area and many tab stops. Build it only after they explicitly approved it. That the reference mod does it is no approval. Without it, Escape does the same in every tab stop
  - Every command of the mod has a key that needs no numpad, since most laptops don't have one
  - Typing triggers the mod's typeahead. If letters are the game's own commands on a screen, ask the user once for the whole game which of the two applies there

## Code

- **CODE-1** Every action uses the first way of [reverse-engineering.md](reverse-engineering.md) that works. The review lists each action with its function, and the checks that the mod does itself
- **CODE-2** Nothing of the game's state is kept across frames where it can become stale. Keeping a reference to an object is fine, but read its current values when they are needed
- **CODE-3** Shared code is used, without duplication or long files, and logic that doesn't depend on the game has unit tests
- **CODE-4** Nothing is assumed that would break in multiplayer, if the game has it
- **CODE-5** No scans of the whole scene every frame, e.g, Unity's `FindObjectsOfType`: they cause stutter in the game and speech. Get objects from the game's own managers, or hook the events or methods that run when they are created, shown or destroyed. Objects that the game has destroyed are never used, which can crash it. Leaving a game or changing scene destroys many at once, sometimes in the middle of the mod's own handler for the key press that caused it. After calling the game, check objects again before using them, and remove destroyed ones from the mod's lists
- **CODE-6**, **CODE-7**, **CODE-8** Clicks, drawn text, and meaning taken from position or looks: see [reverse-engineering.md](reverse-engineering.md). The review lists the source of every text
- **CODE-9** The mod has no setting, confirmation, warning, delay, key or text that does not come from the game, the reference mod, this skill or the user. What came with copied code is removed if the mod named for that area under "Which mod for what" in [example-mods.md](example-mods.md) does not have it

## Behaviour

These are checked in the running game. The tester tries each one that applies before the screen counts as tested. The reviewer answers them from the recorded speech and from tests of its own.

- **PLAY-1** Every element in the screenshots and the game's code is reachable, including each mode, tab and overlay. Elements that the game shows only in some situations are reachable whenever it shows them, and not otherwise
- **PLAY-2** Nothing is read that the player may not know. Before working on a map or anything else with hidden information, write down the game's visibility rules in `llm_docs/systems`: what the player sees now, what they remember from earlier, and what is never shown
- **PLAY-3** The layout was gone through completely as a player does, with Tab, Shift+Tab, arrows and jumps between regions, not only by moving the focus directly. Every control can be reached that way, in an order that makes sense
- **PLAY-4** Speech is brief, what varies comes first, and nothing of the game is left out or reworded. What is read with the focus depends on the kind of text:
  - the name, state, cost and other short facts, and short tooltips of a line: always. There is no setting for them, and none that is only called "Tooltips"
  - long tooltips, such as the box of a weapon, character or region, and explanations of several sentences: by a setting of their own, "Read long tooltips", as in `soc-access`. It is on by default. With it off, they are only in the review buffer, and a fact in them that decides what the player does next, such as a penalty, is still read
  - text that is the item itself, such as dialogue, a question or a tutorial: always, in full
  - everything is in the review buffer, whatever the settings are. Code marks a tooltip as long by its kind, never by counting letters
- **PLAY-5** Every control and key did what it says. Actions changed the game's state, not only what was spoken. If activating a control did something but says nothing, the test has failed, even if the action worked. Silence has one clear meaning, see "Speech" in `SKILL.md`. This includes the game's own keys that still work while the mod is on: their result is spoken, unless the user agreed to silence
- **PLAY-6** Events are narrated, once. If an event leaves a state that affects decisions, it is also said wherever the player meets it: under the cursor, in the scanner and along a planned path, as the reference mod presents similar states. If the state covers an area, PLAY-11 applies to it as well
- **PLAY-7** The same thing is read the same way however the player gets to it. Use one function for the text
- **PLAY-8** A control that switches between states speaks each one, until it is back at the first, with the control and with the game's key for it
- **PLAY-9** Focus is in a sensible place after opening, closing and reopening the screen, and after an action that removes the focused element, with no errors in the log
- **PLAY-10** The focused element is scrolled into view, its tooltip is shown, and the map cursor is drawn if applicable
- **PLAY-11** Ranges and areas on a map are announced as the user chose, see [maps.md](maps.md)
- **PLAY-12** Each setting has an effect that is heard when it alone is changed from the defaults. A setting may depend on another only if its label or tooltip says so, or if it is unavailable while it has no effect. When adding to an existing setting, reconsider the whole setting instead of adding another beside it. Before adding, splitting or renaming a setting, list all settings of its group in the notes, with what each covers here and in the reference mod. One that the reference mod does not have is removed in the same change, unless the user decided to have it: that it was there before is no reason to keep it. What a setting covers is clear from its label alone, beside the others
- **PLAY-13** Every key named in a hint, tutorial, mod note or the guide was pressed and did what the text says. The guide matches the mod. A key in the game's input map may have no code that handles it: do not mention it, and do not add it as a command
- **PLAY-14** Every feature and key of the reference mod behaves the same way here, cannot apply to this game, or differs by a rule of this file, by a fact about the game with its source, or in a way that the user agreed to. "Not yet" needs their agreement
- **PLAY-15** Going from the main menu into a game and back several times causes no crash or errors
- **PLAY-16** The player stays in control. The mod never pauses, chooses or acts for them. A key that reads moves nothing. The cursor moves only when the player pressed a key for moving or jumping, when the reference mod moves it, such as at the start of a unit's turn, or when what it was on is gone. Escape never causes a loss that can't be undone, and does not quit the game: where it would, it does nothing, and the visible control remains

## Notes

Each screen has a `llm_docs/screens/<screen>/notes.md`, copied from [notes-template.md](notes-template.md), which says what goes in each list. It is for what a later session needs to know: facts about the game's screen, how to reach its states, and what is open. Read it before changing the screen. Write notes only for screens that are being worked on, and keep them short.

- Wrong notes were believed and copied into code and the guide, so each fact names its source: "seen in game", "code" with the file and line, or "guess". A guess is also listed under "Open". If a fact was only tried with one kind of unit or item, say which
- Make the lists **Elements**, **Game's input** and **Reference mod** from the screenshots, the game's code and the reference mod's source, before looking at what the mod has and before writing the code for that part of the screen. Then fill in the mod's side. An empty cell is something missing
- **Reference mod** is filled in for the first screen of each kind, and for audits. A later screen of that kind follows the first one. The status of an item is "same", "not applicable" with the reason, "by rule" with the rule or the fact about the game that decided, "agreed" with a link to the decision, or "ask". There is no other
- **Open** is described under "No loose ends" in `SKILL.md`. Remove a row when it is settled
- When the user or a reviewer finds something wrong, add a row under "Situations and past faults" before fixing it, and search the whole mod for the same fault
- When you change code, try the cases again that it can affect, also on other screens that share the code
- Notes in an older form, with a table of steps under "Checks", are not converted. Don't rely on a row there that says "done": check it when it matters
