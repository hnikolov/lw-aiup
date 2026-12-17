# Domain

## Glossary
| Term | Meaning | Avoid |
|---|---|---|
| <Item> | <What it is for the user.> | <synonyms not to use> |

## Storage
### `localStorage["<key>_v1"]`
<What it holds.>
```json
{ "<property>": "<type, allowed values, default>" }
```

### IndexedDB `<db>` → store `<store>` (key: `<id>`)
| Property | Type | Rules |
|---|---|---|
| `id` | string | UUID v4, required |

## File formats
<Export/backup/import formats: name pattern, JSON shape, version field.>

## Invariants
- <A rule that must always hold, e.g. "a breaking shape change bumps the key suffix (_v1 → _v2) and migrates existing data".>
