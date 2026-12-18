---
name: accept
description: >
  Checks the acceptance criteria of a lightweight AIUP (lw-aiup) project against the app: runs the coverage script
  and the automated tests, performs the [agent] checks in a real browser, lists the [manual] checks for the
  developer, and offers to close gaps. Reports only; saves nothing. Use after implementing a plan, before a
  release, or whenever the user asks what is tested, what works, or what is missing.
argument-hint: "[Fxx ...] (default: areas changed since the last release tag)"
---

# Accept

Answer, with evidence: does the app do what its acceptance criteria say, and which criteria are not verified yet?

Input: $ARGUMENTS (areas to check).

## 1. Scope

- Areas given → those areas.
- Nothing given → the areas whose feature file, code or tests changed since the latest git tag (all areas if there
  is no tag). Say which areas you chose and why.

The automated suite always runs in full (a change in one area can break another); the scope only limits the
`[agent]` checks and the `[manual]` list.

## 2. Coverage and automated tests

Run from the project root:

```
python "${CLAUDE_PLUGIN_ROOT}/scripts/coverage.py" --run
```

(Add `--tests <dir> ...` if tests are not in `tests/`; leave out `--run` for a project without pytest, e.g. C++, and
run its own test command instead.)

For every problem it reports, find the cause before you report it:

- **FAIL:** read the test and the code. Is the code wrong (a bug), the test wrong, or the criterion unclear? Do not
  change anything yet.
- **ERROR (could not run):** a setup problem. Run pytest directly, find the cause, and tell the developer what to do.
- **MISSING TEST:** an implemented `[auto]` criterion without a test.
- **Unknown criterion in a test:** a renamed or removed ID; the test needs its new ID or should go.
- **Malformed line, duplicate ID, `(planned)` with a test:** spec housekeeping.

Then check that **passing tests really test their criterion**: a test passes just as well when it asserts nothing,
or something else. For each `[auto]` criterion in scope, read its test(s) and confirm they set up the situation the
criterion describes and assert its observable result, including the failure case it names. Report a test that is
empty, asserts too little, or tests something else as **WEAK TEST**, with what is missing. Also check the tests
against the test rules in `docs/conventions.md` (IDs, no fixed delays) and report breaches.

## 3. Agent checks

For each `[agent]` criterion in scope (not `(planned)`, not `(inferred)`):

- Serve the app (`python -m http.server` in the app folder, run in the background) and open it with the browser
  tool you have: the Claude desktop browser pane, Claude in Chrome, or a short Playwright script that takes
  screenshots you then look at.
- Check the criterion as a careful user would, including the narrow-screen or failure case it names. Start from a
  clean state (new browser context or cleared storage) unless the criterion needs existing data.
- Record per criterion: **pass**, **fail** or **unclear**, with one line of evidence (what you did, what you saw).
- Stop the server you started when you are done.

## 4. Manual checks

List every `[manual]` criterion in scope that is not `(planned)` with its `Steps:` and `Expected:` lines, as a
checklist the developer can work through. Do not claim any of them as checked. Mention `(planned)` manual criteria
separately, with what they still wait for (e.g. a feature that is not built yet).

## 5. Report

1. The coverage table (as the script printed it, trimmed to the areas in scope if long).
2. **Problems,** each with its cause and a proposed fix: "F02.3 FAIL: restore accepts version 3 files; the code
   checks `>` instead of `!=`. Fix the code." or "F01.4 MISSING TEST: write `test_f01_4_...`." or "F01.8 WEAK
   TEST: `test_f01_8_edit` asserts nothing; it must change a note and check the list shows the new text."
3. **Agent checks:** result and evidence per criterion.
4. **Manual checklist.**
5. **Verdict:** in one line, whether the areas in scope meet their criteria; name areas that have no criteria yet,
   because nothing about them is verified.

Save nothing: `/release` records verification results; `/accept` only reports.

## 6. Close gaps (only with approval)

Offer to fix what you found, grouped so the developer can say yes or no per group: write missing tests, fix code
bugs, rename IDs in tests, tidy the spec. Follow `docs/conventions.md`:

- A new test for existing behaviour that **fails** reveals a bug or a `[BUG?]`: report it; do not change the code or
  weaken the test without asking.
- Never change an existing test only to make it pass. Making a weak test stricter is fine once approved.
- A criterion that turns out to be wrong or unclear goes back to `/spec`.

Rerun step 2 after changes, and report the new state.
