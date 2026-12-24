# UI

Notes on how to model various types of screens

- Avoid putting multiple elements on the same row in the graph UI so the user doesn't need to press left / right unnecessarily when it is not semantically meaningful. Exceptions are places where it is expected, mainly tables (which should be represented by a real table), or a row of tabs.
- Screens may have a widget, followed by a previous or next button. If the widget does not consist of multiple components which need to be navigated with the up / down arrows, do the following:
  - If it works similarly to a tutorial slideshow (each page is text), do not model the previous / next buttons in the graph UI. Instead, model that tab stop as a list of items, where going `up` and `down` is equivalent to pressing next or previous. See `soc-access` for how it handles tutorials for an example
  - If this is a selection (e.g, faction choice), model this as a dropdown instead
- If a tutorial section mentions how to do something and the mod has a different way of achieving it, append a "Mod note: " paragraph with how to do this with the mod. Press every key that it names in the running game first to verify that it works
- Tab stops should not contain too many items. For example, it is usually better to have 5 tab stops each with a table instead of a tab stop with 5 regions, each region having a table
- Order tab stops by how the player uses them, not only by where they are on the screen. Visual order, top to bottom and left to right, is the default for simple screens such as forms and menus. On a screen with a main area, such as a map or board:
  1. Put the initial focus on the main area (the graph UI allows setting the element that the user starts on), and count every other stop's distance from it in `Tab` or `Shift+Tab` presses
  2. Before it, put what the player consults before acting, with the most needed closest: toolbars, resources, current instructions such as a tutorial
  3. After it, follow one decision: details of what is under the cursor, details of the selected unit, actions on that unit, ending the turn
  4. Keep stops of the same kind together, such as two toolbars
  5. Leave out a stop that only repeats what a key already reads, such as a message log, unless something can only be done there. Tell the user what is left out
  6. Give the main stops a key to jump to them, and include it in their names. Show the key that is bound now, also after the player changes it

  For example, a 4X game's main screen: menus, display options, resources, tutorial, map (initial focus), tile, selected ship, ship actions, notifications, turn controls

- In the graph UI, Named regions allow for quick navigation in a tab stop. When that corresponding area of the screen for the tab stop has a heading, that heading should usually be the label of a named region

## Ranges and areas on a map

List every range and area that the game draws, such as movement, sensor or supply range, territory and fog, with when it is shown. See `rotp-access` in [example-mods.md](example-mods.md) for an example.

- Announce one when the cursor enters or leaves it, however the cursor got there, and not on every tile
- Name it. "In range" alone does not tell the player which range is meant
- If this info is visually hidden (togglable by the player), say nothing about it while it is hidden
- Provide a key that says which ones the current tile is in, e.g, the key for coordinates
- If one range always contains the other, treat them as bands and only say the band, e.g, "in range", "in range with reserve fuel tanks", "out of range". Check this in the code and in a running game, as ranges that look nested may only overlap. If they overlap, say each one, and use a single phrase when both edges are crossed in the same move
- Before testing, list from the game's data which kinds of tile lie on each side of the range's edge: explored, remembered, unexplored and the edge of the map. Cross each kind in both directions while the range is shown, and check the speech against the game's data
- A range can also change while the cursor stays still, e.g, its display is switched, a ship moves or a turn ends. Check what the player hears when they return to the map

## Events

If an event leaves a state that affects decisions, announce it when it happens, and again wherever the player meets it: under the cursor, in the scanner and along a planned path. Present it as the reference mod presents similar states.

## Spatial Information (e.g, maps)

If the screen shows a space, let the player explore it with a cursor that keeps its shape. Don’t flatten it into a list or a long sentence. See the reference mods for examples
