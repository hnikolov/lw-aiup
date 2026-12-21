# New feature

**Idea:** the vision of Quick Notes promises users can capture a thought "and find it there later", but the app can't
search. Four steps, each ending with your review.

## 1. Where does it belong?

```text
/lw-aiup:features let users search their notes
```

Claude made search a new feature area, **F04 Search**, and drew the border with the notes area. It also proposed two
things the request didn't mention, marked as its own ideas, and asked which to keep:

- show how many notes match, e.g. "2 of 7 notes" → **kept**
- a message when nothing matches → **dropped**

## 2. What exactly should it do?

```text
/lw-aiup:spec F04 Ignore upper and lower case
```

Claude wrote eight criteria and asked one question where the answer really mattered:

> F04.6 – Suppose the user is searching (e.g. "milk") and then adds a note or restores a backup. What should
> happen to the search?
> **Clear the search (Recommended)** · Keep the search

Everything else it decided itself and listed as assumptions. Two of the criteria:

> **F04.2** [auto] The search ignores upper and lower case: "milk" finds "Buy Milk" and "MILK", and "MILK" finds
> "milk".
>
> **F04.3** [auto] The search text is matched literally as plain text: "a.c" finds "a.c" but not "abc", and "<b>"
> finds a note containing `<b>`.

The second one is a failure case most people would only find after shipping.
→ [all F04 criteria](https://github.com/hnikolov/lw-aiup-sample/blob/master/docs/features/F04-search.md)

## 3. How to build it?

```text
/lw-aiup:impl-plan F04
```

Claude proposed to filter the notes inside the one function that draws the list. Before approving, the developer
asked for an alternative:

> Give me one possible alternative approach and briefly explain why your choice fits the goal better.

Claude described hiding non-matching notes separately, and why that is worse: every add and restore redraws the
list, so the search would have to be applied in three places, and missing one is exactly the bug that F04.6 and F04.7
test for. The developer kept the original approach, and Claude built it in three steps:

| Commit | Step |
|---|---|
| [`02f6d14`](https://github.com/hnikolov/lw-aiup-sample/commit/02f6d14) | test: share note and restore helpers between test files |
| [`ea04450`](https://github.com/hnikolov/lw-aiup-sample/commit/ea04450) | feat: search notes, ignoring upper and lower case (F04.1–F04.5, F04.8) |
| [`f67e5d6`](https://github.com/hnikolov/lw-aiup-sample/commit/f67e5d6) | feat: clear the search after adding or restoring (F04.6, F04.7) |

The search itself is a few lines of code; the spec and tests came in the same commits.

[Try it](https://hnikolov.github.io/lw-aiup-sample/): add a few notes, then type in the search field, in upper or lower case.

## 4. Does it work?

```text
/lw-aiup:accept F04
```

All eight criteria pass. Claude also pointed out a limit of the evidence: the test for F04.8 (search is empty after a
reload) runs only in Chromium, so other browsers are unchecked.

## What you get

Search, specified in eight lines anyone can read, tested by eight criteria, with the two decisions that mattered
made by you, and every commit traceable to a criterion.
