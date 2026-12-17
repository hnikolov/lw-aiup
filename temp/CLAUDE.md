# Project Engineering & Lightweight AIUP Rules

This repository follows **Lightweight AIUP (Micro-AIUP)** using the `aiup-core` skill set paired with Plan Mode.

## 1. Living Specifications (Source of Truth)
* `docs/vision.md`: Product scope, users, tech constraints, and explicit non-goals.
* `docs/entity_model.md`: Canonical domain entities, browser storage shapes (`localStorage`, `IndexedDB`, state objects, Service Worker caches), and invariants.
* `docs/requirements.md`: Single-page feature inventory (`REQ-XX -> UC-XX`) and status checklist.
* `docs/use-cases/UC-XX-*.md`: Behavioral contracts (`Trigger`, `Preconditions`, `Happy Path`, `Edge & Error Cases`, `Postconditions`).
* `docs/open_questions.md`: Tracked domain ambiguities and legacy quirks.

## 2. Spec-First Workflow & `aiup-core` Commands
* **No orphan code:** Never implement a non-trivial feature or bug fix without first creating or updating its `UC-XX-*.md` spec and `docs/requirements.md` entry.
* **Use native `aiup-core` skills in Normal Mode:**
  * Use `/entity-model` whenever adding or modifying domain entities, storage keys/schemas, or invariants.
  * Use `/requirements` to derive or sync `docs/requirements.md` from `docs/vision.md`.
  * Use `/use-case-spec` to draft new `UC-XX-*.md` files from `docs/requirements.md`.
  * Use `/spec-review` and `/open-questions` after drafting or modifying specs to catch ambiguities and broken entity references.
  * Use `/use-case-coverage` (or `/test-case`) to verify every flow and edge case has automated test coverage.
  * Use `/next` when unsure which specification or verification step comes next.
  * Use `/release-notes` to create the release notes when preparing a release.
* **Bug fixes:** When fixing a bug, first add the missing edge case or corrected rule to the relevant `UC-XX-*.md` file, then update tests and code to satisfy the updated spec.
* **Keep specs lean:** Write crisp, behavior-focused bullets. Skip `UC-XX` files for trivial CRUD screens that contain no business rules, validation logic, or state transitions.

## 3. Plan Mode Rules (Read-Only Architecture Phase)
* **Always read specs first:** When operating in Plan Mode, inspect the target `docs/use-cases/UC-XX-*.md` and `docs/entity_model.md` before exploring source files.
* **1-to-1 behavioral mapping:** Every step in `Happy Path`, every item in `Edge & Error Cases`, and every `Postcondition` in `UC-XX-*.md` must map explicitly to concrete code changes and automated test cases in the plan.
* **Respect domain vocabulary & storage shapes:** Never invent entity names, JSON property keys, storage keys, or rules that contradict `docs/entity_model.md`. Surface any spec gaps as explicit questions in the plan.
* **1-to-1 test structure:** Map automated tests directly to use cases (e.g., `tests/uc01_auth.test.*` verifying `docs/use-cases/UC-01-auth.md`), naming test cases after the corresponding flow or edge case.

## 4. Existing Codebase Extraction Rules (`/reverse-engineer`)
* **Scoped extraction only:** Never run `/reverse-engineer` across the entire repository in one pass. Extract one bounded feature slice (module, UI flow, route group, or worker) per session after running `/clear`.
* **Ground in existing foundation:** Always read `docs/vision.md` and `docs/entity_model.md` first so extracted use cases reuse canonical entity and storage key names.
* **Flag legacy quirks:** Do not treat accidental bugs or unclear hacks as intentional rules—record them in `docs/open_questions.md` or tag them `[BUG]` in the `UC-XX-*.md` file and run `/spec-review` before generating tests.

## 5. Completion Checklist
Before marking any task complete:
1. Automated tests covering all flows and edge cases in `UC-XX-*.md` pass.
2. `docs/entity_model.md` reflects any schema, storage shape, or invariant changes.
3. The corresponding requirement in `docs/requirements.md` is marked `- [x] REQ-XX: ... -> UC-XX`.
