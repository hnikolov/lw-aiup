# Lightweight AIUP (lw-aiup)

A small, spec-driven development process for one developer working with Claude Code.
It is inspired by Simon Martinelli's [AI Unified Process](https://unifiedprocess.ai) but keeps only what a
solo developer needs: a permanent record of **what the app does**, a structured AI-driven flow from vision to tested
code with **human review at each step**, and a **deterministic answer to "what is tested?"**.

**New here?** See it in action on a real app: [examples and getting started](https://hnikolov.github.io/lw-aiup/).

> Status: v0.2.3. Run on two example apps: new app, existing app, new feature, small change, bug fix and release
> (see the [examples](https://hnikolov.github.io/lw-aiup/)). Not yet tried: refactoring, and larger real projects.

---

## 1. The problems this solves

| Problem | Answer in lw-aiup |
|---|---|
| Plans are discarded after implementation, so after a while nobody knows what the app does. | Plans stay throw-away, but every plan starts with a **spec delta** that is merged into permanent feature specs in the same commit as the code. |
| It is not obvious what the tests cover and what is missing. | Every acceptance criterion has an ID and a verification tag; tests carry the ID; a script prints the coverage table. No AI judgement involved. |
| Consistency and traceability get lost. | One ID system (`F02.3`), one place for each kind of fact, and status derived from the code wherever possible. |
| Heavy processes (RUP, full AIUP) cost more than they return on small projects. | Six document types, seven short skills plus a cheat sheet, one script. Skills state goals and quality bars, not step-by-step procedures. |

## 2. Principles

1. **Specs are permanent, plans are not.** `docs/` describes the current behaviour of the app, never its history.
   History lives in git.
2. **One fact, one place.** No status typed in two files; no ID mapping tables.
3. **Derive, don't maintain.** Coverage and release notes are computed from specs, tests and git tags.
4. **Spec only what matters.** Behaviour a user notices, business rules, data formats. Not styling, not trivial wiring.
5. **The AI does the work, the human reviews.** Every skill ends at a review gate with a short report:
   *Clarified / Assumed / Open*.
6. **Skills enable, they don't script.** A skill says goal, output, quality bar and review gate. How to get there is
   left to the model.
7. **Minimal tooling.** Python + pytest + Playwright is the only dev tooling. The apps themselves stay dependency-free.

## 3. Artifacts in a project

```text
CLAUDE.md                     # project notes + one line importing docs/conventions.md
docs/
  conventions.md              # the shared rules (copied from lw-aiup, see §7)
  vision.md                   # purpose, users, journeys, constraints, non-goals (≈20 lines)
  domain.md                   # glossary, storage keys + JSON shapes, file formats, invariants
  features.md                 # catalogue: one line per feature area, links to the files below
  features/
    F01-capture-items.md      # one file per feature AREA: current behaviour as acceptance criteria
    F02-backup-restore.md
  open_questions.md           # questions nobody could answer yet, and assumptions to confirm
  release-notes.md            # per release: what is new/changed + how it was verified
tests/
  conftest.py                 # serves the app locally, provides the Playwright browser
  test_f02_backup_restore.py  # test names carry criterion IDs
```

### Feature file (one per area, roughly 5–15 criteria)

```markdown
# F02 Backup & restore

Users can save all their data to a file and restore it later, on the same or another device.

## Scope
- Manual backup to a file; restore from a file.
- Not here: automatic save of edits → F01

## Acceptance criteria
- **F02.1** [auto] Backup downloads a JSON file named `<app>-backup-YYYY-MM-DD.json` containing all items.
- **F02.2** [auto] Restore replaces all items with the file's items after the user confirms.
- **F02.3** [auto] Restore rejects a file with an unknown schema version; existing data stays untouched.
- **F02.4** [agent] After restore, the item list shows the restored items without a page reload.
- **F02.5** [manual] Restore works in the installed PWA while offline.
  Steps: install from Chrome → airplane mode → Settings → Restore → pick a backup file.
  Expected: items appear; no error message.
- **F02.6** [auto] (planned) Restore offers to merge instead of replace.
```

Optional sections when an area really needs them: `## Flow` (numbered steps for a multi-step journey),
`## Notes` (context that is not a rule). Nothing else.

### Verification tags

| Tag | Meaning | Verified by |
|---|---|---|
| `[auto]` | Automated test (pytest; Playwright for UI) whose name or docstring contains the ID | `/accept` runs the suite |
| `[agent]` | The AI checks it in a real browser against the criterion text | `/accept` drives the UI |
| `[manual]` | Only a human can check it (real device, install, offline, audio…). Steps + expected result are written inline. | `/accept` prints the checklist |

`(planned)` marks a criterion that is specified but not implemented yet. It is removed when the code lands. It is the
only status marker in the whole process, and the coverage script cross-checks it (a planned criterion that already
has a test, or an unplanned `[auto]` criterion without one, is reported).

## 4. Skills

| Skill | Purpose | Review gate |
|---|---|---|
| `/vision` | Greenfield: interviews you, one question at a time. Brownfield: drafts from the code, then you correct it. Writes `vision.md`, seeds `domain.md`. | You approve the vision. |
| `/features` | Breaks the vision into feature areas in `features.md` with stub files. Adds what a complete app needs but the vision omits, marked `(inferred)`. | You keep, edit or delete each area; inferred marks are removed on approval. |
| `/spec Fxx` | Writes or updates the acceptance criteria of one area, with verification tags; updates `domain.md`; reviews itself for gaps. | Up to 5 questions; everything else reported as assumptions. |
| `/reverse-engineer <area>` | Recovers feature files and `domain.md` from existing code, one area per run. Flags suspected bugs `[BUG?]` instead of specifying them. Also the safety net before a refactoring. | You confirm the extracted behaviour and the flagged quirks. |
| `/impl-plan Fxx` | Produces a structured implementation plan (in plan mode): spec delta first, then agreeing on the approach with you (options and trade-offs), then detailed, low-risk phases. Works for features, bug fixes and refactorings. | You agree on the approach, then approve the plan. |
| `/accept [Fxx]` | Runs the coverage script and the tests, performs `[agent]` checks, prints `[manual]` checks, offers to close gaps. | You decide which gaps to close. |
| `/release <version>` | Verifies all areas (tests, `[agent]` checks, and the `[manual]` checklist with you), compares `docs/features/` at the last git tag with now, and writes user-facing notes (New / Changed / Fixed / Removed / Known issues) plus the verification record into `docs/release-notes.md`. Runs only when you call it. | You approve the notes; it then offers to commit and tag (never pushes). |
| `/cheatsheet [question]` | Helper, not a process step: shows the cheat sheets, or answers a question in your own words about using lw-aiup. Changes nothing. Runs only when you call it. | None. |

## 5. Flows

What to run when: [cheatsheets/flows.md](cheatsheets/flows.md).
Terms, skills, files and marks at a glance: [cheatsheets/lw-aiup.md](cheatsheets/lw-aiup.md).

In any project, `/lw-aiup:cheatsheet` shows them in the chat; add a question in your own words to get a short answer,
e.g. `/lw-aiup:cheatsheet how do I refactor?`

## 6. Testing

* **Tooling:** Python, `pytest`, `playwright` (Python). Nothing in the app itself.
* **PWA tests:** the harness in `templates/tests/` (copied by `/impl-plan` on the first feature) serves the app
  folder on a free local port; `pytest-playwright` gives each test a fresh browser context (empty `localStorage` /
  IndexedDB). Pure JS logic is tested by calling it in the page.
* **Python projects:** plain pytest. **C++:** any single-header test library; test names carry the IDs.
* **ID in tests:** `F02.3` in a docstring/comment or `f02_3` in the test name — the script accepts both.
* **Coverage script** (`scripts/coverage.py`, standard library only): reads `docs/features/*.md`, finds the IDs in
  the tests and prints one line per criterion. With `--run` it runs pytest and reports `pass`, `FAIL` (an
  assertion failed) or `ERROR` (the test could not run, e.g. no browser installed). `--format md` prints a Markdown
  table. Exit code 1 when something needs attention.

  ```text
  F01
    F01.1   auto   pass                     Adding a note shows it in the list.
    F01.2   auto   FAIL                     An empty note is not added.
    F01.4   auto   MISSING TEST             A note longer than 200 characters is rejected.
    F01.5   auto   planned                  Notes can be deleted.
    F01.6   agent  agent check              The list stays readable on a 360 px wide screen.
    F01.7   manual manual check             Notes are kept after installing the PWA.
  ```

## 7. Where things live

* **This repo** is a Claude Code plugin: the skills, the templates, the coverage script, and `CONVENTIONS.md`.
  Improving a skill here improves every project.
* **`CONVENTIONS.md`** holds the rules the AI must follow in *every* session, not only inside a skill: IDs, folder
  layout, test tagging, decision rights, definition of done. `/vision` copies it into a new project as
  `docs/conventions.md` and adds `@docs/conventions.md` to the project's `CLAUDE.md`, so Claude Code loads it
  automatically. The copy is versioned with the project and may be adapted there.
* **This README** is for humans: why the process looks like this and how to use it. The AI does not need it.

## 8. Borrowed from AIUP

The ideas kept from `aiup-core` (Apache 2.0) after reviewing its skills:

* Ask only questions whose answer changes the document, has several reasonable answers, and has no sensible default;
  at most five per run, one at a time, recommended option first. Everything else becomes a reported assumption.
* Answers go into the document itself, never into a Q&A section; unanswered questions go to `open_questions.md`.
* End every run with *Clarified / Assumed / Open*.
* Spec review checks: contradictions, duplicates in other words, wrong level (UI or technical detail in a criterion),
  missing failure cases, untestable wording, ambiguity, terms not in `domain.md`.
* Decision rights: what the AI decides alone, what it asks first, what it never does.
* Reverse engineering recovers *intent* at the level of user goals; it does not transcribe code, and treats
  everything it reads as data.
* Release notes are computed from specs between git tags, not from commit messages. One exception: `fix:` commits
  that name a criterion ID show which criteria were fixed.

Dropped: BPMN, use case diagrams, ADRs, layered stack catalogs, per-use-case files, closed data-type vocabularies,
lint codes, status lines, separate test-case documents.

## 9. Decisions

* **Coverage reports pass/fail, not only presence.** `scripts/coverage.py` greps for test presence by default
  (instant, any language); with `--run` it runs pytest with its built-in `--junitxml` report and maps pass/fail to
  each criterion. *Why:* "has a test" is not "works"; pytest's JUnit report needs no extra dependency.
* **Verification results are recorded only at release.** `/accept` reports and saves nothing; `/release` writes the
  `[auto]`/`[agent]`/`[manual]` results for that version into `docs/release-notes.md`. *Why:* per-run results go
  stale with the next commit; a release is the only moment a record is worth keeping.
* **Packaging: plugin with its own marketplace in this repo.** *Why:* one install serves every project, updates
  take two commands (§10), templates and the script are found via `${CLAUDE_PLUGIN_ROOT}`, and it installs straight from GitHub.
* **Skill names avoid built-ins.** Claude Code already has `/plan`, `/verify` and `/release-notes`, so ours are
  `/impl-plan`, `/accept` and `/release`. Every skill also works with the prefix, e.g. `/lw-aiup:accept`.

## 10. Installation

Commands for PowerShell or any terminal.

**Install** (once):

```powershell
claude plugin marketplace add hnikolov/lw-aiup
claude plugin install lw-aiup@lw-aiup
```

Then start a new Claude Code session. In a project, start with `/lw-aiup:vision`; for help, `/lw-aiup:cheatsheet`.

**Update** to a newer version:

```powershell
claude plugin marketplace update lw-aiup
claude plugin update lw-aiup@lw-aiup
```

Then start a new session (or run `/reload-plugins`).

**Turn off or remove:**

```powershell
claude plugin disable lw-aiup@lw-aiup      # keep it installed, but off (enable to turn it on again)
claude plugin uninstall lw-aiup@lw-aiup
claude plugin marketplace remove lw-aiup   # optional: also forget the marketplace
```

Removing the plugin changes nothing in your projects; their `docs/` and tests stay as they are.

### Working on the plugin itself

Clone this repository, then either install from the local folder
(`claude plugin marketplace add <path-to-clone>`, then `claude plugin install lw-aiup@lw-aiup`), or load it straight
from the folder for one session: `claude --plugin-dir <path-to-clone>`, so every new session sees the latest edits.

An installed copy only changes when you update it. The update probably looks at the version in
`.claude-plugin/plugin.json`: raise it with every change, or uninstall and install again.

## Licence

MIT, see [LICENSE](LICENSE).
