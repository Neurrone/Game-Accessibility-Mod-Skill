# Reading and controlling the game

These are rules for every game, not suggestions. Try the ways in their order, and use the first that works. Reviewed as CODE-1, CODE-6, CODE-7 and CODE-8.

## Information

1. The fields of the game's object: its name, value, and whether it is selected, or has any other special state
2. The game's function that returns the text, such as a description or a translated string
3. For events, a hook on the function that starts them, such as showing an alert. It gets the text and what it is about
4. For text that the game puts together while drawing it and does not keep: read the function that draws it, and build the text from the same words of the game and the same values. Note the function, as the text has to be compared again after an update of the game

If none of these works, ask the user.

CODE-8: What something is, and its state, never comes from its position, size, colour, font or drawing order. This goes for text and pictures.

Objects hold more than the player sees. Read only what the game shows, see "Equivalence" in `SKILL.md`.

### Drawn text is forbidden

CODE-7: Never hook the functions that draw text or pictures, neither for one text nor to record the screen, also not as a development tool. Once it exists, it is used instead of finding the object. To compare the speech with the screen, take a screenshot.

The only exception is an interface that has no objects for its controls, such as Unity's IMGUI, where the call that draws a button is the only place where the button exists. The call itself says what the control is and has its text. Darkvision does this in `src/ModUI/Imgui`. The user agrees to it before it is built.

## Actions

1. The game's handler of the click or key, which has the game's checks. If it reads the hovered or selected item from a field, set that field first
2. If that handler also compares the mouse position, a simulated click, as described below
3. The function inside the handler. Do everything that the handler does before and after it, and list this in the notes

Speak the result from the game's state after the action, not from the action having been sent. If the game refused, say so.

### The only allowed click

CODE-6: The item is known before, from its object. All of this happens within one call:

1. Read the item's own rectangle from its object
2. Save the mouse position and the hover state, and set both to this item
3. Call the handler
4. Restore them, also after an error, and without writing into a window that the click has closed

If the engine takes clicks only through its input queue, hold the position for as few frames as possible, and give the reason in the notes.

The visible pointer may follow the focus, so that the game shows its highlight and tooltip. Nothing may depend on it.

## Kinds of games

|                 | Code that can be read, such as C# or Java                                   | Native code, such as C++                                                                                                                                                       |
| --------------- | --------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Fields          | fields and properties, private ones by reflection                           | offsets found by reverse engineering, with a check that they still fit after an update, and a script that finds them again, see grimdark in [example-mods.md](example-mods.md) |
| Actions         | the control's click handler, or the method that the game calls              | the window's handler, with the hovered item set                                                                                                                                |
| Events          | a patch on the method that starts them                                      | a hook on the function that starts them                                                                                                                                        |
| Simulated click | almost never needed. Each one needs the user's agreement before it is built | listed in the notes with the reason, and told to the user                                                                                                                      |

- Text of a control that is reached from its object, such as the label of a Unity button, is a field. Searching the scene for text and guessing what it belongs to is not
- Games built with IL2CPP usually keep the names and types, but not readable code. Treat them as native code
