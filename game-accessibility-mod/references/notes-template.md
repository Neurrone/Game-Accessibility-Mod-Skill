# <Screen>

Seen or not seen in the running game, the game's files for it, the mod's files for it, and the notes in `systems` that apply.

- <Fact about the game's screen> (<seen in game, the code's file and line, or guess>)

Test results go in `test-output/<screen>.md`, and whether the screen follows the rules in `review.md`. Replace the explanations in <> below with rows.

## Open

| What | Who and when | What settles it |
| --- | --- | --- |
| <"disabled" was heard twice after Apply> | <builder, 2026-12-25> | <find out which code says it the second time> |

## Lists

### Elements

<Every text, heading, picture and state that a screenshot or these notes mention, for each view separately, also for a question that is open over a list. One row is enough for elements that would only repeat each other, such as 20 buttons of the same kind>

| Element | Shown when | Source: object and field, or function | Reached by |
| --- | --- | --- | --- |

### Game's input

<Every handler for clicks, drags, hovering and keys, also of objects on a map, not only buttons. A handler without a command of the mod is a missing feature, unless there is a reason>

| Click, drag, hover or key | What the game does, and where | The mod's command | Function called, fields set, checks done by the mod |
| --- | --- | --- | --- |

### Reference mod

<Which mod, and which of its files were read. Include keys that it leaves unused on purpose>

| Feature, setting or key | There, in each situation (file:line) | Here | Status |
| --- | --- | --- | --- |

### Situations and past faults

<Only what is hard to think of or hard to reach, and every fault that the user or a reviewer found. The usual cases are in the skill's `testing.md`. What is expected comes from the game's code, the reference mod or the user, not from the mod's own code>

| Situation | How to reach it | Expected, and from where |
| --- | --- | --- |

## Decisions

- <Links to the entries in `llm_docs/decisions.md` that apply to this screen>
- <Where a fact about the game decided against a rule or the reference mod, and the reason>
