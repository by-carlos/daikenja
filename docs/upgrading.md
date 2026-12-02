# Upgrading

What to do when a Daikenja release changes something that already exists on your
machine -- your `~/.claude/daikenja/daikenja.yaml`, your ledgers, or the commands
you type.

**This is not the changelog.** [`../CHANGELOG.md`](../CHANGELOG.md) records
*what changed*; this file records *what you have to do about it*. Most releases
appear in the changelog and not here, because most releases change nothing you
already have. Two files holding the same fact drift; two files holding different
facts do not.

## How to use it

Run `/daikenja:setup-user`. It reads the `daikenja_version` recorded in your
configuration, finds the sections below that are later than it, proposes the
exact edits, and writes them once you approve. Nothing here is applied to your
files without you seeing it first.

You can also just read down the page. Sections are **newest first**, so applying
several versions in sequence is reading from your recorded version upwards.
Everything here is written to be done by hand if you would rather.

## How this file is kept

- **One file, newest-version-first sections.** Not a folder of per-version
  files: applying three versions is one read and a scroll, and nothing has to
  enumerate or sort filenames to work out what applies.
- **Only versions that require user action get a section.** A release that
  changes nothing on your disk adds nothing here.
- **The note is written by the change, not by the release.** A pull request that
  changes the `daikenja.yaml` schema, the ledger grammar or location, a skill
  name, or any path the plugin reads adds its section under `## [Unreleased]` in
  the same commit, exactly as it adds its changelog entry. The release then only
  promotes that heading to a dated version. See
  [`../CONTRIBUTING.md`](../CONTRIBUTING.md).
- **Every section states the same five things, in this order:** what changed on
  disk, what happens if you do nothing, the exact edit as before-and-after,
  whether `setup-user` can make it for you, and whether it is reversible.
- The bracketed headings mirror `CHANGELOG.md`'s shape so the two can be
  promoted by the same release step and checked against each other. They are not
  links.

## [Unreleased]

### `meeting-review` runs only when typed, and Tensei offers it

Affects you if you used "what came out of this call?" to start `meeting-review`,
or have Tensei installed.

- **What changed on disk:** nothing yet. `meeting-review` is no longer startable
  by plain words, and the shipped Tensei no longer routes a pasted meeting
  transcript to it: it offers `/daikenja:meeting-review` once instead. Your
  installed `~/.claude/daikenja/tensei.md` is a copy and does not change by
  itself.
- **If you do nothing:** pasting a transcript no longer starts the skill, and
  your installed Tensei keeps telling Claude to route a transcript to a skill
  it can no longer start, so Claude may try and fail or improvise the review.
  Nothing breaks.
- **The edit:**

  ```
  before:  a pasted meeting transcript is routed to meeting-review
  after:   a pasted meeting transcript gets one line offering /daikenja:meeting-review
  ```

  Type `/daikenja:meeting-review` to run it. For Tensei, run
  `/daikenja:tensei`, which shows the change and asks once before updating.
- **Can `setup-user` make it for you?** No. Tensei is updated by
  `/daikenja:tensei`; a copy you edited by hand is never overwritten without
  asking.
- **Reversible?** Yes. The previous Tensei copy is backed up under
  `~/.claude/backups/tensei-<UTC timestamp>/` before it is replaced.

## [0.14.0] - 2026-11-13

### `personas.md` and persona-derived output carry a private marker

Affects you if you keep a `personas.md` file or have Tensei installed.

- **What changed on disk:** nothing yet. The shipped `personas.md` template now
  starts with the line `<!-- daikenja:private -->`, and the shipped Tensei
  keeps anything derived from persona notes in the session's scratch folder,
  with the same first line.
- **If you do nothing:** the next time `remember-persona` writes to your
  `personas.md`, it adds the marker as line 1 in the same write and tells you.
  Until then the file has no marker, so a git hook that looks for the line
  cannot recognise it. Your installed Tensei keeps its old wording until you
  update it.
- **The edit:**

  ```
  before:  # Personas
  after:   <!-- daikenja:private -->
           # Personas
  ```

  For Tensei, run `/daikenja:tensei`, which shows the change and asks once
  before updating.
- **Can `setup-user` make it for you?** No. `setup-user` never edits an
  existing `personas.md`. Add the line by hand, or let `remember-persona` add it
  on its next write. Tensei is updated by `/daikenja:tensei`.
- **Reversible?** Yes. Delete the line; `remember-persona` adds it back on its
  next write.

## [0.13.2] - 2026-11-13

### `writing-style.md` can switch on a stance check

