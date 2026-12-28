# Testing

How to run tests in the game, and the cases to try. Read it when the first version of the code is written, or before a review in the game, not earlier.

## Running tests

- Start the game with `--enable-sandbox`, so that the player's saves and account are not touched. If the mod has no sandbox, ask the user before a test uses their saves
- Before activating a control from a script, check in the code what it does, and do not activate ones that open a store page, buy, post or send something, unless the user agrees
- A test passes on what was spoken, not on the game's state being right. Check both
- Before starting the game, list the cases to try and the state that each needs, group them by state, and add missing states. Go through the whole list in one run: reload code instead of restarting, and close the game only when the list is done
- First go through every view of the screen once, in each layout that the game has, with one script. In each view, compare a screenshot with everything that can be reached there (`gui`): what is on the picture and not in the list is missing. A question or message that is open over a list is a view of its own. Fix faults in wording and layout before trying the cases
- Use the mod's `tools/driver.py`, whose first lines explain it. What the mod has instead, or without, is in `CLAUDE.md`. Any other script that testing needs goes in the mod's `tools` as well, not in a temporary folder
- Moving the focus directly is for getting to what is tested. Once for each screen, open it the way a player does, and go through all of it with Tab and the arrow keys, to check that every control can be reached and in which order
- Reach every state with a `state:` step, also one that takes a single line of code, because it checks that it arrived. Add what is missing to `tools/states.txt`
- Every message sends the whole conversation again, so write many cases into one file for the script, as groups that each begin with a `state:` step. A group that stops then doesn't hold up the others. Only what depends on a result that you have not seen yet needs another message. After it, correct and repeat only the groups that stopped
- Wait for a condition instead of a fixed time, with one command per message, for four minutes at most
- After a fix, try again only what the fix can affect. Stop when every case on the list has been tried: more runs of what already passed find nothing
- Run one instance of the game. Several speed up testing, but may not work or may be too much for the system, so they need the user's permission: ask once when testing holds up the work, and write the answer in `CLAUDE.md`, with how to start them. Give the launch script and `driver.py` the same `--instance`, and each instance its own `--log`

## Cases to try

Faults are often in a variation of something that was tested. Go through this list for each screen, and for each kind of control and event on it. Leave out only what cannot happen there.

1. **Keys**: every key and control that the screen, its hints and the command list name, also on an empty item, a disabled one and plain text. The game's own keys. A key held down, pressed twice quickly, and pressed during an animation or the enemy's turn
2. **Amounts**: nothing, one, two, and more than fit on the screen, with End, Page Down and typing letters in a long list. Two items that are the same
3. **States**: every state of a switch, picture or colour, listed from the game's code. Disabled, locked, too expensive, and two such reasons at once. Missing or damaged data
4. **Refused or cancelled**: an action that the game refuses, No in a question, and Escape halfway: while typing, choosing a target, carrying something, or capturing a key
5. **Opening again**: close and open the screen a second time, for another unit or item, after loading another save, and after going to the main menu and back several times through the game's own menus. Nothing from before may be left
6. **Every way in**: open it from each place that can open it, and reach the same item by moving, jumping, Tab, search and closing a window over it
7. **Interrupted**: another screen, message or battle opens by itself while this one is open, or while one of the mod's own lists is
8. **After an action**: the focused item, the last item or the last row is gone. The value beside it changed: is the new one read, once?
9. **Events**: the event happens to the player, an ally, an enemy and something unseen, several at once, and while focus is elsewhere. Something comes into view because the player moved
10. **Settings**: each setting changed by itself in the options screen with the keyboard, as turning on several together hides the ones that do nothing. Another language, window size or layout that the game has, changed key bindings, a new profile, and the mod turned off and on

Write the expected speech down before trying a case, and where it comes from: the rule, a decision of the user, the reference mod or the game. Never take it from what the mod does now, how its other screens behave, or the notes of the builder, as they may have the same fault. Speech that differs from it is a failed test, not something to consider: fix it or write it under "Open" before the next case. Then read everything that was spoken, and check it for:

- silence after a key or an action
- something said twice, or two lines that mean the same
- empty items, "none; none", names from the code, and numbers without what they count
- names and numbers that differ from the game's data or the screenshot
- text, headings and pictures on the screenshot that were never spoken

**Evidence** goes in `test-output/<screen>.md` in the main checkout, also when working in another worktree, as Git ignores it and it would be lost with the worktree: for each case, the steps, the expected speech, and the speech copied from the log. A case without copied speech, or a view whose picture was not opened, was not tried: list it with the reason, and don't tick or report it as done. If something odd came up or a case could not be tried, it goes under "Open" in the notes.
