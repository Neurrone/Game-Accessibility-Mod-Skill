# Screen notes

Each screen has a `llm_docs/screens/<screen>/notes.md`. It holds what is known about the game's screen, and a "Checks" section that shows, for everything this skill asks of a screen, whether it was done and what shows it. Read it before changing the screen, and update it in the same commit as the change.

A missing "Checks" section, or anything unchecked in it, means that nobody knows whether that part is right. It does not mean that it is fine, even if the roadmap says the screen is done. See [Screens without checks](#screens-without-checks).

## Format

The checks have five parts. "Requirements" has the same rows on every screen, so that nothing is left out because nobody thought of it. The other four are lists made for the screen, which the requirements point to.

Copy [notes-template.md](notes-template.md) to `llm_docs/screens/<screen>/notes.md` and fill it in. Text in angle brackets is replaced. Examples of rows:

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

**Requirements**

- Copy all rows, and do not remove or merge any. The rules behind them are in `SKILL.md`; when a rule is added there, add its row to the template
- **Status** is "done" with the date, "partly", "unchecked", or "not applicable" with the reason beside it. "Partly" names what is missing
- "Done" needs something to show it: a list below without open rows, a screenshot, a test, or the reviewer's result. Having written the code is not enough, and neither is a check from before the last change that affects it

**Elements, Game's input, Reference mod**

- Make these lists from the screenshots, the game's code and the reference mod's source, before looking at what the mod has. Then fill in the mod's side. An empty cell is something missing
- The game's input includes every handler for clicks, drags, hovering and keys, also of objects on a map, not only buttons. A handler without a command of the mod is a missing feature, unless there is a reason
- **Status** of a reference mod's item is "same", "not applicable" with the reason, "agreed" with a decision below, or "ask". Include keys that it leaves unused on purpose

**Situations**

- One row for each. Go through the lists above: every element, handler and feature needs its situations, such as nothing there, one thing, several things, an enemy, something selected, a repeated press, and the limits. Add events, edges of ranges (see [ui.md](ui.md)), and each way of reaching the same thing
- Every state of each control that switches between states, such as toggles, display filters and buttons that cycle, has its own row, with the place in the code that defines it and a screenshot. Take the states from the code and the game's texts, not from the control's picture, which can be the same for several states. A control that only changes how something looks is not an exception: the player needs to know what is shown
- **Expected**: what is heard, and for an action also what changes in the game. Fill this in before testing. "Nothing" is an answer that needs a source like any other
- **From**: the reference mod or the game's code with the file, a screenshot, or "user" with the date. The mod's own code is not a source: a test that only confirms what was implemented does not show that it is the right behaviour
- **Observed**: speech copied from the speech log, and the game's state read from the game, not from memory and not from the mod's code
- **Checked**: the date, and "game" or "unit test". "unchecked" until then. A unit test does not replace a check in the game where one is possible: say which of the two it was

Keep related rows in small tables under a heading rather than one long table. If rows would only repeat each other, such as 20 buttons of the same kind, use one row and name what it stands for. If a file gets too long to read at once, move a list to its own file in the same folder and link to it.

## Keeping it up to date

- When you change code, find the rows that it can affect, also on other screens that share the code. Set them to "unchecked" and check them again. The same goes for the requirements: a review or a test of the main menu from before the change does not cover it
- Do not delete a row because its bug is fixed. It is what the next change is tested against. Only delete it when the situation cannot occur any more
- When the user or a reviewer finds something wrong, add a row for it before fixing it
- When the user decides something, add it to "Decisions" and correct the rows it affects
- If what was expected and what was observed differ, leave both in the row and tell the user. Do not change what was expected to match

## Screens without checks

Screens made before this workflow have no checks. Do not stop to write them for the whole mod, and do not write rows from the mod's code to make a screen look complete.

When you work on such a screen:

1. Copy the "Checks" and "Decisions" sections from the template to its notes, with all requirements left at "unchecked". Something is "done" only if there is still something to show for it
2. Fill the lists for the parts that your change touches, and for what shares code with them. Take what is expected from the game and the reference mod, as for a new screen
3. Test these before the change too, so that you know what was already different. Something that was wrong before and is not part of the task is reported to the user, not fixed along the way
4. Set the requirements that you worked on to "partly", with the parts that are covered, until the whole screen is

Players are used to how an existing screen behaves. If what is expected according to the reference mod differs from what the mod does today, ask the user which one is right.

Offer the user to check whole screens as separate work, starting with the ones used most, such as the map. Until then, add to the roadmap which screens have no checks, or only some.