Affects you only if you want `compose` and `preflight` to check each message's stance against
what you own, or if your `writing-style.md` already has lines about stance
(for example a note on writing in a senior register).

- **What changed on disk:** nothing. Daikenja now reads two new things in
  `writing-style.md`: a line reading exactly `stance-check: on`, and a
  `## Role and stance` section of two lines. Together they turn on the stance
  check in `compose` and `preflight`. Separately, stance lines anywhere in the file are now ranked
  below the rule that keeps your stance: they never change a message.
- **If you do nothing:** the check stays off, `compose` writes exactly as
  before and `preflight` reports exactly as before. An existing stance line does not turn the check on by itself.
- **The edit:**

  ```
  before:  ## Tone
           I write as the team lead: I state decisions, I do not ask for them.
  after:   stance-check: on

           ## Tone

           ## Role and stance
           - What I own or decide: the team's sprint scope and on-call rota.
           - What is usually the reader's to decide: budget and hiring.
  ```

  Moving a stance line into the two role lines is optional; it is what lets
  the check use it.
- **Can `setup-user` make it for you?** Not as an upgrade edit: nothing has
  to change, so the upgrade proposal only reports this note and declining the
  check never holds the upgrade back. The opt-in is a separate question in
  the same run of `/daikenja:setup-user`: on a yes, it appends the switch and
  the section with your two lines to a local `writing-style.md`. It does not
  move or delete your existing stance lines; do that by hand. For a Google
  Drive file it shows the lines to paste.
- **Reversible?** Yes. Delete the switch line to turn the check off; the
  section on its own does nothing.

## [0.13.1] - 2026-11-04

### Your ledger's config moves to `DECISIONS.md`, `open.md` and commit SHAs

Affects you if `daikenja.yaml` has a project with a `ledger:` key, a project
with `paths: []` or no paths at all, or a `last_checkpoint` value.

- **What changed on disk:** nothing yet. Daikenja now reads a project's ledger
  as `DECISIONS.md` at the root of each registered repository and
  `.daikenja/open.md` in the home repository, the first entry of `paths`. Three
  things in `daikenja.yaml` stop meaning what they did: the `ledger:` key is no
  longer read, a project with no paths is no longer supported, and
  `last_checkpoint` becomes a map from each repository path to a commit SHA
  instead of a UTC timestamp.
- **If you do nothing:** a leftover `ledger:` key is ignored, with one notice
  line. A project with no paths, and a project whose old ledger still sits at
  `.daikenja/ledger.md` with no `open.md` beside it, are reported as needing
  migration and not read. A timestamp `last_checkpoint` makes the next catchup
  a first run, and it says so.
- **The edit:**

  ```
  before:  projects:
             atlas:
               path: C:/GitHub/atlas
               ledger: .daikenja/ledger.md
               last_checkpoint: 2026-08-14T09:12Z
  after:   projects:
             atlas:
               path: C:/GitHub/atlas
               last_checkpoint:
                 C:/GitHub/atlas: <commit SHA>
  ```

  A project registered with `paths: []` gains a `path:` to the git repository
  its ledger moves into.
- **Can `setup-user` make it for you?** Yes, through `/daikenja:setup-project`,
  which it hands each project to, and not as a standalone edit. The
  three config removals -- the `ledger:` key, `paths: []`, and a timestamp
  `last_checkpoint` -- happen inside the ledger migration, in the same approval
  as moving the old ledger's content into `DECISIONS.md` and `open.md`, so the
  config never points at files that do not exist yet. Removing them by hand
  before migrating leaves the old ledger unread.
- **Reversible?** Yes. The config edit is shown before it is
  written, and the old ledger is kept as a dated backup beside it.

### Your old ledger migrates to `DECISIONS.md` and `open.md`

The ledger-migration part of the section above. Affects you if any project
keeps its ledger in the old single file -- `.daikenja/ledger.md`, or wherever
its `ledger:` key points -- or has no folder (`paths: []`).

- **What changed on disk:** nothing until you approve. `/daikenja:setup-project`
  migrates one project at a time: decisions still in force become entries in
  `DECISIONS.md` at the repository root, open items, context links and sources
  move to `.daikenja/open.md`, and superseded decisions, resolved items and the
  Changelog are dropped. The old ledger is renamed to
  `ledger.<YYYY-MM-DD>.bak.md` beside itself, and a card kept beside it moves
  to `.daikenja/project.md`. A project with no folder needs a git repository:
  you choose the folder, and by default it is a new one with `git init`.
  The procedure is [`ledger-migration.md`](ledger-migration.md).
