# Onboarding

For a mod that already exists, go to [Mods that already exist](#mods-that-already-exist).

Builders do steps 3, 4, 5 and 7, see "Who does what" in `SKILL.md`, and the main session does the others. Finish all steps without stopping in between, except for questions that block the work.

Ask these together at the start:

- which DLC the user owns
- which languages the mod should support, and which comes first
- whether missing reference mods may be cloned into sibling folders

Don't ask about these, unless there is a reason to doubt one: it is a mod of our own, for the keyboard only; screenshots in `llm_docs` are committed; the game may be started, and test builds installed in it. Use a community mod loader only if it lowers the effort or gives access to more mods, and tell the user why.

## Step 1: investigate the game

Have a Sonnet subagent gather these facts, with their sources: the game's language and engine, its mechanics, its manual and Wiki, and what could be difficult or impossible to make accessible, such as realtime elements that need very fast reactions to information that can't be spoken in time.

Also whether an official way of modding exists, or which existing community modding or reverse engineering efforts can be used.

Find out how a state can be set up for testing: debug commands or cheats, where saves are and whether they can be edited, and the functions that load a save, give items, or start a battle or event.

Judge yourself from them whether the game is practical to make accessible. If something could make it impractical, stop and tell the user before continuing.

## Step 2: setup

Copy [claude-md-template.md](claude-md-template.md) to the mod's `CLAUDE.md` and fill in what is known. The later steps each fill in their part.

Create these files in `llm_docs`:

- `mistakes.md`: rules from corrections and wrong assumptions
- `decisions.md`: what the user decided for the whole mod or a screen, by topic, in their own words with the date. Nothing that a session chose goes in here
- `questions.md`: only used while the user said to work without them. Each question has the answer that was assumed and what another answer would change

Create `docs/roadmap.md`, with the main menu, the mod options screen and the help screen as its first entries.

Ensure the tools are installed to work on the game, offering to help if any are missing.

- A decompiler such as ILSpy, or for C++ a disassembler
- A way to inject code into the game, such as BepInEx for Unity
- `game.props` in the mod's root, which has the game's folder as `GameDir`, and which every script and the build take it from. It is XML that MSBuild can import. `GameDir2` is optional: another installed copy, for a second instance. Commit a `game.props.example` that explains each value, without real paths. Look for the installed game yourself, ask the user if it is not found, and create `game.props`. It never holds secrets
- If the game can be decompiled, a `decompile.ps1` or `decompile.sh` script that writes the source to a `decompiled` folder. Run it
- `decompiled` and `game.props` are ignored by Git

## Step 3: launch script

Read how the grimdark entry in [example-mods.md](example-mods.md) does this before designing it. Write a launch script that launches the game on the normal desktop so it doesn't take keyboard focus or bring its window to the front. Check that this holds for the whole startup, also at the moment when the window is created

## Step 4: Initialization

Set up the following by copying the code from the `Darkvision` mod and adapting it to the game (see "Reusing code" in [example-mods.md](example-mods.md)). Where an item names `soc-access` instead, port its behaviour onto the code from Darkvision, since the two mods have different versions of the graph UI and input code. Remove what CODE-9 in [screens.md](screens.md) does not allow from the copied code:

1. Dev server with hot reloading, and the ability to mute / unmute the game without restarting the game (muting is from `soc-access`). It is enabled via a mod setting, which is off by default for new installs and never shown in the mod options screen. Set it for this user, so that they can start the game and you can debug later. The first lines of [driver.py](../scripts/driver.py) describe the routes that it needs:
   - `/ready` takes its answer from the game's own state: its loader, loading screen, transitions and animations that block input. The game is ready only when this has held for two frames
   - Try every kind of key once, including digits. In Unity, `Enum.TryParse` to a `KeyCode` also accepts numbers, so `1` becomes key code 1 without an error and nothing is pressed. Turn `0` to `9` into `Alpha0` to `Alpha9` first, and refuse other numbers
   - Copy driver.py into the mod as `tools/driver.py`. It brings the game into a state, moves the focus, presses keys, waits and checks, and prints what was spoken. It is a starting point: adapt it, or write another script if it does not suit the game. Copy [functions.py](../scripts/functions.py) as well, which prints single functions of a large code file, and try it on the game's code. If the names there include the class, as Ghidra's `Game_Shop__Buy` does, let the mod's copy also accept the last part, `Buy`
   - States for testing, in `tools/states.txt`. First write two that the others build on: `title`, which returns to the main menu from any screen, and `load`, which loads a save of `llm_docs/saves`. Make the first save by starting a new game in the sandbox. If the game cannot do this while it runs, they restart it. The other states add what the save does not keep, such as the party, by calling the game's functions instead of playing, and open a screen. Each ends with checks that fail in a wrong save. Builders and testers add the states that they need
2. Complete the launch script:
   - `start`, `stop` and `restart`. `start` installs the mod and starts the game. It returns only when `/ready` answers from the process that it started, or says why not, such as that the game closed, and where its log is
   - `start` and `restart` need either `--enable-sandbox` or `--disable-sandbox`, and stop with an error without one. Tests always use `--enable-sandbox`. `--disable-sandbox` uses the player's own saves and account, only when the user asks for it
   - In the sandbox, saves, settings and logs go to a folder of the mod, and the game is cut off from Steam or any other store before its own code runs, so that achievements, statistics and cloud saves do not reach the player's account. Separate saves alone don't do this. If either cannot be set up, the game does not start. If the game does not run without the store, ask the user
   - `--muted`: no screen reader speech, sounds or music. Always use it for tests. Watch out for changes in volume or video playback that could bypass it
   - `stop` asks the game to quit through the dev server. If it does not, end only the process that the script started, by its recorded id, never by name
   - `start` refuses if this instance is running already or its port is taken, as commands would silently go to the other game
   - If Steam starts the game again by itself, environment variables are lost: pass the settings in a file, and record the id of the last process
   - `--instance 2` starts another copy, only in the sandbox and only if the user allowed several. Each has its own port, save folder, log and process id, which the script works out from the number, with the same ports as `driver.py`. It uses the folder `GameDir2` of `game.props` if that is set. Otherwise, find out whether the game can run twice from `GameDir`, and write the answer in `CLAUDE.md`. If it can't, the script copies the game to `build/instance-2/game`, which Git ignores, and keeps the copy up to date. Tell the user how much space this takes before the first copy
   - The window that has the focus keeps it, also when the game quits. Steam's window can come to the front then

   Try it before a test plays the game: the player's save folder is unchanged after a run, the log says that the store is cut off, the focus stays through start and quit, and if several instances are allowed, a key sent to one does not change the other

3. Graph UI framework and exposing the UI via the dev server, with the review buffers (from `soc-access`)
4. Prism integration. Let Prism detect the screen reader by itself. Do not rely on screen reader support built into the engine, such as Godot's AccessKit integration
5. Internationalization
6. Command rebinding
7. Context-sensitive help (from `soc-access`), with commands that only work on the current screen shown first
8. Mod options screen that looks like and integrates with the game's own UI, starting with command rebinding (the settings are from Darkvision, adding them to the game's own UI is from `soc-access`). It is opened by a "Mod options" button next to the "Options" button of the game, on every screen that has one, and by no hotkey. Check that the button looks right. For screens built later, add this as a subtask in the inventory
9. A command to turn the whole mod off and back on without restarting the game (from `soc-access`). While it is off, the game's keyboard and mouse input work as if the mod were not installed
10. The behaviour of controls as in UI-9 of [screens.md](screens.md). For wrapping with Tab, play a suitable sound cue from the game. Compare each kind of control with the reference mod first, including what Enter, Space, Escape, Delete and left / right do and what is said for a disabled or empty one, and ask the user about differences in one go. Then go through "Cases to try" in [testing.md](testing.md) for each kind, and have them reviewed before building more screens, as every screen copies their faults
11. Make the main menu accessible, following the workflow in `SKILL.md`. It is reviewed together with the mod options screen and the help
12. On startup, the mod says "<mod name> <version> ready". The version is a constant in one place, and starts with `0.1.0`
13. A `deploy` script that compiles the mod and copies it to the game, also while the game is running, and a `test` script for the unit tests

