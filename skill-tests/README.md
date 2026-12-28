# Testing this skill

How the skill is tested, what was found, and how to go on. For whoever works on the skill: agents that build mods don't need this folder.

**Goal:** a mod made with the skill takes no more time, tokens and money than a good first build without it (the measure is the Wildermouth mod), and fewer faults reach the player. A result that is better than before but still has faults a player meets is not a success.

**Private:** transcripts, quotes from them, agent and session ids, and anything taken from the user's saves stay out of this repository. Only totals and conclusions go in here. The scripts write to a folder outside it.

## Where it stands (2026-12-26)

| Part | State |
| --- | --- |
| Tester (`mod-tester`) | Cost 1.75 times the ideal, before that 2.9. Found 4 of 8 known faults and 5 others in one run, 5 of 8 and 4 others in the run before |
| Builder (`mod-builder`) | Preparation cost 2.1 to 2.3 times the ideal. The outlines of `functions.py` and "notes for each view, doubts at once" came later and are not tested |
| Researcher (`mod-researcher`) | Good notes for $4.12, but no proof that the builder saves as much. Only for screens too large for one builder |
| Reviewer (`mod-reviewer`) | Fell Seal: 4 findings for $4.76 after the tester, one of them a fault in speech |
| The whole process | Tester, reviewer and fixes run once, on Fell Seal. **Never with a builder** |

Most numbers come from the Wizardry shop, and all from one to three runs each, so small differences may be chance.

**Next step:** one screen that is needed anyway, from start to finish, as described below. No more tuning on the shop: the skill would only be fitted to it. After that run:

- few faults reach the user, at $8 to $10 or less: commit the skill, and change it only when real work shows a problem again and again
- otherwise: see which step let the faults through or cost the most, and change only that

Chosen on 2026-12-26: Fell Seal, as Wizardry has no unbuilt screen that is needed now. The group is placing units and the battle result (`battle_deploy`, `battle_result`): built, but never reviewed. The branch and worktree `deploy-result` are prepared with `/focus`, `tools/keys.py` and `tools/states.txt`; the run was done on 2026-12-26 and 27, see "Results". Next, the user plays both screens. This tries the tester, the fixes and the reviewer, but not the builder, as every screen of that mod is built.

**Done on 2026-12-28:** the main sessions of the six mods were read completely, for how each planned its start and what that caused later. About 31% of their cost was in messages that drive a running game, mostly with scripts that each session wrote again. Moving the focus by name, named states and waiting for a condition were mostly missing. So onboarding now requires these tools, a mod that already exists is checked for them and the user is asked, and `keys.py` became `driver.py`. The skill was shortened as well, by merging repeated rules. **None of this has been tried in a real game yet**, only the script against a stand-in server. The material is in `D:/source/skill-comparison/planning`, which is private and stays outside this repository.

Decided or suggested, but not done:

- Testing took about 60 fresh states of 8 seconds each, mostly for forming the party with keys. Set such things directly in the game, form the party by keys once, and don't reset after cases that change nothing. Suggested as a general rule for states
- The tester may use the 10 kinds of "Cases to try" as the headings of its case list, so that a skipped kind shows. A stricter rule was dropped, as the existing one was not followed either
- Shared parts are tested once by themselves, also with two equal items. This step of the skill has not been tried. Two of the faults missed in the last run are in shared code

## Screens to test with

The user chose all of these except Into the Breach, one game at a time. Only the Wizardry shop was done. The others are on hold in favour of a screen that is needed anyway.

| Mod | Screen | Faults found in the original | Starting point |
| --- | --- | --- | --- |
| `wizardry-five-ordeals-access` | Shop | 5, later 8 in shared code and the shop | `ed5a448`, just before its own commit |
| `battle-brothers-access` | Town shop | 8, half of them rules that were not followed | before `2d540d0`, which built it with other town screens |
| `fell-seal-access` | Crafting | 4, each with another cause | built with other troop screens; find the commit |
| `astro-protocol-access` | Save and load | 5, three of them passed in the builder's own tests | before `a6f726a`, which also built new game and the faction editor |
| `rotp-access` | Transfer reserve funds | 3, among them a crash for a colony with a budget | built before the skill; find the commit |
| `into-the-breach-access` | Achievements and statistics | not counted | left out by the user |

The known faults of the Wizardry shop, for comparing runs. Never tell them to an agent that is tested, and don't write them into the skill as things to look for:

1. Wrong messages when several items have the same name
2. The number of bought scrolls is not said
3. The price cannot be read while a question is open
4. After a sale, the next item with the same name is not read
5. "Base :" without a value
6. Escape leaves the shop from every Tab stop
7. Sold-out goods have "Sold Out" as their name, so typing the item's name does not find them
8. Item details with only titles in the narrow layouts

## A run

**Ask the user before every paid run**, with the expected cost and what it is based on. Early estimates were three to four times too low: compare with the table under "Results". Agree on a limit at which the run is stopped.

