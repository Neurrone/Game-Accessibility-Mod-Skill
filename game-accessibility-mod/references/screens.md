# Screens

The design rules for screens, how to keep notes about them, and how they are reviewed. The rules apply when planning, building and reviewing. Their ids are those in [review-template.md](review-template.md): a new rule gets an id in both files.

## Layout

- **UI-1** One element for each row, so that the player doesn't need to press left / right when it has no meaning. Exceptions are places where it is expected, mainly tables (which should be represented by a real table), cards in a hand, or a row of tabs
- **UI-2** Screens may have a widget, followed by a previous or next button. If the widget does not consist of multiple components which need to be navigated with the up / down arrows:
  - If it works like a tutorial slideshow (each page is text), do not model the buttons. Model the tab stop as a list of items, where going up and down is the same as pressing previous or next. See `soc-access` for how it handles tutorials. This does not fit pages that cannot go back, or where going on has an effect
  - If it is a selection (e.g, faction choice), model it as a dropdown
- **UI-3** If a tutorial mentions how to do something and the mod has a different way, append a "Mod note: " paragraph with how to do it with the mod
- **UI-4** A tab stop is one area as the game shows it. The length of a list is no reason to split it: its headings become named regions
- **UI-5** Order tab stops by how the player uses them, not only by where they are on the screen. Visual order, top to bottom and left to right, is the default for simple screens such as forms and menus. On a screen with a main area, such as a map or board:
  1. Put the initial focus on the main area (the graph UI allows setting the element that the user starts on), and count every other stop's distance from it in `Tab` or `Shift+Tab` presses
  2. Before it, put what the player consults before acting, with the most needed closest: toolbars, resources, current instructions such as a tutorial
  3. After it, follow one decision: details of what is under the cursor, details of the selected unit, actions on that unit, ending the turn
  4. Keep stops of the same kind together, such as two toolbars
  5. Leave out a stop that the game does not show, or that only repeats what a key already reads, such as a message log, unless something can only be done there. What was said earlier belongs in the review buffers. Tell the user what is left out

  For example, a 4X game's main screen: menus, display options, resources, tutorial, map (initial focus), tile, selected ship, ship actions, notifications, turn controls

- **UI-6** For each main screen, propose to the user which stops get a key to jump to them, with how many presses away each stop is. The name of such a stop includes the key that is bound at that moment
- **UI-7** Named regions in the graph UI allow for quick navigation in a tab stop. When that area of the screen has a heading, it should usually be the label of a named region
- **UI-8** If the screen shows a space, such as a map, let the player explore it with a cursor that keeps its shape. Don't flatten it into a list or a long sentence. This is about places, not about diagrams of how things relate, where a list may be clearer: agree on example wordings with the user first. On a grid, the coordinates are said after the tile. This is on by default, with one setting for off, before or after the tile, also where the reference mod has them off
- **UI-9** Each kind of control behaves the same in the whole mod, as in the reference mod's graph UI. Where the game's own control of that kind behaves differently, the mod's behaviour wins, and that is not a question. In particular:
  - Tab and Shift+Tab wrap, with a sound cue. Lists do not wrap
  - Enter on plain text does nothing and says nothing
  - Enter toggles a checkbox. Enter opens a dropdown or a setting with choices. Left / right change neither
  - A text field starts empty when editing begins, and Escape restores the old text. In a field with several lines, Enter adds a line, and Escape leaves it and keeps the text
  - When a key is captured for rebinding, Escape cancels and Delete clears it
  - Escape in another tab stop goes back to the main stop first, where the screen has one
  - Every command of the mod has a key that needs no numpad, since most laptops don't have one
  - Typing letters searches the list. If letters are the game's own commands on a screen, ask the user once for the whole game which of the two applies there

## Code

