# Lightweight AIUP (Micro-AIUP) Guide

A streamlined adaptation of Simon Martinelli's **AI Unified Process (AIUP)** (https://github.com/AI-Unified-Process/marketplace/tree/main/aiup-core) designed for solo developers and 1–2 engineer teams building small-to-medium applications. It preserves permanent domain clarity, deterministic verification, and regression protection while stripping away enterprise ceremony.

---

## 1. Core Philosophy: Spec -> Plan -> Verify

* **Permanent Specs vs. Ephemeral Plans:** Native Plan Mode in Claude Code or GitHub Copilot excels at *how* to modify code in a single session, but session memory resets. Lightweight AIUP keeps *what* the system must do in version-controlled Markdown under `docs/`.
* **What to Keep:**
  * `docs/vision.md`: 15–20 lines defining product purpose, target users, stack constraints, and explicit non-goals.
  * `docs/entity_model.md`: Core domain entities, browser storage shapes (`localStorage`, `IndexedDB`, in-memory state, Service Worker caches), and strict invariants.
  * `docs/requirements.md`: A single-page checklist inventory of functional requirements (`REQ-XX -> UC-XX`), non-functional constraints (`NFR-XX`), and implementation status.
  * `docs/use-cases/UC-XX-name.md`: Concise behavioral specs (`Trigger`, `Preconditions`, `Happy Path`, `Edge & Error Cases`, `Postconditions`) mapped 1-to-1 to automated tests.
  * `docs/open_questions.md`: Ambiguities or legacy quirks surfaced during spec review.
* **What to Drop:** Formal RUP phase gates, BPMN diagrams, manual traceability matrices, custom architecture enforcers, and specs for trivial CRUD lacking domain rules.

---

## 2. Folder Layout

```text
├── CLAUDE.md (or .github/copilot-instructions.md)
├── docs/
│   ├── vision.md
│   ├── entity_model.md
│   ├── requirements.md
│   ├── open_questions.md
│   └── use-cases/
│       ├── UC-01-auth.md
│       └── UC-02-billing.md
├── src/
└── tests/
    ├── uc01_auth.test.*
    └── uc02_billing.test.*
```

---

## 3. Native `aiup-core` Slash Commands

Install only the stack-agnostic `aiup-core` skill package:
* **Claude Code:** `/plugin marketplace add ai-unified-process/marketplace` then `/plugin install aiup-core`
* **GitHub Copilot:** `npx skills add AI-Unified-Process/marketplace/aiup-core`

| Command              | Purpose                                                                            |
| :------------------- | :--------------------------------------------------------------------------------- |
| `/entity-model`      | Extracts or updates `docs/entity_model.md` from schemas, models, or storage shapes. |
| `/requirements`      | Generates or updates `docs/requirements.md` from `docs/vision.md`.                 |
| `/use-case-spec`     | Drafts a structured `docs/use-cases/UC-XX-*.md` spec from a requirement.           |
| `/reverse-engineer`  | Recovers `UC-XX-*.md` specs and requirement links from existing code modules.      |
| `/spec-review`       | Audits specs for missing edge cases, broken entity references, and ambiguities.    |
| `/open-questions`    | Logs and tracks unresolved domain or legacy questions in `docs/open_questions.md`. |
| `/use-case-coverage` | Audits every flow and edge case in `UC-XX.md` against existing code and tests.     |
| `/test-case`         | Generates executable test journeys (`TC-XX.md`) from use cases.                    |
| `/next`              | Read-only check inspecting `docs/` state and recommending the next command.        |
| `/release-notes`     | Generates the release notes for a release.                                          |

---

## 4. Greenfield Feature Loop (Two-Stage Handoff)

Plan Mode is read-only, so separate spec authoring (normal write mode) from implementation planning (Plan Mode):

1. **Update Requirements & Entities (Normal Mode):** Add a one-line requirement (`- [ ] REQ-XX: ...`) to `docs/requirements.md` and run `/entity-model` if new data models, storage keys, or invariants are needed.
2. **Draft Use Case (Normal Mode):** Run `/use-case-spec` to generate `docs/use-cases/UC-XX-name.md`. Run `/spec-review` and spend 2 minutes refining business rules and edge cases.
3. **Architecture & Impact Plan (Plan Mode):** Toggle Plan Mode (`Shift+Tab` in Claude Code or **Plan** in Copilot) and prompt:
   > *"Read `docs/use-cases/UC-XX-name.md` and `docs/entity_model.md`. Inspect the codebase and propose a file-by-file implementation and test plan covering every Happy Path, Edge/Error Case, and Postcondition."*
4. **Execute & Verify (Normal Mode):** Approve the plan, exit Plan Mode, implement the code and 1-to-1 tests, run `/use-case-coverage UC-XX`, and mark `- [x] REQ-XX -> UC-XX` in `docs/requirements.md`.
5. **Bug Fix Rule:** Never patch code without patching the spec first. Add the missing edge case to `UC-XX.md`, then update tests and implementation to match.

---

## 5. Onboarding an Existing Codebase (3-Pass Extraction)

When adopting Lightweight AIUP on a running project, extract permanent specs in controlled, feature-by-feature passes using native `aiup-core` commands rather than scanning the entire repository at once.

### Pass 1: Foundation (`vision.md`, `entity_model.md`, `requirements.md`)
1. Write a brief `docs/vision.md` (15–20 lines covering product purpose, users, tech stack, and non-goals).
2. Stay in **normal (write) mode** and run **`/entity-model`** pointing at your schemas, models, or browser storage/state definitions (`localStorage`, `IndexedDB`, state objects) so `aiup-core` generates `docs/entity_model.md`.
3. Run **`/requirements`** to generate your initial `docs/requirements.md` catalog from `docs/vision.md`.
4. Review and commit (`git commit -m "docs: bootstrap vision, entity model, and requirements"`).

### Pass 2: Feature Slices (`/reverse-engineer` + `/spec-review`)
1. Group existing routes, UI flows, commands, or background workers into **3–6 logical feature areas** (e.g., Auth, Billing, Offline Sync), excluding UI styling, health checks, and boilerplate CRUD without domain rules.
2. Run `/clear` in Claude Code before each slice so leftover code context does not bleed across modules.
3. Run **`/reverse-engineer <folder-or-files>`** on **one feature slice per session** to trace the full call chain (entrypoint -> business logic -> persistence/storage) and generate `docs/use-cases/UC-XX-name.md` plus `- [x] REQ-XX -> UC-XX` links in `docs/requirements.md`.
4. Run **`/spec-review`** after each slice to check for missing edge cases, broken entity references, and ambiguities. Log suspicious legacy workarounds into `docs/open_questions.md` (via **`/open-questions`**) or tag them `[BUG]` rather than locking broken behavior into specs.
5. Commit each slice cleanly.

### Pass 3: Test Gap Backfill (`/use-case-coverage` + Plan Mode)
1. Run **`/use-case-coverage UC-XX`** (or **`/test-case UC-XX`** for multi-step journeys) to audit which flows and business rules in `UC-XX.md` currently lack automated tests.
2. Switch to **Plan Mode** (`Shift+Tab`) with the coverage gaps as input:
   > *"Review the gaps reported for `docs/use-cases/UC-XX-name.md` against existing tests in `tests/`. Propose the exact unit/integration tests needed to cover every unverified Happy Path and Edge/Error Case."*
3. Approve the plan, exit Plan Mode, and generate the missing tests mapped 1-to-1 to `UC-XX.md`.
