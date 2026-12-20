# lw-aiup cheat sheet

**Idea:** specs are permanent, plans are thrown away. Each criterion has an ID, and its test carries the same ID.

What to run when: [flows.md](flows.md). Why it works this way: [README](../README.md).

## Terms

| Term | Meaning |
|---|---|
| **Feature area** (`F02`) | A group of things a user can do, e.g. "Backup & restore". One file in `docs/features/`. |
| **Feature** | Something you ask for in your own words. It becomes one or more scope lines, in an existing area or a new one. |
| **Scope** | What an area covers, and what it leaves to other areas. |
| **Acceptance criterion** (`F02.3`) | One behaviour that is either true or false, e.g. "Restore rejects a file of a newer version". |
| **Spec** | The acceptance criteria of an area. With `domain.md`, they describe what the app does today. |
| **Domain** | The app's own words, stored data and file formats (`domain.md`). |
| **Test** | Code that checks one or more criteria and carries their IDs. |
| **Verification tag** | How a criterion is checked: `[auto]`, `[agent]` or `[manual]`. |
| **Plan** | The step-by-step way to build a change. Thrown away once the code is done. |
| **Spec delta** | The criteria a plan adds or changes. It goes into the feature file with the code. |
| **Small change** | One area, about 1–3 criteria, no change to stored data or file formats. Done without the skills. |
| **Release** | A tagged version, with notes on what changed and how it was checked. |

## Skills

| Skill | Use it to |
|---|---|
| `/vision` | Define purpose, users, limits and non-goals |
| `/features` | Define *what* the app can do, as feature areas |
| `/spec Fxx` | Define *how exactly* one area behaves |
| `/reverse-engineer Fxx` | Recover the criteria from existing code |
| `/impl-plan Fxx` | Agree on the approach, plan small, safe steps, then build it |
| `/accept Fxx` | See what works and what is tested |
| `/release <version>` | Check everything, write the notes, offer to tag |
| `/cheatsheet <question>` | Show these sheets, or ask how to do something |

If a short name doesn't work, add the prefix: `/lw-aiup:spec`.

## Files in `docs/`

| File | Contains |
|---|---|
| `vision.md` | Why the app exists, and what it will never do |
| `domain.md` | Terms, stored data, file formats |
| `features.md` | List of feature areas |
| `features/Fxx-*.md` | Scope and acceptance criteria of one area |
| `open_questions.md` | What is still undecided |
| `release-notes.md` | What changed and how it was checked |
| `conventions.md` | Rules Claude follows in every session |

## Marks

| Mark | Meaning |
|---|---|
| `F02` / `F02.3` | Feature area / criterion |
| `f02_3` or `F02.3` in a test | This test checks criterion F02.3 |
| `[auto]` | Checked by a test |
| `[agent]` | Checked by Claude in a browser |
| `[manual]` | Checked by you |
| `(planned)` | Agreed, not built yet |
| `(inferred)` | Claude's idea, waiting for your approval |
| `[BUG?]` | Looks wrong, waiting for your decision |
