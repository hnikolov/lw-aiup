# Adopt an existing app

**Starting point:** [Quick Notes 0.9.0](https://github.com/hnikolov/lw-aiup-sample/tree/v0.9.0): one HTML file, notes saved in the browser, two tests, no
specs. It works, but nothing says what it must do.

## 1. Vision and feature areas

```text
/lw-aiup:vision
/lw-aiup:features
```

Claude drafts the vision from the code and asks only what code can't tell: the purpose, the users, and what the app
will never do (no accounts, no rich text, no folders). It then splits the app into three feature areas: Notes, Backup &
restore, Install & offline. → [commit](https://github.com/hnikolov/lw-aiup-sample/commit/106c79c)

## 2. Recover what the code does

```text
/lw-aiup:reverse-engineer F01
```

Claude writes down what the notes area does today, as acceptance criteria:

> **F01.3** [auto] A note that is empty or only spaces is not added; nothing happens.

On the way it found something that looked wrong: notes were inserted into the page as HTML, so a note like
`<img src=x onerror=...>` would run code. Instead of writing that down as intended behaviour, Claude flagged it and
asked. Once confirmed as a bug, it became a criterion to fix:

> **F01.7** [auto] (planned) Notes are shown exactly as typed, as plain text: `<b>x</b>` appears as those
> characters and never runs as markup.

The two existing tests got the IDs of the criteria they check. → [commit](https://github.com/hnikolov/lw-aiup-sample/commit/f21cd03)

## 3. Add the first new feature

The app had no backup, so notes were lost with the browser data. `/lw-aiup:spec F02` specified backup and restore
as ten `(planned)` criteria, and the backup file format went into `docs/domain.md`. → [commit](https://github.com/hnikolov/lw-aiup-sample/commit/1b0aef8)

`/lw-aiup:impl-plan F02` planned it. Because restore lets a file inject text into the app, the plan **fixed F01.7
first**, then built backup, restore and the failure cases in separate steps. Each step changed spec, code and tests
together:

| Commit | Step |
|---|---|
| [`a921d92`](https://github.com/hnikolov/lw-aiup-sample/commit/a921d92) | fix: show notes as plain text (F01.7) |
| [`fe4c14b`](https://github.com/hnikolov/lw-aiup-sample/commit/fe4c14b) | feat: backup notes to a file (F02.1, F02.2) |
| [`43af098`](https://github.com/hnikolov/lw-aiup-sample/commit/43af098) | feat: restore notes from a backup file (F02.3, F02.4) |
| [`6663ef3`](https://github.com/hnikolov/lw-aiup-sample/commit/6663ef3) | feat: reject invalid backups and survive storage errors (F02.5–F02.7, F02.10) |

## 4. Check and release

`/lw-aiup:accept` showed which recovered F01 criteria still had no test, and wrote them. → [commit](https://github.com/hnikolov/lw-aiup-sample/commit/6ff123c)

`/lw-aiup:release 1.0.0` wrote [release notes](https://github.com/hnikolov/lw-aiup-sample/blob/master/docs/release-notes.md) for users, with the injection
fix under "Fixed", and tagged the version. → [commit](https://github.com/hnikolov/lw-aiup-sample/commit/d0bced8)

[Try the app](https://hnikolov.github.io/lw-aiup-sample/): Backup saves your notes to a file, Restore reads them back.

## What you get

From an app with two tests and no specs to one where [every behaviour is written down](https://github.com/hnikolov/lw-aiup-sample/tree/master/docs/features)
and almost every criterion has a test, plus a security bug fixed before the new feature could make it worse.
