# Onboarding

For a mod that already exists, go to [Mods that already exist](#mods-that-already-exist).

Subagents do steps 3, 4, 5 and 7, as described under "Who does what" in `SKILL.md`, and the main session does the others. For work that is not a screen, leave out what does not fit in the brief. Finish all steps without stopping in between, except for questions that block the work.

Ask these together at the start:

- which DLC the user owns
- which languages the mod should support, and which comes first
- whether missing reference mods may be cloned into sibling folders

Don't ask about these, unless there is a reason to doubt one: it is a mod of our own, not a contribution to another one; it is for the keyboard only; screenshots in `llm_docs` are committed; the game may be started, and test builds installed in it. Use a community mod loader only if it lowers the effort or provides access to more community mods, and tell the user why.

## Step 1: investigate the game

Have a Sonnet subagent gather the following facts, with their sources. Judge yourself from them whether the game is practical to make accessible:

- Information about the game: what language and engine it is written in, its mechanics, and whether elements of it could be difficult or impossible to make accessible. For example, realtime elements that require very fast reaction times where the inputs can't be communicated efficiently to the user. For example, RTS games. Find the game manual if available, as well as the game's Wiki

If something could make the game impractical to make accessible, stop and tell the user before continuing.

## Step 2: setup

Copy [claude-md-template.md](claude-md-template.md) to the mod's `CLAUDE.md` and fill in what is known. The later steps each fill in their part.

Create these files in `llm_docs`:

- `mistakes.md`: rules from corrections and wrong assumptions
- `decisions.md`: what the user decided for the whole mod or a screen, by topic, in their own words with the date. Nothing that a session chose goes in here
- `questions.md`: only used while the user said to work without them. Each question has the answer that was assumed and what another answer would change

Add a hook to the mod's `.claude/settings.json` that reminds you after a compaction, as summaries of a session tend to lose the rules of this skill:

```json
{
  "hooks": {
    "SessionStart": [
      {
        "matcher": "compact",
        "hooks": [
          {
            "type": "command",
            "command": "echo The context was compacted. Read SKILL.md and the reference file for the current step again from disk, as CLAUDE.md says, before going on. The summary is not enough."
          }
        ]
      }
    ]
  }
}
```

Create `docs/roadmap.md`, with the main menu, the mod options screen and the help screen as its first entries.

Ensure the tools are installed to work on the game. Look first whether another mod in the sibling folders already has them, and make a copy for this one. Ask the user before installing anything else

- If the game can be decompiled (e.g, a Unity game), ensure that a decompiler like ILSpy is installed. Likewise if it is in C++, ensure that the appropriate disassemblers are installed
- A way to inject code into the game. For example, BepInEx for Unity / C#-based games
- If the game can be decompiled, write a `decompile.ps1` or `decompile.sh` script that takes the game's install path from a `.env` file and run the script. The script should decompile the game's source to a `decompiled` folder. `decompiled` and `.env` must never be committed

## Step 3: launch script

Read how the grimdark entry in [example-mods.md](example-mods.md) does this before designing it. Write a launch script that launches the game on the normal desktop so it doesn't take keyboard focus or bring its window to the front. Check that this holds for the whole startup, not only once the game has loaded, as the window can come to the front for a moment when it is created

## Step 4: Initialization

Set up the following by copying the code from the `Darkvision` mod and adapting it to the game (see "Reusing code" in [example-mods.md](example-mods.md)). Where an item names `soc-access` instead, port its behaviour onto the code from Darkvision, since the two mods have different versions of the graph UI and input code. Remove what CODE-9 in [screens.md](screens.md) does not allow from the copied code:

1. Dev server with hot reloading, and the ability to mute / unmute the game without restarting the game (muting is from `soc-access`). The dev server should also be enabled via a mod setting, which should be set for this user so they can start the game and you can debug later if needed. The dev server should be off by default for new installs, and never exposed through the mod options screen. Its helper for keys names the control that must have focus, and refuses to press if another one has it
2. Add an option to the launch script to launch it muted (i.e, it does not send screen reader speech or play sounds or music) and always use it when you are testing the game. Watch out for changes in volume or video playback that could bypass the mute. The same option uses a separate save folder if possible, and cuts the game off from achievements, statistics and cloud saves, before anything is played by a script
3. Graph UI framework and exposing the UI via the dev server, with the review buffers (from `soc-access`)
4. Prism integration. Let Prism detect the screen reader by itself. Do not rely on screen reader support built into the engine, such as Godot's AccessKit integration, and make sure that it does not speak at the same time as the mod
5. Internationalization
6. Command rebinding
7. Context-sensitive help (from `soc-access`)
8. Mod options screen that looks like and integrates with the game's own UI to configure settings, starting with command rebinding (the settings are from Darkvision, adding them to the game's own UI is from `soc-access`). On every screen that has an "Options" button for opening the game options, have a "Mod options" button next to it that opens a separate options screen for mod options. No separate hotkey is needed to open this mod options screen. Ensure that this extra button renders fine visually. For future screens that require this, add a subtask for it in the screen inventory
9. A command to turn the whole mod off and back on without restarting the game (from `soc-access`). While it is off, the game's keyboard and mouse input work as if the mod were not installed
10. The behaviour of controls as in UI-9 of [screens.md](screens.md). For wrapping with Tab, play a suitable sound cue from the game
11. Make the main menu accessible, following the workflow in `SKILL.md`. It is reviewed together with the mod options screen and the help
12. The mod version should be set as a constant, e.g in the build config. On startup, it says "<mod name> <version> ready", with the version starting from `0.1.0` initially
13. A `deploy.ps1` or `deploy.sh` script that compiles the mod and copies the build output to the game. Account for the game running
14. A `test.ps1` or `test.sh` script for running tests

