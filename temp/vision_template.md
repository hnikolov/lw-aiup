# Product Vision (`docs/vision.md`)

## Purpose
- **What it is:** [1–2 sentences on what the PWA does and the core problem it solves.]
- **Target Users & Context:** [Who uses it, on what devices, and in what conditions—e.g., intermittent connectivity, one-handed mobile use.]

## Core User Journeys (Seed Capabilities)
- [Journey 1 — e.g., Capture and organize items quickly with zero network latency.]
- [Journey 2 — e.g., Review, filter, and update items across sessions.]
- [Journey 3 — e.g., Safeguard user data against accidental browser storage clears.]

## Technical & Architectural Constraints
- **Stack:** Vanilla HTML5, CSS3, ES2023+ JavaScript (no heavy frontend frameworks).
- **Persistence:** Browser-only (`localStorage` / `IndexedDB`); no backend database.
- **PWA & Offline:** Installable web app with Service Worker offline support.

## Explicit Non-Goals (Hard Boundaries)
- No user accounts, authentication, or cloud database sync.
- No server-side dependencies or external tracking scripts.

## AI Requirement Inference Guidance
When generating `docs/requirements.md` from this vision:
- **Infer supporting requirements** needed to make the Core User Journeys complete, reliable, and usable offline (e.g., input validation, empty/error states, local JSON backup/restore, storage quota handling, update prompts).
- **Respect Hard Boundaries:** Never infer features listed under Explicit Non-Goals.
- **Tag inferred items:** Append `(Inferred)` to any requirement not explicitly stated above so the developer can approve, edit, or delete it before generating `UC-XX` specs.
