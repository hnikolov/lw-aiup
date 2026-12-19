# lw-aiup cheat sheet

**Idea:** specs are permanent, plans are thrown away. Each criterion has an ID, and its test carries the same ID.

What to run when: [flows.md](flows.md). Why it works this way: [README](../README.md).

## Skills

| Skill | Use it to |
|---|---|
| `/vision` | Define purpose, users, limits and non-goals |
| `/features` | Define *what* the app can do, as feature areas |
| `/spec Fxx` | Define *how exactly* one area behaves |
| `/reverse-engineer Fxx` | Recover the criteria from existing code |
| `/impl-plan Fxx` | Plan the work in small, safe steps, then build it |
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