At the end of this step, you should be able to use the dev server to agentically interact with the game: inspect the UI, simulate input and hot reload. The user should hear the mod ready message at startup and can use the main menu and the mod options screen with their screen reader

## Step 5: screen inventory

- Use the decompiled code, if available, to inventory the screens that the game has, starting from the ones that will be needed first like the main menu and options screens. For screens, ensure that different modes like overlays, tabs, tooltips and events are also included. For a control that switches between states, list every state by name from the code, e.g, "network display: hidden, faint, bright" rather than "show the network"
- Use the dev server to visit each screen it can reach and take a screenshot, including one for each state of its switching controls. Mark the rest as not yet seen
- For the screen inventory, save screenshots and other relevant info that you find (e.g, notes about mechanics or references to decompiled code) in `llm_docs/screens`, one `notes.md` for each screen, copied from [notes-template.md](notes-template.md) and filled in as described in [screens.md](screens.md). Its checks are filled in when the screen is made accessible. The notes of one screen are written before going on to the next
- Create additional folders in `llm_docs` if needed for game systems that span multiple screens or to make future reverse engineering easier
- Create a `llm_docs/saves` folder, which contains game saves for conveniently loading the game at various state points. These save files are committed to the repo. For example, just before a battle, victory or defeat. Add a `llm_docs/saves/readme.md` file which serves to index the saves. Before committing a save, check it and its file name for personal data, such as a Steam ID, account name or the path of the user's folder. Remove it if the game still loads the save, otherwise don't commit that save and tell the user

Delegate to subagents, with each inventorying at most 5 screens at a time.

Write an index in `llm_docs/screens/README.md` that lists every state of every screen from the code, each with its screenshot or the concrete reason why there is none. The inventory is complete when no row lacks both, not when the subagents say so.

Then, review the inventory adversarially with another subagent, which compares the index with the game's own files. It also compares the rules that sessions added to `CLAUDE.md` with this skill.

Fill in the reference mods in `CLAUDE.md`, from "Which mod for what" in [example-mods.md](example-mods.md).

## Step 6: roadmap

Add the screens of the inventory to `docs/roadmap.md`, to keep track of the work that needs to be done to make the game accessible, use task list syntax to keep track of unfinished items. For screens, use the same name as the `llm_docs/screens` folder, linking each screen to its associated `notes.md`. Each screen has its state, see "Reviews" in [screens.md](screens.md). If it is difficult to get to a specific screen directly via the REPL, have this noted as a planned task when it is time to work on the screen in the roadmap and also plan to create a save file for it.

For example, the main screen of a game with a map may require reading the map, moving units, providing orders etc. These subtasks should be in that screen's `notes.md`

## Step 7: documentation

Set up building of docs with `mdbook` by referencing `soc-access`

- Start with the readme, intro, getting started and installation pages. The installation page should mention how to perform a manual install
- GitHub workflow for publishing documentation

## Step 8: check

Before saying that onboarding is finished, go through all steps above, and name what is missing in each.

## Mods that already exist

When this skill is added to a mod that already exists, do not run the steps above or rearrange its documents. Before the first change:

1. Read `CLAUDE.md`, `AGENTS.md`, the documentation and recent commits. Find where the repository already keeps the same knowledge, such as a list of keys, decisions of the owner, notes about the game, a roadmap, or a list of known issues
2. Find out how to build, install, start and test the mod, whether there is a dev server or another way to send keys and read what was spoken, and whether tests can run without touching the player's saves
3. Tell the user in a short summary what you found, what is missing for this workflow, and what you suggest. Ask about these together:
   - where the notes go. Suggest `llm_docs/screens/<screen>/notes.md`, unless the repository has its own place for notes about screens
   - where the state of each screen is kept, if there is no roadmap
   - what to add from the steps above, such as a dev server, a muted launch or the hook
   - which reference mod to compare with, if the repository does not say
4. Add the parts of [claude-md-template.md](claude-md-template.md) that are missing to `CLAUDE.md`, at least "How to work here" and "Keeping the documents up to date", with the places that the repository uses

Link to existing documents instead of copying them: if there is already a table of keys or a list of decisions, "From" in the notes can name it, and "Decisions" is a link. Where a document and the running mod disagree, tell the user. Decisions of the owner in existing documents count as the user's decisions.

If the repository's own rules conflict with this skill, follow those that the user decided. Any other, such as one that an earlier session wrote, goes to the user, and this skill applies until they answer.

### Screens without checks

Do not stop to write checks for the whole mod, and do not write rows from the mod's code to make a screen look complete. When you work on a screen that has none, or whose review does not answer the rules in [review-template.md](review-template.md):

1. Copy the "Checks" and "Decisions" sections from [notes-template.md](notes-template.md) to its notes, with everything left at "unchecked"
2. Fill the lists for the parts that your change touches, and for what shares code with them. Take what is expected from the game and the reference mod, as for a new screen
3. Test these before the change too, so that you know what was already different. Something that was wrong before and is not part of the task is reported to the user, not fixed along the way
4. Keep the screen as "before this workflow" in the roadmap until the whole screen is reviewed, and name the parts that were

Players are used to how an existing screen behaves. If what is expected according to the reference mod differs from what the mod does today, ask the user which one is right.

Offer the user to check whole screens as separate work, starting with the ones used most, such as the map.
