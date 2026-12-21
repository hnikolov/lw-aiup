# Small change

**Request**, in a new session, with no command:

> Show the number of notes above the list.

A change is small when it touches one feature area, about 1–3 criteria, and no stored data or file format. Then no
skill is needed: Claude follows the project's rules on its own.

## What Claude did

1. Called it a **small change**: one area, one new criterion, stored data unchanged.
2. Added the criterion, the code and a test together, and ran all tests.
3. Reported, then waited for approval before committing.

**The new criterion** in `docs/features/F01-notes.md`:

> **F01.8** [auto] The number of notes is shown above the list and stays current after adding, reloading and
> restoring: "0 notes", "1 note", "2 notes", ….

**The code:** one line of markup and two lines in the function that draws the list, so the count also stays right after a
restore.

**The test** checks 0, 1 and 2 notes, that the count is above the list, after a reload, and after a restore.

**Assumptions it reported**, because the request didn't say: the wording ("1 note", "N notes", "0 notes" when empty).

## Your part

Read the criterion, the test result and the assumptions; say yes. → [commit](https://github.com/hnikolov/lw-aiup-sample/commit/19d1b68)

[Try it](https://hnikolov.github.io/lw-aiup-sample/): add a few notes and watch the count.

About a minute of Claude's work, one review, and the spec still describes the app exactly.
