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

Write a launch script that launches the game in such a way that it doesn't take keyboard focus or bring its window to the front, see Grimdark for an example. Check that this holds for the whole startup, not only once the game has loaded, as the window can come to the front for a moment when it is created. Update `CLAUDE.md` with how to invoke it

## Step 4: Initialization

Set up the following by copying the code from the `Darkvision` mod and adapting it to the game (see "Reusing code" in [example-mods.md](example-mods.md)). Where an item names `soc-access` instead, port its behaviour onto the code from Darkvision, since the two mods have different versions of the graph UI and input code:

1. Dev server with hot reloading, and the ability to mute / unmute the game without restarting the game (muting is from `soc-access`). The dev server should also be enabled via a mod setting, which should be set for this user so they can start the game and you can debug later if needed.
2. Add an option to the launch script to launch it muted (i.e, it does not send screen reader speech or play sounds or music).
3. Graph UI framework and exposing the UI via the dev server
4. Prism integration. Do not rely on screen reader support built into the engine, such as Godot's AccessKit integration, and make sure that it does not speak at the same time as the mod
5. Internationalization
6. Command rebinding
7. Context-sensitive help (from `soc-access`)
8. Mod options screen that integrates with the game's own UI to configure settings, starting with command rebinding (the settings are from Darkvision, adding them to the game's own UI is from `soc-access`)
9. A command to turn the whole mod off and back on without restarting the game (from `soc-access`). While it is off, the game's keyboard and mouse input work as if the mod were not installed
10. Make the main menu accessible, following the per-screen workflow in `SKILL.md`

At the end of this step, you should be able to use the dev server to agentically interact with the game: inspect the UI, simulate input and hot reload. The user should be able to interact with the main menu and the mod options screen with their screen reader

## Step 5: screen inventory

- Use the decompiled code, if available, to inventory the screens that the game has, starting from the ones that will be needed first like the main menu and options screens. For screens, ensure that different modes like overlays, tabs, tooltips and events are also included
- Use the dev server to visit each screen it can reach and take a screenshot. Mark the rest as not yet seen
- For the screen inventory, save screenshots and other relevant info that you find (e.g, notes about mechanics or references to decompiled code) in `llm_docs/screens`
- Create additional folders in `llm_docs` if needed for game systems that span multiple screens or to make future reverse engineering easier
- Create a `llm_docs/saves` folder, which contains game saves for conveniently loading the game at various state points. These save files are committed to the repo. For example, just before a battle. Add a pointer to `CLAUDE.md` to this folder and mention how it should be used.

## Step 6: roadmap

Using the screen inventory, create a `docs/roadmap.md` file to keep track of the work that needs to be done to make the game accessible, use task list syntax to keep track of unfinished items. For screens, use the same name as the `llm_docs/screens` folder so roadmap items can find info about their respective screens from the previous step. If it is difficult to get to a specific screen directly via the REPL, create a save file for it, or have this noted as a planned task when it is time to work on the screen

## Step 7: documentation

Set up building of docs with `mdbook` by referencing `soc-access`

## Step 8: Self-improvement

Create a `llm_docs/mistakes.md` file.

Ensure that `CLAUDE.md` has instructions for maintaining the `llm_docs` folder in future sessions. Add a pointer to te mistakes file so future sessions can record their learnings. The pointer should also say to read the file before starting work.
