# Who writes what

Depends-on (reverse index -- hand-maintained, checked against SKILL.md
headings by tests/check-invariants.py):
- § Who writes what -- learn-voice "Step 0: read the contracts", setup-project "Setup project", setup-user "Setup user", setup-user "Offering Google Drive, without ever requiring it", project-catchup "Step 0: read the contracts", project-catchup "Step 5: propose and write the checkpoint"

Which skill owns which file, and which part of it. Companion to
[`config-resolution.md`](config-resolution.md), which holds where the files
live and how a pointer resolves to one.

| File | Written by | Notes |
|---|---|---|
| `daikenja.yaml` -- the `profile:` block | `setup-user` | Only on user approval. Never touches `projects:`. |
| `daikenja.yaml` -- `daikenja_version` | `setup-user` | Stamped on every successful run, in the same approved write as whatever else that run changed. No other skill writes it, and no skill writes it because it noticed a mismatch. See [Version marker and upgrades](config-versioning.md#version-marker-and-upgrades). |
| `daikenja.yaml` -- a project's entry under `projects:` | `setup-project` | Only on user approval, and only the entry matching the directory it runs in, or an entry the user names to add this directory to. Registration is idempotent: an exact normalized-path match anywhere in the entry's `paths` leaves the existing entry and its key alone. Never writes `last_checkpoint`, except that the migration from the old ledger ([`ledger-migration.md`](ledger-migration.md), run by `setup-project`) edits a migrated entry in the same approval: it drops the `ledger:` key, removes a timestamp `last_checkpoint` (a map is left alone), and sets `paths` for a project that had no folder. The same migration renames the old ledger to its dated backup beside it. |
| `daikenja.yaml` -- `last_checkpoint` | `project-catchup` | Proposes advancing each repository's SHA after reporting; writes on approval. |
| `personas.md` -- creating the file | `setup-user`, and `remember-persona` on absence | Both copy the blank template if and only if no file exists at the resolved **default** path, and neither inspects or overwrites content. `setup-user` does this proactively on every run; `remember-persona` does it only when it has an entry to write and finds the default file missing, folding the scaffold into that write's report. Copying the template twice is idempotent, so the two never conflict. This scaffold never runs against a path the user named explicitly in `profile.personas` -- see the note below on a configured pointer that fails to resolve. |
| `personas.md` -- content | the user by hand, and `remember-persona` | Appends an entry for a person the user described. Any other skill that needs a persona recorded runs it. The append is silent only where the user described the person with nothing pasted; a description that arrived with pasted material is offered once and written on a yes. Amending prose the user wrote by hand is proposed, never silent. |
| `writing-style.md` -- creating the file | `setup-user` on absence | Copies the blank template if and only if no file exists, and never inspects content. Same rule as `personas.md`. |
| `writing-style.md` -- content | the user by hand, and `learn-voice` | `learn-voice` derives the file from writing samples the user supplies, backs up whatever the file held to a dated copy beside it, and writes the derived file in full. It carries the `stance-check: on` switch line and the `## Role and stance` section across verbatim, never derived. Nothing else edits it apart from the row below, and `learn-voice` writes nothing else apart from its dated `writing-style.watch.<YYYY-MM-DD>.md` report, always local, which no skill reads as a style file. |
| `writing-style.md` -- the stance-check switch and `## Role and stance` section | the user by hand, and `setup-user` | `setup-user` appends the switch line and the two role lines the user dictates, only on the user's yes and only to a local file; it reads nothing in the file but the switch line, and changes nothing above what it appends. For a `drive:` pointer it shows the lines for the user to paste. See [`config-resolution.md`](config-resolution.md) § Voice and writing style. |
| `glossary.md` -- creating the file | `setup-user` on absence | Copies the blank template to `~/.claude/daikenja/glossary.md` if and only if no file exists, and never inspects content. Same rule as `writing-style.md`, but the file is always local: it is not a `daikenja.yaml` pointer and has no Drive form. |
| `glossary.md` -- content | the user by hand, and `review` | `review` appends a term the user defined when it asked, and rewrites an `unverified` line the user confirmed. A gloss inferred from a source is never written. `summary` searches the file and never writes it. |
| The project's ledger -- `DECISIONS.md` at each registered repository's root and `.daikenja/open.md` in the home repository | `project-log`, and only `project-log` | `meeting-review` and `project-sources` write through `project-log`. Every other skill reads. The Sources section of `open.md` is ledger content like any other. `project-log` writes the files and never commits them: the user commits them with the work they belong to. |
| The project card -- `.daikenja/project.md` in the home repository, per [`project-card.md`](project-card.md) § Location | `setup-project` creates it; the user writes its content by hand | Created from the template only on user approval and only when no file exists at the derived path; an existing card is never inspected or overwritten by any skill. The one exception is the migration from the old ledger, which moves a card found beside the old ledger to this path unchanged, and never over a card already there ([`ledger-migration.md`](ledger-migration.md)). Every skill that matches content against a project reads it. No skill writes content into it -- there is no learned or derived card, and a read skill that finds a malformed line reports it and moves on. |
| The documents a source points at -- the tracked wiki page, epic, thread or file itself | nobody | Not a Daikenja write surface. See below. |

**The table names the local defaults, and who may write does not change with
where the prose lives.** When `personas` or `writing_style` points at a Drive
file, the same skill writes the same content to that file instead of to a local
one, through the replacement sequence in
[`config-drive.md`](config-drive.md) § Writing replaces the file. Two rules
follow from the fact that Daikenja can only see Drive files it created itself:

- **`setup-user` is the only skill that creates a Drive file or the `daikenja`
  folder**, and only when the user chooses Drive during setup and the connector
  is present. It creates the folder if it is not already there, writes the blank
  template into a new file inside it, and puts that file's name in the pointer.
  This is not a convention about tidiness. A file Daikenja did not create cannot
  be seen at all, so creating it is the only way one can exist to point at.
- **`remember-persona` does not create Drive files, and never redirects a
  write.** Its scaffold-on-absence rule covers the local default path only. If
  `personas` is a Drive pointer that does not resolve, it writes nothing, says
  so, and keeps the entry in the conversation. Falling back to the local
  default would split the user's notes across two stores without telling them,
  which is worse than not writing. The same rule holds one level down: if
  `personas` names a **local** path the user chose and that specific file does
  not resolve, `remember-persona` still writes nothing and keeps the entry in
  the conversation, rather than falling back to the default local path instead
  -- per [`config-resolution.md`](config-resolution.md#failure-behavior). Only
  the default path scaffolds; a path the user named is never silently swapped
  for a different one. `learn-voice` follows the same rule for
  `writing-style.md`: an unresolvable `writing_style` path stops the write and
  shows the derived file instead of saving it elsewhere.

**The single-writer rule governs the ledger, not `daikenja.yaml`.** This
distinction matters: `project-catchup`'s job is to report a delta and move the
checkpoint, so it must be able to write that one key. It still never touches
ledger content.

**A tracked document itself is outside every skill's write scope.** Writes
*about* a source -- where it is, what its system last reported, when it was
read -- land in the ledger's Sources section and are ledger content, owned by
`project-log` like everything else there; `project-sources` proposes a
refresh and writes it through `project-log`, exactly as `meeting-review` does
entries. Writes *to* the document a source points at -- editing the wiki page,
updating the tracked file -- are granted to no skill by this table, and there
is no config key that grants them. The only path is the offer
`project-log` § Step 8 already defines: when a written entry names another
document in the project, the skill offers the follow-up, and the edit happens
on the user's yes as its own change, never under the ledger write's approval.
Each such edit is approved where it is made; nothing standing licenses the
next one.

**`personas.md` has two writers doing two different acts, not one job split in
two.** `setup-user` owns *creation* as a standing rule -- existence is its only
test, and a file that is already there is left alone whatever is in it.
`remember-persona` owns every *content* write, and appending an entry is the
only way content reaches the file from Daikenja; because a content write needs
the file to exist, it also scaffolds the same template on absence rather than
stopping to wait for `setup-user`. Creation is now something both skills can
do, but the split that matters is unchanged: `setup-user` never writes
content, and `remember-persona` never inspects or overwrites content on an
existing file. That is the boundary the ledger's stricter single-writer rule
does not transfer here unchanged.

A learned entry is written without asking and reported afterwards, which is
deliberate: an append is additive and reversible, and the report names the file
and shows the exact entry so it can be edited or deleted. That licence covers
new people only. Prose the user wrote by hand is never rewritten silently.

**The licence also stops at the file's own subject: real colleagues.** Where the
description came in with material the user pasted -- a draft, a thread, an
example -- the person may be invented, and nothing in a pasted block has to say
so. `remember-persona` therefore offers those entries and writes them on a yes,
per its Step 1 § Where the description came from. That test lives there and
nowhere else: a skill that routes a description to it reports the outcome and
never re-decides it. **The question never gates the caller** -- a review or a
draft finishes and carries the offer back as one line, the same one line a
silent write would have cost it.

**`writing-style.md` splits the same way, and its content writer backs up
every time.** `setup-user` owns creation on the same existence-only test, and
`learn-voice` owns every content write. The two prose files differ only in what
buys the write: an appended persona is additive, so it is silent and reported
afterwards, while a derived writing style replaces the whole file and is
therefore preceded by a dated backup of the previous content, named in the
report together with any section the new file no longer carries. Neither skill
may write the other's file, and `setup-user`'s never-inspect rule is unchanged
-- `learn-voice` reads the file under its own contract, to back it up and to
say what changed.

`setup-user` writes a fresh configuration by asking the user. It does not
import or convert anything from another tool or from any pre-plugin layout.

**It does apply Daikenja's own documented upgrade steps**, and it is the only
skill that does. When the recorded `daikenja_version` is behind the installed
one, its upgrade branch reads [`upgrading.md`](upgrading.md), proposes the exact
edits for the versions in between, and writes them on approval -- the same
propose-then-approve shape as everything else it does. That is a different act
from importing a foreign layout, which it still refuses. See
[Version marker and upgrades](config-versioning.md#version-marker-and-upgrades).

**`setup-project` may propose ledger content but never writes it.** Its optional
seeding step derives candidate decisions and open items from sources the user
names, and hands them to `project-log`, which shows the exact lines and waits.
That keeps the single-writer rule for the ledger intact while letting a project
start with the history it already has.
