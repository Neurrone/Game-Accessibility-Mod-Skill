# Example mods

## Which mod for what

- Code and architecture: Darkvision
- Controls, buffers, the command list, help, mod options, the wording of announcements, and sounds: `soc-access`. For tooltips with clickable elements: Darkvision
- The map and what belongs to the genre, including its keys: the mod whose game is most similar, e.g, `Civ-V-Access` for a 4X game or a hex grid on a world map, or `soc-access` for tile-based combat like in Heroes of Might and Magic

"The reference mod" in this skill means the mod named here for the matter at hand. Read how it does something before designing your own, also for tools such as the launch script or finding addresses in a native game.

## Following a reference mod

Players know its keys, wording and behaviour, so follow it unless the order in "Deciding, and asking the user" in `SKILL.md` settles the difference, or the user agrees to it. Do not judge alone whether a difference matters: differences are easily missed because they look like improvements. "Easier to remember", "simpler to implement", "minor" and "not yet" are not reasons. Every case where this mod stays silent and the reference mod speaks is a difference too: "goes without saying", "redundant" and "it is said on the next move" are not reasons either.

1. List what the reference mod has in the area you are working on, from its source and docs, in the screen's notes: features, confirmations, settings with their choices, spoken texts, tests, and a table of every key beside this mod's, including keys it leaves unused on purpose, such as the arrow keys on a hex grid
2. Compare behaviour, not names. For each item, write down what the reference mod does in each situation, with its source file and line, and beside it what this mod does or will do. Situations include: nothing there, one thing, several things in the same place, an enemy, something already selected, nothing selected, a repeated press and the limits. For example, "Enter: implemented" is not an answer, while "Enter on a tile with a city and a unit: opens a list of both (file:line)" is. "Already covered" needs the same evidence
3. Ask the user before building about every difference that this order does not settle, and every feature you would leave out. If a key clashes with the game or with this mod, propose a change to only that key, not the related keys. A note in the screen's notes or the roadmap does not replace asking. Features that cannot apply to this game only need the reason in the notes, and replacing the reference mod's terms with this game's own terms is not a difference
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

Copy code from these mods instead of rewriting it. It has already been tested by players, and a rewrite tends to bring back bugs that were already fixed.

- Copy code that doesn't depend on the game, changing only names and namespaces, such as Darkvision's `UI/Graph/` and its unit tests
- Copy the speech, dev server, hot reload, input and rebinding, localization, buffers and settings code as well, but check each file for calls to the original game, its engine or its libraries, and replace those. `soc-access` has unit tests for more of these areas than Darkvision
- Adapt code that is tied to the game, such as screens, scanner sources and event hooks: keep the structure and what the player hears, and replace the parts that read the game
- If the new game uses a different language or engine, port the design and the tests. For example, grimdark's graph UI is a C++ port of Darkvision's
- Before copying a file, check what else it depends on, and copy or replace that too
- Keep the original mod's copyright and licence notice with the copied code, including for any third-party libraries that come with it. `soc-access` has no licence file, but its author allows its code to be copied

## List of Mods

The paths below were last checked on 2026-12-23, at these commits: Darkvision `8a4385c`, Civ-V-Access `cfc5f192`, VisionNotIncluded `5e52e633`, soc-access `cf9e053e`, grimdark `ddca94d`, rotp-access `592fef9`.

### Darkvision

- Game: Pathfinder: Wrath of the Righteous, CRPG
- Engine: Unity
- Repository: https://github.com/bradjrenshaw/darkvision-wotr
- This is the reference for good engineering patterns for many other mods
- Learn from it (paths are relative to `src/`; a leading `/` means the repository root):
  - graph-based UI: engine in `UI/Graph/`, driven by `UI/GraphNavigator.cs`; screens derive from `Screens/Screen.cs`, with `Screens/MainMenuScreen.cs` as an example
  - screen reader output: `Tts.cs`, `Speech/SpeechManager.cs`. This goes through the Loadstar audio library, which loads Prism; for direct Prism bindings see soc-access
  - reading order and what is repeated: `UI/ControlTypes.cs`, `UI/Graph/GraphAnnouncer.cs`
  - configurable speech announcements: `UI/Announcements/`, and `Events/EventRegistry.cs` for game events
  - internationalization: `Message.cs`, `Localization/`
  - buffers: `Buffers/`
  - tooltip handling: `Screens/TooltipScreen.cs`, `UI/Tooltips/TooltipFlowBuilder.cs`
  - dev server: `Dev/DevServer.cs`, `Dev/DevHttpServer.cs`, `Dev/CSharpEvaluator.cs` (REPL)
  - hot reload: `Modularity/ModuleLoader.cs`, `Host/Main.cs`, `ModuleMain.cs`
  - command rebinding: `Input/InputManager.cs`, `Settings/BindingSetting.cs`, `Screens/ModKeyCaptureScreen.cs`
  - scanner for finding points of interest: `Exploration/Scanner.cs`, `Exploration/ScanTaxonomy.cs`, `Exploration/WorldModel.cs`
  - sonification of the environment: `Exploration/Overlays/SonarSystem.cs`, `Exploration/Overlays/WallToneSystem.cs`, `Audio/Spatializer.cs`

