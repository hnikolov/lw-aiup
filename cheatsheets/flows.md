# lw-aiup flows cheat sheet

## The loop

All larger work goes through these steps, one feature area at a time:

```text
/spec Fxx   →   /impl-plan Fxx   →   implement   →   /accept Fxx
what exactly    how, in safe         code and        does it work,
should it do?   small steps?         tests           is it tested?

you approve     you approve          (automatic)     you decide
the criteria    the plan                             which gaps to close
```

"Implement" is not a command: Claude starts once you approve the plan.

## What, when, how

| What | When | How |
|---|---|---|
| **New app** | Starting from zero | `/vision` → `/features` → the loop, per area |
| **Existing app** | Code but no specs | `/vision` → `/features` → per area: `/reverse-engineer Fxx` → `/accept Fxx` → add missing tests |
| **New feature** | The app should do something new | `/features <description>` → the loop for that area |
| **Larger change** | A feature should behave differently | `/spec Fxx <change>` → rest of the loop |
| **Small change** | One area, about 1–3 criteria, stored data unchanged | Just ask; one review at the end |
| **Bug** | Something is broken | Describe it; see below |
| **Refactoring** | Better code, same behaviour | No criteria yet? `/reverse-engineer Fxx` first. Then `/accept Fxx` → add missing tests → `/impl-plan refactor Fxx` → implement → `/accept Fxx` (all green, spec unchanged) |
| **Status** | What works? What is tested? | `/accept` |
| **Release** | Ready to ship | `/release <version>` |

## Fixing a bug

Describe what you see, e.g. *"After restoring a backup, my newest note is gone."* Claude reproduces it, finds the
cause and compares it with the spec:

| The spec… | Then |
|---|---|
| is right, the code is wrong | Fix the code and add a test |
| doesn't mention this case | Add the criterion, then fix the code and add a test |
| describes exactly this behaviour | Not a code bug: you decide whether to change the spec |

A small fix gets one review at the end. Not fixing it now? Ask Claude to record it as a `(planned)` criterion.

## Remember

- No criteria for existing code? Run `/reverse-engineer Fxx` before changing it.
- A change or fix that touches stored data or file formats always goes through `/impl-plan`.
- You can use `/spec` or `/impl-plan` for small changes and fixes too, whenever you want an extra review.
- Not sure whether it is small? Just ask: Claude says which size it chose, and you can overrule it.
