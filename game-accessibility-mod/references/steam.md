# Games from Steam

How to keep test runs away from the user's Steam account, saves and window focus. Read it before writing the launch script for a game that uses Steam.

What was measured here comes from one game, Fell Seal (Unity, IL2CPP, on Windows, 2026-12-30). Measure it again in yours, and correct this file if it differs.

## What Steam does with a test run

A game registers with Steam when it calls `SteamAPI_Init`, also if its program was started directly and not through Steam. Then:

- When the process ends, Steam brings its own window to the front if Big Picture Mode is open. This interrupts the user at every quit
- When the process ends, Steam looks through the player's real save folder for its cloud, also if the test kept its saves elsewhere
- Achievements, statistics and the online status reach the user's account

These did not help:

- Blocking single functions, such as those for achievements and statistics: the game is still registered
- `SteamAPI_Shutdown` after the start: Steam follows the process until it ends
- Starting the window without activating it: Steam's own window takes the focus, not the game's

So a test run must never connect. Asking the user to close Steam or leave Big Picture Mode is not a solution.

## What to do

1. Find in the game's code what it asks Steam: the connection, `SteamAPI_RestartAppIfNecessary`, whether the game and each DLC is owned, cloud, Workshop, multiplayer
2. In the sandbox, make the functions that connect (`SteamAPI_Init` and its variants, `SteamAPI_RestartAppIfNecessary`) answer "no", before the game's own code runs. If that fails, end the game instead of letting it connect
3. Try whether the game runs like this, only without what needs Steam. If it does, nothing else is needed
4. If it stops because it asks whether it is owned, **ask the user** before going on: may the mod answer this itself, in sandboxed test runs only? Say what happens otherwise. Do it only for a game that the user owns, and only within these limits:
   - active only with the sandbox, never with `--disable-sandbox` or in normal play
   - in a file of its own that only the launch script brings into the game, and takes away once the game has read it. It is never part of what players install, and the `deploy` script removes a forgotten one
   - a DLC counts as owned only if its files are there
   - only the answers to the game's own questions to Steam. If the program itself is protected (SteamStub, Denuvo or similar), stop and tell the user: do not work around it
5. Things that really need Steam, such as multiplayer or the Workshop, cannot be tested this way. Tell the user which, and ask before a test that connects

How it was done in Fell Seal: `src/TestRun/NoSteam.cs` and `run-game.py` of `fell-seal-access`. Steam's library is loaded early, and the names of the functions that connect are pointed at one that returns 0, as compiled code looks them up by name. A game that calls them in another way needs another place.

Without Steam, a game may log errors or write files before the sandbox has redirected its folders. Look for new files in the player's folder after the first run.

## Checks

With Steam running, and Big Picture Mode open if the user can do that, for a start and a quit of each instance:

- `logs/gameprocess_log.txt` in Steam's folder has no new line. A connected run adds "AppID <id> adding PID" and, at the end, "no longer tracking PID"
- `logs/cloud_log.txt` has no new line with the game's id
- The player's save folder has the same files and hashes as before
- `focus_log.py` in the skill's `scripts`, copied into the mod's `tools`, shows that neither Steam nor the game took the focus, from before the start until 15 seconds after the quit. Changes that the user makes are marked with the key or click before them
- The game shows its DLC as before

Never start and end the game in a loop to look for a fault: each end may interrupt the user.