- **CODE-1** Every action uses the first way of [reverse-engineering.md](reverse-engineering.md) that works. The review lists each action with its function, and the checks that the mod does itself
- **CODE-2** Nothing of the game's state is kept across frames where it can become stale. Keeping a reference to an object is fine, but read its current values when they are needed
- **CODE-3** Shared code is used, without duplication or long files, and logic that doesn't depend on the game has unit tests
- **CODE-4** Nothing is assumed that would break in multiplayer, if the game has it
- **CODE-5** No scans of the whole scene every frame, e.g, Unity's `FindObjectsOfType`: they cause stutter in the game and speech. Get objects from the game's own managers, or hook the events or methods that run when they are created, shown or destroyed. Objects that the game has destroyed are never used, which can crash it. Leaving a game or changing scene destroys many at once, sometimes in the middle of the mod's own handler for the key press that caused it. After calling the game, check objects again before using them, and remove destroyed ones from the mod's lists
- **CODE-6**, **CODE-7**, **CODE-8** Clicks, drawn text, and meaning taken from position or looks: see [reverse-engineering.md](reverse-engineering.md). The review lists the source of every text
- **CODE-9** The mod has no setting, confirmation, warning, delay, key or text that does not come from the game, the reference mod, this skill or the user. What came with copied code is removed if the mod named for that area under "Which mod for what" in [example-mods.md](example-mods.md) does not have it

## Behaviour

These are checked in the running game. The builder tries each one that applies before the screen counts as built, and the reviewer tries them again.

