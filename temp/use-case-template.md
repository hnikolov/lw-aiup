# UC-XX: [Short Action-Oriented Title]

- **Requirement:** `REQ-XX`
- **Status:** Draft | Ready | Implemented
- **Test File:** `tests/uc_xx_short_name.test.*`

## Trigger
- Who or what initiates this use case (e.g., User clicks action, App loads offline, Service Worker sync fires).

## Preconditions
- System or browser storage state that must be true before execution begins.
- Example: `localStorage` settings initialized; target record exists in `docs/entity_model.md` with status `ACTIVE`.

## Happy Path
1. System validates input against `docs/entity_model.md` shapes and invariants.
2. System performs core state transition / business calculation.
3. System persists updated state atomically to browser storage / state store.
4. System updates UI and returns expected confirmation.

## Edge & Error Cases
- **Invalid input / invariant violation:** System rejects input with clear validation message; no state or storage changes occur.
- **Duplicate / concurrent action:** System handles idempotently without creating duplicate records.
- **Storage quota, corrupted JSON, or offline state:** System falls back safely without crashing and surfaces actionable feedback.

## Postconditions
- Exact guarantees that hold true after the Happy Path completes (updated storage keys/records, UI state, cache state).
