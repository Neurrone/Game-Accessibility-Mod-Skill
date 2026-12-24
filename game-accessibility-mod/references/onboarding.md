# Onboarding

## Step 1: investigate the game

Research the following with Sonnet:

- Information about the game: what language and engine it is written in, its mechanics, and whether elements of it could be difficult or impossible to make accessible. For example, realtime elements that require very fast reaction times where the inputs can't be communicated efficiently to the user. For example, RTS games. Find the game manual if available, as well as the game's Wiki

If something could make the game impractical to make accessible, stop and tell the user before continuing.

## Step 2: setup

Ensure the tools are installed to work on the game. Ask the user before installing anything

- If the game can be decompiled (e.g, a Unity game), ensure that a decompiler like ILSpy is installed. Likewise if it is in C++, ensure that the appropriate disassemblers are installed
- A way to inject code into the game. For example, BepInEx for Unity / C#-based games
- If the game can be decompiled, write a `decompile.ps1` or `decompile.sh` script that takes the game's install path from a `.env` file and run the script. The script should decompile the game's source to a `decompiled` folder. `decompiled` and `.env` must never be committed. Ensure there are pointers to these scripts and the decompiled source in `CLAUDE.md`

## Step 3: launch script

Write a launch script that launches the game on the normal desktop so it doesn't take keyboard focus or bring its window to the front, see the grimdark entry in [example-mods.md](example-mods.md) for an example. Check that this holds for the whole startup, not only once the game has loaded, as the window can come to the front for a moment when it is created. Update `CLAUDE.md` with how to invoke it

## Step 4: Initialization

Set up the following by copying the code from the `Darkvision` mod and adapting it to the game (see "Reusing code" in [example-mods.md](example-mods.md)). Where an item names `soc-access` instead, port its behaviour onto the code from Darkvision, since the two mods have different versions of the graph UI and input code:

1. Dev server with hot reloading, and the ability to mute / unmute the game without restarting the game (muting is from `soc-access`). The dev server should also be enabled via a mod setting, which should be set for this user so they can start the game and you can debug later if needed. The dev server should be off by default for new installs, and never exposed through the mod options screen
2. Add an option to the launch script to launch it muted (i.e, it does not send screen reader speech or play sounds or music) and always use it when you are testing the game. Update CLAUDE.md to document how to use the script and to do so muted when testing.
3. Graph UI framework and exposing the UI via the dev server
4. Prism integration. Do not rely on screen reader support built into the engine, such as Godot's AccessKit integration, and make sure that it does not speak at the same time as the mod
5. Internationalization
6. Command rebinding
7. Context-sensitive help (from `soc-access`)
8. Mod options screen that integrates with the game's own UI to configure settings, starting with command rebinding (the settings are from Darkvision, adding them to the game's own UI is from `soc-access`). On every screen that has an "Options" button for opening the game options, have a "Mod options" button next to it that opens a separate options screen for mod options. Ensure that this extra button renders fine visually. For future screens that require this, add a subtask for it in the screen inventory
9. A command to turn the whole mod off and back on without restarting the game (from `soc-access`). While it is off, the game's keyboard and mouse input work as if the mod were not installed
10. Make the main menu accessible, following the per-screen workflow in `SKILL.md`
11. Tab or shift-tab navigation should wrap in either direction, playing a suitable sound cue from the game to indicate when this happens
12. The mod version should be set as a constant, e.g in the build config. On startup, it says "<mod name> <version> ready", with the version starting from `0.1.0` initially
13. A `deploy.ps1` or `deploy.sh` script that compiles the mod and copies the build output to the game. Account for the game running
14. A `test.ps1` or `test.sh` script for running tests
15. Update CLAUDE.md with instructions on how to invoke the dev server, and mention that a running game can be live reloaded without asking for permission. Ensure it has instructions on how to run the deploy and test script

At the end of this step, you should be able to use the dev server to agentically interact with the game: inspect the UI, simulate input and hot reload. The user should hear the mod ready message at startup and can use the main menu and the mod options screen with their screen reader

## Step 5: screen inventory

- Use the decompiled code, if available, to inventory the screens that the game has, starting from the ones that will be needed first like the main menu and options screens. For screens, ensure that different modes like overlays, tabs, tooltips and events are also included. For a control that switches between states, list every state by name from the code, e.g, "network display: hidden, faint, bright" rather than "show the network"
- Use the dev server to visit each screen it can reach and take a screenshot, including one for each state of its switching controls. Mark the rest as not yet seen
- For the screen inventory, save screenshots and other relevant info that you find (e.g, notes about mechanics or references to decompiled code) in `llm_docs/screens`, one `notes.md` for each screen, copied from [notes-template.md](notes-template.md) and filled in as described in [screens.md](screens.md). Its checks are filled in when the screen is made accessible
- Create additional folders in `llm_docs` if needed for game systems that span multiple screens or to make future reverse engineering easier
- Create a `llm_docs/saves` folder, which contains game saves for conveniently loading the game at various state points. These save files are committed to the repo. For example, just before a battle, victory or defeat. Add a pointer to `CLAUDE.md` to this folder and mention how it should be used. Add a `llm_docs/saves/readme.md` folder which serves to index the saves.

If the game is very similar to one of the reference mods, add a pointer to it in `CLAUDE.md`

## Step 6: roadmap

Using the screen inventory, create a `docs/roadmap.md` file to keep track of the work that needs to be done to make the game accessible, use task list syntax to keep track of unfinished items. For screens, use the same name as the `llm_docs/screens` folder, linking each screen to its associated `notes.md`. If it is difficult to get to a specific screen directly via the REPL, have this noted as a planned task when it is time to work on the screen in the roadmap and also plan to create a save file for it.

For example, the main screen of a game with a map may require reading the map, moving units, providing orders etc. These subtasks should be in that screen's `notes.md`

Delegate to subagents, with each inventorying at most 5 screens at a time.

Then, review the inventory adversarially with another subagent to ensure it is accurate.

## Step 7: documentation

Set up building of docs with `mdbook` by referencing `soc-access`

- Start with the readme, intro, getting started and installation pages. The installation page should mention how to perform a manual install
- GitHub workflow for publishing documentation

## Step 8: Self-improvement

Create a `llm_docs/mistakes.md` file.

Ensure that `CLAUDE.md` has instructions for maintaining the `llm_docs` folder in future sessions, including to read a screen's notes before changing it and to update its checks. Add a pointer to the mistakes file so future sessions can record their learnings. The pointer should also say to read the file before starting work.
