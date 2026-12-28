# Ranges and areas on a map

Read this before building or reviewing a map. It belongs to PLAY-11 in [screens.md](screens.md).

List every range and area that the game draws, such as movement, sensor or supply range, territory, dangerous ground and fog, with when it is shown.

- Before building the map, ask the user for each one whether it is announced when the cursor crosses its edge, on every tile, or only with a key. Give an example of what is heard each way, and what the reference mod does. See `rotp-access` in [example-mods.md](example-mods.md) for announcing edges
- It does not matter how the cursor got to the tile
- Name it. "In range" alone does not tell the player which range is meant
- If it is visually hidden (togglable by the player), say nothing about it while it is hidden
- Provide a key that says which ones the current tile is in, e.g, the key for coordinates
- If one range always contains the other, treat them as bands and only say the band, e.g, "in range", "in range with reserve fuel tanks", "out of range". Check this in the code and in a running game, as ranges that look nested may only overlap. If they overlap, say each one, and use a single phrase when both edges are crossed in the same move
- Before testing, list from the game's data which kinds of tile lie on each side of the range's edge: explored, remembered, unexplored and the edge of the map. Cross each kind in both directions while the range is shown, and check the speech against the game's data
- A range can also change while the cursor stays still, e.g, its display is switched, a ship moves or a turn ends. Check what the player hears when they return to the map
