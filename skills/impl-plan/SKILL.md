---
name: impl-plan
description: >
  Produces a structured, low-risk implementation plan in a lightweight AIUP (lw-aiup) project for a feature area's
  planned criteria, a bug fix or a refactoring: spec check first, then agreeing on the approach with the developer
  (options and trade-offs), then small phases that each leave the app working and tested, with every acceptance
  criterion mapped to its test. Works read-only (plan mode) until the developer
  approves. Use after /spec, or whenever the user wants to plan an implementation, fix or refactoring.
argument-hint: "<Fxx | Fxx.n ... | 'bug' description | 'refactor' area>"
---

# Implementation plan

Plan the change so that it can be built in small, safe steps, and so that when it is done the spec, the code and
the tests agree. The plan itself is thrown away afterwards; what lasts is the updated feature file, `domain.md`,
the code and the tests.

Input: $ARGUMENTS. Work read-only until the developer approves: if plan mode is available and not active, enter it.

## 1. Check the spec first

Read `docs/conventions.md`, the area file(s), `docs/domain.md`, `docs/vision.md` (constraints, non-goals) and the
open questions that touch the area.

- **Feature or change:** the work is the area's `(planned)` criteria, or the IDs given. If the requested behaviour
  is not in the spec yet, stop and suggest `/spec Fxx` first; only a trivial addition may go into the plan's spec
  delta instead.
- **Bug:** find the criterion the bug violates. None, or a wrong one → stop and suggest `/spec`. Otherwise the plan
  fixes the code and adds a regression test tagged with that ID.
- **Refactoring:** the spec does not change. The affected behaviour must be specified and covered by passing
  tests *before* the code changes; if it is not, the plan starts with `/reverse-engineer` and test backfill.
- `(inferred)` criteria, `[BUG?]` behaviour and non-goals are never implemented.
- **Related criteria:** if the change makes another `(planned)` criterion or a `[BUG?]` more dangerous (e.g. a new
  import path makes an existing injection bug exploitable), ask the developer whether to include it in this plan,
  with your recommendation, before writing the plan.

## 2. Understand the current state

Inspect the code the change touches, how data flows through it today, and which tests exist for the area (search the
tests for the area's IDs). Note conventions the code already follows and reuse them.

## 3. Agree on the approach

Before you write the plan or leave plan mode, agree on the approach with the developer:

- **The change adds structure** (new files or modules, a new data shape or storage key, a new pattern, or the first
  feature of a project): always present 2–3 options with their trade-offs and your recommendation, with
  AskUserQuestion. Discuss for as many rounds as the developer wants.
- **The change fits inside existing structure:** state the approach in one line and ask whether to go ahead.

Write the detailed plan only after you agree.

Judge options first by how well they fit the feature and the existing code. Among options that fit equally well,
prefer the one with less code. If something new (a module, a data structure, a pattern) is the better fit, recommend
it and say why it is worth its cost.

## 4. Write the plan

Use this structure. Make it detailed enough that implementing it needs no further design decisions; a small fix may
still be short and need only sections 1, 4 and 5.

1. **Goal:** one or two sentences, and the criterion IDs this plan delivers.
2. **Spec delta:** criteria added, changed or removed, and `domain.md` changes. "None" for a refactoring.
3. **Approach:** the agreed approach and why, in a few bullets; name the options you rejected in one line each.
   New dependencies, new storage keys or anything outside `domain.md` need the developer's approval:
   list them here as questions.
4. **Phases.** Order them so that risk is met early and every phase ends with the app working and all tests green:
   - riskiest or most uncertain part first (a spike if needed), so surprises cost little;
   - data before behaviour: storage shape, version bump and migration of existing user data come before the code
     that relies on them;
   - thin vertical slices (one capability end to end) rather than layer by layer;
   - each phase small enough for one commit and one review.

   Per phase: what changes, files and functions touched, data changes, tests written or changed (with criterion
   IDs), how to check it (the pytest command, or what to look at in the browser), a proposed commit message.
5. **Verification map:** every criterion of the goal → its test (`tests/test_fxx_*.py::test_name`), `[agent]`
   check or `[manual]` step. No criterion without a line.
6. **Risks:** what could break for existing users and how the plan prevents it. Always consider: loss or corruption
   of stored data; old data read by new code; the service worker serving stale files (bump the cache version when app
   files change); offline behaviour.
7. **Done when:** the conventions' "Done means" applied to this change, including removing `(planned)`.
8. **Open questions:** anything that blocks or changes the plan.

**First feature of a project:** if there is no test harness yet, phase 0 copies `conftest.py`, `pytest.ini` and
`requirements-dev.txt` from `${CLAUDE_PLUGIN_ROOT}/templates/tests/` (adapt `APP_DIR` if the app is not at the
project root) and proves it with one trivial test. Python and C++ projects use their own test setup instead.

## 5. Review gate

Present the plan for approval (in plan mode: exit plan mode with it). Answer questions and revise until approved.

## 6. After approval

Implement phase by phase. Where practical, write a criterion's test first and see it fail against the old code:
a test that never failed may not test anything. After each phase run the tests; do not start the next phase with
failing tests. Update
the feature file and `domain.md` in the same phase as the code they describe. Never change an existing test only to
make it pass; if it seems wrong, stop and ask. When all phases are done, remove `(planned)` from the delivered
criteria and suggest `/accept Fxx`.
