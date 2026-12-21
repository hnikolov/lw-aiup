# Lightweight AIUP (lw-aiup)

A small, spec-driven way to build apps with Claude Code. It keeps a **permanent record of what your app does**, lets
Claude do the work in reviewed steps, and tells you exactly **which behaviour is tested**.

## The problem

You build with Claude Code. Plans are made, implemented and thrown away. A few months later:

- Nobody knows exactly what the app is supposed to do; the code is the only answer.
- You can't tell what the tests cover, or what is missing.
- A change breaks something nobody wrote down.

Heavy processes fix this, but cost more than they return for a solo developer.

## The idea

- **Specs stay, plans go.** Every feature area has one short file of acceptance criteria. Plans are thrown away, but
  only after their changes reach the spec, in the same commit as the code.
- **One ID links everything.** Criterion `F02.3` is named in its test, so a script shows what is tested. No AI guesswork.
- **Claude works, you review.** Each step ends with a short report: what you decided, what Claude assumed, what is open.
- **Small things stay small.** A small change or bug fix needs no command at all: one request, one review.

## What it looks like

The examples come from two real apps. [Quick Notes](https://github.com/hnikolov/lw-aiup-sample) is one HTML file with
notes in the browser. Its git history shows every step. **[Try the app](https://hnikolov.github.io/lw-aiup-sample/)**: it runs in your browser, and your notes
stay on your device.

A [shopping list](https://github.com/hnikolov/lw-aiup-shopping-list) was built from an empty folder.

| Example | What it shows |
|---|---|
| [New app](examples/new-app.md) | From an empty folder to a tested first feature area |
| [Adopt an existing app](examples/adopt-existing-app.md) | Specs recovered from code, and a security bug found on the way |
| [Small change](examples/small-change.md) | One request, one review, one commit |
| [Bug fix](examples/bug-fix.md) | Reproduce first, compare with the spec, fix with a test |
| [New feature](examples/new-feature.md) | From an idea to tested code, with your decisions on the way |
| [Release](examples/release.md) | Release notes written from the specs, with a fixed bug listed |

## Get started

[Install the plugin and try it on your app](get-started.md) in about ten minutes.

Quick reference: [what to run when](https://github.com/hnikolov/lw-aiup/blob/master/cheatsheets/flows.md) ·
[terms, skills and marks](https://github.com/hnikolov/lw-aiup/blob/master/cheatsheets/lw-aiup.md) ·
[full description](https://github.com/hnikolov/lw-aiup#readme)
