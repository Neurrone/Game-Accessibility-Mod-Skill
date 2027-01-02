# Testing

How to run tests in the game, and the cases to try. How much to test is decided by the level in "How much to check" in `SKILL.md`. Read it when the first version of the code is written, or before a review in the game.

## What to test

Use equivalence partitioning, and try one case of each group and its edges:

- Group by the path through the **mod's** code, not by the game's items or scripts. Two situations are in one group if what happened before doesn't matter, and they differ only in values that the mod doesn't treat specially: a hundred weapons that one function reads are one group. Only descriptions of pictures are each checked by eye
- Being rare or hard to reach is no reason to skip a group. If the code leaves open whether two are the same, try both
- Use the cheapest method that would show the fault: a unit test, then a script that prints only differences from the game's data, then the running game for speech, order, timing, repeats, focus and keys. Before a run in the game, name the fault that nothing cheaper would find
- A recorded result counts until the code involved changes. After a fix, repeat only what it can affect. Stop when each group was tried

## Running tests

- Start the game with `--enable-sandbox`, so that the player's saves and account are not touched. If the mod has no sandbox, ask the user before a test uses their saves
- Before activating a control from a script, check in the code what it does, and do not activate ones that open a store page, buy, post or send something, unless the user agrees
- A test passes on what was spoken, not on the game's state being right. Check both
- Before starting the game, list the cases by the state that they need, and add missing states. Go through the whole list in one run, with hot reload instead of restarts
- First compare a screenshot of every view, in each layout that the game has, with everything that can be reached there (`gui`). A question or message over a list is a view of its own. Fix wording and layout before trying the cases
- Use the mod's `tools/driver.py`, whose first lines explain it. What the mod has instead, or without, is in `CLAUDE.md`. Any other script that testing needs goes in the mod's `tools` as well, not in a temporary folder
- Once for each screen, open it the way a player does, and go through all of it with Tab and the arrow keys: every control can be reached, in a sensible order. Otherwise, move the focus directly to what is tested
- Reach every state with a `state:` step, as it checks that it arrived. Add what is missing to `tools/states.txt`
- Write many cases into one file for the script, as every message sends the whole conversation again. Begin each group of steps with a `state:` step, so that one that stops doesn't hold up the others, and afterwards repeat only those that stopped
- Wait for a condition instead of a fixed time, with one command per message, for four minutes at most
- Run one instance of the game. More need the user's permission: ask once when testing holds up the work, and write the answer in `CLAUDE.md`, with how to start them. Give the launch script and `driver.py` the same `--instance`, and each its own `--log`

## Cases to try

Groups often differ in these ways. Go through the list for each new or rebuilt screen, and for each kind of control and event on it. For a change, take only what it can affect.

1. **Keys**: every key and control that the screen, its hints and the command list name, also on an empty item, a disabled one and plain text. The game's own keys. A key held down, pressed twice quickly, and pressed during an animation or the enemy's turn
2. **Amounts**: nothing, one, two, and more than fit on the screen, with End, Page Down and typing letters. Two items that are the same
3. **States**: every state of a switch, picture or colour, from the game's code. Disabled, locked, too expensive, and two such reasons at once
4. **Refused or cancelled**: an action that the game refuses, No in a question, and Escape while typing, choosing a target, carrying something or capturing a key
5. **Opening again**: a second time, for another unit or item, after loading another save, and after going to the main menu and back several times. Nothing from before may be left
6. **Every way in**: each place that opens the screen, and the same item reached by moving, jumping, Tab, search and closing a window over it
7. **Interrupted**: another screen, message or battle opens by itself over this one, or over one of the mod's own lists
8. **After an action**: the focused item, the last item or the last row is gone. A value beside it changed: is the new one read, once?
9. **Events**: to the player, an ally, an enemy and something unseen, several at once, and while focus is elsewhere. Something comes into view because the player moved
10. **Settings**: each changed by itself, with the keyboard. Another language, window size or layout, changed key bindings, a new profile, and the mod turned off and on

Before trying a case, write down the expected speech and its source: the rule, a decision of the user, the reference mod or the game, never the mod itself or the builder's notes. Speech that differs is a failed test: fix it or write it under "Open" before the next case. Then read everything that was spoken, and check it for:

- silence after a key or an action
- something said twice, or two lines that mean the same
- empty items, "none; none", names from the code, and numbers without what they count
- names and numbers that differ from the game's data or the screenshot
- text, headings and pictures on the screenshot that were never spoken

**Evidence** goes in `test-output/<screen>.md` in the main checkout, also from another worktree, as Git ignores it: for each case, the steps, the expected speech, and the speech copied from the log. A case without copied speech, or a view whose picture was not opened, was not tried: list it with the reason, here and under "Open" in the notes, and don't report it as done. Anything odd goes under "Open" as well.
