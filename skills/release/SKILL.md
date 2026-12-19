---
name: release
description: >
  Prepares a release of a lightweight AIUP (lw-aiup) project: verifies all acceptance criteria (automated, agent and
  manual checks), works out what is new, changed, fixed or removed since the last release by comparing the feature
  specs at the last git tag with now, and writes user-facing release notes plus the verification record into
  docs/release-notes.md. Uses commit messages only to find which criteria were fixed, never for content. Use when
  the user wants to release, ship, tag a version, or write release notes.
argument-hint: "<version, e.g. 1.2.0> [since <tag or ref>]"
disable-model-invocation: true
---

# Release

Answer two questions for the people who use the app and for the developer: **what can users do now that they could
not before**, and **how do we know it works**. The specs already say the first; the verification record says the
second. Commit messages are developer talk: they only show which criteria a `fix:` commit names, never what the
notes say.

Input: $ARGUMENTS. Without a version, ask for one and show the latest tag as the reference.

## 1. Baseline

- The ref after `since`, else the latest tag (`git describe --tags --abbrev=0`).
- No tag and no `since`: ask whether this is the **first release** (then every delivered criterion is new) or
  which ref to compare with. Never pick a baseline yourself from commit messages or dates.
- A baseline without `docs/features/` (an app that adopted lw-aiup after its last release): there is no spec to
  compare with, so compare each delivered criterion with the **baseline's code** (`git show <ref>:<path>`) instead.
  Behaviour the baseline already had is not new for users and is left out; only what is really new, changed or
  fixed is listed. Say in the notes that this is the first release with a specification.
- Uncommitted changes in the project: name them and ask whether to commit them first; the notes must describe
  what is tagged.

## 2. Verify everything

A release checks **all** areas, not only changed ones.

- **Automated:** run `python "${CLAUDE_PLUGIN_ROOT}/scripts/coverage.py" --run` (or the project's own test command
  for non-pytest projects). Diagnose every problem as `/accept` does. Missing tests or failures block the release
  unless the developer explicitly decides to ship with them as known issues.
- **Agent:** perform every `[agent]` check (not `(planned)`) as described in `/accept`, with one line of evidence each.
- **Manual:** go through every `[manual]` criterion (not `(planned)`; if there are none, say so) with the developer, one at a time with
  AskUserQuestion, showing its `Steps:` and `Expected:` and offering: passed · failed · not checked. Never mark a
  manual check as passed yourself.
- **PWA:** if app files changed since the baseline and the app has a service worker, check that its cache version
  changed too; otherwise installed users keep the old version.

A failed or unchecked item is the developer's call: fix it first, or ship it as a known issue.

## 3. Work out what changed

For each feature file, compare the baseline version (`git show <ref>:<path>`) with now, criterion by criterion,
matched by **ID**. Only criteria without `(planned)`, `(inferred)` or `[BUG?]` now count as delivered.

- **New:** delivered now, and missing or `(planned)` at the baseline. A whole new area is one entry.
- **Changed:** delivered at both, with a different meaning (ignore pure rewording).
- **Fixed:** delivered now and, at the baseline, `[BUG?]` or a corrected version of the criterion; or named by ID in a
  `fix:` commit since the baseline (`git log <ref>..HEAD --grep="^fix"`). Fixed wins over New and Changed, unless the
  criterion belongs to a feature that is itself new in this release: users never saw that bug.
- **Removed:** present at the baseline, gone now.
- Criteria still `(planned)` are not mentioned: they are not delivered.

## 4. Write the notes

Add a section on top of `docs/release-notes.md` (create it if missing; newest version first):

```markdown
## 1.2.0 (2026-12-18)

### New
- You can back up all your notes to a file and restore them, e.g. on a new phone. (F02)

### Changed
### Fixed
- Notes are now always shown exactly as typed. (F01.7)

### Removed
### Known issues

### Verification
<the coverage table from coverage.py --run --format md: one row per criterion, planned ones included>
- Agent checks: F01.9 pass (…evidence…)
- Manual checks: F02.9 passed (developer, 2026-12-18); F03.2 not checked
```

- Write for users: what they can do, in the glossary terms of `domain.md`, no code or file names. Group related
  criteria into one line and cite their IDs at the end for traceability. Leave out empty sections.
- **Known issues:** failed or unchecked items the developer chose to ship, open `[BUG?]` items, and confirmed bugs
  whose fix is still `(planned)`, whenever users may notice them.
- The verification record is the only place where check results are stored.

## 5. Review gate

Show the new section. Revise until the developer approves. Then offer, as one step they can accept or decline:
commit `docs/release-notes.md` and create the annotated tag `v<version>` (`git tag -a v<version> -m "<version>"`).
Do not push; publishing is the developer's decision.
