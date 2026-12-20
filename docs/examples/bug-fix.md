# Bug fix

**Report**, in plain words, as a user would give it:

> Bug: sometimes when I press Add, nothing happens. The text stays in the box, the note doesn't appear in the list,
> and there's no message. I think it happened when my phone was almost out of space.

## What Claude did

1. **Reproduced it first,** as a test that simulates full storage. The test failed with exactly what the user saw: no
   message.
2. **Found the cause:** saving the note fails when storage is full, and the Add button didn't handle that. Existing
   notes were never at risk.
3. **Compared with the spec:** no criterion covered this case, so it added one:

   > **F01.9** [auto] If a new note cannot be saved because storage is full, the user gets a message, the typed
   > text stays in the input field and the stored notes are unchanged.

4. **Fixed it** with a few lines of error handling, and ran all tests: the new test passed, the others still passed.
5. **Reported** its assumptions (the message text; the typed text stays in the box) and a related known issue it did
   not touch, then waited for approval.

The commit names the criterion: `fix: show a message when a note cannot be saved because storage is full (F01.9)`.
That is how the next release lists it under "Fixed". → [commit](https://github.com/hnikolov/lw-aiup-sample/commit/625add1)

## Why it matters

The bug is now a criterion with a test: it can't come back unnoticed, and the spec covers a case nobody had thought of.

| If the spec… | Claude… |
|---|---|
| is right, the code is wrong | fixes the code and adds a test |
| doesn't mention the case | adds the criterion, then fixes and tests |
| describes the reported behaviour | asks you whether the spec should change |
