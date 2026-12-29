# Mods that already exist

For a mod that was started without this skill.

- The first time the skill is used in it: [Before the first change](#before-the-first-change)
- For every fix, new screen or audit, also in later sessions: [How much to do](#how-much-to-do)

## Before the first change

Do not run the steps of [onboarding.md](onboarding.md) or rearrange the mod's documents. Instead:

1. Read `CLAUDE.md`, `AGENTS.md`, the documentation and recent commits. Find where the repository already keeps the same knowledge, such as a list of keys, decisions of the owner, notes about the game, a roadmap, or a list of known issues
2. Find out how to build, install, start and test the mod. Check which of the tools under [Development tools](onboarding.md#development-tools) it has, by trying them with the mod's own scripts, not only by looking for files. Also check whether the game's code can be searched, and whether tests run muted, without taking the focus, and without touching the player's saves or their Steam account
3. Tell the user in a short summary what you found, what is missing for this workflow, and what you suggest. Ask about these together:
   - where the notes go. Suggest `llm_docs/screens/<screen>/notes.md`, unless the repository has its own place for notes about screens
   - where the states of each screen is kept, if there is no roadmap
   - which of the missing development tools to add: what adding each would take, and what you recommend for the task at hand
   - which reference mod to compare with, if the repository does not say
4. Add only the development tools that the user agrees to, before the other work, as in step 4 of [onboarding.md](onboarding.md) and in a commit of their own. Write the answer in `llm_docs/decisions.md`, and which tools the mod has under "Commands" in `CLAUDE.md`. Don't ask again unless something changes
5. Leave an existing `.env` or similar files and the scripts that use it as they are, unless the user wants `game.props` instead. Add the parts of [claude-md-template.md](claude-md-template.md) that are missing to `CLAUDE.md`, at least "How to work here" and "Keeping the documents up to date", with the places that the repository uses. Keep the line about `existing-mods.md` in "How to work here", so that later sessions find [How much to do](#how-much-to-do)

Link to existing documents instead of copying them: if there is already a table of keys or a list of decisions, "From" in the notes can name it, and "Decisions" is a link. Where a document and the running mod disagree, tell the user. Decisions of the owner in existing documents count as the user's decisions.

If the repository's own rules conflict with this skill, follow those that the user decided. Any other, such as one that an earlier session wrote, goes to the user, and this skill applies until they answer.

## How much to do

How the mod behaves today stays, unless the task or a decision of the user says otherwise. Players are used to it. For a new screen or an audit, if the reference mod or a rule of this skill differs from it, ask the user which one is right. For a fix or small change, mention every difference that you noticed, before building. Before treating a document's rule as the user's decision, check that it was the user who made it.

- **A design change, also when it was reported as a bug**: anything that adds or removes a control or key, or changes what one does, what is said or where the focus goes. "Deciding, and asking the user" in `SKILL.md` applies in full: compare that part with the reference mod, and settle every difference before building. The rest is done as for a small change
- **A fix or small change** that restores what was already intended: read the notes if there are any. Try what the change touches before and after it, so that you know what was already different, with the cases from "Cases to try" in [testing.md](testing.md) that apply. Write down only new facts and past faults. No lists, no comparison with the reference mod, and a review only if "Changes to what was already reviewed" in `SKILL.md` asks for one
- **A new screen, or a rebuilt one**: the workflow in `SKILL.md`, as for a new mod
- **An audit**, only if the user asks for one. It reports, and fixes nothing: the user decides what is fixed, and in which order
  1. One reviewer checks what all screens share: how they read the game and activate things, the controls of UI-9, and the shared code. Tell the user what was found before going on, as one cause can affect every screen
  2. Plan the states for the screens to be audited, and have the missing ones made
  3. Reviewers go through whole screens, starting with the ones used most, such as the map. A screen without notes gets its lists first. The roadmap gets one line for each screen: the date, what was tried and what was not

For a fix or a small change, something else that was wrong before is reported to the user, not fixed along the way. For a new or rebuilt screen, "No loose ends" in `SKILL.md` applies instead. Keep a screen as "before this workflow" in the roadmap until the whole screen is reviewed.