1. **Copy.** Never work in the user's mod or the installed game. Copy the mod at its starting commit with `git archive` into a new folder and make a new repository there with a single commit, so that the later history and its faults cannot be found. Copy the game too, and the decompiled code, which Git ignores. Don't copy or read `.env`: give the game's path as the environment variable that the mod's scripts use
2. **Skill.** Copy `agents` and `game-accessibility-mod` of the version to test into the copy, as `skill-plugin`. For a screen in the real mod, `claude --plugin-dir <this repository>` loads the version of the working folder for one session. Mods otherwise get the plugin from GitHub, so changes that are not pushed don't reach them
3. **Setup.** Give the copy what a mod has after setup: current `tools/driver.py` (called `keys.py` until 2026-12-28) and `tools/functions.py`, `tools/states.txt`, the routes that `driver.py` describes, and their lines in `CLAUDE.md`. Try the states: twice in a row, from an open question, with a wrong save, and after a reload. This is free, and showed two faults of the key script
4. **Brief.** The same text for every run that is compared. It names the repository, the agent's instructions to read first, the task, the notes that apply, how the game is started, and the limits: no other copies or transcripts, temporary files in `build/tmp`, no subagents, no `.env`, no push, no pause over 4 minutes, `/quit` at the end. It does not mention known faults
5. **One at a time in the game.** Runs that only read and write can go side by side. Start `cost.py --limit` in the background as soon as the agent runs, somewhat below the agreed limit
6. **Check it yourself.** Compare the changed code and the log of speech with the known faults and with the report. Reports have left out skipped cases and called faults acceptable. If two builds are compared, one reviewer plays both, without knowing which is which
7. **Write the totals** into "Results", and update "Where it stands"

For a whole screen from start to finish: builder, tester, reviewer and fixes as in `SKILL.md`, then count the total cost, the time, and the faults that the user still finds. A rough guess for a screen of the shop's size is $12 to $18. Ask the user if the builder alone passes $10.

## Finding out why

Totals don't show causes. Conclusions from samples and from reports were wrong several times, so transcripts are read completely, by one subagent for each run, about $2 to $3 each. Beginning and end of long tool results are enough.

- `cost.py`: what agents have cost, and the watch for a limit
- `transcript.py`: makes transcripts readable, with time, context and cost of each step
- `reader.md`: the instructions for the readers, who judge what each call was needed for. `part.py` prints the parts for them
- `ideal.py`: compares each run with its ideal, a subagent told exactly where everything is that it needs. 1.0 is perfect; about 1.5 seems possible. Also shows what would be saved without each kind of waste

For a tester, also have one reader judge only how it operated the game: keys, waits, restarts, failed calls.

## Results

Wizardry shop, Opus 5.6:

| Run | Cost | Minutes | Result |
| --- | --- | --- | --- |
| Build with the old skill | $8.34 | 34 | 8 faults left |
| Build with the new skill, first | $8.31 | 25 | 4 faults left |
| Build with the new skill, second | $10.20 | 30 | 7 faults left |
| Review of the first two builds together, then of the third | $6.03, $5.02 | 41, 16 | |
| Preparation only: old skill, new skill, no skill (3 each) | $4.32, $3.97, $4.00 on average | about 7 for one | noted 1, 1, 1; 1, 2, 2; 0, 0, 1 of 6 faults in shared code |
| Researcher | $4.12 | | good notes, three details missing |
| Tester on the second build with the new skill | $6.15 | 23 | 5 of 8 known faults and 4 others fixed |
| The same with the new `keys.py` and states | $3.73 | 22 | 4 of 8 and 5 others fixed |
| Complete reading of eleven transcripts | $27.25 | | the causes below |

Fell Seal, placing units and the battle result together, built with the older skill and tried by their builder:

| Run | Cost | Minutes | Result |
| --- | --- | --- | --- |
| Tester | $10.77 | 109, of them 105 in commands | 9 faults fixed |
| Reviewer | $4.76 | 24 | 4 findings: number format (caused in part by a fix of the tester), a wrong sentence in the guide written by the tester, a name taken from drawing order, a missing unit test |
| Fixes | in the main session, not measured | | all four, heard in the game |

- What the user still finds when playing is not known yet
- Three of the four findings of the reviewer came from reading, one from the game
- Waiting for something that never came took at least 12 minutes of the tester's time: `until:` in `keys.py` gives up after 90 seconds. Changed on 2026-12-27 to 20 seconds, or what the step asks for, and it then prints the screen
- `functions.py` finds a function only by its full name, such as `Game_Battle_MapScript__CalculateInjuries`, not by `CalculateInjuries`. Changed only in Fell Seal, and onboarding.md says to do so for similar code

What they showed:

- **Tools helped more than instructions.** Agents often did not follow what was only written, such as listing functions first
- **Builders read too much around the right place.** That is 70% of the waste, and 24 to 33% of the cost of preparing. Notes that name function and line helped
- **Compaction** comes from large reads and the limit of about 367,000 tokens, not from the skill: it happened without it as well. Doubts that were not written down at once were lost with it
- **Testers cost by messages,** as each one sends the whole conversation again. Many cases in one file and states without a restart cut 68 messages to 25
- **Faults get through** because they are not noticed, noticed but not written down, or judged fine from the code or from how other screens behave. Several known faults were on the screen in front of the agent

## Changing the skill

- General rules, no lists of possible faults. If a fault needs its own sentence to be found, the sentence does not belong here
- Prefer a script to more text. Replace or shorten a sentence instead of adding one
- Change one thing for a cause that was seen in transcripts, not for a single result
- Commit and push only when the user asks
- Afterwards: `git diff --check` and `claude plugin validate .`