- **If you do nothing:** every skill reports the project as needing migration
  and does not read its ledger. The Slack bot posts its one
  project-data-unreadable line for it instead of a verdict.
- **The edit:**

  ```
  before:  C:/GitHub/atlas/.daikenja/ledger.md
           C:/GitHub/atlas/.daikenja/project.md
  after:   C:/GitHub/atlas/DECISIONS.md
           C:/GitHub/atlas/.daikenja/open.md
           C:/GitHub/atlas/.daikenja/project.md
           C:/GitHub/atlas/.daikenja/ledger.2026-11-03.bak.md
  ```

  plus the `daikenja.yaml` edit in the section above, in the same approval.
- **Can `setup-user` make it for you?** It hands off. Its upgrade branch lists
  each project that needs migration with the command for it,
  `/daikenja:setup-project <key>`; that skill shows the whole migration and
  writes nothing until you approve it. Nothing is committed: commit the new
  files and the rename yourself.
- **Reversible?** Yes. The backup is the old ledger byte for byte; restore it
  under its old name, delete the two new files and put the config entry back.

**If you run the Slack bot**, update in this order, so it never reads a layout
it does not know:

1. Update the plugin.
2. Run `/daikenja:setup-user`, then migrate each project it lists.
3. Pull the bot's checkout.
4. Restart the bot.
5. Run `python -m daikenja_bot --check` from `bot/`; it names any project still
   unreadable.

### Tensei gained a design review and a second installed file

Only affects you if you installed Tensei with `/daikenja:tensei`.

- **What changed on disk:** nothing yet. The shipped `templates/tensei.md`
  gained a rule in *Recommending a design* that reads
  `~/.claude/daikenja/plan-review-lenses.md`, and the plugin now ships that
  file as `templates/plan-review-lenses.md`. Neither reaches your machine by
  itself.
- **If you do nothing:** your sessions keep the older text and run no design
  review. If you update `tensei.md` by hand without the lens file, a durable
  design recommendation says the lens file is missing and goes out
  unreviewed. Nothing breaks.
- **The edit:**

  ```
  before:  ~/.claude/daikenja/tensei.md            (no lens review)
  after:   ~/.claude/daikenja/tensei.md            matching the shipped template
           ~/.claude/daikenja/plan-review-lenses.md  matching the shipped template
  ```

- **Can `setup-user` make it for you?** No. Run `/daikenja:tensei`: it shows
  what changed, asks once, and writes both files. A `tensei.md` you edited by
  hand is never overwritten without asking; the lens file is still added,
  but it does nothing until your copy has the new paragraph in *Recommending
  a design*: copy it in from the shipped template, or take the overwrite
  option.
- **Reversible?** Yes. Replaced copies are backed up under
  `~/.claude/backups/tensei-<UTC timestamp>/`, and uninstalling removes both
  files.

### Tensei names a recorded decision in words, not by ID

Only affects you if you installed Tensei with `/daikenja:tensei`.

- **What changed on disk:** nothing yet. The shipped `templates/tensei.md`
  no longer gives "D-003 chose the other path" as its example of naming a
  recorded decision, because decisions in `DECISIONS.md` have no IDs. Your
  installed `~/.claude/daikenja/tensei.md` is a copy and does not change by
  itself.
- **If you do nothing:** your sessions keep the older example. Nothing
  breaks; Claude may cite a decision by an ID your ledger does not have.
- **The edit:**

  ```
  before:  ("D-003 chose the other path")
  after:   ("the ledger says schema changes are frozen until the rollout completes")
  ```

- **Can `setup-user` make it for you?** No. Run `/daikenja:tensei`: it shows
  what changed and asks once whether to adopt it. A copy you edited by hand
  is never overwritten without asking.
- **Reversible?** Yes. The previous copy is backed up under
  `~/.claude/backups/tensei-<UTC timestamp>/` before it is replaced.

### Tensei gained a way-of-working section

Only affects you if you installed Tensei with `/daikenja:tensei`.

- **What changed on disk:** nothing yet. The shipped `templates/tensei.md`
  gained two sections -- *Recommending a design* and *Working practice* --
  and three rules in *The discipline*. Your installed
  `~/.claude/daikenja/tensei.md` is a copy and does not change by itself.
- **If you do nothing:** your sessions keep the older text. Nothing breaks.
- **The edit:**

  ```
  before:  ~/.claude/daikenja/tensei.md without "## Recommending a design"
  after:   ~/.claude/daikenja/tensei.md matching the shipped template
  ```

