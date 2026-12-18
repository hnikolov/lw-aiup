# TODO

Agreed follow-ups for after the first pilots. Check each against pilot experience before building it.

## CLAUDE.md template
- Add `templates/CLAUDE.md` (~20 lines): header line + `@docs/conventions.md`, Run and test, Layout, Code style,
  Gotchas (starts empty; grows from repeated mistakes).
- `/vision` setup: no `CLAUDE.md` → create it from the template, fill Run/Layout/Code style from the code (existing
  app), leave out sections it cannot fill. `CLAUDE.md` exists → only add the import line; never rewrite it.
- Ownership: Claude keeps factual sections current in the same commit as the change; code style and gotchas are the
  developer's decision (Claude proposes).
- README: "Don't run `/init` after `/vision`; `/vision` creates `CLAUDE.md`." (`/init` before `/vision` is safe.)

## App version in `/release`
- Convention: the app version lives in exactly one place in the code; `docs/domain.md` names it.
- `/release`: set the version there; if a service worker exists, check its cache name changes with the version;
  no version place yet → say so and suggest `/spec` (not blocking). Commit with the release notes, before the tag.

## Non-functional requirements (discussed, not decided)
- `vision.md`: short "Quality goals" section with measurable targets.
- `docs/design.md` template (~30 lines) for look-and-feel; `[agent]` criteria check screens against it.
- `/features`: infer cross-cutting quality areas (performance, accessibility, app info and updates).

## Pilot
- Install the plugin and run it in fresh sessions on real apps; record findings here.
