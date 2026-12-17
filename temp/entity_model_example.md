# State & Storage Model (`docs/entity_model.md`)

Canonical JSON shapes, browser storage keys, and domain invariants for this PWA.

## Browser Storage Keys
- `localStorage["app_settings_v1"]`:
  - `theme` (`"light"` | `"dark"`, default `"light"`)
  - `lastSyncedAt` (`number | null`, Unix epoch ms)
- `IndexedDB("pwa_store") -> "items"`:
  - `id` (`string`, UUID v4, primary key)
  - `title` (`string`, 1–120 chars, required)
  - `status` (`"pending"` | `"synced"` | `"deleted"`)
  - `updatedAt` (`number`, Unix epoch ms)

## Service Worker Caches
- `app-shell-v1`: Static HTML, CSS, JS bundle, manifest, and icons.

## Invariants
- Never hard-delete records from `IndexedDB` while offline; mark `status: "deleted"` until sync completes.
- Always wrap `JSON.parse` reads from `localStorage` in a safe fallback parser in case storage is empty or corrupted.
- Bump storage key version suffix (`_v1` -> `_v2`) whenever introducing a breaking JSON shape change.