At the end of this step, the user hears the mod ready message at startup, and can use the main menu and the mod options screen with their screen reader.

### Development tools

Before step 5, try each of these in the running game, twice in a row:

- Move the focus directly to a control of the graph UI by its id or name, without pressing Tab or arrow keys to get there. Then send the key to try, such as Enter on a button or Right on a slider, through the mod's normal input handling. This also works for entries of a long list that are not visible. If no control matches, or several do, it stops with an error that lists the similar ones
- Wait until the game is ready, or until a condition is true, instead of for a fixed time. A timeout says what was missing
- Bring the game into a named state from any other, and check that it is the right one
- An unknown key, command or option gives an error

If the game makes one of these impossible, write the reason and what is used instead under "Commands" in `CLAUDE.md`, and tell the user.

## Step 5: screen inventory

- Inventory the screens that the game has from its code, starting with the ones that are needed first. Include modes such as overlays, tabs, tooltips and events. For a control that switches between states, list every state by name from the code, e.g, "network display: hidden, faint, bright" rather than "show the network"
- Use the dev server to visit each screen it can reach and take a screenshot, including one for each state of its switching controls. Mark the rest as not yet seen
- Save the screenshots and what you find, such as mechanics or places in the code, in `llm_docs/screens`, with one `notes.md` for each screen, copied from [notes-template.md](notes-template.md). Its lists are filled in when the screen is made accessible. Write the notes of one screen before going on to the next. What several screens share goes in `llm_docs/systems`
- Before committing a save, check it and its file name for personal data, such as a Steam ID, account name or the path of the user's folder. Remove it if the game still loads the save, otherwise don't commit that save and tell the user

