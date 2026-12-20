---
name: cheatsheet
description: >
  Shows the lightweight AIUP (lw-aiup) cheat sheets, or answers a question about how to use lw-aiup from them.
argument-hint: "[terms | marks | any question, e.g. how do I refactor?]"
allowed-tools: Read, Grep, Glob
disable-model-invocation: true
---

# Cheat sheet

Input: $ARGUMENTS

- **Nothing given:** show `${CLAUDE_PLUGIN_ROOT}/cheatsheets/flows.md` as it is.
- **`terms`, `marks`, `skills` or `files`:** show `${CLAUDE_PLUGIN_ROOT}/cheatsheets/lw-aiup.md` as it is.
- **Anything else is a free-text question:** read both sheets and answer in a few lines: what to type, in which order,
  and why. If they do not fully answer it, read only the file that does:
  - how a skill works in detail → `${CLAUDE_PLUGIN_ROOT}/skills/<name>/SKILL.md`
  - rules Claude follows → `${CLAUDE_PLUGIN_ROOT}/CONVENTIONS.md`
  - reasons, testing, installation → `${CLAUDE_PLUGIN_ROOT}/README.md`

  If files disagree, the skill or the conventions win: they decide what actually happens. If the answer is not there,
  say so instead of inventing one.

Only explain: do not start any of the steps and change no files.