- **PLAY-1** Every element in the screenshots and the game's code is reachable, including each mode, tab and overlay. Elements that the game shows only in some situations are reachable whenever it shows them, and not otherwise
- **PLAY-2** Nothing is read that the player may not know. Before working on a map or anything else with hidden information, write down the game's visibility rules in `llm_docs/systems`: what the player sees now, what they remember from earlier, and what is never shown
- **PLAY-3** The layout was gone through as a player does, with Tab, Shift+Tab, arrows and jumps between regions
- **PLAY-4** Speech is brief, what varies comes first, and nothing of the game is left out or reworded. The full text is read by itself, never only in a buffer
- **PLAY-5** Every control and key did what it says. Actions changed the game's state, not only what was spoken. If activating a control did something but says nothing, the test has failed, even if the action worked. Silence has one clear meaning, see "Speech" in `SKILL.md`
- **PLAY-6** Events are narrated, once. If an event leaves a state that affects decisions, it is also said wherever the player meets it: under the cursor, in the scanner and along a planned path, as the reference mod presents similar states. If the state covers an area, PLAY-11 applies to it as well
- **PLAY-7** The same thing is read the same way however the player gets to it: by moving, jumping, Tab and Shift+Tab, and closing a menu over it. Use one function for the text, and compare the speech of each way after every change to it
- **PLAY-8** Every control that switches between states was activated until it was back at its first state, with the control and with the game's key for it, and each state was spoken
- **PLAY-9** Focus is in a sensible place after opening, closing and reopening the screen, and after an action that removes the focused element, with no errors in the log
- **PLAY-10** The focused element is scrolled into view, its tooltip is shown, and the map cursor is drawn
- **PLAY-11** Ranges and areas on a map are announced as the user chose, see [below](#ranges-and-areas-on-a-map)
- **PLAY-12** Each setting was changed by itself from the defaults, in the options screen with the keyboard, and its effect was heard. Turning on several together from a script hides the ones that do nothing by themselves. A setting may depend on another only if its label or tooltip says so, or if it is unavailable while it has no effect. When adding to an existing setting, reconsider the whole setting instead of adding another beside it
- **PLAY-13** Every key named in a hint, tutorial, mod note or the guide was pressed and did what the text says. The guide matches the mod. A key in the game's input map may have no code that handles it: do not mention it, and do not add it as a command without asking
- **PLAY-14** Every feature and key of the reference mod behaves the same way here, cannot apply to this game, or differs by a rule of this file, by a fact about the game with its source, or in a way that the user agreed to. "Not yet" needs their agreement
- **PLAY-15** Going from the main menu into a game and back several times, through the game's own menus with the keyboard, causes no crash or errors
- **PLAY-16** The player stays in control. The mod never pauses, chooses or acts for them. A key that reads moves nothing. The cursor moves only when the player pressed a key for moving or jumping, when the reference mod moves it, such as at the start of a unit's turn, or when what it was on is gone. Escape never causes a loss that can't be undone, and does not quit the game: where it would, it does nothing, and the visible control remains

### Ranges and areas on a map

List every range and area that the game draws, such as movement, sensor or supply range, territory, dangerous ground and fog, with when it is shown.

- Before building the map, ask the user for each one whether it is announced when the cursor crosses its edge, on every tile, or only with a key. Give an example of what is heard each way, and what the reference mod does. See `rotp-access` in [example-mods.md](example-mods.md) for announcing edges
- It does not matter how the cursor got to the tile
- Name it. "In range" alone does not tell the player which range is meant
- If it is visually hidden (togglable by the player), say nothing about it while it is hidden
- Provide a key that says which ones the current tile is in, e.g, the key for coordinates
- If one range always contains the other, treat them as bands and only say the band, e.g, "in range", "in range with reserve fuel tanks", "out of range". Check this in the code and in a running game, as ranges that look nested may only overlap. If they overlap, say each one, and use a single phrase when both edges are crossed in the same move
- Before testing, list from the game's data which kinds of tile lie on each side of the range's edge: explored, remembered, unexplored and the edge of the map. Cross each kind in both directions while the range is shown, and check the speech against the game's data
- A range can also change while the cursor stays still, e.g, its display is switched, a ship moves or a turn ends. Check what the player hears when they return to the map

## Notes

Each screen has a `llm_docs/screens/<screen>/notes.md`, copied from [notes-template.md](notes-template.md). It holds what is known about the game's screen, and "Checks", which show what was compared and tested. Read it before changing the screen. Anything unchecked or missing in it means that nobody knows whether that part is right, even if the roadmap says that the screen is reviewed. The status of a step is "done" with the date, or "unchecked" with what is missing. A check from before the last change that affects it does not count.

Examples of rows:

```markdown
Elements
| Rename button | planet is the player's, mouse over it | `planet_label.gd`, `map.png` | Tab to Tile |

Game's input
| F9 | station size, `keybinds.gd:12` | the game's own key; button in Display | yes |

Reference mod
| Range words | said when the edge is crossed, `GalaxyMap.java:586` | the same, for three ranges | same |

Situations
| Toggle Network, Enter from hidden | "faint"; lines drawn faintly | `network_indicators.gd`, `ALPHA_STEPS`; `network_faint.png` | "faint"; `alpha_step` 1 | 2026-12-23, game |
| Cursor steps onto an unexplored tile, network shown | "outside your network" | rotp-access `GalaxyMap.java`, `landed` | | unchecked |
```

**Elements, Game's input, Reference mod**

- Make these lists from the screenshots, the game's code and the reference mod's source, before looking at what the mod has and before writing code. Then fill in the mod's side. An empty cell is something missing
- The game's input includes every handler for clicks, drags, hovering and keys, also of objects on a map, not only buttons. A handler without a command of the mod is a missing feature, unless there is a reason
- **Status** of a reference mod's item is "same", "not applicable" with the reason, "by rule" with the rule or the fact about the game that decided, "agreed" with a link to the decision, or "ask". There is no other. Include keys that it leaves unused on purpose

**Situations**

- One row for each. Go through the lists above: every element, handler and feature needs its situations, such as nothing there, one thing, several things, an enemy, something selected, a repeated press, and the limits. Add events, edges of ranges, and each way of reaching the same thing
- Every state of a control that switches between states has its own row, with the place in the code that defines it and a screenshot. Take the states from the code and the game's texts, not from the control's picture, which can be the same for several states. A control that only changes how something looks is not an exception
- **Expected**: what is heard, and for an action also what changes in the game. Fill this in before testing. "Nothing" is an answer that needs a source like any other. If what was observed differs, leave both in the row and tell the user. Do not change what was expected to match
- **From**: the reference mod or the game's code with the file, a screenshot, or "user" with the date. The mod's own code is not a source: a test that only confirms what was implemented does not show that it is the right behaviour
- **Observed**: speech copied from the speech log, and the game's state read from the game, not from memory and not from the mod's code
- **Checked**: the date, and "game" or "unit test". "unchecked" until then. A unit test does not replace a check in the game where one is possible

Use small tables under a heading rather than one long table, and one row for elements that would only repeat each other, such as 20 buttons of the same kind. If a file gets too long to read at once, move a list to its own file in the same folder and link to it.

**Keeping them up to date**

- When you change code, find the rows that it can affect, also on other screens that share the code. Set them to "unchecked" and check them again
- When the user or a reviewer finds something wrong, add a row for it before fixing it, and search the whole mod for the same fault. Keep the row afterwards: the next change is tested against it
- When the user decides something, add it to `llm_docs/decisions.md`, link to it from the notes and correct the rows it affects

## Reviews

The roadmap shows each screen as not started, built or reviewed, and "reviewed" links to its `review.md`. When reviews are due is described under "Workflow" in `SKILL.md`. Screens that existed before this skill was added are shown as "before this workflow". They do not hold up new screens, but the parts that a change touches are reviewed like any other change, and the roadmap names them.

- Copy [review-template.md](review-template.md) to `llm_docs/screens/<screen>/review.md`. Parts that many screens are built from, such as a dialog, a table or a list of items, get one review each in `llm_docs/systems/reviews/<part>.md`. A screen may leave out a pass A rule that a part under "Uses" answers, unless it does something differently there. The reviewer looks for that. Pass B rules are answered for every screen
- The reviewer first makes their own list of behaviours from the reference mod's source and the game's input handlers, with a table of all keys, and writes it in the review. Only then do they look at this mod and its notes. They check whether the lists in the notes have everything on their own list, and try some rows of their own choice in the running game. Reviewing the code alone does not show what is missing, and the comparison with a reference mod is complete only after this
- Pass A is answered from the code, and may run while another agent uses the game. Pass B is answered in the running game, after the findings of pass A are fixed. Pass A alone never makes a screen reviewed
- Each rule has one line: its id and name, a result, and evidence, e.g. "- UI-1 One element for each row, real tables: breaks, `temple.js:21`, two buttons side by side". The results are "follows", "breaks", "accepted", "does not apply" (with the reason) and "unchecked"
- Evidence is a place in the code for pass A, and for pass B speech copied from the speech log or a screenshot. A result without evidence counts as open
- CODE-1, CODE-6, CODE-7 and CODE-8 are answered from a search of all code of the screen. The evidence is a list of every place in the code that the rule is about, each with its file and line and whether it is allowed, e.g. "`shop.cpp:136`, buying an item: simulated click, allowed; `shop.cpp:226`, closing: click at a written position, breaks". If there is none, say what was searched for. One example is no evidence. A use that reverse-engineering.md does not allow is "breaks", also when it works, when it is the only way found, or when a comment explains it
- "accepted" is a "breaks" that the user agreed to, with a link to the decision about this very use. A session never accepts for the user. A broken rule is never a matter of taste
- Fix a finding by removing what breaks the rule, not by making it work in more cases. A finding is closed by a reviewer, never by the one who fixed it
- A screen is reviewed when every rule has an answer with evidence, and each "breaks" is fixed or accepted
- A change to a reviewed screen sets it back to "built" in the roadmap, until a reviewer has answered the rules that the change can affect again and added a line under "Rechecked" in the review. When a shared part changes, its own review is checked again, and the screens that use it are looked at for what the change can affect