- **Can `setup-user` make it for you?** No. Run `/daikenja:tensei`: it shows
  what changed and asks once whether to adopt it. A copy you edited by hand
  is never overwritten without asking.
- **Reversible?** Yes. The previous copy is backed up under
  `~/.claude/backups/tensei-<UTC timestamp>/` before it is replaced.

## [0.11.2] - 2026-09-25

### The digest moved out of Daikenja

Only affects you if you used the digest added in 0.10.0: the
`/daikenja:digest` skill, or `python -m daikenja_bot --digest` (with or
without `--dry-run`). Nothing else changes.

If you do nothing, the skill is simply absent after the update, and a
scheduled job that still runs `--digest` exits with an argument error instead
of posting. Remove that job, or replace it with the `daikenja-digest-bot`
plugin from [`by-carlos/claude-shared`](https://github.com/by-carlos/claude-shared),
which collects from Slack itself and takes no item list:

```
before:  python -m daikenja_bot --digest items.json
after:   (removed -- use daikenja-digest-bot instead)
```

`setup-user` cannot make this edit: the job lives in your scheduler, not in a
file Daikenja reads. Reversible by pinning Daikenja to 0.11.1.

## [0.11.1] - 2026-09-23

### The Slack bot's default model moved from `claude-opus-5` to `claude-opus-5-5`

Only affects you if you run `bot/` with `claude.model` unset (or set to
`claude-opus-5` yourself) in `bot.yaml`. Anthropic's Opus 5 line moved on to
5.5, and `claude-opus-5` had been resolving to the retired Opus 5.0 rather
than tracking the current release, so an unset `claude.model` was silently
running on last generation's model. Nothing to do if that suits you -- the
new default picks up on the next restart. To pin the old model instead, set
`claude.model` to `claude-opus-5` explicitly.

## [0.10.0] - 2026-09-21

### The Slack bot can now be triggered by a reaction, not just a mention

Only affects you if you run `bot/` and want to use the new reaction trigger.
Nothing changes and there is nothing to do if you leave `slack.reaction_trigger`
unset.

To turn it on: create a custom emoji in your workspace (**Settings &
administration → Customize workspace → Emoji**), add `reactions:read` to the
bot token scopes and `reaction_added` to the event subscriptions at
[api.slack.com/apps](https://api.slack.com/apps), **reinstall the app** under
**Install App**, then set `slack.reaction_trigger` to the emoji's name (no
colons) in `bot.yaml`. An allowed person reacting with it on any message then
runs `summary` + `judgement` together and posts one combined reply in that
message's thread.

### The Slack bot needs four more Slack scopes to answer in a DM

Only affects you if you run `bot/` and want to use it in a direct message or a
group DM. In a channel nothing changes and there is nothing to do.

`channels:history` and `groups:history` cover channels only. Without the DM
scopes the bot receives the mention, then answers `conversations_replies
failed: missing_scope`, because it can see the mention but not the thread
around it. At [api.slack.com/apps](https://api.slack.com/apps), under **OAuth &
Permissions**, add to the bot token scopes:

```
im:history      mpim:history      im:read      mpim:read
```

Then **reinstall the app** under **Install App** -- a scope added to an
installed app does nothing until you do. The bot token does not change. In a
group DM there is no `/invite`: mention the bot and Slack offers to add it to
the conversation.

### The Slack bot now picks its own model, instead of your account's default

Only affects you if you run `bot/`. The bot now starts its headless session
with `--model claude-opus-5 --effort low`, where before it passed neither and
got whatever your account's interactive default was. Nothing to do if that
suits you: an existing `bot.yaml` with no `model:` line picks this up on the
next restart. The largest model at the lowest effort is deliberate -- the
deliverable is a few lines in a fixed format, which is not hard reasoning, but
mid-size runs were ignoring the fixed format's instructions and posting a
question into Slack instead of an answer.

To keep following your account's default instead, add an empty value to the
`claude:` block of your `bot.yaml` -- an absent key now means "the bot's
default", so removing the line is not how you unpin it:

```yaml
claude:
  model:
  effort:
```

`claude.effort` takes `low`, `medium`, `high`, `xhigh` or `max` and is separate
from the model name. A level appended to the model (`claude-opus-5-low`)
is not a model, and `python -m daikenja_bot --check` now refuses it rather than
letting it fail at the first mention.

### A project card can sit beside each ledger

Daikenja now reads an optional `project.md` next to `.daikenja/ledger.md` (or
`<name>.project.md` next to a ledger with another file name, such as a
pathless project's `~/.claude/daikenja/ledgers/q4-planning.md`). Nothing to do
before upgrading: no existing file is read differently, `daikenja.yaml` gains
no key, and a project without a card behaves exactly as before. To add one,
run `/daikenja:setup-project` in the project -- it offers the card and writes
it on your yes -- or copy `templates/project.md` from the plugin into place by
hand. If you already keep a file of your own at that path, it will be read as
a card and reported as malformed; rename it or fill in the three sections.

### `learn-voice` saves its "what to watch" report to a dated file

Each `/daikenja:learn-voice` run now also writes
`writing-style.watch.<date>.md` next to `writing-style.md` (in
`~/.claude/daikenja/` when the style file is on Drive), and the next run
compares against the most recent one. Nothing to do before upgrading. A watch
report you copied out of an earlier conversation, or a `## Habits to watch`
section sitting in a `writing-style.<date>.bak.md`, is not read -- the first run
after upgrading marks every line new. The file is not a style file: leave it out
of `profile.writing_style`. The plugin never removes old watch files.

## [0.9.0] - 2026-09-09

### Eight skills answer only to their slash command

`compose`, `preflight`, `project-catchup`, `project-summary`,
`project-decisions`, `project-gaps`, `project-sources` and `self-review` no
longer fire on a phrase such as "tone this down", "is this ready to go" or
"catch me up". Type the command instead: `/daikenja:compose`,
`/daikenja:preflight`, `/daikenja:project-catchup`, `/daikenja:project-summary`,
`/daikenja:project-decisions`, `/daikenja:project-gaps`,
`/daikenja:project-sources`, `/daikenja:self-review`. Nothing on disk changes
and nothing to do before upgrading.

## [0.8.0] - 2026-09-08

### `learn-voice` replaces `writing-style.md` after a backup, without asking

If you have edited `writing-style.md` by hand, the next `/daikenja:learn-voice`
run no longer shows a diff or asks which sections to keep. It copies the current
file to `writing-style.<date>.bak.md` beside it (in `~/.claude/daikenja/` also
when the file itself is on Drive), then writes the derived file over the
original, and its report names every section the old file had that the new one
does not. Nothing to do before upgrading. After a run, copy back from the
backup any hand-written section you still want, and delete backups you no
longer need; the plugin never removes them.

## [0.6.0] - 2026-08-25

### `project-list` no longer answers a natural-language ask

**What changed.** `/daikenja:project-list` used to fire on its own when you
asked something shaped like "which project am I in" or "check my Daikenja
setup". It now only runs when you type the command, same as `setup-user`,
`setup-project` and `learn-voice` already do.

**What happens if you do nothing.** The command itself is unchanged --
`/daikenja:project-list` and `/daikenja:project-list <key>` work exactly as
before. You only lose the auto-trigger: a natural-language ask that used to
reach it now needs the explicit command.

**Reversible?** Not by you -- this is a skill-frontmatter setting, not
something recorded in your configuration.

### Your ledger can now track the documents it is built from

**What changed on disk.** Nothing, until you record a source. The ledger
gained an optional fifth section, `## Sources`, sitting between
`## Context links` and `## Changelog` -- a registry of the documents a project
is tracked from, each with an `S-nnn` ID and up to four fields: the
last-modified value the document's own system reports (`modified:`), the date
you last read it (`read:`), what it covers (`covers:`), and what it
deliberately does not answer (`does not answer:`). A new read skill,
`/daikenja:project-sources`, compares each stored `modified:` against what the
system reports now and tells you which sources moved -- so a staleness check
across twenty documents is one comparison per source, with re-reads only for
what actually changed. The entry grammar for Decisions and Open items is
untouched: a source's fields ride on indented continuation lines, which every
version already skips.

**What happens if you do nothing.** Nothing breaks and nothing is lost. A
ledger without the `## Sources` heading is complete as it stands, every skill
reads it exactly as before, and no notice nags about the missing section. You
only miss the new behaviour: `project-sources` has nothing to check, and
finding out what moved stays a re-read of everything.

**The exact edit.** None by hand. Ask `/daikenja:project-log` to track a
document ("track the standards page as a source") and it adds the heading
together with the first source, in one approved write:

```markdown
<!-- before: the four sections you have today -->
## Context links

- Standards page -- https://example.com/wiki/standards

## Changelog

<!-- after: the heading plus the first source, added by project-log -->
## Context links

- Standards page -- https://example.com/wiki/standards

## Sources

- S-001 -- Standards page -- https://example.com/wiki/standards
  modified: 2026-08-10T09:12Z
  read: 2026-08-11
  covers: the mandatory controls and which services they bind.
  does not answer: rollout timing; the page scopes controls, not schedules.

## Changelog
```

Your context links stay where they are -- a source does not replace a link,
and the same target may appear in both.

**Can `setup-user` do it for you?** No, and deliberately. Which documents a
project is tracked from, what each covers and what it does not answer are
judgements about your work, not a migration -- there is no old shape to
convert. `/daikenja:project-log` records sources; `/daikenja:project-sources`
checks them.

**Reversible?** Yes. Delete the section (or ask `project-log` to delete each
source, which keeps the Changelog complete) and the ledger is the
four-section file you had. A ledger carrying sources is also readable by an
older Daikenja: the head lines sit in a section its skills never look for,
and the field lines are continuation lines it already ignores.

### Your ledger can now record blocks, contradictions and imposed decisions

**What changed on disk.** Nothing. The entry grammar is untouched -- same
fields, same separator, same two tails -- and every line in every ledger you
have means exactly what it meant before. What grew is the set of **body
markers**: literal sentences that may open a body, joining the
`Supersedes D-nnn.` and `Approximate date.` markers you already had.

| New marker | Written on | Says |
|---|---|---|
| `Blocked by <id>.` | the entry that cannot move | it is waiting on the named entry |
| `Contradicts <id>.` | the newer of the two entries | both are on record and cannot both stand |
| `Imposed.` | a decision | it was made outside your group and is binding on you |

**What happens if you do nothing.** Nothing breaks and nothing is lost. Your
ledger keeps reading exactly as it does today, and every skill keeps behaving
the same way against it. You only miss the new reporting: `project-decisions`
showing what contradicts or blocks a decision and whether it was imposed, and
`project-gaps` naming what is blocking an item it already reports.

**The exact edit.** Optional, and only where you have already written a
relationship as prose. Move it to the front of the body as a marker, on the
entry that is *constrained* -- never on both entries:

```markdown
<!-- before: prose nothing can read -->
- [ ] 2026-08-19 -- O-008 -- @sam -- Can't start this until the exemption criteria land, see O-004.

<!-- after -->
- [ ] 2026-08-19 -- O-008 -- @sam -- Blocked by O-004. Start the shared ingress migration.
```

For a decision another team handed you and you cannot reopen, add `Imposed.`
and say who imposed it:

```markdown
<!-- before -->
- 2026-08-20 -- D-010 -- @unassigned -- Every service writes to the shared audit log. The architecture board published this.

<!-- after -->
- 2026-08-20 -- D-010 -- @unassigned -- Imposed. Published by the programme's architecture board. Every service writes to the shared audit log.
```

Where an entry needs several markers they run in one fixed order --
`Supersedes D-nnn.`, `Imposed.`, the relationship markers, `Approximate
date.`, then the body. `@unassigned` on an imposed decision is normal and is
still not reported as a gap.

**Can `setup-user` do it for you?** No, and deliberately. Which of your entries
block or contradict each other is a judgement about your own work, and
Daikenja's no-invention rule means nothing may write a relationship you did not
state. Ask `/daikenja:project-log` to add a marker to an entry by ID, or edit
the line by hand -- it is a markdown file.

**Reversible?** Yes, completely. Delete the marker sentence and the entry is
what it was. A ledger with markers is also readable by an older Daikenja, which
treats them as ordinary body text and shows them.

### A persona entry can now record the handles someone goes by

**What changed on disk.** Nothing, until you write one. A persona section in
`personas.md` gained an optional field, **`Known as`** -- their full name and
anything else that means the same person: another handle, a chat ID, an email
address. `project-log` reads it to tell a genuinely new ledger handle apart
from a second spelling of someone you already have, and `meeting-review` reads
it to attribute a transcript's action items to the handle you already use
instead of minting a fresh one from however the speaker label was spelled.

**What happens if you do nothing.** Nothing breaks. Every persona section you
have stays exactly as valid as it is today, and both skills keep working --
`project-log`'s check narrows to comparing a new handle against the ledger
alone, and `meeting-review` keeps deriving a handle from the speaker label,
which stays the common case. You only miss the cross-check: a colleague
spelled two ways -- `@priya` in one ledger entry, `@priya.nair` in a meeting
transcript -- reads as two people instead of one.

**The exact edit.** Optional, on any persona section, existing or new:

```markdown
<!-- before -->
## Priya Nair

**Who they are.** ...

<!-- after -->
## Priya Nair

**Known as.** Priya Nair, @priya.nair, priya@example.com

**Who they are.** ...
```

**Can `setup-user` do it for you?** No, and deliberately. `personas.md` is
your own notes on real colleagues; `setup-user` never writes persona content.
`/daikenja:remember-persona` adds the field for you, and only from an
identifier you actually stated.

**Reversible?** Yes. Delete the line and the persona section is what it was --
neither skill requires it, and its absence just narrows what each one can
resolve.

### A project can now span several directories, or none

**What changed on disk.** Nothing, unless you want it to. A `projects:` entry
gains an optional `paths:` key holding a list of directories. The `path:` key
you already have is the single-value form of exactly that, so **no file already
on your disk needs editing and none of them resolve any differently.** This
section exists because the schema grew, not because something you have has
stopped working.

**What happens if you do nothing.** Every project keeps resolving from its one
directory, exactly as before. What you do not get is the two shapes the list
allows: one project spanning several repositories, and a project with no
repository at all.

**The exact edit.** Only if you want one of those two shapes. To make one
project out of several directories, replace its `path:` with a `paths:` list.
**The first path in the list is the project root, and a relative `ledger:`
resolves against it** -- put the repository you already keep the ledger in at
the top, or the ledger you have stops being the one that gets read:

```yaml
# before
projects:
  platform-programme:
    path: C:/GitHub/platform-api

# after
projects:
  platform-programme:
    paths:
      - C:/GitHub/platform-api      # still the root: the ledger stays here
      - C:/GitHub/platform-web
      - C:/GitHub/platform-infra
```

To register work that has no directory -- a programme living in a wiki, a
tracker and a chat space -- give it an empty list. It is then reachable by
name, from anywhere. Pair it with an **absolute** `ledger:`, per the section
below: with no directory there is nothing for a relative one to be relative
to, and the two keys together are what make such a project work.

```yaml
# after
projects:
  q4-planning:
    paths: []
    ledger: C:/Users/you/.claude/daikenja/ledgers/q4-planning.md
```

**Can `setup-user` do it?** No, and it will not offer. Which of your projects
belong together is a judgement about your work, not a migration, and there is
no old shape for it to convert. `/daikenja:setup-project` is what makes these
edits: run it in the second directory of a project and it asks whether that is
a new project or another root of one you already track.
`/daikenja:project-list` shows you what is registered today.

**Reversible?** Yes, completely. A one-element `paths:` list and a `path:`
scalar mean the same thing, so collapsing a list back to a scalar restores the
file you had. The only irreversible act is reordering a `paths:` list, which
moves the project root and therefore repoints a relative `ledger:` at a
different file -- that is why `setup-project` appends and never reorders.

### A project's `ledger:` key now also accepts an absolute path

**What changed on disk.** Nothing in any file you already have. A project's
`ledger:` key in `daikenja.yaml` (under `projects: <key>:`) used to be
understood only as a path relative to that project's own directory. It now also
accepts an absolute path, resolving to that location verbatim -- useful for a
project with no repository of its own, where the recommended convention is
pointing it at `~/.claude/daikenja/ledgers/<project-key>.md`. See
`docs/config-resolution.md` § Resolving `ledger`.

**What happens if you do nothing.** Nothing changes. Every `ledger:` value
you already have is a relative path, which resolves exactly as it always has
-- relative to the project root, with `.daikenja/ledger.md` as the default
when the key is absent. This addition is purely a widening of what
the key accepts, not a change to what any existing value means.

**The exact edit.** Optional, and only if you want a project's ledger to live
outside its own directory:

```yaml
# before
projects:
  vendor-onboarding-programme:
    path: C:/Users/you/daikenja-projects/vendor-onboarding-programme

# after
projects:
  vendor-onboarding-programme:
    path: C:/Users/you/daikenja-projects/vendor-onboarding-programme
    ledger: C:/Users/you/.claude/daikenja/ledgers/vendor-onboarding-programme.md
```

**Can `setup-user` do it?** No. `ledger:` is a per-project key, owned by
`/daikenja:setup-project`, which offers it when registering or re-running
against a project. `setup-user` never touches `projects:` entries.

**Reversible?** Yes, for the pointer. Delete the key, or point it back at a
relative path, and Daikenja looks in the default location again -- this only
changes where it looks, never the ledger's own format. It does not move the
file for you: if you already have content at the absolute location, moving it
back under the project (or updating the key to point at wherever you leave it)
is yours to do by hand.
### Ledger entries may carry an approximate date, and a Changelog line may be compacted

**What changed on disk.** Nothing, until you write one. Two things a ledger may
now contain were not valid before:

- An entry whose date is only approximately known opens its body with the
  literal `Approximate date.`, followed by where the approximation came from.
- A Changelog summary may compact a run of consecutive IDs taking the same verb
  into a dense range (`+D-004..D-007`), and may continue onto lines indented two
  spaces when it is too long to read on one.

Both are additive. **No ledger already on your disk becomes invalid**, no
existing line changes meaning, and nothing is rewritten.

**What happens if you do nothing.** Nothing at all. Your existing ledgers are
already valid and every skill reads them exactly as before. You will only meet
either form when you record a project that already has history -- normally
through `/daikenja:setup-project` -- and even then `project-log` shows you the
exact lines before writing them.

**The exact edit.** There is none to make. For reference, this is what the new
forms look like:

```markdown
- 2026-04-01 -- D-006 -- @souei -- Approximate date. The wiki page recording this carries no date; it was created in April 2026. Cap query fan-out at 32 shards.
```

```
- 2026-08-21T10:15Z -- project-log via setup-project -- +D-004..D-007, +O-003..O-005,
  +link "Architecture wiki"
```

**Can `setup-user` make it for you.** There is nothing for it to make. This
section exists so that a ledger written by 0.6.0 or later, opened on an older
install, has a name.

**Is it reversible.** Yes, and by hand. Expanding a range back into
comma-separated IDs, joining a continued summary onto one line, or deleting the
`Approximate date.` marker all leave a ledger every version reads. Only the
readability is lost.

**One consequence worth knowing before you seed a project.** Entries dated to
when they were actually decided are older than `stale_after_days` the moment
they land, so `/daikenja:project-gaps` reports the open ones as stale on its
very next run. That is the audit working, not a fault in the entries.

### Your configuration now records which version wrote it

**What changed on disk.** `daikenja.yaml` gains one top-level key,
`daikenja_version`, holding the version of Daikenja that last wrote the file.
Nothing else about the file changes, and no existing key moves or changes
meaning. A file written before this release simply does not have the key, which
is a legal state meaning "written before this key existed".

**What happens if you do nothing.** Every Daikenja skill that reads
`daikenja.yaml` adds one line to its output, every run:

```
daikenja.yaml predates version tracking; <installed version> is installed -- run /daikenja:setup-user.
```

Nothing stops working and nothing is blocked -- it is one extra line. It does
not go away on its own, and it is there so that the next release which *does*
change something on your disk has a way to reach you.

**The exact edit.** One key at the top of the file:

```yaml
# before
profile:
  name: Carlos
```

```yaml
# after
daikenja_version: <the version you have installed>

profile:
  name: Carlos
```

**Can `setup-user` do it?** Yes, and this is the whole of the upgrade. Run
`/daikenja:setup-user` once; it stamps the key and the notice stops.

**Reversible?** Yes. Delete the line. The key is optional and its absence is a
supported state -- you get the notice back, nothing else.

## [0.3.0] - 2026-08-17

### Five project skills were renamed

**What changed on disk.** Nothing, in any file you own. This is a rename of
commands, not of data. Five skills gained a `project-` prefix:

| Before | After |
|---|---|
| `/daikenja:log` | `/daikenja:project-log` |
| `/daikenja:summary` | `/daikenja:project-summary` |
| `/daikenja:catchup` | `/daikenja:project-catchup` |
| `/daikenja:decisions` | `/daikenja:project-decisions` |
| `/daikenja:gaps` | `/daikenja:project-gaps` |

Ledger Changelog lines written before 0.3.0 name their writer `log` rather than
`project-log`. Those lines are correct as they stand and are read correctly:
`docs/ledger-format.md` § Section: Changelog documents `log` as a
recognised writer name for exactly this reason.

**What happens if you do nothing.** The five old command names stop resolving --
Claude Code reports the command as not found. Your ledgers are unaffected: every
read skill accepts the old writer name, so no entry becomes unreadable and no
delta report loses anything.

**The exact edit.** Only in what you type, and in anything of your own that
names one of these commands -- notes, a project README, a saved prompt:

```
# before
/daikenja:catchup

# after
/daikenja:project-catchup
```

**Can `setup-user` do it?** No. There is nothing on disk to edit, so there is
nothing for it to propose. It reports the version gap and stamps
`daikenja_version`; the command names are yours to update where you use them.

**Reversible?** There is nothing to reverse -- no file changed. The old command
names are gone for good, so a ledger's old `log` lines are the only trace, and
they are supported indefinitely rather than migrated.