Delegate to subagents, with each inventorying at most 5 screens at a time.

Write an index in `llm_docs/screens/README.md` that lists every state of every screen from the code, each with how it is reached, and its screenshot or the concrete reason why there is none. The inventory is complete when no row lacks both, not when the subagents say so.

From the index, plan the states and saves in `llm_docs/saves/readme.md`: as few saves as possible, each serving many screens, such as early game, late game with everything unlocked, and before a battle. What a save lacks is set by a state that calls the game's functions. Include rare situations, such as defeat, an empty list or a full inventory. Make the ones for the first group of screens now, and the others before their group is built. Show the user the list of planned saves and states, and how each state is reached.

Then have another subagent review the inventory and this plan. It compares the index with the game's own files, and checks that every screen can be reached with the planned states. It also compares the rules that sessions added to `CLAUDE.md` with this skill.

For each kind of screen and control in the inventory, find out how the mod gets its text, its state and its changes, and what activates it, following [reverse-engineering.md](reverse-engineering.md). Also find out how the game receives keys, and what depends on the mouse being over something. Try each on one real screen in the running game, and write the results in `llm_docs/systems/game-access.md`. Builders use these ways. If one does not fit their screen, they correct the file.

In all research, mark what was only read in the code as "not tried", and write "not found", with where you looked, instead of "does not exist".

Fill in the reference mods in `CLAUDE.md`, from "Which mod for what" in [example-mods.md](example-mods.md) and inform the user about which reference mods various patterns will be used, do use the ones the user tells you about.

Then for main screens (which are likely to be more complex), model the screen and ask the user if the proposed graph UI model is acceptable. Getting this right will save a lot of time by preventing rework. Also if there are screens that are similar, find a representative screen for each group and also confirm modelling with the user. Note that trivial screens like the main menu and options screen shouldn't need this usually.

## Step 6: roadmap

