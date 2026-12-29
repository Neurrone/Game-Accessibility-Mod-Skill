# Example mods

## Which mod for what

- Code and architecture: Darkvision
- Controls, buffers, the command list, help, mod options, the wording of announcements, and sounds: `soc-access`. For tooltips with clickable elements: Darkvision
- The map and what belongs to the genre, including its keys: the mod whose game is most similar, e.g, `Civ-V-Access` for a 4X game or a hex grid on a world map, or `soc-access` for tile-based combat like in Heroes of Might and Magic

"The reference mod" in this skill means the mod named here for the matter at hand. Read how it does something before designing your own, also for tools such as the launch script or finding addresses in a native game.

## Following a reference mod

Players know its keys, wording and behaviour, so follow it unless the order in "Deciding, and asking the user" in `SKILL.md` settles the difference, or the user agrees to it. Do not judge alone whether a difference matters, as many look like improvements: "easier to remember", "simpler", "minor", "redundant" and "not yet" are not reasons. Staying silent where the reference mod speaks is a difference too.

1. List what the reference mod has in the area you are working on, from its source and docs, in the screen's notes: features, confirmations, settings with their choices, spoken texts, tests, and a table of every key beside this mod's, including keys it leaves unused on purpose, such as the arrow keys on a hex grid
2. Compare behaviour, not names. For each item, write down what the reference mod does in each situation, with its source file and line, and beside it what this mod does or will do. Read the whole handler, not only the lines that a search found, and include what Enter, Space, Escape, Tab, left / right and the keys for going through a list do. Situations include: nothing there, one thing, several things in the same place, an enemy, something already selected, nothing selected, a repeated press and the limits. For example, "Enter: implemented" is not an answer, while "Enter on a tile with a city and a unit: opens a list of both (file:line)" is
3. Ask the user before building about every difference that this order does not settle, and every feature you would leave out. If a key clashes with the game or with this mod, propose a change to only that key, not the related keys. Features that cannot apply to this game only need the reason in the notes, and replacing the reference mod's terms with this game's own terms is not a difference
4. For a map or another main screen that the player uses all the time, also show the user:
   - the table of keys, with every difference and clash
   - the kinds of things on the map, how many types of each there are, and the questions a player needs to ask about them, with the key, scanner category or survey that answers each. A question that needs several lists, or has no answer, shows what is missing
   - the categories and subcategories of a scanner or similar list beside the reference mod's, in order, with what each is grouped by
   - the ranges and areas, with the ways to announce each, see [screens.md](screens.md)
   - the order of the tab stops, with a reason for each position, how many presses away each is, and which ones you suggest a key for
5. Reuse its texts, adapted to this game, and replicate its tests for the functionality you take

## Where they are

Reference mod's source code should live in sibling folders of the project, e.g `../Darkvision`. If one that you need is missing, ask the user before cloning it there from its repository below. The paths below may differ in a newer version

## Reusing code

Copy code from these mods instead of rewriting it, as a rewrite tends to bring back bugs that were already fixed.

- Copy code that doesn't depend on the game, changing only names and namespaces, such as Darkvision's `UI/Graph/` and its unit tests. Groups differ in Darkvision, see UI-9 in [screens.md](screens.md): take `TreeRight` and `TreeLeft` in `ui/graph/KeyGraph.cs`, how `ui/GraphNavigator.cs` handles their results, and their tests in `tests/KeyGraphTests.cs` from `soc-access`
- Copy the speech, dev server, hot reload, input and rebinding, localization, buffers and settings code as well, but check each file for calls to the original game, its engine or its libraries, and replace those. `soc-access` has unit tests for more of these areas than Darkvision
- Adapt code that is tied to the game, such as screens, scanner sources and event hooks: keep the structure and what the player hears, and replace the parts that read the game
- If the new game uses a different language or engine, port the design and the tests. For example, grimdark's graph UI is a C++ port of Darkvision's
- Before copying a file, check what else it depends on, and copy or replace that too
- Keep the original mod's copyright and licence notice with the copied code, including for any third-party libraries that come with it

## List of Mods

Only the places to start from are listed. Search the mod for the rest: files are named after what they do, such as `Scanner`, `Bookmarks` or `Help`. The paths were last checked on 2026-12-28.

### Darkvision

Pathfinder: Wrath of the Righteous, CRPG, Unity. https://github.com/bradjrenshaw/darkvision-wotr. The reference for good engineering patterns. Paths are relative to `src/`:

- graph UI: engine in `UI/Graph/`, driven by `UI/GraphNavigator.cs`. Screens derive from `Screens/Screen.cs`, with `Screens/MainMenuScreen.cs` as an example
- speech: `Speech/`, through the Loadstar audio library, which loads Prism. Reading order and what is repeated: `UI/ControlTypes.cs`, `UI/Graph/GraphAnnouncer.cs`. Configurable announcements: `UI/Announcements/`, `Events/EventRegistry.cs`
- internationalization: `Message.cs`, `Localization/`. Buffers: `Buffers/`. Tooltips: `UI/Tooltips/`
- dev server and REPL: `Dev/`. Hot reload: `Modularity/ModuleLoader.cs`, `Host/Main.cs`
- command rebinding: `Input/InputManager.cs`, `Settings/BindingSetting.cs`
- scanner and sonification of the environment: `Exploration/`

### Civ-V-Access

Civilization V, 4X, C++ with Lua scripting. https://github.com/rashadnaqeeb/Civ-V-Access. Paths are relative to `src/dlc/UI/`, where the files begin with `CivVAccess_`:

- in `InGame/`: hex grid (`HexGeom`), what is said about a tile (`PlotComposers`), activating a tile with several things on it (`CursorActivate`), giving orders (`UnitControlCore`), previews of a move or attack (`UnitTargetMode`), summarizing terrain (`SurveyorCore`), scanner (`ScannerCore`), also for valid targets in combat (`ScannerBackendTargets`), bookmarks and audio beacons
- also in `InGame/`, events that only sighted players would notice: `ForeignUnitWatch`, `CombatLog`, `RevealAnnounce` (what comes into view or leaves it), with `MessageBuffer` for reviewing them
- settings and their choices: `InGame/CivVAccess_InGameStrings_en_US.lua` (`SETTINGS_`), and the readme
- complex screens: `Shared/CivVAccess_TabbedShell.lua`, `Shared/CivVAccess_BaseTableCore.lua`, `TechTree/`. Help: `Shared/CivVAccess_Help.lua`
- from the root of the repository: described images in `docs/leader-descriptions.md` and `docs/great-work-descriptions.md`, movies with audio description in `audio described intros/`, and calling a native screen reader library from Lua through a proxy DLL in `src/proxy/proxy.c`

### VisionNotIncluded

Oxygen Not Included, colony simulator, Unity. https://github.com/rashadnaqeeb/VisionNotIncluded. Paths are relative to `OniAccess/`:

- in `Handlers/Tiles/`: scanner (`Scanner/`), larger cursor sizes for exploring (`TileCursor.cs`, `AreaScan/`), information of map overlays (`Overlays/`, `GlanceComposer.cs`), bookmarks (`FastTravel/`)
- building and shapes: `Handlers/Build/`, `Audio/ShapeEarconPlayer.cs`. Other sonification: `Audio/`
- complex screens: `Handlers/Screens/DetailsScreenHandler.cs`, `Widgets/SideScreenWalker.cs`
- audio descriptions of video: `Handlers/Screens/VideoDescriptions.cs`
- Mac support: `Speech/SpeechOutputSelector.cs`, and `EnableMod/mac/` in the root

### soc-access

Songs of Conquest, like Heroes of Might and Magic, Unity. https://github.com/Neurrone/soc-access. Paths are relative to `soc-access/`; a leading `/` means the root of the repository:

- graph UI and complex screens: `/docs/ui-graph.md`, `screens/GraphScreen.cs`, `ui/graph/`
- story dialogs: `screens/StoryTextScreen.cs`, `adapters/DialogueMenuAdapter.cs` (`AdvanceNow`). The announcements of camera movement (`StoryCameraFocus*`) are specific to that game: don't copy them
- hex-grid combat: `screens/CombatScreen.cs`, `ui/CombatHexGrid.cs`. Narration: `events/CombatNarrationPlanner.cs`. Damage previews: `adapters/CombatAdapter.AttackPreview.cs`, `ui/CombatAttackPreviewText.cs` (wording)
- review buffers: `buffers/`, `/docs_src/src/buffers.md`
- scanner: `scanner/ScannerController.cs`. Grouping nearby resources: `/clusters-plan.md`. Bookmarks: `bookmarks/`. Sonification: `audio/`
- direct Prism bindings: `speech/PrismNative.cs`, `speech/SpeechService.cs`
- context-sensitive help: `screens/CommandListScreen.cs`, `input/AvailableCommands.cs`
- muting the game and speech: `dev/GameMute.cs`, `/run-game.ps1`. Turning the whole mod off and on: `SocAccessMod.cs`, `input/AccessibilityInputRouter.cs`
- mod options in the game's own UI: `screens/ModOptionsScreen.cs`, `ui/ModDialog.cs`, `adapters/OptionsMenuHost.cs`. Conflicts of keys with the game's: `input/ModKeybindConflicts.cs`
- multiplayer: `/multiplayer-plan.md`, `scopes/PlayerScope.cs`. Mac: `/docs/macos.md`
- AI-written battlefield descriptions: `/battlefields/PROMPT.md`
- publishing the guide with mdbook: `/docs_src/`, `/build_docs.sh`, `/.github/workflows/build-docs.yml`

### rotp-access

Remnants of the Precursors, 4X, Java. https://github.com/Neurrone/rotp-access

- announcing ranges and areas only when the cursor crosses their edge, and a key that says them for the current position: `map/GalaxyMap.java` (`landed`, `rangeHere`, `coordinates`) and `map/GameMap.java` (`rangeWord`) in `module/src/main/java/rotpa/module/`; design in `docs/keymap.md` ("Range speech") and `docs/decisions.md`

### grimdark

Grim Dawn, ARPG, C++. https://github.com/ahicks92/grimdark. Paths are relative to `src/`; a leading `/` means the root of the repository:

- reverse engineering of C++: scripts in `/tools/`, findings in `/docs/exe-ui-layout.md` and `/docs/re_*.md`, used in `hooks.h`, `gameapi.h`, `exe_ui.h`
- finding addresses again after an update of the game: `/tools/exe_reloc.py` compares the code of the old and new version, so keep a dump of each version. `version_gate.cpp` installs no hooks in a version of the game that it does not know, and says so
- do not copy its text capture (`textcap`), which CODE-7 in [reverse-engineering.md](reverse-engineering.md) forbids
- launching the game without it taking focus: "How it stays unfocused" in `/AGENTS.md`, `/tools/inject.ps1` (`-Launch`), `inject/main.cpp`, `hooks.cpp` ("dev mode")
- waiting until the game is ready, and bringing it into a state by calling its functions: `/settle` and `/teleport` of its dev server, used in `/tools/shots.py`
- graph UI: `core/key_graph.h`, `core/graph_builder.h`, `core/navigator.h`
- sonification: `core/sonar_field.h`, `sonar.cpp`, `telegraph.cpp` (incoming attacks), `hazard.cpp` (harmful ground)
- labeling of a 2d world for orientation: `/docs/rooms.md` (design), `rooms.cpp`
