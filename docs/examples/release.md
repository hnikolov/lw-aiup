# Release

```text
/lw-aiup:release 1.1.0
```

Claude checks everything first: it runs all tests and goes through any checks that need you. Then it compares the
feature specs at the last release (`v1.0.0`) with now, and writes notes for users. It doesn't use commit messages,
except to find bug fixes by their criterion ID.

## The notes it wrote

> **New**
> - You can search your notes: type part of a note's text and the list shows only the notes that contain it, while
>   you type. Upper and lower case do not matter, and the count shows how many notes match, e.g. "2 of 7 notes". (F04)
> - The number of notes is shown above the list. (F01.8)
>
> **Fixed**
> - If your browser storage is full, adding a note now tells you so, and the text you typed stays in the input field
>   instead of being lost. (F01.9)
>
> **Known issues**
> - If the notes stored in the app become unreadable, the app does not tell you, and adding a note replaces them.
>   Restoring a backup still works. (F01.6, planned)

Below that comes a table with every criterion and its test result: the record of how this version was verified.
→ [full release notes](https://github.com/hnikolov/lw-aiup-sample/blob/master/docs/release-notes.md)

## Where each line comes from

| Line | Source |
|---|---|
| Search | the new area F04 in the specs |
| Count | the new criterion F01.8 |
| Storage full | the `fix: … (F01.9)` commit from the [bug fix](bug-fix.md) |
| Known issue | criterion F01.6, still `(planned)` |

After you approve, Claude commits the notes and tags the version. Pushing stays your decision.