### Civ-V-Access

- Game: Civilization V, 4X
- Engine: C++, Lua scripting
- Repository: https://github.com/rashadnaqeeb/Civ-V-Access
- Learn from it (paths are relative to `src/dlc/UI/`; a leading `/` means the repository root):
  - hex grid modeling: `InGame/CivVAccess_HexGeom.lua`, `InGame/CivVAccess_CursorCore.lua`, `InGame/CivVAccess_PlotComposers.lua` (what is said about a tile)
  - activating a tile, with a list to choose from when there are several things on it: `InGame/CivVAccess_CursorActivate.lua`, tests in `/tests/cursor_activate_test.lua`
  - settings and their choices: `InGame/CivVAccess_InGameStrings_en_US.lua` (`SETTINGS_`), `/README.md` for what they do
  - controlling entities and giving them orders: `InGame/CivVAccess_UnitControlCore.lua`, `InGame/CivVAccess_UnitActionMenu.lua`, `InGame/CivVAccess_UnitTargetMode.lua`
  - action previews, e.g, the path and turns for a move or the expected result of an attack: `InGame/CivVAccess_UnitTargetMode.lua`, `InGame/CivVAccess_UnitSpeech.lua`
  - surveyor for summarizing characteristics of terrain: `InGame/CivVAccess_SurveyorCore.lua`
  - scanner: `InGame/CivVAccess_ScannerCore.lua`, `InGame/CivVAccess_ScannerSnap.lua`. It also reacts to the current context, e.g, a category for finding valid targets in combat: `InGame/CivVAccess_ScannerBackendTargets.lua`, `InGame/CivVAccess_TargetPlots.lua`
  - additional notifications for events that are apparent to sighted players that a blind player wouldn't know about, such as unit movements or combat: `InGame/CivVAccess_ForeignUnitWatch.lua`, `InGame/CivVAccess_UnitMoveLog.lua`, `InGame/CivVAccess_CombatLog.lua`, with `InGame/CivVAccess_MessageBuffer.lua` for reviewing them
  - announcements for units / terrain being explored or no longer in sight: `InGame/CivVAccess_RevealAnnounce.lua`
  - UI modelling of complex screens: `Shared/CivVAccess_TabbedShell.lua`, `Shared/CivVAccess_BaseTableCore.lua`, `TechTree/CivVAccess_TechTreeAccess.lua`
  - described images (for works of art and leaders): `Shared/CivVAccess_GreatWorkDescription.lua`, `Shared/CivVAccess_LeaderDescription.lua`; text in `/docs/great-work-descriptions.md`, `/docs/leader-descriptions.md`
  - audio descriptions of video: replacement movie files in `/audio described intros/`, installed by `/deploy.ps1`
  - bookmarks: `InGame/CivVAccess_Bookmarks.lua`, `InGame/CivVAccess_Beacons.lua` (audio beacons)
  - context-sensitive help: `Shared/CivVAccess_Help.lua`, `Shared/CivVAccess_HandlerStack.lua`
  - calling a native screen reader library (Tolk) from Lua through a proxy DLL: `/src/proxy/proxy.c`, `Shared/CivVAccess_SpeechEngine.lua`, `Shared/CivVAccess_SpeechPipeline.lua`

### VisionNotIncluded

- Game: Oxygen Not Included, Colony simulator
- Engine: Unity
- Repository: https://github.com/rashadnaqeeb/VisionNotIncluded
- Learn from it (paths are relative to `OniAccess/`; a leading `/` means the repository root):
  - scanner: `Handlers/Tiles/Scanner/TileScanner.cs`, `Handlers/Tiles/Scanner/Core/SnapBuilder.cs`, `Handlers/Tiles/Scanner/Sources/`
  - using larger cursor sizes to explore the map: `Handlers/Tiles/TileCursor.cs`, `Handlers/Tiles/AreaScan/IAreaScanner.cs`
  - conveying overlay-specific information in the world: `Handlers/Tiles/Overlays/OverlayProfileRegistry.cs`, `Handlers/Tiles/GlanceComposer.cs`, `Handlers/Tiles/Sections/`
  - building shapes and blueprint information: `Handlers/Build/BuildToolHandler.cs`, `Handlers/Build/BuildInfoHandler.cs`, `Audio/ShapeEarconPlayer.cs`
  - bookmarks: `Handlers/Tiles/CursorBookmarks.cs`, `Handlers/Tiles/FastTravel/`
  - sonification: `Audio/EarconScheduler.cs`, `Audio/SonifierController.cs`
  - audio descriptions of video: `Handlers/Screens/VideoDescriptions.cs`, `Handlers/Screens/VideoScreenHandler.cs`
  - UI modelling for complex screens: `Handlers/Screens/DetailsScreenHandler.cs`, `Widgets/SideScreenWalker.cs`
  - context-sensitive help: `Handlers/HelpHandler.cs`, `Handlers/HandlerStack.cs`
  - Mac support: `Speech/SpeechOutputSelector.cs`, `Speech/MacSystemVoiceBackend.cs`, `/EnableMod/mac/`

