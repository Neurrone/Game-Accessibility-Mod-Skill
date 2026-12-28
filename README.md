# Game Accessibility Mod Skill

A [Claude Code](https://code.claude.com/docs) plugin for building mods that make games playable with a screen reader. It contains:

- the skill `game-accessibility-mod`: design rules, a workflow, and pointers to how existing accessibility mods solve common problems
- four subagents: `mod-builder` builds a screen, `mod-tester` tests and fixes it in the game, `mod-reviewer` checks it against the rules, and `mod-researcher` writes the notes first if a screen is too large for one builder
- a hook that reminds Claude to read the skill again after a conversation was compacted

## Installation

Add this repository as a plugin marketplace. This is only needed once on each computer:

```
claude plugin marketplace add Neurrone/Game-Accessibility-Mod-Skill
```

Then install the plugin in the folder of each mod that should use it. For a new mod, create an empty folder first:

```
cd path/to/your-mod
claude plugin install game-accessibility@game-accessibility-mods --scope project
```

With `--scope project`, the plugin is only active in that folder. This adds it to the mod's `.claude/settings.json`, which can be committed. Others who work on the mod also need to add the marketplace and install the plugin.

## Usage

Start `claude` in the mod's folder.

- For a new mod, ask Claude to onboard the game, e.g. "Onboard this game, it is installed in `C:\Games\Example`"
- For a mod that already exists, ask for what you want, e.g. "Make the shop screen accessible"

Claude should use the skill by itself. To start it yourself, type `/game-accessibility:game-accessibility-mod`, followed by what you want.

## Updating

```
claude plugin marketplace update game-accessibility-mods
```

Then run this in the folder of each mod, and restart Claude Code:

```
claude plugin update game-accessibility@game-accessibility-mods --scope project
```

## Changing the skill

To try your own changes, clone this repository and add the clone as the marketplace instead of the GitHub repository:

```
claude plugin marketplace add path/to/Game-Accessibility-Mod-Skill
```

The plugin is then loaded directly from the clone. Changes apply in the next session, or after running `/reload-plugins`.

## License

[MIT](LICENSE)