Add the screens of the inventory to `docs/roadmap.md` as a task list. Each has the name of its folder in `llm_docs/screens`, a link to its `notes.md`, and its state, see "Reviews" in `SKILL.md`. Subtasks, such as reading the map, moving units and giving orders on a main screen, go in that screen's `notes.md`. The order that screens will be made accessible is in the roadmap.

## Step 7: documentation

Set up building of docs with `mdbook` by referencing `soc-access`

- Start with the readme, intro, getting started and installation pages, including how to install by hand
- GitHub workflow for publishing it

## Step 8: check

Before saying that onboarding is finished, go through all steps above, and name what is missing in each.

## Mods that already exist

When this skill is added to a mod that already exists, do not run the steps above or rearrange its documents. Before the first change:

1. Read `CLAUDE.md`, `AGENTS.md`, the documentation and recent commits. Find where the repository already keeps the same knowledge, such as a list of keys, decisions of the owner, notes about the game, a roadmap, or a list of known issues
2. Find out how to build, install, start and test the mod. Check which of the tools under [Development tools](#development-tools) it has, by trying them with the mod's own scripts, not only by looking for files. Also check whether the game's code can be searched, and whether tests run muted, without taking the focus, and without touching the player's saves or their Steam account
3. Tell the user in a short summary what you found, what is missing for this workflow, and what you suggest. Ask about these together:
   - where the notes go. Suggest `llm_docs/screens/<screen>/notes.md`, unless the repository has its own place for notes about screens
   - where the states of each screen is kept, if there is no roadmap
   - which of the missing development tools to add: what adding each would take, and what you recommend for the task at hand
   - which reference mod to compare with, if the repository does not say
4. Add only the development tools that the user agrees to, before the other work, as in step 4 above and in a commit of their own. Write the answer in `llm_docs/decisions.md`, and which tools the mod has under "Commands" in `CLAUDE.md`. Don't ask again unless something changes
5. Leave an existing `.env` or similar files and the scripts that use it as they are, unless the user wants `game.props` instead. Add the parts of [claude-md-template.md](claude-md-template.md) that are missing to `CLAUDE.md`, at least "How to work here" and "Keeping the documents up to date", with the places that the repository uses

Link to existing documents instead of copying them: if there is already a table of keys or a list of decisions, "From" in the notes can name it, and "Decisions" is a link. Where a document and the running mod disagree, tell the user. Decisions of the owner in existing documents count as the user's decisions.

If the repository's own rules conflict with this skill, follow those that the user decided. Any other, such as one that an earlier session wrote, goes to the user, and this skill applies until they answer.

### How much to do

How the mod behaves today stays, unless the task or a decision of the user says otherwise. Players are used to it. For a new screen or an audit, if the reference mod or a rule of this skill differs from it, ask the user which one is right. For a small change, only mention a difference that you noticed. Before treating a document's rule as the user's decision, check that it was the user who made it.

- **A fix or small change**: read the notes if there are any. Try what the change touches before and after it, so that you know what was already different, with the cases from "Cases to try" in [testing.md](testing.md) that apply. Write down only new facts and past faults. No lists, no comparison with the reference mod, and a review only if "Changes to what was already reviewed" in `SKILL.md` asks for one
- **A new screen, or a rebuilt one**: the workflow in `SKILL.md`, as for a new mod
- **An audit**, only if the user asks for one. It reports, and fixes nothing: the user decides what is fixed, and in which order
  1. One reviewer checks what all screens share: how they read the game and activate things, the controls of UI-9, and the shared code. Tell the user what was found before going on, as one cause can affect every screen
  2. Plan the states for the screens to be audited, and have the missing ones made
  3. Reviewers go through whole screens, starting with the ones used most, such as the map. A screen without notes gets its lists first. The roadmap gets one line for each screen: the date, what was tried and what was not

For a fix or a small change, something else that was wrong before is reported to the user, not fixed along the way. For a new or rebuilt screen, "No loose ends" in `SKILL.md` applies instead. Keep a screen as "before this workflow" in the roadmap until the whole screen is reviewed.
