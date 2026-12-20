# Get started

## What you need

- [Claude Code](https://code.claude.com)
- Python with pytest and Playwright, for the tests. lw-aiup uses no other tools, and your app gets no dependencies.

## 1. Install the plugin

```powershell
claude plugin marketplace add hnikolov/lw-aiup
claude plugin install lw-aiup@lw-aiup
```

Start a new Claude Code session afterwards.

## 2. Start in your project

Open a session in your app's folder and type:

```text
/lw-aiup:vision
```

- **Existing app:** Claude reads the code, drafts the vision (purpose, users, limits, what the app will never do) and
  asks only what the code can't tell. Continue with `/lw-aiup:features`, then `/lw-aiup:reverse-engineer F01` for
  each area. See [Adopt an existing app](examples/adopt-existing-app.md).
- **New app:** Claude interviews you one question at a time. Continue with `/lw-aiup:features`, then build area by
  area. See [New feature](examples/new-feature.md).

`/vision` also sets the project up: it copies the rules Claude follows into `docs/conventions.md` and loads them in
every session through `CLAUDE.md`.

## 3. Work as usual

- **Small change or bug:** just ask, in your own words. See [Small change](examples/small-change.md) and
  [Bug fix](examples/bug-fix.md).
- **Larger feature:** `/lw-aiup:features <idea>`, then `/lw-aiup:spec`, `/lw-aiup:impl-plan`, `/lw-aiup:accept`.
- **What is tested?** `/lw-aiup:accept`.
- **Ship:** `/lw-aiup:release 1.2.0`.

Not sure what to run? Ask in your own words: `/lw-aiup:cheatsheet how do I refactor safely?`

## Install the test tools

Once per machine:

```powershell
python -m pip install pytest pytest-playwright
python -m playwright install chromium
```

Claude adds the test setup to your project with the first feature.
