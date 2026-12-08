# Domain glossary

Terms from the material you work with -- acronyms, rule IDs, team names,
terms of art -- each glossed once, so you have one place to look a term up
instead of asking twice what it means.

This file is yours and it stays on your machine. Nothing here ships with the
plugin, and no skill copies the file anywhere. `setup-user` creates it blank.
After that the `review` and `summary` skills search it for the terms they meet,
and a term they use appears glossed in what they write. Only `review` writes to
it, adding the terms you define when it asks. You can edit it by hand at any
time.

**One line per term.** Bold term, an em dash, a gloss of ten words or fewer,
then a bracket with the project the term belongs to, the date, and where the
gloss came from. Add `· unverified` inside the bracket for a gloss nobody has
confirmed yet -- an unconfirmed entry is used with a question mark, never as
fact. The two examples below are indented so that a search for real entries,
which start at the left margin, never finds them.

```
    - **DBO** — database owner team, approves schema and pooling changes. [example-db · 2026-09-12 · Alex]
    - **pool mode** — one server connection reused per transaction. [example-db · 2026-09-12 · vendor docs § pooling · unverified]
```

## Entries

