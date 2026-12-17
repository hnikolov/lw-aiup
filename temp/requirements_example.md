# Requirements (`requirements.md`)

> **Rules:** Keep every requirement to **one crisp line**. Update status checkboxes and `-> UC-XX` links as features move from planned to implemented.

## Core Functional Requirements

- [x] **REQ-01**: Users can sign in using email and password with rate-limited login attempts. -> `UC-01`
- [ ] **REQ-02**: Users can reset a forgotten password via a single-use, 15-minute email token. -> `UC-02`
- [ ] **REQ-03**: System exports monthly activity summaries as CSV without blocking active sessions. -> `UC-03`

## Non-Functional & Quality Constraints

- [x] **NFR-01**: All state-changing operations must execute atomically inside database transactions.
- [ ] **NFR-02**: Automated integration tests must cover 100% of Happy Path and Error Cases in `docs/use-cases/`.

## Out of Scope / Non-Goals

- Multi-tenant organization hierarchies or custom RBAC roles (single-user / flat workspace only).
- Real-time collaborative editing.
