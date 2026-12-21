# New app

**Starting point:** an empty folder and an idea: a shopping list app. This example ends with the first feature area
built and tested. → [the project on GitHub](https://github.com/hnikolov/lw-aiup-shopping-list)

## 1. What is the app for?

```text
/lw-aiup:vision a shopping list app
```

Claude interviewed the developer with eight questions, one at a time, each with concrete options and a recommendation:

> What is the main problem this shopping list app should solve for you?
> **Forget nothing (Recommended)** · Shared household list · Faster recurring shops · Budget control

The answers set the course: one person, one phone, one list, items with an optional quantity, past items suggested
again, works offline in the shop. Where no option fitted, the developer answered in their own words: *"Backup and
restore as future implementation - not in the initial version."*

The result is a [vision](https://github.com/hnikolov/lw-aiup-shopping-list/blob/master/docs/vision.md) of 28 lines. Its most useful part lists what the app will
never do:

> - No accounts, sync or sharing: one user, one device, no server.
> - No prices, budgets or spending statistics.
> - No multiple lists: there is exactly one list.

## 2. Which parts does it have?

```text
/lw-aiup:features
```

Claude split the app into five feature areas: List items, Suggestions, Shopping, Offline & install, Data safety. It
also proposed what a reliable app needs but the vision didn't mention, and asked per area which to keep:

| Kept | Dropped |
|---|---|
| a message when the list is empty · rejecting empty names · no duplicate items | undo the last "clear ticked items" |
| removing a typo from the suggestions | |
| a reload prompt after an update · a message when saving fails · surviving damaged data | |

## 3. What exactly should the first area do?

```text
/lw-aiup:spec F01
```

Claude wrote 15 criteria for List items and asked **one** question, the only one without a sensible default:

> When I add a name already on the list (ignoring case), what should happen?
> **Point to existing (Recommended)** · Just a message · Merge quantity

Everything else it decided and reported as assumptions, such as names of at most 60 characters. Two of the criteria:

> **F01.7** [auto] Adding a name that matches an item already on the list (after trimming, ignoring case) adds no
> second item; the existing item is highlighted and "Already on the list" is shown. The existing item's name and
> quantity stay as they are.
>
> **F01.15** [agent] On a 360 px wide phone screen the name field, quantity field and Add button are visible without
> scrolling sideways, and a 60-character name wraps instead of widening the page.

The second is checked by Claude in a real browser, not by a test. → [all F01 criteria](https://github.com/hnikolov/lw-aiup-shopping-list/blob/master/docs/features/F01-list-items.md)

## 4. How to build it?

```text
/lw-aiup:impl-plan F01
```

Claude's first plan split the code into several JavaScript modules. Reviewing it, the developer asked:

> Since it is a simple app, why not having the app as a single file?

Claude agreed and offered the options, recommending one `index.html` to be split only if it grows past about 600
lines. With that settled, the developer approved the plan and Claude built it:

| Commit | Step |
|---|---|
| [`ee08493`](https://github.com/hnikolov/lw-aiup-shopping-list/commit/ee08493) | docs: vision, feature catalogue and F01 spec |
| [`502632b`](https://github.com/hnikolov/lw-aiup-shopping-list/commit/502632b) | chore: test harness and app skeleton |
| [`3f5be06`](https://github.com/hnikolov/lw-aiup-shopping-list/commit/3f5be06) | feat: add items to the list (F01.1–F01.6, F01.14) |
| [`72edae1`](https://github.com/hnikolov/lw-aiup-shopping-list/commit/72edae1) | feat: duplicate check (F01.7, F01.8) |
| [`ab8309d`](https://github.com/hnikolov/lw-aiup-shopping-list/commit/ab8309d) | feat: edit items (F01.9–F01.12) |
| [`446023e`](https://github.com/hnikolov/lw-aiup-shopping-list/commit/446023e) | feat: remove items (F01.13); F01 done |

The first build step set up the tests: a small harness that serves the app and opens it in a browser, proven by one
trivial test before any feature code. The app ended as one file of 253 lines.

## 5. Does it work?

```text
/lw-aiup:accept F01
```

All 14 automated criteria pass (17 tests), and Claude checked F01.15 in the browser at 360 px. It also named what the
tests can't show yet: the empty-list message after clearing ticked items depends on the Shopping area, so that case
gets its test when Shopping is built.

[Try the app](https://hnikolov.github.io/lw-aiup-shopping-list/): add, edit and remove items. Ticking off and suggestions come with the next areas.

## What you get

From an idea to a working, tested first feature, with the decisions that shape the app made by the developer in
fourteen answers, and a written record of what it does that the next areas build on.
