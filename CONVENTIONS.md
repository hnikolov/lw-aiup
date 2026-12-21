# lw-aiup conventions

This project follows lightweight AIUP. These rules apply in every session, not only inside the lw-aiup skills.

## Documents (source of truth for behaviour)

- `docs/vision.md`: purpose, users, journeys, constraints, non-goals. Never build a non-goal.
- `docs/domain.md`: glossary, storage keys with their JSON shapes, file formats, invariants. Use its terms and key
  names exactly; never invent a storage key, property or format that is not there.
- `docs/features.md`: catalogue of feature areas. `docs/features/Fxx-<name>.md`: current behaviour of one area as
  acceptance criteria.
- `docs/open_questions.md`: unanswered questions and assumptions waiting for confirmation.

Documents describe the app **as it is now**. No history, no Q&A sections, no status lines; git keeps the history.

## IDs and tags

- Feature area: `F01`, `F02`, … Criterion: `F02.3`. IDs are never reused or renumbered; a removed criterion's ID
  stays unused.
- Every criterion has exactly one tag: `[auto]` automated test, `[agent]` AI checks in a real browser,
  `[manual]` human only (with `Steps:` and `Expected:` lines).
- `(planned)`: specified, not implemented. Remove it in the commit that implements the criterion.
- `(inferred)`: proposed by the AI, not yet approved by the developer. Never implement an inferred item.
- `[BUG?]`: behaviour found in existing code that looks unintended. Never write a test that locks it in.

## Writing criteria

- One observable behaviour per criterion, testable as pass/fail, in the words of `domain.md`.
- State **what** the user or system achieves, not **how** (no CSS, element IDs, function names) unless the developer
  explicitly requires that detail.
- Cover failure cases: invalid input, empty state, storage full or corrupted, offline, repeated or concurrent action.
- Concrete values, not "large", "quickly", "some".

## Code

- **Minimal:** write only the code the criteria need. No "just in case" options, parameters, abstractions or error
  handling for cases that cannot happen. Delete code that the change leaves unused.
- **Readable:** plain names and short functions; clear over clever, no cryptic one-liners. Follow the existing
  structure and style.
- **No duplication:** logic that appears in two or more places goes into one shared function. Do not extract code
  that is used only once.

## Tests

- Tooling: Python, pytest, Playwright for Python. Add no other test dependency without asking.
- Every `[auto]` test carries its criterion ID: `F02.3` in the docstring or `f02_3` in the test name.
  One test may cover several IDs; every `[auto]` criterion needs at least one test.
- Test files live in `tests/`, grouped by feature area: `tests/test_f02_<name>.py`.
- Never change an existing test (one that existed before the current task) just to make it pass. If it seems
  wrong, the spec is unclear: ask. A test written in the current task may be corrected, but say so in the report.
- Tests wait for observable signals (a message, an element, a state), never for fixed delays. If the app gives no
  signal to wait for, that is usually a missing piece of user feedback too.

## Changing behaviour

- Behaviour change or new rule: update the feature file (and `domain.md` for data/format changes) in the **same
  commit** as the code.
- A storage shape or file format change needs a version bump of the key/format in `domain.md` and a migration of
  existing data.
- Trivial changes (styling, copy, refactoring without behaviour change) need no spec change.

### Small changes: no skills needed

A change or fix is **small** if it affects one area and about 1–3 criteria, changes no stored data or file format, and
adds no dependency. Say which size you chose; the developer can overrule it.

- **Small:** read the whole area file, then update criterion, code and test together and run all tests. Show the
  criterion, the test result and your assumptions; commit only after the developer approves.
- **Larger:** suggest `/features` (new capability) or `/spec` (changed behaviour), then `/impl-plan`.
- If a small change turns out larger, stop and say so before continuing.
- Code without criteria: suggest `/reverse-engineer` for that area before changing it.

### Bugs

1. Reproduce it first, ideally as a failing test. If you cannot, ask for details (steps, device, app version);
   never guess a fix.
2. Find the cause. Check for the same mistake elsewhere and for stored data that is already damaged.
3. Compare with the spec. Criterion right → fix the code, add or extend its test. Criterion missing → add it, then
   fix and test. Criterion describes the reported behaviour → ask the developer whether the spec should change.
   Say whether the fix is small or larger (see above); a larger fix goes through `/impl-plan`.
4. Commit the fix as `fix: <what> (F02.3)`; `/release` finds fixed criteria by this ID.
5. Not fixed now → record the correct behaviour as a `(planned)` criterion.

## Decision rights

- **Decide alone:** code structure and naming (within `domain.md` terms), UI layout and labels, test data and test
  structure.
- **Ask first:** anything the spec does not cover or leaves ambiguous; limits, defaults and user-visible messages the
  spec does not state (in a small change: choose a sensible default and report it); a change to `domain.md`; a new
  dependency; a deviation from `vision.md`.
- **Never:** implement an `(inferred)` item or a non-goal; remove or weaken a criterion on your own; delete user data
  without a migration path.

## Done means

1. Every changed or new `[auto]` criterion has a passing test.
2. `(planned)` is removed from implemented criteria; `domain.md` matches the code.
3. `[agent]` criteria of the area were checked in the browser, or the developer was told they still need checking.
4. `[manual]` criteria touched by the change are listed for the developer.