### soc-access

- Game: Songs of Conquest, Heroes of Might and Magic spiritual successor
- Engine: Unity
- Repository: https://github.com/Neurrone/soc-access
- Learn from it (paths are relative to `soc-access/`; a leading `/` means the repository root):
  - combat narration: `adapters/CombatEventNarrator.cs`, `events/CombatNarrationPlanner.cs`
  - modelling of hex-grid combat: `screens/CombatScreen.cs`, `ui/CombatHexGrid.cs`, `ui/HexGridMoves.cs`, `speech/spatial/CombatTileSpeechFormatter.cs`
  - damage previews for actions: `adapters/CombatAdapter.AttackPreview.cs`, `adapters/CombatAdapter.SpellPreview.cs`, `ui/CombatAttackPreviewText.cs` (wording)
  - review buffers: `buffers/`, `/docs_src/src/buffers.md`
  - scanner: `scanner/ScannerController.cs`, `ui/HexGridScanner.cs`
  - clustering for finding groupings of nearby resources: `/clusters-plan.md` (design), `scanner/ScannerClusterRule.cs`, `scanner/ScannerClusterSynthesizer.cs`
  - bookmarks: `bookmarks/AdventureBookmarkManager.cs`
  - sonification: `audio/TileCueSelector.cs`, `audio/CueLibrary.cs`, `audio/SweepPlayer.cs`
  - UI modelling for complex screens: `/docs/ui-graph.md`, `screens/GraphScreen.cs`, `ui/graph/`
  - direct Prism bindings: `speech/PrismNative.cs`, `speech/SpeechService.cs`
  - context-sensitive help: `screens/CommandListScreen.cs`, `input/AvailableCommands.cs`
  - muting the game and speech during development: `dev/GameMute.cs`, `dev/ModRoutes.cs`, `/run-game.ps1`
  - turning the whole mod off and back on: `SocAccessMod.cs`, `input/AccessibilityInputRouter.cs`
  - multiplayer support: `/multiplayer-plan.md`, `scopes/PlayerScope.cs`, `screens/TurnEndAnnouncer.cs`, `screens/LobbyPlayerAnnouncer.cs`
  - AI-written battlefield descriptions: `/battlefields/PROMPT.md`, `dev/BattlefieldDump.cs`, `battlefields/BattlefieldDescriptions.cs`
  - integration with the game's own UI for drawing mod options: `screens/ModOptionsScreen.cs`, `ui/ModDialog.cs`, `adapters/OptionsMenuHost.cs`
  - command rebinding that accounts for conflicts with the game's existing commands: `input/ModKeybindConflicts.cs`
  - documentation publishing workflow with mdbook: `/docs_src/`, `/build_docs.sh`, `/.github/workflows/build-docs.yml`
  - Mac support: `/docs/macos.md`

### rotp-access

- Game: Remnants of the Precursors, a Master of Orion successor, 4X
- Engine: Java
- Repository: https://github.com/Neurrone/rotp-access
- Learn from it (paths are relative to `module/src/main/java/rotpa/module/`; a leading `/` means the repository root):
  - announcing ranges and areas only when the cursor crosses their edge, and a key that says them for the current position: `map/GalaxyMap.java` (`landed`, `rangeHere`, `coordinates`), `map/GameMap.java` (`rangeWord`); design in `/docs/keymap.md` ("Range speech") and `/docs/decisions.md`

### grimdark

- Game: Grim Dawn, ARPG
- Engine: C++
- Repository: https://github.com/ahicks92/grimdark
- Learn from it (paths are relative to `src/`; a leading `/` means the repository root):
  - reverse engineering workflow for C++: `/tools/dump_exe.py`, `/tools/exe_dis.py`, `/tools/dll_dis.py`, `/tools/dll_xref.py`; findings in `/docs/exe-ui-layout.md` and `/docs/re_*.md`; how they are used in `hooks.h`, `gameapi.h`, `exe_ui.h`
  - finding addresses again after an update of the game: `/tools/exe_reloc.py` compares the code of the old and new version, so keep a dump of each version. `version_gate.cpp` installs no hooks in a version of the game that it does not know, and says so
  - do not copy its text capture (`textcap`), which records the text that the game draws. Its own `/AGENTS.md` keeps it only for development and as a fallback, and this skill forbids both, see CODE-7 in [reverse-engineering.md](reverse-engineering.md)
  - launching the game without it taking focus: `/tools/inject.ps1` (`-Launch`), `inject/main.cpp` (starts the window without activating it), `hooks.cpp` (stops the game from activating itself later, see "dev mode"); explained in `/AGENTS.md` under "How it stays unfocused"
  - graph UI implementation: `core/key_graph.h`, `core/graph_builder.h`, `core/navigator.h`
  - sonification: `core/sonar_field.h`, `sonar.cpp`, `telegraph.cpp` (incoming attacks), `hazard.cpp` (harmful ground)
  - labeling of 2d world for orientation: `/docs/rooms.md` (design), `/tools/rooms.py`, `rooms.cpp`, `core/rooms_model.h`
