# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.15.0] - 2026-12-08

**Codename:** Tensura 2

### Added

- **Two new skills, `review` and `summary`.** `/daikenja:review` checks outside
  material (document dumps, exported wikis, standards sets, pull requests,
  repositories) before you trust or import it, and saves ranked findings under
  `docs/reviews/`; it also starts from plain words, so six skills now do.
  `/daikenja:summary` writes a subject up in a fixed, skimmable format and runs
  only when typed. Both need the Tensei plugin and use your glossary, which
  until now no skill read or wrote.

### Removed

- **Tensei, the way of working, has moved to its own plugin.** The `tensei`
  skill, its installed template and review-lens file, the Tensei guide page and
  the check that kept the lens file in sync with plan-staged-rollout are gone
  from Daikenja, and `/daikenja:setup-user` no longer offers it. Tensei now
  ships as the `tensei` plugin in
  [by-carlos/tensei](https://github.com/by-carlos/tensei), which switches its
  rules on by itself. A copy installed with `/daikenja:tensei` keeps loading
  and never updates, so install the new plugin and remove the old copy; the
  steps are in `docs/upgrading.md`.

### Changed

- **`judgement` now starts only when you type `/daikenja:judgement`.** Nothing
  starts it on its own, and being startable by plain words kept its description
  in every session's skill listing. Its behaviour is unchanged, its description
  now says it runs only when typed, and the Slack bot's `@daikenja judgement`
  still works, because the bot already types the command. The Commands,
  Reviewing, Install and FAQ guide pages now say five skills start from plain
  words, not six.

- **`meeting-review` now starts only when you type `/daikenja:meeting-review`.**
  It ran once across two machines, and being startable by plain words kept its
  description in every session's skill listing, about 70 tokens a turn. A
  pasted meeting transcript is no longer routed to it: the Tensei plugin offers
  the command once, in one line. Its behaviour and its hand-off to `project-log`
  are unchanged, its description now says it runs only when typed, and
  `project-log` stays startable by plain words. The
  Commands, Reviewing, Install and FAQ guide pages now say six skills start
  from plain words, not seven.

## [0.14.0] - 2026-11-13

### Changed

- **Anything derived from persona notes stays in the scratch folder, marked
  private.** Tensei's working practice now says that a role-play review, a
  reply plan built around a person's predicted reaction, or a digest quoting
  either is written only to the session's scratch folder, never the working
  folder or a repository, and that its first line is
  `<!-- daikenja:private -->`. The "long output goes to a file" rule points at
  this exception. Every `preflight` reviewer brief now names a scratch-folder
  output path and requires the same first line, and `preflight` reads the
  findings back from those files.
- **`personas.md` starts with `<!-- daikenja:private -->`.** The shipped
  template carries it, so `setup-user` and `remember-persona` scaffold it.
  When `remember-persona` writes to a file whose first line is not the marker,
  it adds the marker in the same write and says so. A git hook that refuses
  files carrying the line can then keep persona notes out of a commit.

## [0.13.2] - 2026-11-13

### Added

- **`compose` takes an inline goal with a pasted draft.** Add a line
  `-- goal: <what the message is for>` after the draft and `compose` uses it
  instead of asking whether you are informing, requesting or announcing a
  decision. The free-text goal is read as one of the four types the `thread`
  intent block already uses (inform, request, state a decision, push back),
  and the message is written toward it. When the pasted draft would not
  achieve the goal, `Comment` flags it in the style of the substance checks
  and the draft is still written; the goal never adds content or moves the
  ask. With no goal line, behaviour is unchanged
  (`skills/compose/SKILL.md`, `docs/substance-checks.md`,
  `docs/guide/writing.md`) (#332).
- **`compose` can check a message's stance against your role, if you opt
  in.** A line `stance-check: on` and a `## Role and stance` section (what you
  own or decide, what is usually the reader's) in `writing-style.md` turn on a
  new Step 6c. It flags four mismatches in `Comment` with a suggested reframe:
  asking permission for something you own, deciding what is the reader's,
  apologising for a fault you do not hold, and complaining where an
  expectation fits. The stance is never rewritten. `setup-user` asks the
  opt-in question and appends the lines on a yes; `learn-voice` carries them
  across every rewrite. Off by default, and nothing changes without the
  switch (`skills/compose/SKILL.md`, `skills/setup-user/SKILL.md`,
  `skills/learn-voice/SKILL.md`, `templates/writing-style.md`,
  `docs/config-resolution.md`, `docs/config-writers.md`,
  `docs/guide/writing.md`) (#331).
- **`preflight` runs the same opt-in stance check.** With `stance-check: on`
  in `writing-style.md`, a new Step 3b checks the draft as given for the four
  cases and reports each match as a `Stance fit` line with a suggested
  reframe. It is never a wording fix, never a question in `Needs you`, never
  counted toward the verdict, and never shown to a reviewer; the revised
  draft keeps your stance. Without the switch, `preflight`'s output is
  unchanged (`skills/preflight/SKILL.md`, `docs/preflight-reference.md`,
  `docs/reviewer-personas.md`, `docs/guide/writing.md`; `setup-user`'s opt-in
  question and `learn-voice`'s note now name both skills) (#335).

### Changed

- **`compose` starts from plain words again, on a narrow trigger.** This
  supersedes the `compose` part of the earlier "Eight deliberate-command
  skills now run only on their slash command" entry; the other seven stay
  slash-only. With the skill hidden from the model, Claude could not run it
  when drafting a message it would post for the user, so every draft had to
  be retyped as `/daikenja:compose`. Both reasons for the earlier change still
  hold, and each has an answer. Token cost: the description is one sentence
  of 249 characters, against about 5.1K for the eight trigger blocks that
  were removed. Stray firing: the description names explicit triggers only
  -- "compose", "run compose on", "polish this message", or a request to
  draft a message Claude will post or send (Slack, email, a Jira comment).
  The skill body now states that `compose` never posts or sends anything:
  it returns the draft, and posting stays with the caller after the user's
  explicit yes (`skills/compose/SKILL.md`, `docs/guide/writing.md`,
  `docs/guide/commands.md`, `docs/guide/faq.md`, `docs/guide/install.md`) (#337).

- **The four stance cases live in one shared `docs/stance-check.md`.**
  `compose` Step 6c now points there instead of restating them, the same way
  both skills share `docs/substance-checks.md`; its behaviour is unchanged
  (`skills/compose/SKILL.md`, `docs/rewrite-rules.md`,
  `docs/config-resolution.md`) (#335).

- **Stance prose in `writing-style.md` may trigger a flag, never an edit.**
  `docs/rewrite-rules.md` now ranks the stance-kept rule above anything a
  user's writing style says about stance, in any section, and
  `docs/config-resolution.md` § Voice and writing style states the same
  ranking (#331).

## [0.13.1] - 2026-11-04

**Codename:** wow!

### Added

- **Tensei now carries a way of working, not only a conversational
  register.** Two new sections join it. *Recommending a design* lists every
  option weighed, ranked best-first, with each reason marked verified or
  assumed and the constraints named as fixed facts or settings. *Working
  practice* asks for an explicit yes before anything others can see, reads
  another repository's `CLAUDE.md` first, creates no worktree unasked, keeps
  repository facts out of memory, caps how much is read into the
  conversation, and hands reading and contract-filling to subagents. The
  discipline also gains three rules: long output goes to a file, revisions
  show only the changed paragraph, and a fix that has to be repeated is
  treated as a symptom.
- **Tensei reviews a durable design before recommending it.** When a design
  recommendation in plain conversation is a durable decision (architecture, a
  contract, an interface, a process), the planning plugin's plan-review
  lenses run on it first, without asking: Simplicity always, plus Architect,
  Security or Operator when their triggers fire. Each runs in a subagent
  that writes to a file, and one merged digest comes back. A clean pass is
  one line, a finding shows only when it changes the recommendation, and an
  unsound design gets a warning. The lens spec ships as
  `templates/plan-review-lenses.md`, a byte-identical copy of
  `by-carlos/plan-staged-rollout`'s `plan-review.md`, and `/daikenja:tensei`
  installs it next to `tensei.md` and removes it on uninstall (#306).
- **Copies of other repositories' files are checked for drift.**
  `tests/vendored.json` pins each byte-identical copy to its upstream commit
  and blob hash. `tests/check-vendored.py` fails CI when a copy no longer
  matches its pin, and a daily `vendored-drift` workflow fails when the
  upstream file has moved on; `--resync` re-copies and re-pins (#306).
- **`/daikenja:setup-user` offers `/daikenja:tensei` once**, at its hand-off,
  and only when Tensei is not installed. No other skill suggests it.
- **Rewrites no longer change wording that had nothing wrong with it.**
  `rewrite-rules.md` has a new rule: every span a rewrite changes needs a
  flagged problem behind it, and a span changed without one goes back to the
  source wording. `compose` keeps its deliberate clarity, tone, structure and
  voice edits. `preflight` changes only the spans its accepted wording findings
  point at. The idea is adapted from `devswha/patina` (MIT), restated in
  Daikenja's own words.
- **`preflight` now checks that a wording fix keeps the draft's claim.** A fix
  can use only words already in the draft and still say something different.
  Step 6 now names three shifts to check for, in either direction: a hedged
  claim made firm, a number that loses precision, and a cause turned into a
  correlation. A fix that shifts one is reworded to keep the source's claim,
  or dropped. Step 7 checks its own edits against the same three. The idea is
  adapted from `devswha/patina` (MIT), restated in Daikenja's own words.
- **Two format specs for the new ledger.** `docs/decisions-format.md` is a
  byte-identical copy of the `DECISIONS.md` format plan-staged-rollout uses,
  so both plugins read and write the same file. `docs/open-format.md` defines
  `.daikenja/open.md` -- open items, context links and sources -- and the
  format-version rule for both files. `templates/DECISIONS.md` and
  `templates/open.md` are the starting copies `project-log` scaffolds from.
- **The Slack bot says when it cannot read a project's ledger.** When a
  project still needs migration, or one of its files was written by a newer
  format, `judgement` and `thread` return a fixed marker instead of a verdict.
  The bot logs it and posts one fixed line -- that it could not read the
  project's ledger and has not answered -- rather than an answer built on
  nothing. `python -m daikenja_bot --check` gains a `projects:` line naming
  each project whose ledger is unreadable, and why. The bot still reads the
  files only, never git history, and gains no dependency.

### Changed

- **`project-log` takes a project name from any folder.**
  `/daikenja:project-log <key>` used to refuse a project that has
  repositories unless it ran from one of them. That refusal guarded which
  root a write landed in, and the ledger's fixed paths now settle that from
  the entry alone: `DECISIONS.md` at each repository's root, `open.md` in the
  home repository. The key is now used from any directory, the proposal heads
  each file with its absolute path, and an unknown key or a `paths: []` entry
  still stops as before. Which repository a decision belongs in is still
  asked when its paths do not say (`skills/project-log/SKILL.md`,
  `docs/project-log-reference.md`, `docs/config-resolution.md`,
  `tests/fixtures/project-resolution.md`, `docs/guide/`) (#320).
- **The reply-naming rule's heading no longer promises an ID.** In
  `docs/response-format.md`, "Entries are named topic-first, ID in
  parentheses" is now "Entries are named topic-first, location in
  parentheses", matching the rule's body, which has said since the ledger
  replacement that entries carry no IDs. The skills and docs that cite the
  heading follow it.
- **The Tensei guide page now describes all of Tensei.** The "without"
  example is a realistic long prose answer, with the right check buried in
  the middle and the downtime risk after the commands, instead of a tidy
  numbered plan. The "with" example shows the review a lasting design gets.
  The page adds what was missing: advice that starts from the project's
  ledger and routes work conversations to the matching skill, one question
  with its context, suggestions made once, and the smallest change that
  works. The README lists Tensei in "Is it for me?", and the install section
  now points to `/daikenja:setup-user` and the optional `/daikenja:tensei`.

- **The README is now a landing page, and the detail moved into a user
  guide.** The README says what Daikenja is, who it is for, how to install
  and try it, and where to read next. The detail lives in
  [`docs/guide/`](docs/guide/), one page per task: install, commands,
  writing, the ledger, reviewing, Tensei, your data, the Slack bot, an FAQ
  and why. The Tensei page opens with the same question answered without
  and with Tensei. Two diagrams show the read, draft, record loop and where
  files live. The data page now says plainly that what a skill reads is
  processed by Claude, and which writes do not wait for your yes
  (`remember-persona` for a new person, and `learn-voice`). The ledger
  skills are documented as working without `setup-project`, as they always
  have. The contracts in `docs/` did not move. CI now fails on a relative
  Markdown link that does not resolve.
- **Installing Tensei is now a single acknowledgement.** `/daikenja:tensei`
  shows five to eight plain lines on what the agent will do differently,
  built from the shipped file, then asks "Adopt this way of working?". The
  manifest it already wrote is the record of what was adopted and when, and
  it never leaves the machine.
- **A risk label now opens the response.** Tensei always asked for a SAFE /
  RISKY / DESTRUCTIVE label before an action was proposed. In testing, the
  longer text pushed that label below the command it covered, so the rule
  now says the label comes first, above the command.
- **Tensei no longer points at a file only its author has.** Its dialog
  recap rule cited a personal `git-workflow.md`; the shape is now written
  out in place.
- **The AI-tell check now says when each tell fires and when it does not.**
  It was a one-paragraph list of tell names. It is now a table of eight
  tells, each with a condition for firing and one for not firing, plus a list of
  normal work writing that is never a tell (formal register, plain work
  verbs, ordinary closings). A new tell, flat rhythm, catches runs of
  sentences with the same length and shape; its fix only ever shortens.
  `voice.md` now says the 20-word limit is a ceiling, not a rhythm, and
  `compose` drafts against the table instead of leaving it to `preflight`.
  Several conditions are adapted from `devswha/patina` (MIT), restated in
  Daikenja's own words.
- **Five AI-tell rows fire less often on ordinary writing.** The table was
  checked against real work messages, and none of its hits on human
  writing was a real tell. Flat rhythm now needs four same-shaped sentences
  in a row, not three. Hollow three fires only when dropping an item would
  lose nothing, and no longer fires on two lists of three. Throat-clearing
  no longer fires on a trailing aside or on a phrase that heads off a
  misreading. Empty enthusiasm skips praise that is the whole message, and
  stacked hedges skip a claim whose writer says how sure they are.
- **The domain glossary is described as manual-only.** The blank glossary
  template, the templates README and `setup-user` said that review and
  summary skills search `~/.claude/daikenja/glossary.md` and may append
  terms you defined. No skill ever did either: `setup-user` creates the blank
  file and nothing touches it afterwards. They now say so, and
  `docs/config-writers.md` gains the two rows it was missing. Nothing
  behaves differently. A glossary you already have keeps its old paragraph,
  since templates only change new copies; its two sentences about skills
  searching and appending can be deleted.
- **`daikenja.yaml` now describes a ledger kept as `DECISIONS.md` and
  `.daikenja/open.md`.** The config contracts in `docs/` say where the two
  files are found: `DECISIONS.md` at the root of every repository a project
  registers, `open.md` in its home repository, which is the first path listed.
  Reading skills read every repository's `DECISIONS.md`, not just the one you
  are standing in. `last_checkpoint` becomes one commit SHA per repository
  instead of a timestamp, so catchup can ask git what changed. A leftover
  `ledger:` key, a project with no paths, or an old ledger at
  `.daikenja/ledger.md` with no `open.md` beside it is reported as needing
  migration, pointing at `/daikenja:setup-user`. See `docs/upgrading.md`.
- **An old ledger migrates to `DECISIONS.md` and `open.md` on your
  approval.** `/daikenja:setup-project` migrates one project at a time:
  decisions still in force become `DECISIONS.md` entries, with an imposed
  decision saying who imposed it; open items, context links and sources move
  to `.daikenja/open.md`; superseded decisions, resolved items and the
  Changelog are left out. Nothing is written until you approve the whole
  migration, which also edits the project's `daikenja.yaml` entry and moves a
  project card kept beside the old ledger. The old ledger is kept, renamed to
  `ledger.<YYYY-MM-DD>.bak.md` beside itself. An existing `DECISIONS.md` is
  added to, never replaced. A project with no folder moves into a git
  repository you choose, a new folder with `git init` by default, and you are
  told the content leaves a private folder. `/daikenja:setup-user` lists the
  projects that need it, with the command for each. See `docs/upgrading.md`,
  including the update order for a Slack bot install.
- **A project with no folder now migrates all the way through.** `project-log`
  no longer stops the migration's own write for an entry with no paths yet.
- **`project-log` writes `DECISIONS.md` and `open.md` in one approved
  batch.** The proposal shows every line it would add, change or delete,
  grouped under the absolute path of the file it lands in. A decision is the
  rule, why, and what would reopen it, filed under the area whose paths it
  constrains -- in a multi-repository project, in the repository whose code it
  constrains, with project-wide ones going home; an unclear placement is a
  question. It asks for the why and the revisit condition when they are
  missing. There are no IDs, no Changelog and no markers except a
  `Blocked by:` prefix on an open item; closing an item deletes its line. An
  existing `DECISIONS.md`, whoever wrote it, is adopted and added to, never
  replaced. It refuses the whole batch when a file it would write carries a
  newer format version, and refuses to write over an old ledger that still
  needs migration. **It never commits:** commit the files yourself.
- **`project-catchup` reads what changed from git.** For each repository it
  diffs `DECISIONS.md` and `.daikenja/open.md` from the commit in your
  checkpoint to now, and reports the change by current wording. A checkpoint
  commit that is no longer in the history, a repository with no checkpoint,
  or an old timestamp checkpoint makes that repository a first run, and the
  report says why. Edits to the two files that are not committed yet are
  listed as "not committed yet". A checkpoint value is checked to be a commit
  hash before it reaches git. Moving the checkpoint writes the current commit
  of each repository that changed, after your yes.
- **`project-decisions` follows a topic through git history.** It shows the
  entry in force now and the earlier wording it replaced, read from
  `git log`. An imposed decision is recognised from its why clause, and an
  open item that questions an entry is shown beside it. An ADR named as an
  entry's source is read locally; issue and pull request links are shown,
  never fetched.
- **`project-gaps`, `project-summary`, `project-list` and `project-sources`
  read the new files.** Gaps reads `open.md` and matches a `Blocked by:`
  prefix against the other items by their words, saying when the blocker is
  no longer open. Summary lists every repository's `DECISIONS.md`, grouped by
  repository and then area. List reports, per repository, whether each file
  exists, and which projects need migration. Sources reads the Sources
  section of `open.md` and names each source by its label.
- **`judgement`, `thread`, `meeting-review` and `preflight` read the new
  files.** `judgement` reads every registered repository's `DECISIONS.md`;
  every entry is in force, and two repositories that disagree are both named.
  A decision is cited by its topic with its repository in parentheses -- "the
  cutover-day decision (harbor)" -- and an open item as "(open item)", with no
  IDs. `meeting-review` hands `project-log` decisions as rule and why, and
  open items with their owner and date. `preflight`'s already-answered check
  reads both files.
- **`setup-project` registers git repositories only.** Projects without a
  folder can no longer be registered: every path it writes is a git
  repository, a plain folder is offered `git init` first, and "no folder at
  all" is offered a new folder named after the project. For a project
  spanning several repositories it asks which one is home and writes it
  first. It no longer offers the `ledger` key. The project card is
  `.daikenja/project.md` in the home repository. Seeding from ADRs, a
  decision log or a channel proposes `DECISIONS.md` entries and `open.md`
  items through `project-log`, one entry per decision still in force, and
  extends an existing `DECISIONS.md` rather than replacing it. Nothing is
  committed for you.
- **The user guide and README describe the ledger as two files plus git
  history.** The ledger page, your data, install, FAQ, commands, why,
  reviewing, writing and Slack bot pages, and both diagrams, now describe
  `DECISIONS.md` and `open.md`, where they live, that `project-log` never
  commits, how catchup uses git, the migration and the newer-format warning.
  The Slack bot page gains the update order after a Daikenja upgrade. The
  word "ledger" still names the pair.

### Removed

- **Pathless projects are gone.** A project registered with `paths: []` and
  an absolute `ledger:` pointer, reachable only by name, is no longer
  supported: every project now lives in a git repository, because git holds
  the ledger's history. The `ledger:` key goes with it; both files sit at
  fixed paths. An existing pathless project is reported as needing migration
  until it is moved into a repository.
- **`docs/ledger-format.md` and `templates/ledger.md` are gone.** The
  single-file ledger format, with its IDs, supersession chains, Changelog and
  checkpoints, is replaced by `docs/decisions-format.md` and
  `docs/open-format.md`. The migration procedure,
  `docs/ledger-migration.md`, carries the little of the old grammar it needs
  to read an old ledger.

### Fixed

- **`tests/check-invariants.py` runs on Windows.** It now finds `claude`
  through the `PATH` lookup, so it no longer fails to launch `claude.cmd`.
- **Tensei names a recorded decision in words, not by ID.** Its example
  still read "D-003 chose the other path", but decisions in `DECISIONS.md`
  have no IDs. An installed copy updates through `/daikenja:tensei`; see
  `docs/upgrading.md`.

## [0.12.0] - 2026-09-30

### Changed

- **Tensei opens with a cold-read test: every message must make sense to a
  reader who saw none of the earlier ones.** Names come first with any code
  in brackets after; there is no "item 3" or "listed above", and no invented
  labels. A question states what is being decided, the options and what
  each one changes. A warning states the risk to the user and the choice
  they have to make. A finished task ends with what is left for the user,
  and status verbs say exactly what happened. The test outranks the brevity
  cap ("cut items, not words"). Unlike the rest of the file, it also binds
  deliverables a person will read. It replaces the old human-readable-name
  bullet, and the file no longer permits skipping re-explanation of what
  the session already established. Why: a September 2026 review of 31
  "in plain words?" follow-ups found 21 broke a rule that already existed.
  The brevity cap was rewarding codes, and "defined earlier in the session"
  did not survive the user switching between sessions. Run
  `/daikenja:tensei` to pick up the new text.

## [0.11.2] - 2026-09-25

### Removed

- **The digest layer is gone from this repo.** The `digest` skill,
  `bot/daikenja_bot/digest.py`, the bot's `--digest` and `--dry-run` flags,
  and their tests and fixture are removed. They shipped in 0.10.0, so anything
  that runs `python -m daikenja_bot --digest` now fails at argument parsing;
  see [`docs/upgrading.md`](docs/upgrading.md). The digest is now its own
  plugin, `daikenja-digest-bot` in
  [`by-carlos/claude-shared`](https://github.com/by-carlos/claude-shared),
  which collects from Slack itself rather than taking a feeder's item list.
  Keeping two digests in two formats was the thing worth not doing. A project
  still matches by an exact `Owns` handle or not at all -- that rule is shared
  with `summary` and `judgement` and is untouched.

## [0.11.1] - 2026-09-23

### Changed

- **The bot's default model is now `claude-opus-5-5`.** Anthropic's Opus 5
  alias resolved to the retired Opus 5.0 rather than floating to the current
  release, so the pinned default fell behind Opus 5.5 silently. Only affects
  installs whose `bot.yaml` leaves `claude.model` unset.

## [0.11.0] - 2026-09-23

### Added

- **An `:x:` reaction on one of the bot's own messages deletes it.** The
  reaction equivalent of `@daikenja delete`, backed by a new
  `slack.delete_reaction` config key (default `x`, `null` turns it off).
  Same allowlist as everything else, and reacting to a message that is not
  the bot's own does nothing.

- **The bot reads the Confluence pages a subject links to.** Every command --
  `summary`, `judgement` and the reaction trigger -- now also fetches the
  pages its thread or page links to, one hop deep, and hands them to the model
  as separately labelled attachments, with the same "data, not instruction"
  fence as the subject. Links come from message text, from Confluence unfurl
  cards, and from a page's own links, internal title-only links included.
  Further links typed after a command's first argument are read the same
  way. A link that cannot be read never stops the run: the model is told
  which one and why. Fixed limits: six links, 12,000 characters each, 40,000
  in total, 45 seconds for the whole fetch. A run with attachments uses at
  least `medium` effort. No `bot.yaml` change.

- **The bot reads Jira issues, comments included.** A Jira issue link --
  `/browse/KEY-123`, or a board URL's `selectedIssue=` -- works as a
  command's argument, as a further argument, as a link found in a thread,
  and as a `jira` macro on a page. The issue comes with its header, its
  description and its comments oldest to newest; over the size limit, whole
  comments are dropped from the oldest end so the latest decision survives.
  It uses the existing `confluence` block's site, email and token, so there
  is no new configuration.

## [0.10.0] - 2026-09-21

### Added

- **`setup-user` seeds a domain glossary, `~/.claude/daikenja/glossary.md`.**
  A new `templates/glossary.md` is copied there if absent, the same way
  `personas.md` and `writing-style.md` are, and never touched again: one line
  per term -- bold term, a gloss of ten words or fewer, then project, date and
  source in a bracket. It gives skills that gloss the terms they meet (a review
  or summary skill in another plugin that declares Daikenja as a prerequisite)
  a stable, local file to search, so the same acronym is explained the same
  way every time and only what the user actually defined is ever written back.
  Existing installs get it by re-running `/daikenja:setup-user`; until then
  those skills simply run without a glossary. It is not a pointer in
  `daikenja.yaml` and has no Google Drive form.

- **A public digest layer: a feeder's item list, grouped by project and
  posted to your DM.** `python -m daikenja_bot --digest items.json` takes a
  list of messages something else collected, places each one against a
  registered project, adds that project's open ledger items beside its group,
  and posts one message to the owner's direct message. `--dry-run` prints it
  instead. The item list is JSON -- `ts`, `channel`, `sender`, `summary`,
  `permalink`, `bucket`, and `topic` or a project key, of which only
  `summary` is required -- so any feeder can hand items over without this
  layer knowing how it collected or ranked them. `bucket` is shown and never
  interpreted: nothing here decides what is urgent.

  It reuses the bot's existing Slack app, token and posting layer. A DM to
  the owner needs only the `chat:write` scope the app already has, so there
  is no new scope, nothing to reinstall, and no second app. It also needs no
  app-level token -- that one is for Socket Mode, which is how events are
  received -- so a digest runs on a machine that never runs the listener.

  The grouping and the ledger enrichment are a new `digest` skill running in
  the headless session, not Python in `bot/`: placing an item against a
  project means reading project cards and ledgers, and a second copy of that
  grammar beside the transport would be a second copy to keep true. A project
  card that only nearly fits decides nothing, because nobody is reading a
  digest live to confirm it -- that item comes back under Unmatched, with the
  command that would settle it.

- **`bot/`: `project <key>` names the project a command checks.**
  `@daikenja judgement project harbor`, with a link after it if the subject
  is elsewhere, and the same for `summary`. A key named this way is decisive:
  the session reads that project's ledger and falls back to nothing. The bot
  does not validate it -- it has never read `daikenja.yaml` -- so an unknown
  key comes back as an answer naming the registered keys rather than as a
  parse error.

- **`bot/`: `@daikenja delete`, and :point_up_2: as a way to write
  `judgement`.** `delete` takes down the bot's own most recent post in the
  thread it is typed in and confirms in a message only the person who asked
  can see, so a bad answer can be removed from Slack rather than left to
  stand. A bot token can delete only what that same token posted, so the
  command cannot reach anybody else's message, and it removes one message per
  invocation rather than clearing the thread. It needs no scope beyond the
  `chat:write` the bot already has, runs no headless session, and is limited
  to the same people and channels as the other commands. Separately,
  `@daikenja :point_up_2:` now means `@daikenja judgement` -- the shortcode
  or the character, with or without a skin tone, and it takes the same link
  argument.

- **`bot/`: a personal-instance Slack bot that answers in the thread.** A
  new Python service, shipped with the plugin and run by hand, takes two
  commands from an @-mention: `summary` posts the five-line thread summary
  `thread` produces at its Step 2, including the `Ledger:` line when the
  thread matches a registered project, and `judgement` posts the shareable
  `message` form of the `judgement` skill. Either command takes a Slack
  permalink or a Confluence page URL as an argument and works on that
  instead, answering in the thread it was asked from. It is a personal
  instance: it runs on one person's machine, reads that person's ledgers,
  posts as its own Slack app rather than as the user, and is owner-only
  until its config widens it. Someone who is not on that allowlist gets an
  ephemeral reply saying so -- visible to them alone, notifying nobody and
  leaving nothing in the channel, so a refusal can never be used to fill a
  public thread; `slack.unauthorized_message` sets the wording, or `null`
  restores complete silence. The model and the posting layer are separate
  by construction -- the headless `claude -p` session is handed no Slack
  client, has the credentials stripped out of the environment it inherits,
  and runs with a read-only tool allowlist, while a layer it cannot reach
  owns the token and calls `chat.postMessage`. Socket Mode means no public
  URL is needed. Confluence support is optional and off until credentials
  are configured, at which point it uses the standard library rather than a
  second HTTP client. Before answering anything the bot checks that the
  skills it depends on are actually installed, reading `claude plugin
  details` or the configured working tree, and switches off any command
  whose skill is missing rather than letting a session that cannot find the
  skill improvise an answer into a public thread. The deliverable is lifted
  out of the session's output by the block shape each skill fixes, so a
  personal conversational register or a skill's own closing question never
  reaches Slack. It can run without a console -- `--log-file` writes a
  rotating log for a Windows scheduled task or a systemd user unit, both
  documented. `bot/README.md` carries the Slack app manifest, the scopes,
  the configuration table and the tests; `bot/requirements.txt` introduces
  this repository's first runtime dependency, `slack-bolt`.
- **A reaction can trigger the bot too.** `slack.reaction_trigger` names a
  custom emoji; an allowed person adding it to any message runs `summary` and
  `judgement` together and posts one combined reply in that message's
  thread, with no @-mention needed -- a quieter way to ask than typing a
  command everyone in the channel sees. A reaction on a thread reply is
  resolved to the thread's parent, same as a typed command. `ack_reaction`
  doubles as the re-fire guard: once the bot has marked a message with it,
  removing and re-adding the trigger, or a second person adding it, does
  nothing. Off by default -- it needs a custom emoji created in the
  workspace first, plus the `reactions:read` scope and the `reaction_added`
  event subscription, both documented in `bot/README.md`.
- **A third file-location category.** `CLAUDE.md`, `AGENTS.md`,
  `CONTRIBUTING.md` and the README now say that `skills/` ships to users and
  Claude Code loads it, `bot/` ships to users and Claude Code never loads
  it, and `.claude/` is for people working on this repository. The middle
  case is new and is why `bot/` must stay lean and must hold nothing a skill
  needs.
- **`judgement`: a read-only check of a thread or a document against the
  ledger.** A new skill takes a Slack thread link, a Confluence page link, a
  repository path or pasted text -- or, with no argument, the most recent
  link or pasted block in the session -- triages what it claims or asks,
  resolves its project by key, directory or content, and checks every claim
  against the project's Decisions and Open items first and against general
  knowledge second. Every statement in the result is labelled `ledger`, with
  the entry named topic-first and its ID in parentheses, or `general
  knowledge`, and carries a confidence of certain, likely or guessing. A
  claim the subject presents as settled without establishing it is a
  finding; a source is linked only when the subject or the ledger's Sources
  already carry the link, otherwise named and marked `link needed`; and
  every result closes with one line saying what was not checked. Two forms:
  `answer`, the default, is a reply in the conversation opening with the
  same summary block `thread` uses; `message` is a shareable deliverable for
  a cold reader opening with a one- or two-sentence `⚖️ Verdict`, a
  `📒 Ledger -- <project name>` section present only when a project resolved,
  a `🔍 Basis` section of bold-topic, italic-confidence findings, and
  `💡 Suggestion` and `🚧 Not checked` sections -- bulleted, about 150 words,
  no conversational markers, no emoji beyond its own section markers, no
  code fence, and written as an AI pass, never as the user. A subject that
  matches no project is said outright, and the check continues on general
  knowledge alone rather than reading another project's ledger. It never
  drafts a reply, never edits the document and never writes the ledger; a
  consumer that posts the `message` form into a chat surface is separate
  work (#251).
- **The shared summary block -- `thread`'s and `judgement`'s -- stops
  narrating its own plumbing, and the second person stays inside the
  session.** `🧵 Thread` / `📄 Document` now leads with subject matter and
  never names how the content arrived (a pasted block, a link) or states an
  absence; a channel that is not known is simply not mentioned. `⏳ Waiting
  on` carries `you` only in the conversational `answer` reply -- any form
  built to leave the session, such as `judgement`'s `message` form, names the
  person instead, per the new `response-format.md` § The second person
  belongs to conversation. `🌡️ Tone` is written in the conversational reply
  only, since it exists to feed `compose`, which nothing leaving the session
  reaches. Neither block, nor `judgement`'s `message` form, is ever wrapped
  in a code fence or contains one, even when the subject quotes a fenced
  snippet -- a rule stated in both skills and backed, in the bot, by
  stripping any stray fence line from the deliverable before it posts.
- **Voice-only mode for generated output.** `docs/config-resolution.md`
  § Voice and writing style now defines a mode a skill may declare for one of
  its outputs: `voice.md` applies in full and the user's `writing_style` and
  `personas` are not read at all, for output written as an AI pass rather
  than as the user. Layering stays the default for everything else; no
  `daikenja.yaml` key selects the mode. `judgement`'s `message` form is the
  one shipped use (#251).
- **Project cards: a per-project description beside the ledger.** A new
  `docs/project-card.md` contract and `templates/project.md` define a short
  file -- one paragraph of scope, the channels, repositories and trackers the
  project owns, and the people on it -- sitting beside the ledger as
  `project.md` (or `<name>.project.md` beside a ledger with another name).
  Nothing changes in `daikenja.yaml` or in the ledger grammar; the card's path
  is derived from the ledger's. `setup-project` offers to create it in a new
  Step 3b and never touches an existing one; `project-summary` opens its
  overview with the card's Scope when there is one. The card is optional, and
  a project without one resolves and reads exactly as before (#250).
- **`thread` places a thread against the project's ledger.** A new Step 2b
  resolves the project -- by a key the user named, by the current directory,
  or, when neither applies, by the thread's content -- reads its Decisions
  and Open items, and adds a `Ledger:` line to the summary: decisions the
  thread touches, decisions it contradicts (named by ID), and open items it
  bears on or appears to resolve. The step is read-only; `project-log`
  remains the ledger's only writer, and a thread that matches no project gets
  no line at all. A contradiction the user does not address is carried into
  the intent block's `Risks` for `compose` (#250).
- **A project can be resolved by content.** `docs/project-card.md`
  § Resolving a project by content defines a third resolution route beside
  key and directory: a scan across every registered project's card, where an
  owned channel, repository, tracker key or document decides, a Scope match
  is only a candidate the user confirms, and a project without a card is
  named as unmatchable. It runs only when no key and no directory resolve,
  and as a cross-check that reports a mismatch when one did. Designed so a
  caller with no working directory can use it on its own (#250).

- **`learn-voice` persists the "what to watch" report and compares re-runs
  against it.** Step 8 now writes the block to a dated
  `writing-style.watch.<YYYY-MM-DD>.md` beside the style file (locally, beside
  the backups, for a Drive pointer), and Step 5 reads the most recent one, so
  each watch line shows its previous value and date next to the current one.
  New lines are marked new; a previous line with no current match is listed as
  no longer seen at a reportable frequency, never as fixed. A failed watch
  write is reported and does not stop the run. The file is not a style file and
  no other skill reads it (#242).
- **`thread` gets a `message` form, for a summary that leaves the session.**
  `/daikenja:thread message` produces the Step 2 block as a deliverable for a
  surface where the user is not the only reader: people are named rather than
  addressed as `you`, `🌡️ Tone` is omitted, and the `📒 Ledger` line names the
  project without its absolute path, which carries the machine's own username
  and cannot be opened by a reader in a channel. Steps 3 to 5 do not run. The
  conversational form is unchanged and still says `you`, where it has exactly
  one referent. The bot's `summary` command now asks for this form by name:
  it was asking the conversational form, in prose, to behave like a form the
  skill did not yet have, and real runs came back with `Waiting on you`.

### Changed

- **The bot runs on Opus 5 at low effort by default.** It no longer inherits
  whatever the account's interactive default happens to be. This was Sonnet 5
  at medium effort on the reasoning that reading a thread and writing a few
  lines to a fixed format does not need the largest model; that held for the
  reasoning and failed on the format, with runs ignoring a verbatim "never
  ask which project applies" instruction and posting a question into Slack
  instead of an answer. Following a long fixed-format instruction tracks the
  model rather than the effort level, and the deliverable is short, so the
  effort goes down as the model goes up. `claude.model` and the new
  `claude.effort` set both; an empty value for either follows the account
  default as before. The effort level is a separate setting from the model,
  and a level appended to the model name (`claude-opus-5-low`) is not a
  model -- `bot.yaml` is now checked for that at startup rather than letting
  it surface as a failed run at the first mention.

- **A project is matched by a handle or not at all, and a near miss is never
  asked about.** `project-card.md` § Resolving a project by content, tier 2
  made a Scope match a *candidate* the user confirmed before its ledger was
  read, with an exception for a caller whose output lands where nobody can
  answer. Two rules in tension is what a run actually resolves, and runs
  resolved it wrong: three in one afternoon stopped to ask which project
  applied, produced no deliverable at all, and what they said while stopping
  is what the Slack bot posted in place of an answer. Tier 2 now decides
  nothing, for every caller: no ledger is read on a Scope fit, the answer is
  produced on general knowledge, and the near miss is named at the end of it
  as an offer -- `This looks like <project> -- say <command> project <key> to
  check it.` Naming the project is one line, and that line is now always in
  front of the reader. `thread`, `judgement` and `digest` all follow the one
  rule; `digest` already did.

### Fixed

- **`bot/`: an ask phrased without a question mark no longer reaches Slack as
  the answer.** The guard that replaces a question with `I could not produce
  an answer for that.` looked for a trailing `?`, and a run got past it in the
  imperative -- `Project: probably <key> -- confirm, or say no project
  applies` -- so the whole ledger-check preamble was posted into a public
  thread as the verdict. The guard now also recognises the shapes that ask
  takes, never the word `confirm` on its own: a verdict that legitimately says
  somebody should confirm something is found by its own shape first.

- **`bot/`: the reaction trigger no longer risks resolving to the wrong
  message.** `fetch_message` used `conversations.history`, which only
  returns top-level channel messages -- given a thread reply's `ts`, Slack
  silently returned a different, nearby channel-level message instead of an
  error. `handle_reaction` uses that lookup to decide whether it has already
  answered a message and which thread to post the answer into, so a reply
  trigger could skip an unanswered message, re-answer one already handled,
  or post into the wrong thread, with nothing showing up as a failure.
  `fetch_message` now tries `conversations.replies` first -- it accepts
  either a thread's parent `ts` or a reply's own `ts` -- and falls back to
  `conversations.history` only for plain channel messages, checking the
  returned message's own `ts` against the one requested either way.

- **`bot/`: a leaked skill invocation is rewritten as the mention that does
  the same thing.** A run with no project match posted ``No project context.
  Add `/daikenja:thread project <key>` if you want a ledger checked.`` into a
  channel -- a Claude Code slash command, which nobody in Slack can type,
  because the bot has no slash commands at all. The prompt already gives that
  sentence verbatim with `@daikenja summary` written out; now `/daikenja:thread`
  and `/daikenja:judgement` are also rewritten to `@daikenja summary` and
  `@daikenja judgement` on the way out, alongside the absolute paths and code
  fences already scrubbed there. A skill announcement without the slash
  (`Using daikenja:thread to ...`) is prose and is left alone.

- **The startup skill check now runs with the scrubbed environment too.** The
  bot strips the Slack credentials from the environment every session it
  starts -- except the one `preflight` runs at startup to see which skills are
  installed, which built the scrubbed environment and then started the CLI
  without it. Nothing was reachable through it: that check runs one fixed
  command over a file on disk, before any thread has been read. But the rule
  held in one of the two places that start the CLI, and the test covering it
  asserted against an injected runner rather than the real one, so neither
  said anything. Both now pass the scrubbed environment, and the test exercises
  the real runner.

- **A project matched only by a card's Scope paragraph no longer stalls a
  bot answer.** `project-card.md` makes such a match a candidate the user
  confirms, which is right in a conversation and wrong in a Slack thread,
  where nobody can answer: a real run stopped at `Project: probably <key> --
  confirm`, produced no deliverable, and the bot posted the whole
  conversational report -- a question, register markers and an absolute
  ledger path -- as the verdict. A caller with no reader now takes a
  candidate as no match: no ledger is read, the answer comes back on general
  knowledge saying so, and the candidate is *offered* with the command that
  would check it (`@daikenja judgement project <key>`) instead of asked
  about. `judgement` names it in `Suggestion`, `thread` on its `Ledger`
  line.

- **The bot no longer posts a question into a thread.** The rule above tells
  the session to state which project it assumed rather than ask about it, and
  a real run asked anyway -- `Should I check this against the
  azure-to-gcp-migration ledger, or proceed on general knowledge only?` -- so
  the last extraction pass, which posts whatever it got when no block is
  recognised, put that in the thread. Nobody there can answer it and the bot
  keeps no pending state, so the thread just stopped. Now an unrecognised
  output that asks something is replaced by one fixed line naming
  `project <key>` as the way to rephrase, with the raw output logged.
  Anything else unrecognised is still posted as it came. The two sentences
  the skills ask for are also given verbatim now rather than described, since
  a sentence to copy is followed more reliably than one to compose.

- **The bot no longer posts an absolute path into a thread.** Both skills
  say a `Ledger` line names the project and never the path, because the path
  carries the machine's own username and nobody in a channel can open it.
  That relied on the model complying, and when it did not the path went into
  a public thread. Every absolute path is now replaced with `a local path`
  on the way out, whichever extraction pass the text came from; links are
  left alone.

- **The bot no longer opens a console window on Windows for every mention.**
  The Claude Code CLI installs as a batch file, so starting it runs
  `cmd.exe`; when the bot itself runs without a console -- `pythonw.exe`, a
  scheduled task, a service -- the child could not inherit one and Windows
  gave it a new visible window each time. The two places that start the CLI
  now pass `CREATE_NO_WINDOW`. Output is still captured through the pipes,
  and the flag does not exist on POSIX, where it resolves to no flag at all.
- **The bot's Slack app manifest now asks for the DM scopes.** A mention in a
  group DM or a one-to-one DM arrived, was acknowledged, and then answered
  `conversations_replies failed: missing_scope`: `channels:history` and
  `groups:history` cover public and private channels only, and nothing in the
  manifest covered a DM. `bot/README.md` adds `mpim:history`, `im:history`,
  `mpim:read` and `im:read`, says that a scope added to an installed app only
  takes effect on reinstall, and notes that a group DM has no `/invite` -- you
  mention the bot and Slack offers to add it.
- **The bot no longer summarizes the wrapper around a forwarded message.** A
  Slack message forwarded into another channel carries its text in an
  attachment, not in the message, so a bare `summary` or `judgement` in the
  thread under one was handed an empty parent -- and answered about it,
  saying the replies it could see referred to were unreadable. The original's
  permalink travels in that attachment and is now followed, once, and named
  as the source above the answer. A link typed as an argument is never
  overridden by the thread it was typed in.
- **The bot's own answers are no longer read back as thread content.** A
  second command in a thread the bot had already answered was handed that
  earlier answer as part of the thread, and summarized the summary --
  including its message count, which is where a claim about eight unreadable
  replies came from. This bot's own messages are now dropped from the
  transcript. Another app's messages are somebody's actual content and stay.

- **A failed acknowledgement no longer leaves the reaction trigger's re-fire
  guard blind.** The guard treats the bot's own `:eyes:` reaction on a
  message as proof it already answered, but that write is best-effort and
  can fail -- observed with `reactions.add` returning `message_not_found`,
  most likely because the reacted-to message was deleted while the two
  headless sessions the trigger runs were still working, tens of seconds
  after it was fetched. While the write kept failing, the guard never
  engaged, so the same trigger answered the same message twice, each answer
  costing a full model run. The failure is now logged as a warning instead
  of info, and the bot now also keeps its own in-memory record of messages
  it has answered by reaction this run, so the guard still holds when the
  Slack-side write fails for any reason.

## [0.9.1] - 2026-09-10

### Fixed

- **`learn-voice` no longer contradicts itself over the watch material.**
  Step 4 listed `## Habits to watch` as a heading to add to
  `writing-style.md`, while Step 8 defines that content as a conversation-only
  block that is never written anywhere. A run that took Step 4 wrote a section
  the next run silently dropped as a lost heading. Step 4 now forbids the
  heading outright.

### Changed

- **Plugin description now leads with the README's own framing.** The
  marketplace and plugin list showed a mechanics-first blurb about
  configuration paths and Google Drive; it now opens with what Daikenja is
  for, which is what a truncated listing actually shows.

## [0.9.0] - 2026-09-09

**Codename:** Tensei

### Added

- **`/daikenja:tensei` -- installs, updates, or removes the Tensei
  conversational persona (`~/.claude/daikenja/tensei.md`) and its
  `CLAUDE.md` import line.** Ships `templates/tensei.md`, the current
  answer-shaping, register and query-mechanics contract, and diffs an
  existing installed copy against it: a five-state model (`new` /
  `unchanged` / `update` / `local-edit` / `conflict`, tracked in
  `~/.claude/daikenja/.tensei-manifest.json`) means an update never
  overwrites a hand-edited copy without saying so first, a copy placed by
  hand that already matches the payload can be adopted by recording the
  manifest alone, and every write is backed up under
  `~/.claude/backups/tensei-<UTC timestamp>/` first. Unlike
  `personas.md` and `writing-style.md`, tensei is maintained content this
  plugin revises, not a blank template the user owns after creation --
  Tensei governs conversation, not deliverables, and needs neither
  `daikenja.yaml` nor a prior `setup-user` run. Carries one fix to the
  persona itself in the same change: Query mechanics now covers the case
  where no user reply separates the substance turn from the dialog turn,
  folding a 60-word recap into the dialog instead of relying on a text turn
  that never happens.

### Changed

- **Skill descriptions trimmed to one sentence plus, where the model needs
  them, trigger phrases.** The five model-invocable skills -- `doc-review`,
  `meeting-review`, `project-log`, `remember-persona` and `thread` -- drop
  from 3,617 to 1,398 characters, about 61% off what their descriptions cost
  in every session's system prompt. Behavioural prose that a description was
  carrying (which file a skill writes, which skill it hands off to, what it
  refuses) belongs in the skill body and is already there. The twelve
  `disable-model-invocation: true` skills were trimmed the same way for the
  slash menu, and their now-redundant "Run explicitly with /daikenja:x -- it
  never fires on its own" tails are gone: the flag already says that, so the
  sentence was noise.


- **Eight deliberate-command skills now run only on their slash command.**
  `/daikenja:compose`, `/daikenja:preflight`,
  `/daikenja:project-catchup`, `/daikenja:project-summary`,
  `/daikenja:project-decisions`, `/daikenja:project-gaps`,
  `/daikenja:project-sources` and `/daikenja:self-review` carry
  `disable-model-invocation: true`, and their descriptions shrink to what a
  slash-menu reader needs. A skill with that flag is not listed to the model
  at all, so this removes about 5.1K characters of trigger prose from every
  session's system prompt. The move follows from a 9 Sep 2026 review: each of
  these is a ledger operation, a drafting pass or a private coaching ask that
  a user runs on purpose, never something a stray phrase should fire, and on a machine with
  many plugins loaded the listing was already dropping half of Daikenja's
  auto-trigger descriptions. The five skills that fire on pasted content or
  vague phrasing (`doc-review`, `thread`, `meeting-review`, `project-log`,
  `remember-persona`) keep auto-triggering.

## [0.8.0] - 2026-09-08

### Changed

- **`voice.md` § The substitution floor now names its idiom examples from
  evidence.** The three hand-picked keepers (`a heads up`, `a rabbit hole`,
  `catch up`) are folded into a list built from a frequency count over a
  64,000-word sample of real workplace messages, judged phrase by phrase on
  two separate questions: does it block a non-native reader, and is the plain
  form at least as natural. The section now carries three named groups --
  stays, replaced, banned -- with the reason each phrase lands where it does,
  so the floor can be extended by the same method instead of from memory.
  Closes #61.

- **`/daikenja:learn-voice` leaves beta.** Its first live run on 8 Sep 2026
  took a 1,419-message corpus across 10 sources, landed above the evidence bar,
  and produced a file its author recognised as their own writing. The Step 2
  thresholds (a floor of 30 messages or about 1,000 words; a bar of about 200
  messages across 3 sources and 2 audiences) stay as they were: the run gives
  no reason to move them and no evidence about the floor either way. The
  derivation steps executed as written, including the authorship filter and
  the question about excluding Daikenja-drafted messages, which is a question
  by design. The write step did not: against a 348-line hand-edited file, the
  proposal-and-diff design produced a draft under a temporary path and a
  repointed `daikenja.yaml` instead of a written file. The beta marker is
  removed from `README.md`; the 0.5.0 entry below keeps its historical
  wording. Closes #93.

- **`/daikenja:learn-voice` writes in one pass: back up, write, report.** The
  proposal, the diff against existing content, the partial approval and the
  merge of hand-written lines are gone. The skill now copies whatever the file
  held to `writing-style.<date>.bak.md` beside it (locally, also for a Drive
  file), confirms the copy, writes the derived file in full, reads it back, and
  reports the backup together with every section the previous file had that
  the new one does not. It never writes a draft, a scratch copy or any other
  path, and never edits `daikenja.yaml`. The observations that describe the
  writer but do not belong in a style file -- habits, non-native patterns,
  anything a `Fixed` rule kept out -- come back as a separate "what to watch"
  block in the conversation, never written anywhere. `config-writers.md` § Who
  writes what, the fixture's Walk D and `tests/README.md` follow. Upgrade note
  in `docs/upgrading.md`.

### Fixed

- **`response-format.md` now says how a user-side conversational layer composes
  with a skill's reply.** The contract previously pointed three ways at once:
  § Scope claimed the whole reply for the skill, `compose`'s "Exactly this.
  Nothing else." read as forbidding any outside annotation, and `guided`
  `profile.tone` scales narration up in a way an always-on personal brevity
  layer would flatly contradict. A new § Scope subsection draws the line: the
  deliverable stays the skill's alone, the sections a skill's format defines
  around it (`Comment`, a caveat, a closing offer) are conversation a
  user-side layer may label or compress, and `profile.tone` and that layer
  compose as an inner setting and an outer one rather than competing.



### Fixed

- **Docs consistency sweep.** `reading.md`'s shared-notices line says "five
  skills" again (it still said four from before `project-sources` existed);
  `response-format.md`'s reverse index now lists every skill that actually
  cites its headings, and `config-schema.md`'s adds `project-list` under
  § Field notes; the shipped ledger template's format hint documents the five
  body markers added in 0.6.0; and the 2026-08-16 preflight design spec
  carries a historical note that `config-contract.md` was split into the five
  config docs it cites.

- **README's desktop install steps match what the app actually does.** They
  described clicking a **Browse** button to reach the plugin directory; the
  directory opens on its own once **Sync** finishes, so that step is gone and
  the two steps read as one flow. The directory screenshot is reshot against a
  standalone `by-carlos/daikenja` add rather than the shared `carlos-plugins`
  marketplace, so the paragraph explaining the mismatch is gone too. Confirmed
  by installing from the live marketplace after #225 landed.

### Added

- **The repo is now self-installable.** A `.claude-plugin/marketplace.json`
  lists Daikenja as its own plugin, pinned to the `release` branch, so
  `claude plugin marketplace add by-carlos/daikenja` works without needing
  the shared `by-carlos/claude-plugins` catalog. README's Install section
  documented a bare `claude plugin install by-carlos/daikenja`, which was
  never valid syntax; it's replaced with the real two-command sequence.
- **README gained "What using it looks like", "Updating" and "Contributing".**
  The first walks one real sequence end to end -- `thread` into `compose` into
  `preflight`, then `project-log`, then `project-catchup` weeks later -- so a
  new reader sees the loop before the seventeen-skill catalog. "Updating" gives
  the two commands (`claude plugin marketplace update`, `claude plugin update
  daikenja`, both verified against the installed CLI), the restart requirement,
  and the `/daikenja:setup-user` re-run that applies upgrade notes.
  "Contributing" links `CONTRIBUTING.md`, `SECURITY.md` and the issue tracker,
  none of which the README referenced before.

### Changed

- **README's Updating section splits by surface, and stops telling you to
  re-run `setup-user` after every release.** It covers the desktop app's
  per-plugin **Update** button and the CLI's **Marketplaces** tab, which is
  where **Enable auto-update** lives -- the desktop app has no equivalent, so a
  desktop user is told where the toggle is rather than left hunting. It also
  warns that desktop updating has been inconsistent in testing: a plugin sat on
  an old version across a release with **Check for updates** reporting nothing
  available, and a remove-and-reinstall was what reached the new version. That
  makes the CLI the dependable route, and the reinstall the fallback. Auto-update is presented as worth checking rather than assumed
  off: Claude Code enables it by default for Anthropic's own marketplaces and
  not necessarily for others. The re-run advice was also wrong
  against this repo's own contract: `docs/config-versioning.md` has every skill
  that reads `daikenja.yaml` emit a notice **only** when `upgrading.md` names a
  section later than the recorded version, precisely so the line does not become
  noise the user learns to skip. A new `Do I have to re-run setup?` subsection
  says the answer is usually no and shows the notice that means yes.
- **README's Install section is split into `Claude Desktop app`, `Claude Code
  CLI` and `After installing` subsections**, and uses Anthropic's own names for
  the two surfaces throughout -- their docs contrast "the Claude Desktop app"
  with "the Claude Code CLI" in one sentence, so the README now matches. This
  also retires the "From a Claude Code session in the terminal" label, whose
  terminal qualifier was never tested against the Desktop app's Code tab; under
  a `Claude Code CLI` heading the block is accurate without it.
- **`setup-project` is back with the other setup steps.** Moving "Where it runs"
  below Install stranded the `setup-project` paragraphs inside it, where they
  read as a non-sequitur after the skill-listing budget note. They now close
  `After installing`, next to `setup-user`.
- **"Where it runs" names the Desktop app's three tabs.** It described Cowork as
  a separate product; per Anthropic's docs, Chat, Cowork and Code are three tabs
  of the same app and only Code runs plugins, which is both shorter to say and
  the actual reason Daikenja does not appear in the other two.
- **README's Install section covers all three install paths.** The desktop app
  (with screenshots of the **Add marketplace** dialog and the plugin
  directory), the in-session `/plugin` commands, and the shell `claude plugin`
  commands, each labelled so a reader picks the one matching how they work.
  The desktop path is two steps -- add the marketplace, then install from it --
  which the previous single-step wording ran together.
- **README's "Where it runs" moved below Install and leads with what works.**
  It previously sat in the second slot and opened with unsupported surfaces
  plus the skill-listing budget arithmetic, so a reader met the caveats before
  the capability. It now states that Daikenja runs in the terminal and the
  desktop app's Code tab, then names what does not run it (the Chat tab,
  claude.ai, Cowork, and desktop cloud sessions, which load plugins from the
  claude.ai account instead). The auto-invocation limit leads with the
  actionable half -- the slash form always works -- and the character counts
  move into a closing parenthetical.
- **README says how the `docs/` contract rule is enforced.** It stated that a
  skill never redefines a contract without naming anything that would catch a
  violation; it now points at `tests/check-invariants.py`, which CI runs.
- **README defines Cowork on first use** rather than naming it unexplained
  alongside claude.ai and the Chat surface.

## [0.6.0] - 2026-08-25

### Changed

- **`docs/future-work.md` records why only `project-summary` runs forked.**
  `preflight` and `project-log` were evaluated for `context: fork` alongside
  the size work and deliberately left inline: a forked skill has no access to
  the calling conversation, which three parts of `preflight` are defined over,
  and forking `project-log`'s classify half saves little because the parent
  still reads `ledger-format.md` for the write. The entry names the two changes
  that would reopen it (#214).
- **`/daikenja:project-log`'s branch-only sections moved out of `SKILL.md`.**
  Eight sections a run reaches only on some branches -- scaffolding a missing
  ledger, marking a decision imposed, recording a relationship, recording a
  source, backfilling, a meeting date handed over by `meeting-review`, the
  failure cases, and what the skill does not do -- now live in
  `docs/project-log-reference.md`, read at the point each branch opens instead
  of on every invocation. The always-read steps stay inline. No behaviour
  changes: the moved text is verbatim bar one stranded "below" that now names
  its file, and each step names its section where the branch opens. `SKILL.md`
  goes from 745 to 534 lines, 43,240 to 28,223 bytes. The same pass as the
  `preflight` split below (#214).
- **`/daikenja:preflight`'s branch-only sections moved out of `SKILL.md`.**
  Seven sections a run reaches only on some branches -- re-running on the same
  draft, an unresolvable recipient conflict, learned personas, reporting a
  re-run, the no-dispatch path, the failure cases, and what the skill does not
  do -- now live in `docs/preflight-reference.md`, read at the point each
  branch opens instead of on every invocation. The always-read steps stay
  inline. No behaviour changes: the moved text is verbatim, and each step names
  its section where the branch opens. `SKILL.md` goes from 697 to 594 lines
  (38,166 to 30,985 bytes, a 19% cut to what an ordinary run reads) (#214).
- **README says auto-invocation needs a 1M-token context window.** On a
  200K-context model the harness's 8,000-character skill-listing budget drops
  every plugin skill's description, so Daikenja is name-only there and only the
  slash form works; the note gives the measured numbers and the
  `skillListingBudgetFraction` workaround (#199).
- **`/daikenja:project-summary` now runs in an isolated subagent.** Its Step 0
  reads three shared contracts in full plus the whole ledger before writing a
  word, and none of that has any bearing on the report once it's built -- so
  it now carries `context: fork` and `background: false`, keeping every
  intermediate read out of the calling conversation's context and returning
  only the finished overview, synchronously, exactly as before. A prototype
  for the other three read-only report skills (`project-gaps`,
  `project-decisions`, `project-catchup`); those are unchanged (#193).
- **`/daikenja:project-list` no longer fires on a natural-language ask.**
  Nothing in `skills/` or `docs/` routed into it by prose -- every reference
  was already the explicit `/daikenja:project-list` command -- so it now
  carries `disable-model-invocation: true`, matching `setup-user`,
  `setup-project` and `learn-voice`. A request like "which project am I in"
  or "check my Daikenja setup" no longer auto-triggers it; type the command
  (#190).

### Added

- **CI now warns when a `SKILL.md` doubles in size since the last release.**
  `skills/project-log/SKILL.md` and `skills/preflight/SKILL.md` more than
  doubled between releases with nobody prompted to look again (measured on
  #164), so `tests/check-skill-size.py` runs as a new `validate` step on every
  pull request: it compares each changed `skills/*/SKILL.md` against its size
  at the most recent release tag, and posts (or updates) one PR comment naming
  any file at 2x that baseline or more. Warn-level only -- it never fails the
  build and never edits the file -- and the baseline moves with each release,
  so a file reviewed and accepted at its new size isn't flagged again until it
  doubles past the next tag (#194).
- **The ledger can now record the documents a project is tracked from, and a
  new skill says which of them moved.** A context link is a label and an
  address, so for work that consists largely of tracking documents other
  people own, the one thing a person needs -- has this changed since I read
  it, and did it ever answer my question -- had nowhere to live, and finding
  out what moved meant opening every source again. The ledger gains an
  optional fifth section, `## Sources`: per-source `S-nnn` IDs (the never-reuse
  rule applies), a head line splitting on ` -- ` at most twice (id, label,
  target), and up to four field lines riding on indented continuation lines,
  which every existing reader already skips -- `modified:` (the last-modified
  value the source's own system reports, stored verbatim), `read:`, `covers:`
  and `does not answer:`, the field that saves the most re-reading. The frozen
  entry-grammar split bound is untouched, an absent field means unknown and is
  never invented, and `modified:`/`read:` move only together, on an actual
  re-read -- updating the baseline without one would erase the very signal it
  carries. The new `/daikenja:project-sources` skill -- the mirror image of
  `project-catchup`, which reports what Daikenja itself wrote -- compares each
  stored `modified:` against what the system reports now (a comparison for
  difference, not date arithmetic, so revision numbers work too), degrades to
  per-source notices when a connector is missing, and on approval records a
  re-read through `project-log` (`~S-nnn`, writer `project-log via
  project-sources`). `project-log` registers sources, adds the heading with
  the first one, and never fetches a target; `project-summary` lists sources
  without querying anything; `project-catchup` resolves `S-nnn` IDs in its
  delta. A ledger without the section is complete as it stands and no skill
  reports the absence. The documents a source points at stay outside every
  skill's write scope, per the row `config-writers.md` now states explicitly
  (`docs/ledger-format.md` § File skeleton and § Section: Sources,
  `docs/reading.md`, `docs/config-writers.md`, `docs/config-resolution.md`,
  `skills/project-sources/SKILL.md`, `skills/project-log/SKILL.md`,
  `skills/project-catchup/SKILL.md`, `skills/project-summary/SKILL.md`,
  `skills/project-list/SKILL.md`, `templates/ledger.md`, `docs/upgrading.md`,
  `tests/fixtures/sources-ledger.md`) (#70).
- **Meeting attribution now prefers a handle you have already recorded, instead
  of deriving a fresh one from every transcript.** `meeting-review` minted an
  owner token from the speaker label each time, so a colleague recorded in
  `personas.md` under a different handle gained a second spelling on every
  meeting -- and the check added alongside `Known as` could only report that
  after the fact, on every run, until somebody fixed it by hand. § Step 4:
  attribute now looks the speaker up first, by persona section heading or by any
  identifier in that persona's `Known as`, and attributes the entry to the
  handle recorded there; deriving from the label stays the fallback and stays
  the common case. Where two personas could both be one speaker it does not
  guess -- the label wins and the report says which two, in one line under
  `Notes`, as it does whenever a resolved handle is not what the label would
  have produced. `personas.md` is still optional prose and still not a roster: a
  speaker missing from it is the normal case, it is never written from here, and
  `project-log`'s check is unchanged and still reports whatever this step could
  not account for. The three places that described `Known as` as buying one
  check in `project-log` alone now name both consumers
  (`skills/meeting-review/SKILL.md`, `docs/ledger-format.md` § Who an owner
  handle refers to, `skills/remember-persona/SKILL.md`, `templates/personas.md`,
  `tests/fixtures/owner-handles.md`) (#137).
- **The ledger can now say that one entry blocks or contradicts another, and
  that a decision was imposed from outside.** Supersession was the only
  relationship the entry grammar could express, so "this open question
  contradicts that decision" and "this cannot move until that lands" were
  written as prose nothing could read. Both are now **body markers** --
  `Blocked by <id>.` and `Contradicts <id>.` -- literal sentences at the front
  of a body, alongside the `Supersedes D-nnn.` and `Approximate date.` markers
  that already existed and in a fixed order with them. They are deliberately
  **not** a third tail form: the two tails are unchanged, so no body that
  parsed one way before parses differently now, including one containing `->`
  as punctuation. A relationship is recorded on the constrained entry only and
  never on both, since one direction cannot disagree with itself; readers scan
  both. `Imposed.` marks a decision **made outside the group keeping the ledger
  and binding on it**, which changes the correct response from "reopen it" to
  "comply, seek an exemption, or escalate" -- most of the record for anyone
  embedded in a programme they do not control, and previously indistinguishable
  from a call the group made itself. `project-decisions` reports relationships
  one hop in both directions and says when a decision was imposed;
  `project-log` writes a marker **only where the material states it**, never
  from a relationship it inferred, and never against an ID that does not
  resolve. Nothing already on disk changes meaning
  (`docs/ledger-format.md` § Body markers, § Relationships between entries and
  § A decision imposed from outside, `docs/reading.md`,
  `skills/project-decisions/SKILL.md`, `skills/project-log/SKILL.md`,
  `tests/fixtures/ledger-relationships.md`) (#73).

- **An owner handle nobody has seen before is now reported before it is
  written.** `project-log` checks each entry's owner against the handles that
  ledger already uses and -- only for one it cannot account for -- against
  `personas.md`, then says so in one line inside the proposal it was already
  showing, naming an existing handle that plausibly means the same person when
  there is one. `@priya` and `@priya.nair` sitting in one ledger was previously
  invisible to every skill, including the audit. It is a notice and nothing
  else: never a block, never a rewritten handle, never a write to
  `personas.md`, and `@unassigned` is never reported. To give a handle
  something to resolve against, `personas.md` gains an optional **`Known as`**
  field -- full name, other handles, chat ID, email address -- written by
  `remember-persona` alone and only from identifiers the user actually stated,
  never derived from a name. Nothing already on disk changes meaning: a
  personas file without the field, or no personas file at all, narrows the
  comparison to the ledger and says so in the same line
  (`skills/project-log/SKILL.md`, `skills/remember-persona/SKILL.md`,
  `templates/personas.md`, `docs/ledger-format.md` § Who an owner handle refers
  to, `tests/fixtures/owner-handles.md`) (#74).
- **`tests/check-invariants.py` now checks the backfill fixture against the
  ledger contract**, replaying `tests/fixtures/ledger-backfill.md`'s two bulk
  writes through the insert rule `docs/ledger-format.md` states, and its
  Changelog lines through the continuation-join and range expansion it defines.
  That rule is the only part of the ledger contract that is arithmetic rather
  than judgement, which is what makes it worth a script; every other fixture in
  `tests/` is still exercised by hand, and this does not change that. Verified
  by mutation rather than assumed: a swapped entry, a backwards range, a range
  crossing sections, and a well-formed line filed as malformed are each caught
  (#71).
- **A project may now span several directories, or none at all.** `projects:`
  gains `paths:`, a list; `path:` is its single-value form and keeps working
  exactly as it did, so every configuration already on disk resolves
  identically. Directory matching runs across every path of every entry,
  longest prefix still winning. An entry with no paths -- `paths: []` -- is
  legal and means the project is reachable only by name, which is what a
  programme spanning a wiki, a tracker and a chat space needs: before this it
  had to be recorded against whichever folder happened to be open. The project
  root, which a relative `ledger:` resolves against, is the **first** path in
  the entry rather than the path that matched, so one project keeps one ledger
  from every direction, and a pathless project keeps one by pairing `paths: []`
  with an absolute `ledger:` (`docs/config-schema.md` § Schema and § Field
  notes, `docs/config-resolution.md` § Finding the project and § Finding the
  ledger, `templates/daikenja.yaml`) (#68).
- **The four read skills take an optional project name.**
  `/daikenja:project-summary harbor-rollout` reads that project from anywhere
  on disk. A named key is decisive: it skips directory matching entirely and
  **never** falls back to the current directory, because an answer about the
  wrong project reads exactly like a right one. An unknown key stops and lists
  the registered ones. The rule lives once, in `docs/reading.md` § Step A0, and
  the four skills defer to it. `project-log` and `setup-project` deliberately
  do not take a key: a name does not say which of a project's roots a write
  belongs in (#68).
- **`/daikenja:project-list`**, the index read back: every registered project,
  its paths, which one the current directory resolves to, and whether each
  ledger actually exists. It also reports ledgers found on disk that no entry
  points at -- what a person is left with after logging decisions from the
  wrong directory -- through a bounded scan that says where it looked. It is
  read-only, and names the skill that fixes each finding rather than fixing
  anything itself (#68).
- **A project's `ledger:` key now accepts an absolute path**, not only a path
  relative to the project's `path`. A project with no repository of its own
  -- work tracked across a wiki, a chat space or a ticket system -- has no
  natural folder for its ledger to sit in, and previously had nowhere else to
  put it. The recommended convention for that case is
  `~/.claude/daikenja/ledgers/<project-key>.md`. The `drive:` form is
  deliberately not extended to `ledger:` -- a ledger is written far more often
  than `personas.md` or `writing-style.md`, and "a ledger found on disk wins
  over the config" has no meaning for a file that is not on disk
  (`docs/config-resolution.md` § Resolving `ledger` and § Finding the ledger,
  `docs/ledger-format.md` § Location, `docs/reading.md` § Step B,
  `skills/project-log/SKILL.md`, `skills/setup-project/SKILL.md`,
  `templates/daikenja.yaml`) (#69).
- **An approximate date has a marker.** An entry whose date the source never
  recorded opens its body with the literal `Approximate date.` and says where
  the approximation came from. The user's approximation is normalized to the
  first day of the coarsest unit they gave, and the proposal states the
  derivation before the write. This does not weaken the rule that a date is
  never invented -- `project-log` still refuses to choose one, to fall back to
  today, or to read one off a file's timestamp, and an entry the user cannot
  even approximate is still dropped. What it adds is somewhere for a run to go
  once the user does supply an approximation, instead of stalling
  (`docs/ledger-format.md` § Approximate dates,
  `skills/setup-project/SKILL.md` Step 4c) (#71).
- **A Changelog summary may be compacted, losslessly, two ways.** Consecutive
  IDs taking the same verb become a dense range (`+D-004..D-007`), and a summary
  too long for one line continues on lines indented two spaces -- which is what
  makes context links readable, since a link is named by its quoted label and
  has no order to range over. A bulk write that produced a nine-hundred-character
  unbroken line now produces a readable one naming exactly the same changes.
  `project-catchup` joins continuations and expands ranges before computing its
  delta, and `docs/reading.md` requires that of every read skill: a compaction a
  skill cannot read would drop changes from the report with nothing saying so
  (`docs/ledger-format.md` § Compacting a long summary,
  `skills/project-catchup/SKILL.md` Step 3) (#71).
- **`tests/fixtures/ledger-backfill.md`**, three hand-run walks over one ledger:
  a bulk write of entries older than everything already in the file, a second
  bulk write three days later that supersedes an entry the first one wrote, and
  a `project-catchup` run that has to recover twelve changes from two compacted
  lines. Its "what must not happen" lists carry the weight -- a sparse range, a
  renumbering and an invented date are each shown as the wrong answer (#71).
- **`daikenja.yaml` now records which version of Daikenja last wrote it**, in a
  top-level `daikenja_version` key. It sits at the top level rather than under
  `profile:` because it describes the file, not the person -- a profile key
  would imply it is a setting the user chose. An absent or empty value is a
  legal state meaning "written before this key existed", never an error, so no
  configuration already on disk becomes invalid. Until now nothing on a user's
  machine recorded this, so a release that changed something they already had
  simply landed and they found out when it stopped resolving. That has already
  happened once: the five skills renamed in 0.3.0 were handled by shipping the
  change before anyone was using it, which is timing, not a mechanism
  (`docs/config-versioning.md` § Version marker and upgrades,
  `templates/daikenja.yaml`) (#67).
- **`docs/upgrading.md`**, the document that says what a user has to do when a
  release changes something already on their disk. One file, newest-version
  first, one section per version that needs action and nothing at all for a
  release that needs none. Each section states the same five things: what
  changed on disk, what happens if the user does nothing, the exact edit as
  before-and-after, whether `setup-user` can make it, and whether it is
  reversible. It does not duplicate `CHANGELOG.md` -- the changelog records
  *what changed*, this records *what you must do about it*, and two files
  holding different facts do not drift the way two files holding the same fact
  do. It ships with the 0.3.0 skill rename as its first real section (#67).
- **`setup-user` Step 2, the upgrade branch** -- the only place in Daikenja
  where an existing configuration is migrated, and no new skill. It runs after
  Step 1's read and before anything is written, because every step below it
  assumes the current schema and a file that does not parse has to stop the run
  first. On a version match it is a silent no-op, so an ordinary re-run reads
  exactly as it did before. When the recorded version is behind, it shows the
  applicable `docs/upgrading.md` sections oldest-first, proposes the edits it
  can make, and writes on approval -- stamping `daikenja_version` in the same
  edit. Declining writes nothing and deliberately does not stamp, so the notice
  keeps saying the upgrade is outstanding; a version *ahead* of the installed
  one is never stamped backwards, which would destroy the only record that a
  newer version had been there. It never edits a ledger: `project-log` remains
  the single writer of ledger content and an upgrade step touching one is
  reported rather than performed (`skills/setup-user/SKILL.md`) (#67).
- **A one-line version-mismatch notice wherever the configuration is read.**
  It names both versions and `/daikenja:setup-user`, never blocks the run it
  appears in, and is what makes the upgrade branch get reached at all -- nobody
  re-runs setup after an upgrade unless something tells them to. It fires only
  when `docs/upgrading.md` actually names a version later than the recorded one,
  so a patch release that changes nothing on disk stays silent; a line that
  fired on every bump would teach the user to ignore the one that matters. The
  rule is defined once in `docs/config-versioning.md` and inherited rather than
  restated, since a rule copied into a dozen skills drifts a dozen ways
  (`docs/reading.md`, `skills/project-log/SKILL.md`,
  `skills/setup-project/SKILL.md`) (#67).
- **A ledger missing one of its four required sections now has a defined
  reader behaviour.** The stop rule existed only for `project-log`'s write
  path; the five read skills shared a contract that never mentioned the case,
  so each session improvised -- report and continue, stop, or silently treat
  the section as empty -- and a user repairing a file got a different story
  from every command. `docs/ledger-format.md` § Reading rules gains rule 8: a
  read skill reports which heading is missing, then asks the user whether to
  continue over the sections that are present, and waits for the answer.
  `/daikenja:project-log` is named as the repair path. `project-log`'s own
  hard stop on the same defect is unchanged, and the rule does not reach
  `## Sources`, whose absence was already not a defect
  (`docs/ledger-format.md` § Reading rules, `docs/reading.md` § Step C) (#158).

### Removed

- **claude.ai / Chat / Cowork support is removed. Daikenja is Claude Code
  only.** The same six skills were being delivered twice -- once as the local
  plugin, once as zips uploaded to claude.ai Skills -- and account-side skills
  and plugins are also materialized into Claude Code desktop sessions, so the
  duplicate showed up under two different namespaces there with no setting
  able to suppress it (`skillOverrides` is a confirmed no-op for this,
  anthropics/claude-code#50631). There is also no per-surface scoping
  mechanism anywhere a plugin could use to keep the two disjoint. Removed:
  `scripts/build-claude-ai-skills.py` and the invariant that ran it; the
  claude.ai upload instructions in `README.md`, replaced with one line stating
  the supported surface; the detailed claude.ai limitations in
  `docs/future-work.md`, reduced to one paragraph; the `dist/` build output and
  its `.gitignore` entry. Google Drive support for your own files (`personas.md`,
  `writing-style.md`) is unchanged and continues to work from Claude Code. If
  you previously uploaded the six writing skills to claude.ai Skills, delete
  them there -- they will keep duplicating into Claude Code otherwise. Resolves
  #191 (#198).

### Changed

- **License changed from MIT to FSL-1.1-ALv2** (Functional Source License).
  Every use stays free except offering the plugin in a competing commercial
  product, and each release automatically becomes Apache-2.0 two years after it
  is made available. Versions released before this change remain MIT.

- **`project-gaps` now says what is blocking an item it reports**, naming the
  blocker topic-first with its ID and whether that blocker is itself still
  open -- an item waiting on something already resolved is the case worth
  seeing. **Its filter is unchanged**: unowned or past `stale_after_days`, on
  `- [ ] ` lines in Open items and nothing else. Being blocked is not a gap and
  never becomes one, and an unowned decision -- including one marked
  `Imposed.` -- is still never reported, because `<owner>` on a decision is
  attribution rather than accountability. What an imposed decision creates on
  this side is work, which is an Open item the existing filter already audits;
  `project-log` offers to raise it when the decision is written and never
  writes one unasked (`skills/project-gaps/SKILL.md`,
  `skills/project-log/SKILL.md`) (#73).
- **`project-log` now reads `personas.md`, so a `drive:` pointer that fails can
  stop a run that would previously have written.** The stop is the one already
  in `docs/config-resolution.md` § Failure behavior -- a pointer the user
  configured and that cannot be reached is a failed request, not an unset key,
  and never degrades to the local default. What is new is that `project-log` is
  now subject to it. The reach is deliberately narrow: the check consults
  `personas.md` only for a handle the ledger cannot already account for, so a
  run naming only owners that ledger has seen writes normally whatever the
  pointer does. When it does stop, it stops before writing and shows the
  proposal, so nothing is lost (#74).
- **A Changelog summary item that looks like a range and cannot be expanded**
  -- endpoints in two different sections, or running backwards -- is now
  covered by `docs/ledger-format.md` § Reading rules as rule 5: report the
  line, skip that item, never expand it partially. It had been stated only in
  `project-catchup`'s failure table, which is a skill restating a property of
  the format -- the layering this repo's rules forbid, and the reason Option B
  was rejected on #71 in the first place. The old rule 5 is now rule 6; the
  only rule the repo cross-references by number is rule 3, which did not move
  (#71).
- **An approximate date is never written on `project-log`'s same-turn dictated
  path.** The marker's contract states the normalization *before* the write,
  and the dictated path has no proposal -- it writes first and shows the lines
  afterwards, while its condition 3 admitted "a date the user gave". Since
  "some time in March" becomes a real date only by a derivation the user should
  approve rather than be shown, a run needing the marker now proposes and waits
  like any other (#71).
- **`stale_after_days`' field note says again what a backfill does to it.**
  Splitting `config-contract.md` into focused documents (#130) carried the note
  over in its pre-#128 wording, dropping the two sentences saying a backfilled
  item dated to its true origin is stale the moment it lands. Restored in
  `docs/config-schema.md`, which is where that note now lives (#71).
- **The ledger's ordering rule is now a position, not a location.** A new entry
  goes directly above the first entry whose date is the same as or older than
  its own, and at the end of the section when there is none. For an entry dated
  today -- every entry an incremental write produces -- that resolves to
  directly under the H2 heading, so nothing about an ordinary `project-log` run
  changes. It only differs for a backfill, where the old wording ("insert
  directly under the H2 heading") broke newest-first on the very first entry
  and left each session to invent its own way out
  (`docs/ledger-format.md` § Ordering, `skills/project-log/SKILL.md` Step 7)
  (#71).
- **A written ledger entry is never renumbered**, stated outright rather than
  left to be derived from the Changelog-completeness rule. IDs are allocated in
  proposal order and carry identity; the date field carries chronology. A
  backfill decorrelates the two on purpose, and a second backfill arriving later
  would break any attempt to keep them aligned anyway
  (`docs/ledger-format.md` § IDs, `skills/project-log/SKILL.md` Step 4) (#71).
- **`docs/config-contract.md` split into five focused documents** --
  `config-resolution.md` (the resolution core: location, lookup order,
  precedence, voice layering, failure behavior), `config-schema.md` (the
  key-by-key schema, field notes, worked examples), `config-writers.md` (who
  writes what), `config-drive.md` (Google Drive pointer mechanics), and
  `config-versioning.md` (the `daikenja_version` marker and upgrade path).
  Every skill's Step 0 pre-read now names only the sections it actually uses,
  instead of the whole 611-line contract -- `project-gaps` now loads 148 lines
  instead of 611. No documented behavior changed; only which file a skill
  reads and how the sections are grouped.

- **`setup-project` asks whether a directory is a new project or another root
  of one already tracked**, and appends to that entry's `paths` when it is the
  second. Appending never reorders the list, since the first path is where the
  ledger lives; an entry in the `path:` scalar form is converted to a list with
  the existing value first, and the proposal says so. It can also register a
  project with no directory at all, and never invents a path to fill that gap
  (#68).
- **Upgrade notes are written as-you-go, exactly like changelog entries.** A
  pull request that changes the `daikenja.yaml` schema, the ledger grammar or
  location, a skill name, or any path the plugin reads adds its section under
  `## [Unreleased]` in `docs/upgrading.md` in the same commit; the release only
  **promotes** that heading. A release that had to reconstruct what was
  breaking across a whole batch would get it wrong, which is the same version
  drift the changelog rule already exists to prevent. `scripts/prepare_release.py`
  promotes the heading when there is one and treats its absence as the normal
  case rather than an error -- unlike the changelog, where every release has an
  entry -- while a heading left behind with an empty body is an error, since
  shipping a version section with nothing under it tells the user a migration
  exists when none is written. `release-prepare.yml`'s `git add` now includes
  the file, without which an automated release would promote nothing
  (`CONTRIBUTING.md`, `CLAUDE.md`, `AGENTS.md`) (#67).
- **Issue filing now has a floor: describing it must cost less than doing it.**
  § When to file scoped its trivia rule to work "you would just fix in the
  current change", which left a mechanical follow-up noticed *outside* the
  current change with no path but a full four-section body, a provenance line
  and a board decision -- routinely more writing than the fix. A session that
  spots a handful of one-line corrections now offers to make them on a short
  branch, and files only when the maintainer declines or the item needs a
  decision, a discussion or another session. The section also states that fixing
  it now is not free either, so the two costs get compared rather than one being
  assumed (`.claude/reference/github-issues.md`).

- **The release scripts derive `owner/repo` instead of hardcoding it.**
  `scripts/changelog_lib.py` gains a `repo_slug()` helper that reads
  `GITHUB_REPOSITORY`, which Actions always sets, and falls back to the origin
  remote for local runs; `scripts/prepare_release.py` and
  `scripts/changelog_section.py` call it in place of their
  `REPO = "by-carlos/daikenja"` constant. Every generated link is unchanged,
  because that variable resolves to the same slug in this repository's own
  workflow runs. The point is portability: `by-carlos/plan-staged-rollout` now
  runs the same pipeline, and the hardcoded slug was the only thing that made
  the three script files impossible to keep in step. Two of the three are now
  byte-identical between the repositories and the third differs only in
  docstrings.

### Fixed

- **Two walks of the owner-handles fixture read as the same case.** Once #156
  put walk 3 on the same-turn path, walk 8's heading -- "a dictated write
  carrying a new handle" -- described walk 3 just as accurately, leaving
  nothing in the headings to say why the file has both. Walk 8 is now titled
  for the job only it does, "why the notice does not demote a dictated run";
  its body and expectations are unchanged. The fixture's `Depends on:` line
  also gains `config-resolution.md "Failure behavior"`, the rule walk 7's stop
  actually rests on and the one section its expectation cites in prose but the
  header did not name (#156).
- **`preflight` asked the sender to supply facts that either weren't missing or
  weren't needed.** Step 3 treated every failing substance check as a content
  gap -- "the missing piece is a fact only the user has" -- but two of the six
  checks don't fit that mold. A check-4 failure over a compound ask (two asks
  tangled into one line) needs no new fact, only a split; and a check-6 hit
  (the question is already answered) fails by finding an answer, not by
  missing one. Both used to land in the `Needs you` list as if the sender had
  left something out. Step 3 now routes by failure kind: checks 1, 2, 3 and 5
  stay content gaps; a check-4 compound-ask failure is fixed directly in
  Step 7 as an ordinary wording fix and reported there, never as a question; a
  check-6 hit reports the pre-existing answer topic-first with its ledger ID
  in parentheses and asks only whether the draft should defer to it. The
  `preflight-recipient-conflict.md` fixture's second seeded conflict --
  Milim and Gabiru asked different things in the same closing line -- is
  re-staged to match: it is the check-4 wording fix above, not a
  recipient-versus-recipient conflict, and must not surface as one
  (`skills/preflight/SKILL.md`,
  `tests/fixtures/preflight-recipient-conflict.md`,
  `tests/fixtures/sample-drafts-preflight.md`, `tests/README.md`) (#161).
- **A pathless project could be registered and read but never written to.**
  `docs/config-resolution.md` and `docs/config-schema.md` document `paths: []`
  plus an absolute `ledger:` as how a project with no directory of its own --
  work tracked across a wiki, a tracker and a chat space -- keeps a ledger, and
  the five read skills already reached such a project by key. `project-log`
  Step 2 skipped any pathless entry outright and took no key at all, so the
  ledger could be created and browsed and never grow. Step 2 now accepts a
  project key too, but narrowly: only when the named entry has no paths, the
  one case a key alone is unambiguous about where the write belongs -- any
  other key is refused with the same multi-root rationale the read skills
  already use, and never falls back to the directory you happen to be
  standing in. The resolved ledger is the entry's absolute `ledger:`; a
  pathless entry with a relative or absent one is a config error, named and
  stopped rather than guessed at. Step 3's unconditional home-directory
  refusal now checks the directory the ledger would actually land in rather
  than "the current directory you are standing in," so a `ledger:` pointer
  that resolves straight into `~` or `~/.claude` still refuses, key-resolved
  or not (`skills/project-log/SKILL.md`, `docs/config-resolution.md`,
  `docs/config-schema.md`, `tests/fixtures/project-resolution.md`) (#160).
- **A meeting reviewed after the fact got entries dated to the review, not the
  meeting -- silently.** `meeting-review` handed `project-log` classified
  entries with no date, and `project-log` dated an ordinary write to today by
  default; a transcript reviewed a week late landed a week young against
  `stale_after_days`. `meeting-review` Step 6 now carries the meeting's own
  date in the handoff -- taken from whatever the material states, never
  invented, and stated as unknown when the material never gives one --
  and `project-log` gains a rule treating a handed-over meeting date like a
  user-supplied one, falling back to its existing ask / `Approximate date.`
  machinery when none was handed over. Separately, `meeting-review` Step 4
  never stated how a decision's owner is derived; it now names the rule the
  Step 5 report template and `ledger-format.md`'s Section: Decisions already
  implied -- whoever closed the decision out loud (#159).
- **Four skills handled a missing local `writing_style`/`personas` file four
  different ways, all citing the same contract.** `docs/config-resolution.md`'s
  failure table said a pointed-at local prose file that's missing gets "one
  notice naming the path, then continue" -- but `compose` was silent for
  `personas` while noticing for `writing_style`, `preflight` was silent by
  design ("the Reviewers: line already names what ran"), and
  `learn-voice`/`remember-persona` retried at the tool's default path instead,
  an undocumented redirect that risked silently splitting a user's prose
  across two files. The contract now distinguishes an absent key (unchanged:
  default path, scaffolded on first use) from a *configured* pointer that
  fails to resolve, and states two things it did not before: a skill may
  substitute an equivalent disclosure already required elsewhere in its own
  report for the standalone notice (`compose` and `preflight` now cite this
  instead of restating it), and a writer skill facing its own unresolvable
  local pointer stops -- write nothing, never redirect to the default path --
  exactly as it already does for a broken Drive pointer. `learn-voice` and
  `remember-persona`'s behavior changes; `compose` and `preflight`'s wording is
  clarified to match what they already did (#157).
- **The owner-handles fixture contradicted itself about whether a new handle
  holds up a dictated write.** `tests/fixtures/owner-handles.md` walks 3 and 6
  said the write "proceeds on approval" and walk 7 inherited that framing,
  while walk 8 took a message of the same shape and correctly said the entry
  is written in the same turn. Every message in walks 1-8 is dictated and
  `skills/project-log/SKILL.md` § Say when a handle is new states that the
  check "produces a notice, not a question, so it does not fail condition 3"
  -- so the three walks were teaching the wrong side of a boundary the skill
  had already settled in #74. Walks 3 and 6 now assert the same-turn path with
  the notice shown beside the written lines, walk 7 keeps its stop but shows
  the lines that would have been written rather than "the proposal", and the
  file's opening now says the same-turn path is the baseline across walks 1-8
  and that walks 9-11 never take it because they enter from another skill.
  Walk 8 and the skill are unchanged (#156).
- **`project-log`'s classify step had no test for telling a source from a
  context link.** Since the ledger learned to track source documents, a link
  in pasted material has two possible homes, but the classify bullet only
  named the source case and the distinguishing rule lived unreferenced in
  `docs/ledger-format.md`. Two runs could classify the same link differently
  depending on which document the session happened to weight. The bullet now
  states the test inline -- tracked from it and staleness matters: a source;
  a useful address: a context link; the material doesn't say: ask -- and
  `tests/fixtures/sample-thread.md` and `dictated-log-requests.md` scenario 4
  now name the choice and its resolution (#155).
- **`project-log`'s missing-section stop reported only the first defect it
  found.** A ledger missing one of the four required H2 sections stops the
  run, but the failure table's wording said only to name the missing section
  -- read literally, a ledger that was also malformed elsewhere got that one
  defect reported and the rest silently dropped when the run stopped. The row
  now says to report any other defect already seen while reading the whole
  ledger alongside the stop; the run still writes nothing (#150).
- **`project-decisions` missed a broken supersession pair when queried from
  one particular side.** Step 4 checked whether the matched entry's own tail
  claimed supersession, or whether another entry's body named the matched
  entry -- but not the mirror case, where another entry's tail names the
  matched entry without the matched entry's body confirming it. A user
  querying that side got a clean "no history" answer for a decision the
  ledger format's own mismatch rule says should be flagged. Step 4 gains a
  third bullet for that direction.
- **`project-summary` and `project-catchup` could drop the one word that
  changes the correct reaction to a decision.** Both reword entries
  topic-first rather than quoting them, and neither Step 0 named
  `ledger-format.md` § Body markers, so an entry carrying `Imposed.`,
  `Blocked by <id>.` or `Contradicts <id>.` could lose that marker in exactly
  the two reports a newcomer with no prior context reads. `project-summary`
  also had no failure row for a marker naming an ID that does not resolve,
  unlike its sibling read skills. Both skills now read § Body markers, say a
  decision carrying `Imposed.` is reported as imposed, carry a `Blocked
  by`/`Contradicts` marker into the reworded line, and `project-summary`
  reports a dangling marker reference the same way `project-decisions` and
  `project-gaps` already do (`skills/project-summary/SKILL.md`,
  `skills/project-catchup/SKILL.md`) (#146).
- **`templates/ledger.md` shipped a live `## Sources` heading the format
  contract says must not exist yet.** The section's own commented-out example
  lines were correctly hidden, but the heading above them was not, so every
  ledger scaffolded from the template was born contradicting
  `docs/ledger-format.md`'s "the heading is never added on its own" rule and
  `docs/upgrading.md`'s "four sections you have today" description of an
  unmigrated ledger. The heading is now commented out like the rest of the
  section; `project-log` still adds it, live, together with the first
  recorded source (#144).
- **`build-claude-ai-skills.py` failed on a fictional example path and shipped
  no `remember-persona.zip`.** The `DOC_REF` regex that walks doc-to-doc
  references matched inside fenced code blocks too, so the invented
  `./docs/legacy-schema.md` Context-links line in `docs/ledger-format.md`'s
  worked example was read as a real reference to resolve. The scan now strips
  fenced code blocks before applying `DOC_REF`, so a worked example can use a
  plausible-looking path without tripping the build (#143).
- **`project-log`'s home-directory refusal is unconditional again.** The
  registered-project exemption added alongside the `ledger:` pointer change
  was scoped to the whole of Step 3, which also disabled the refusal that
  stops a ledger being scaffolded in `~` or `~/.claude`. Because project
  matching takes the longest prefix and `daikenja.yaml` is hand-editable, an
  entry whose `path` is the home directory's parent made the home directory
  resolve to a project and silently bypassed the guard. The exemption now
  covers only the `.git`/`.daikenja/` heuristic it was meant for, which is
  what a project with no repository of its own actually needs
  (`skills/project-log/SKILL.md`, `tests/fixtures/ledger-location.md`
  Config E) (#69).
- **`tests/fixtures/ledger-location.md` Config D asserted the wrong outcome.**
  It described `project-log` scaffolding into an absolute path on a volume
  that does not exist, where the skill's own failure table says an unwritable
  ledger path is a stop. It now splits the writable and unwritable cases and
  states the stop, since a fixture encoding the wrong expectation is worse
  than no fixture (#69).
- **Three write-scope references still said the ledger is always
  `<project>/.daikenja/ledger.md`** -- `project-log`'s frontmatter `writes:`
  key, `docs/config-writers.md` § Who writes what, and `README.md`'s file
  table. All three now say the ledger is wherever `ledger:` resolves to, with
  that path as the default (#69).
- **Plugin author name corrected to "Carlos Eng"** in
  `.claude-plugin/plugin.json`, which was showing the shortened "Carlos" in
  the plugin marketplace listing.

- **Three stale references left behind by earlier renames.**
  `docs/reading.md` still named `project-log` as the skill that registers an
  unregistered project; it now names `setup-project`, matching
  `docs/config-resolution.md` and `skills/project-log/SKILL.md`.
  `templates/daikenja.yaml` still called the checkpoint-writing skill
  `catchup`; it now says `project-catchup`, matching the 0.3.0 rename.
  `.gitignore` now excludes `__pycache__/`, since both
  `tests/check-invariants.py` and `scripts/prepare_release.py` leave one behind
  in the working tree.
- **Invariant (d)** in `tests/check-invariants.py`: `docs/upgrading.md`'s
  version headings are well-formed semver, newest-first, and each names a
  version `CHANGELOG.md` also records. `setup-user` applies those sections in
  the order it reads them, so an out-of-order heading migrates in the wrong
  sequence. The rule that matters most -- that a pull request touching
  user-side data adds a section -- is deliberately **not** checked: whether a
  diff changes something on a user's disk is a judgement, not a pattern, and a
  check that guessed would either pass everything or block everything. The
  docstring says so rather than adding a check that does not check (#67).
- **`tests/fixtures/setup-user-upgrade.md`**, five synthetic configurations
  with the walk each is for -- no version key, an older version, the current
  version, a file that does not parse, and a version ahead of the installed one
  -- plus walks of a read skill and `project-log` over the older-version file
  (#67).
- **Eight small self-contradictions across five skills and two docs.**
  `doc-review`'s cap sentence claimed parity with `self-review`'s tone-scaled
  cap when its own cap is a flat 5; it now says so without claiming parity.
  `doc-review`'s report closed with its summary line instead of leading with
  it, unlike every other reporting skill. `project-decisions`' Step 6 example
  named an ID bare and showed a second hop past the one hop Step 5 allows.
  `project-gaps`' example override used the same value as the profile
  default, showing nothing. `config-drive.md` named only `remember-persona`
  as a prose writer where `config-writers.md` also names `learn-voice`.
  `project-log`'s Step 1 input list was missing the fifth kind ("material
  handed over by another skill") that a later step already depends on.
  `docs/reading.md` scoped its shared mechanism to five read skills while
  `preflight` also reads through it, for lookup. `setup-user`'s Step 2 never
  said whether "section" meant a version heading or one change note under it,
  so a heading with several notes could migrate only the first (#151).
- **`project-list` promised a named-project filter no step implemented.** The
  failure table said naming one project narrows the report to that entry, and
  `config-resolution.md` already listed `project-list` as a key-accepting
  skill, but the frontmatter description never advertised the key and no step
  resolved or acted on one -- unlike the five read skills, which all defer to
  `docs/reading.md`'s Step A0 for the same resolution. `project-list` gains a
  Step 1a that resolves a given key per `config-resolution.md` § Finding the
  project (decisive, no directory fallback, unknown key lists the registered
  ones), and Steps 2-4 now narrow to that one entry -- including scoping the
  unregistered-ledger scan to the entry's own paths instead of the current
  directory, since a keyed lookup may run from anywhere (#154).

### Documentation

- **The ledger's known limitations now say plainly that it tracks ownership
  and staleness, not severity.** `project-gaps` filters only on whether an
  item is unowned or stale, so an item that blocks everything but is owned and
  recent is invisible to the audit, while a cosmetic item that has merely sat
  is reported. `docs/future-work.md` § The ledger names this as current
  behaviour, and `project-gaps`'s own framing now says the same thing in one
  line so a reader of a report is not left inferring it
  (`docs/future-work.md`, `skills/project-gaps/SKILL.md`) (#72).
- `README.md` now says seventeen skills ship, matching the `skills/`
  directory; it previously stated two different, both wrong, counts.
  `tests/README.md` now lists `dictated-log-requests.md`, `ledger-location.md`
  and `sources-ledger.md`, all present in `tests/fixtures/` and previously
  unindexed, and its `self-review` fixture entries now say that walking them
  needs a scratch `daikenja.yaml` whose `profile.name` matches the fixture
  cast and whose `norms_doc` points at `self-review-norms.md`, never a live
  configuration (#148).
- `CONTRIBUTING.md` now records a shared-document size review trigger: a
  `docs/` file read by more than three skills that crosses roughly 500 lines
  prompts a split review on its next change, outcome allowed to be "no
  split". The trigger came out of a cost measurement on #117
  (`docs/ledger-format.md` growing 328 to 773 lines in two days while seven
  skills read it in full) but had lived only in that closed issue's comment
  until now (#153).

## [0.5.1] - 2026-08-20

### Added

- Two GitHub Actions workflows automate the release sequence `CLAUDE.md`
  documents by hand: `release-prepare.yml` (`workflow_dispatch`, with a
  `bump` input that defaults to inferring minor-vs-patch from whether a
  `feat` commit landed since the last tag) bumps `version` in
  `.claude-plugin/plugin.json`, dates the `CHANGELOG.md` entry, and opens a
  PR against `main`; `release-publish.yml` (on push to `main`, gated on the
  plugin version having actually changed) tags the release, cuts the GitHub
  release from that version's changelog section, and fast-forwards `release`.
  Both need a `RELEASE_TOKEN` repository secret, since the default
  `GITHUB_TOKEN` can neither update `release` under its ruleset nor open a PR
  that `ci.yml` will run checks against -- setting that secret up is a
  repository-settings change left to the maintainer, so both workflows are
  inert until it exists and the manual sequence stays the fallback. The
  version-bump and changelog-rotation logic lives in
  `scripts/prepare_release.py` and `scripts/changelog_section.py` (#113).

### Fixed

- `CLAUDE.md`'s documented recovery command for the last release step,
  `git push origin vx.y.z:release`, was wrong: tags in this repo are
  annotated, so the command asks GitHub to point a branch at a tag object and
  is rejected with `remote: fatal error in commit_refs`. It now reads
  `git push origin 'vx.y.z^{}:release'`, which peels the tag to its commit
  first, with a note that the quotes are required in PowerShell since `^` is
  its escape character. Found the day this bit: the 0.5.0 release looked
  complete from every trace on the repository -- version bumped, changelog
  dated, tag and GitHub release cut -- while `release`, the branch the
  `by-carlos/claude-plugins` marketplace entry actually reads, silently
  stayed on 0.4.0 (#113).
- A person described in material the user pasted could be written into
  `~/.claude/daikenja/personas.md` without being confirmed. The only guard was a
  declaration in the material itself -- `preflight` Step 9 and
  `remember-persona` both refused a person only where the text said it was
  synthetic -- and a draft pasted on its own never says that, so the file this
  tool treats as a record of real colleagues could take on people who do not
  exist, with nothing afterwards to tell them apart. `remember-persona` now
  decides on **provenance** instead: a description the user gave with nothing
  pasted is still a silent append, while one that arrived alongside pasted
  material is offered once and written only on a yes. The test lives in that
  skill alone, so every routing caller inherits it -- `preflight` and `compose`
  now report the outcome (`Learned:` or `Not learned:`) rather than re-deciding
  it, and neither waits for the answer, so a persona still never holds up a
  review or a draft (#96).

## [0.5.0] - 2026-08-20

### Added

- `docs/response-format.md`, a binding contract for how a skill reports to the
  user in the conversation -- the third contract surface next to the ledger
  file (`ledger-format.md`) and drafted messages (`voice.md`). It fixes six
  rules drawn from the first days of live use: the answer or verdict comes
  first, findings are itemised rather than narrated, entries are named
  topic-first with the ID in parentheses, `profile.tone` scales narration
  length in every skill, a clean result is one line, and a coined term is
  defined where it first appears. All fifteen skills now cite it from their
  reading list or output step; the ledger read skills and `project-log` flip
  their reply templates to topic-first entry references, and `self-review` no
  longer moves the verdict to the end in `guided` mode (#97).

- `/daikenja:learn-voice` (**beta**), a slash-only skill that derives a proposed
  `writing-style.md` from writing samples the user supplies. That file was
  created blank and nothing had ever been able to fill it in, so for anyone who
  did not write one by hand the layering contract resolved to the default voice
  and the feature quietly did nothing. The skill works in two passes -- evidence
  with registers and frequencies first, synthesis second -- shows the complete
  proposed file, and writes only what the user approves. It reads only samples
  the user states are their own, stops when authorship in a pasted block cannot
  be separated, stops below a floor of 30 messages rather than describing a
  voice from three, records style and never facts about people or projects, and
  drops any observation that contradicts a `Fixed` rule in `docs/voice.md`
  because such a line would have no effect. A file that already holds content is
  diffed, never overwritten (#58).
- **Why `learn-voice` is marked beta.** Its acceptance surface is a live run, and
  it has not had one. What has been done is a hand-walk of every branch against
  `tests/fixtures/learn-voice-samples.md`, which is how two of its rules were
  found. Until a real run against a real corpus happens, read the proposal
  before approving it rather than assuming the derivation is right, and expect
  the thresholds in Step 2 to move once there is evidence about where they
  should sit (#58).
- `tests/fixtures/learn-voice-samples.md`, 33 of the invoker's own messages
  across four sources and three audiences, with six traits seeded to be found,
  four to be observed and kept out, and two never to be recorded. Four walks
  cover the untouched template, an unseparable block that must be refused, an
  under-the-floor corpus, and a re-run that must diff (#58).
- The writing skills -- `compose`, `doc-review`, `preflight`,
  `remember-persona`, `self-review` and `thread` -- can now be run on
  claude.ai. `scripts/build-claude-ai-skills.py` builds one upload zip per
  skill into `dist/`, carrying the documents and templates each one
  reads and resolving their paths for a surface that has no
  `${CLAUDE_PLUGIN_ROOT}`. Settings come from the `daikenja` folder in Google
  Drive, so nothing needs uploading or keeping in sync. The `project-*` skills
  and `meeting-review` stay Claude Code only by design -- they need the ledger,
  and Claude Code remains the source of truth (#42).
- `remember-persona` appends its entry to the Drive `personas.md` on claude.ai,
  by the replace-and-verify sequence the config contract already defined.
  Verified on 19 August 2026: the template survived byte for byte, the entry
  landed below it with its recorded date, and the superseded copy was trashed
  leaving one file in the folder. The local path is not a fallback there -- the
  filesystem a skill can reach is discarded with the session, so writing to it
  would report a success and lose the prose (#42).
- `docs/future-work.md` records what claude.ai cannot do, measured on
  19 August 2026: no reviewer dispatch, no ledger, no `setup-user`, no syncing
  between surfaces, a separate connector approval per call, and skills that
  need to be named rather than triggered by description on a long pasted
  draft (#42).
- `/daikenja:setup-project`, a slash-only skill that registers the project you
  are standing in. Registering a second repository used to cost a full
  `setup-user` run, questionnaire included, because one skill carried a
  once-per-person job and a once-per-project one. The new skill requires a
  configured `daikenja.yaml`, does the registration idempotently, and offers
  the per-project keys `docs/config-contract.md` defines (`ledger`,
  `stale_after_days`, `norms_doc`) rather than leaving them to be discovered.
  It never writes `last_checkpoint`, which stays `project-catchup`'s (#57).
- **Optional ledger seeding** in the same skill. A project can start from what
  it already has -- a decision log, a wiki space, a Slack channel, a README --
  instead of from an empty file. Its first action is to look for a register the
  project already keeps, because many do, and the documented answer when it
  finds one is that the ledger is the index and those documents are the depth:
  one-line bodies pointing at the record, and source identifiers carried across
  so `ADR-0007` stays citable. Seeding writes nothing itself. Candidates go to
  `/daikenja:project-log` in bounded tranches -- decisions, then open items,
  then context links -- with any unanswered tranche restated before a new one
  opens, so partial approval stays usable at forty entries and a proposal the
  user replied around cannot be mistaken for an approved one. No second
  approval gate is added; `project-log`'s is the gate (#57).
- `tests/fixtures/setup-project-seed.md`, covering a first registration, a
  re-registration of the same path under a user-chosen key, and a seed run the
  user only partly approves, with a source no connector can reach and an open
  item whose date exists nowhere (#57).
- `CONTRIBUTING.md` and `SECURITY.md`, both written for a public repository:
  how to file an issue and open a pull request, the conventions that are easy
  to trip over (voice, ledger format, templates, fixtures), and a private
  disclosure route through GitHub security advisories with an explicit scope
  statement for a plugin that has no server (#15).
- A "This repo is public" section in `.claude/reference/github-issues.md`
  covering the scrub rule and the rendered-body-plus-explicit-OK gate before
  filing, and naming the two things the scrub deliberately does not cover --
  Daikenja's own config paths and the synthetic test fixtures (#15).
- Two hard rules in `docs/voice.md` § Fixed that were written down nowhere:
  **no profanity or slurs** in anything Daikenja generates, with quoted
  material in a pasted draft or a log line still copied across untouched, and
  **no shouting** -- no capitals for emphasis and no stacked exclamation marks,
  since those read as anger whatever the writer intended (#28).

### Changed

- `project-log` gains a same-turn path for dictated facts: when the material is
  the user's own short statement -- typed as the request itself, classification
  settled by their phrasing, every field resolved without a question, and the
  operation byte-determined (new entries, or an ID the user named) -- the skill
  writes immediately and shows the written lines and Changelog line verbatim,
  instead of proposing and waiting. The hard rule is reworded, not weakened:
  never write lines the user has not stated or approved -- a dictation *is* the
  approval, and it holds only while the written lines add nothing the user did
  not say. Threads, pastes, transcripts, bulk backfills, duplicate-check hits
  the user did not name, ledger scaffolding, repairs, and runs entered from
  another skill all keep propose-then-wait. Two more frictions from the same
  live session: all clarifying questions in a run now land in a single round,
  computed once and never re-asked -- a revised proposal re-opens no settled
  question -- and when a written entry points at another project document, the
  confirmation offers the follow-up update instead of declining it (still its
  own approval; companion-document config is deferred to #70). The ledger file
  grammar in `docs/ledger-format.md` is untouched. Walked by hand against
  `tests/fixtures/dictated-log-requests.md` (#99).
- `docs/voice.md` § Absolute dates narrows its `Fixed` core to a hard deadline
  and any reader in another time zone -- both still always get an absolute
  date. A new `## Defaults` rule, § Relative soft deadlines, lets a
  `writing-style.md` entry permit relative phrasing ("ideally by end of day")
  for a soft deadline to a reader who shares the writer's own time zone, with
  the entry carrying the burden of naming that exact scope; a line that just
  says "use relative dates" would reach into the Fixed core, where it still
  has no effect. Follows the structure #66 used to split the spelling variant
  out of a Fixed block. A live session on 18 Aug 2026 saw the user hand-edit a
  drafted "by end of day today, 2026-08-18" to "Ideally by EOD" for a
  same-timezone reader; `compose` logged the preference to `writing-style.md`
  but correctly noted it was inert against the old rule, and predicted the
  same conflict would keep resurfacing. `docs/config-contract.md`'s
  illustrative Fixed-tier example and `templates/writing-style.md` are updated
  to match (#100).
- `docs/config-contract.md` § Who writes what now splits `writing-style.md` into
  creation and content, the same way `personas.md` is split, and names
  `learn-voice` as its content writer. The old row said the file was written by
  the user by hand and that Daikenja never edits it, which a skill that writes it
  would have contradicted -- and the contract wins over a skill, so the skill
  would simply have been wrong. The paragraph next to it fixes what buys each
  write: an appended persona is additive, so it is silent and reported
  afterwards, while a derived writing style replaces the whole file and is
  therefore proposed in full and written only on approval. `setup-user`'s
  never-inspect rule is untouched (#58).
- `preflight` dispatches each reviewer on a model tier matched to what that
  reviewer simulates, rather than running all nine on whatever the session is
  set to. The busy reader and the machine reader take `haiku` -- both simulate
  a *degraded* reader, and a strong model asked to skim does not skim; it reads
  properly and then reports what a skimmer would have missed, which is a
  different and weaker signal. The executive, the tone-sensitive reader and the
  person being asked to do the work take `sonnet`. The fact-checker, the risk
  reader, the subtext reader and the dissenter take `opus`, because they
  simulate a reader sharper than normal. The tiers live in
  `docs/reviewer-personas.md` and nowhere else, so there is no second copy to
  drift; a named addressee inherits the tier of the archetype it embodies, and
  no user setting changes one. `preflight`'s own context is unaffected and still
  wants the strongest model, which is what its Opus notice is about -- that
  notice now says so explicitly. Where nothing dispatches, as on claude.ai, no
  tier applies and the `Reviewed:` line already reports that (#38).

- `docs/voice.md` § Assume the reader is not a native English speaker split its
  last bullet, "International (US) English. Neutral, no regional slang or
  idiom.", into two Fixed rules: neutral English with no regional slang or
  idiom, and holding to one spelling variant consistently within a message
  (never "organize" next to "colour"). Which variant to use is a new
  `## Defaults` rule, § Spelling variant, whose shipped default flips from US
  to Commonwealth/British spelling, on the reasoning that a non-native reader
  was more likely taught Commonwealth spelling than US -- the same premise the
  surrounding Fixed block already rests on. Unlike the other Defaults rules
  audited in #28, this one is replaceable outright rather than narrowing-only,
  since a user writing to a US audience has an equally legitimate claim on US
  spelling. `templates/writing-style.md` now prompts the user to name their
  variant (#66).

- `skills/setup-user/SKILL.md` no longer registers a project. Step 5 is gone,
  the remaining steps renumber, and the skill closes by handing off to
  `/daikenja:setup-project`, so a first-ever run is still one continuous flow
  while a second repository costs only the second skill. Its frontmatter
  `description` and `metadata.writes` now say `profile:` block only.
  `docs/config-contract.md` carries the matching boundary: three skills write
  configuration keys and each owns a different block (#57).
- `project-log`, `project-catchup` and `remember-persona` name
  `/daikenja:setup-project` as the way to register a project instead of
  `/daikenja:setup-user`. `project-log` also stops printing a YAML block for
  the user to paste by hand, since the new skill adds the entry itself (#57).
- `project-log`'s duplicate check gains the criterion it was missing: same
  subject is not the same fact. A standing policy and a project decision stay
  separate entries even when they read alike, and the test is what would have
  to change for each to stop being true. The rule said to compare by meaning
  and gave nothing to compare with, which left the call to whoever was running
  the skill (#57).
- `docs/voice.md` now carries a **substitution floor**: a replacement only
  counts when it is at least as natural as what it replaced, so an idiom with
  no better plain form stays. The idiom rule read as a blanket ban, which is
  what turned "I do not want to kick it off without a heads up" into the
  stiffer "without telling you first". `a heads up`, `a rabbit hole` and
  `catch up` are named as examples that stay, and `docs/reviewer-personas.md`
  binds the non-native readability check to the same floor so `preflight` does
  not flag them (#40).
- `docs/voice.md` is now split into a **`## Fixed`** tier that no user
  `writing-style.md` can switch off and a **`## Defaults`** tier that a user's
  file may narrow or replace, with every rule audited into one of them. Fixed
  takes absolute dates and the whole "assume the reader is not a native English
  speaker" block, which encodes the product premise rather than a taste
  preference and was overridable until now. Defaults keeps the substitution
  floor, the ~300-word length threshold and humor; the floor and humor are
  marked narrowing-only, so a user can tighten them but cannot loosen either
  past a Fixed rule. `docs/config-contract.md`, `templates/writing-style.md`,
  `docs/rewrite-rules.md`, `docs/README.md`, `compose` and `preflight` all
  restate the layering in terms of the two tiers; `compose` had also been
  claiming two non-overridable rules since #23 removed the second one (#28).
- `preflight` now states how the reviewers actually ran, on every report, in a
  mandatory `Reviewed:` line. It previously raised a notice only when dispatch
  was unavailable, which asked it to notice an absence -- across four runs the
  notice appeared twice, and one of the silent runs claimed a fix was
  "confirmed cycle 2" when no reviewer had read the revision. Cycle 2 now
  re-reads in the sequential mode and never confirms. `README.md` and
  `.claude-plugin/plugin.json` drop the flat "Claude Code only" claim for the
  split between the two halves (#42).
- `tests/fixtures/`'s invented people are renamed to a single convention --
  no more real-looking first names next to bare initials. `tests/README.md`
  now states the rule: names come from *That Time I Got Reincarnated as a
  Slime* (《告。》 diablo, benimaru, and friends), not initials or names that
  read as specific individuals. The two load-bearing quirks survive intact:
  `sample-transcript.md`'s three-label trap for one speaker, and the
  `D-003` cross-reference between `sample-ledger.md` and
  `sample-drafts-preflight.md` (#39).
- `.github/workflows/ci.yml` pins every third-party `uses:` reference
  (`actions/checkout`, `actions/setup-python`, `actions/setup-node`) to its
  current release commit SHA instead of a mutable tag, so a repointed tag
  upstream can no longer change what CI runs silently (#22).

### Fixed

- `preflight` and `compose` now name `/daikenja:remember-persona` in the one
  line they already report when a named recipient has no `personas.md` entry,
  instead of reporting the absence and stopping there. Two live sessions on
  19-20 Aug 2026 hit that line and neither pointed at the skill that exists to
  capture exactly what was missing (#102).
- `templates/writing-style.md` no longer tells the user that Daikenja never
  edits this file. That stopped being true when `learn-voice` shipped, and the
  template is the one place a user reads about the file before they own a copy
  of it. It now names the one skill that writes it and the approval that buys
  the write. Templates are copied out and never edited afterwards, so this
  reaches new copies only (#58).
- `docs/config-contract.md` § Finding the current project no longer says that a
  read skill stops when no `projects:` entry matches. It continues, because an
  unregistered project can still have a ledger on disk and a ledger on disk wins
  over the config. That behaviour landed with #47 and updated
  `docs/reading.md` § Step A; the contradicting sentence in the contract was
  left behind, so the two documents disagreed on the branch a reader is most
  likely to check first. The corrected step states the rule and defers the
  branch to `docs/reading.md`, which stays the single home for the shared read
  recipe. No skill behaviour changes -- `project-catchup`'s failure table and
  `project-summary` Step 4 already implement the continue path (#75).
- `docs/future-work.md` and the preflight design spec no longer disagree with
  `skills/preflight/SKILL.md` about whether the no-dispatch reviewer fallback
  has been run against the fixtures. It has -- `dist/claude-ai` zips build
  straight from the working-tree `skills/` and `docs/`, with no marketplace
  cache in between, so the claude.ai runs in #77 genuinely exercised the
  in-context fallback, and claude.ai's total lack of subagents guaranteed
  every one of them hit it. The permanent limitation was never the testing
  gap -- it is that a sequential reviewer has read the ones before it and
  cannot produce isolation, whatever it scores on a fixture. No skill
  behaviour changes (#85).
- `preflight` Step 6 no longer refers a deletion back to the user as a missing
  fact. The test was written as a one-way guard against inventing facts, so an
  ambiguous case had only one safe-looking exit, and a run on 19 August 2026
  asked whether "as discussed" was accurate when the repair was to cut the
  phrase. The step now states both failure directions: a fix that only removes
  or rearranges words already on the page is a wording fix even when the reason
  to remove them turns on something only the sender knows, and a phrase is a
  content gap only when the message needs the absent fact in order to stand.
  The guard in the invention direction is unchanged, and no third
  classification was added. Cutting an unearned "as discussed" or "as you know"
  is the worked example (#79).
- `preflight` no longer pads the report on a draft that has nothing wrong with
  it. The reviewer contract required a finding to quote the span it reacted to
  but never required the fix to be worth making, so a run on 19 August 2026
  returned `ready to send` on the clean control draft and then added a wording
  nitpick and a full rewritten version beside it -- which reads as the original
  having fallen short, whatever the covering sentence says.
  `docs/reviewer-personas.md` now sets a second bar next to the anchor: a
  finding survives only if the draft would land materially worse without the
  fix, and a cost that can only be stated as a possibility is discarded exactly
  as an unanchored finding is. The two always-on checks are bound by both bars
  as well. `preflight` Step 5 discards on either bar and carries nothing
  forward as a nitpick, and Step 10 states what the clean report is: the
  verdict, the original draft and the evidence lines, with no rewrite and none
  offered as an alternative. The anchor rule is unchanged and no draft is
  special-cased (#78).
- `preflight` no longer starts cold when it runs a second time on a revision
  of a draft it already reported on in the same conversation. A live session
  on 19-20 August 2026 saw run one end `needs 3 facts`, the user answer all
  three with explicit directions, and run two end `needs 3 facts` again --
  all new items, with nothing said about which earlier questions were now
  settled, so the two runs never visibly converged. Step 1 now collects the
  user's directions given since the earlier report and states each as
  settled in one line, never re-raised; Step 10 reports that via a new
  `Settled since last run:` line, and when a second consecutive run still
  ends `needs facts`, states whether the remaining set is finite and names
  all of it. The existing two-cycle structure inside a run is untouched, and
  this is distinct from #78, which bars weak findings within a single run
  rather than convergence across runs. Exercised by
  `tests/fixtures/preflight-rerun.md` (#101).
- `preflight` no longer drops a finding as resolved when the text it anchored
  to was never changed. Dispatched runs of
  `tests/fixtures/preflight-recipient-conflict.md` on 20 August 2026 had two
  reviewers close a cycle-1 finding in cycle 2 by citing a clause that was in
  the original draft and had never been edited -- the problem left the report
  with nothing in the message having changed, which is the opposite of what
  the second cycle is bought for. The cause is structural: Step 5's isolation
  rule means a re-dispatched reviewer has not seen its own cycle-1 finding and
  reads the revision cold, so "resolved" was a fresh opinion rather than a
  confirmation. Step 7 now records, finding by finding, the edit it made in
  answer to each one, and Step 8 closes a cycle-1 finding only where that
  record shows an edit -- one the rewrite never touched stands as a restate
  whatever cycle 2 says about it. The test is the edit rather than the literal
  anchor text, so a length finding answered by cutting elsewhere still closes.
  Step 10 states that `Applied:` counts edits and not findings closed, and the
  `Reviewed:` guidance now says a dispatched cycle 2 is a second read of the
  revision rather than a memory of the first. The isolation rule is unchanged,
  no cycle and no reviewer is added, and no fixture is special-cased (#95).
- `docs/config-contract.md`'s `tone` field note no longer describes its effect
  in its own words. It said `tone` "sets how much the skills explain
  themselves," but at the time only `preflight` and `self-review` read the
  key -- the other thirteen skills never consulted it, so a user on `direct`
  still got full-length narration nearly everywhere. `docs/response-format.md`
  (#97) now gives `profile.tone` one binding mechanism that every skill's
  output step follows, so the field note points there instead of restating
  the behaviour a second place (#98).

## [0.4.0] - 2026-08-17

### Added

- A plausibility check in `project-log` Step 3 before it offers to scaffold a
  ledger: refuses outright in the user's home directory or `~/.claude`, and
  requires a path-naming confirmation, separate from the Step 5 write
  approval, anywhere else that is neither a VCS root nor already has a
  `.daikenja/`. Closes the gap where `/daikenja:meeting-review`, run from a
  directory that is not a project, ended in an ordinary-looking approval to
  scaffold a ledger nobody meant to create (#47).
- `docs/reading.md` § Step B now requires every read skill to name the
  resolved ledger path in a `Ledger: <path>` line before its answer, success
  or failure, so `project-catchup`, `project-summary`, `project-decisions` and
  `project-gaps` all state their scope without four copies of the rule (#47).
- `profile.writing_style` and `profile.personas` may now name a **Google Drive
  file**, written `drive:<file name>`, as well as a relative or an absolute
  path. The prose is read and written through the Google Drive connector under
  the user's own account, which makes a persona file or a writing style
  reachable from a machine other than the one that wrote it -- the grant spans
  surfaces, so a file created in Claude Code is readable from claude.ai. The
  two keys resolve independently, so personal notes on colleagues can stay
  local while a writing style is shared. Local files remain the default: a
  user who never mentions Drive sees no change, and `/daikenja:setup-user`
  offers the option once and completes without a Google account. Drive is the
  only remote store; a pointer is a path or it is `drive:`. The rule lives in
  `docs/config-contract.md` § Resolving `writing_style` and `personas`, and
  the five skills that touch these keys defer to it. The ledger does not move
  -- it stays in the project, and `docs/ledger-format.md` is untouched (#41).
- Everything Daikenja stores in Drive lives in **one `daikenja` folder**,
  created by `/daikenja:setup-user`, mirroring `~/.claude/daikenja/` on the
  user's machine. Nothing is left loose at the top level of a Drive (#41).
- A Drive pointer names the **file**, never a URL, an ID or a path, and
  resolves by searching that folder for the exact name. The folder is fixed, so
  it stays out of the pointer: `drive:personas.md` is the whole value. Every
  write mints a new file ID, so a stored ID would be stale the first time the
  user's prose changed. Two files sharing the name does not resolve, and
  neither does a missing or duplicated folder: those states mean an earlier
  write was interrupted, and choosing between the copies is the user's call
  (#41).
- `/daikenja:setup-user` is the only skill that creates the `daikenja` folder or
  a Drive file, and now has to be: the connector shows Claude only the files it
  created itself, so a document already in the user's Drive cannot be pointed at
  however it is shared. It creates the folder if it is absent, stops rather than
  choosing when two carry that name, proposes a file name, refuses to create a
  second file under a name already in use, writes the shipped template, confirms
  the file reads back, and only then writes the pointer (#41).
- `/daikenja:remember-persona` now says how a Drive write works: download,
  splice the entry into the downloaded bytes, create a new file under the same
  name in the same folder, confirm it reads back, and only then trash the old
  one. A replacement created outside the folder would hold everything and stop
  resolving, which is worse than a failed write. The connector
  has no content-update tool, so a write is a replacement. **Never trash
  first** -- a create that fails after a successful trash destroys prose that
  cannot be recovered. What is written is always the downloaded bytes plus the
  one entry, never a regenerated file (#41).
- Reads always use the connector's `download_file_content`, never
  `read_file_content`. Measured 17 August 2026 against the same 171-byte
  Markdown file: the former returned it byte-exact, the latter returned a lossy
  rendering with Markdown syntax backslash-escaped (`\#`, `\- \[ \]`,
  `\[link\]`) and hard-break spaces added. Splicing an entry into that text and
  writing it back would permanently corrupt hand-written prose (#41).
- Drive writes disable conversion to Google's own document types. Measured
  17 August 2026: a 203-byte Markdown upload without that flag was stored as a
  Google Doc and read back at 205 bytes with trailing hard-break spaces added;
  with the flag it read back byte-identical (#41).
- Resolving a Drive pointer passes an explicit page size and reads every page.
  Measured 17 August 2026: the search tool's default page size is one, so a
  name carried by two files returned only the older one, and the duplicate
  appeared only once the page size was set. Left as-is, the duplicate check
  would have missed exactly the case it exists to catch and resolved to the
  stale copy (#41).

### Changed

- `/daikenja:remember-persona` no longer hard-stops on a first run before
  `/daikenja:setup-user` has created `~/.claude/daikenja/personas.md`. When it
  has an entry to write and the file is missing, it now scaffolds it from
  `templates/personas.md` itself and reports the scaffold alongside the entry,
  mirroring how `/daikenja:project-log` scaffolds a missing ledger.
  `setup-user`'s own create-if-absent rule is unchanged, and it still never
  writes persona content (#35).
- The plugin description in `.claude-plugin/plugin.json` no longer says that
  everything Daikenja reads lives under `~/.claude/daikenja/`. The
  configuration file still does; the persona and writing-style prose it points
  at may now live in Google Drive. The Claude Code and Cowork restrictions are
  unchanged (#41).
- **A configured pointer that fails is no longer treated as an unconfigured
  one.** `docs/config-contract.md` § Failure behavior now separates the two:
  a key the user never set still degrades with one notice, but a `drive:`
  pointer that cannot be resolved -- connector absent, no file or several files
  under that name, or a download that comes back empty -- stops the skill and
  names the file. None of those can be told apart from prose the user never
  wrote, so continuing would mean drafting in the default voice while the user
  believed their own style had been applied. An empty download counts as a
  failure deliberately: treating it as an empty file costs a persona write that
  replaces the user's prose with a file holding one entry, and treating it as a
  failure costs one run. Local paths keep the older behavior, because a missing
  local file is a fact that can be established (#41).

## [0.3.0] - 2026-08-17

### Added

- `/daikenja:remember-persona`, the single owner of content writes to
  `~/.claude/daikenja/personas.md`. It records what the user says about a
  person they write to, appending a section for a new person without asking
  and reporting it afterwards, and proposing rather than silently applying any
  change to prose the user wrote by hand. It records only what the user
  actually stated -- never a trait inferred from a draft, a thread or a role --
  and it never creates the file, which stays `setup-user`'s job
  (`skills/remember-persona/SKILL.md`).
- `docs/reviewer-personas.md`, the fixed roster of nine reviewer archetypes
  `preflight` dispatches, the two checks it always runs in its own context
  (the AI-tell check and non-native English readability), and the critique
  contract every finding comes back in. Archetypes are reading behaviours
  rather than people, which is what lets a named recipient layer on top of one
  instead of competing with it. The roster changes only by pull request.
- `docs/future-work.md`, recording what the shipped design does not do -- no
  group-level personas, no user-defined archetypes, no persona onboarding by
  sampling past messages, and the two-cycle ceiling on the review loop.
  Written as limitations of current behaviour, not as a roadmap.
- Three `preflight` fixtures covering the cases the review loop can be
  falsified on: a draft whose missing facts appear nowhere in the file, a
  draft with two real recipients no single fix serves, and two drafts that
  are complete on the facts (`tests/fixtures/preflight-content-gap.md`,
  `tests/fixtures/preflight-recipient-conflict.md`,
  `tests/fixtures/preflight-clean-draft.md`).
- `tests/check-invariants.py`, a script enforcing the invariants every v2
  build stage checked by hand: `claude plugin validate .` exits clean, and
  every `skills/*/SKILL.md` frontmatter block parses as YAML with a `name`
  matching its directory and a `description`, catching the unquoted `": "`
  trap that silently drops a skill's frontmatter at load time. Wired into
  CI via `.github/workflows/ci.yml` (renamed from `gitleaks.yml`, which now
  also runs this check as a second job) on push and pull request. The em
  dash / en dash scan this issue originally specified is omitted: the rule
  it would enforce was already removed.

### Changed

- **Pull requests now require maintainer approval.** Every tracked path is owned
  by `@by-carlos`, allowing contributions while ensuring the maintainer's review
  is required before changes merge.
- **Required CI jobs now use the shared names `gitleaks` and `validate`.** The
  existing plugin and skill invariant checks are unchanged; only their public
  GitHub job context is normalized.
- **The five project-scoped skills now carry a `project-` prefix**: `log` ->
  `project-log`, `summary` -> `project-summary`, `catchup` -> `project-catchup`,
  `decisions` -> `project-decisions`, `gaps` -> `project-gaps`. The other eight
  skills already carried their scope in their names and are unchanged. This is a
  rename and documentation sweep only -- no skill's behaviour, failure branches
  or output shape changed. Landing now, ahead of the repo going public, costs one
  sweep instead of breaking other users' muscle memory later
  (`skills/project-log/SKILL.md`, `skills/project-summary/SKILL.md`,
  `skills/project-catchup/SKILL.md`, `skills/project-decisions/SKILL.md`,
  `skills/project-gaps/SKILL.md`, and every skill and doc that names one).
  `docs/ledger-format.md`'s `<writer>` field now documents `project-log` as the
  current writer name, noting that ledgers written before 0.3.0 name it `log`
  instead; the field grammar itself is unchanged. `templates/ledger.md` reflects
  the new name for ledgers scaffolded from now on -- existing ledgers keep
  whatever wording they already have, since templates are copied once and never
  edited afterwards. `tests/fixtures/sample-ledger.md` gained one Changelog line
  written by `project-log` alongside its existing `log` lines, so the fixture
  exercises reading both the pre- and post-rename writer name.
- `/daikenja:preflight` is now a bounded review loop instead of a one-shot
  verdict. It runs the six substance checks, dispatches reviewer personas as
  isolated subagents, applies the wording fixes they raise, re-checks once,
  and returns a revised draft plus the facts only the user can supply. The
  loop may change wording and never content: every proposed fix is tested
  against the draft in the main context, and one that needs a fact the draft
  does not contain is reclassified as a question rather than written in. The
  rewrite step is never delegated. Reviewer selection caps at four archetypes
  plus two named recipients, the busy reader is always dispatched, and a
  conflict between two real recipients is reported rather than resolved. With
  subagents unavailable the reviewers run in sequence after one notice
  (`skills/preflight/SKILL.md`).
- `preflight` now says so in one line when it can tell it is not running on
  Opus, before it does anything else. Its adjudication step is what stops the
  loop inventing content, and that judgment is the part most sensitive to
  model strength. The notice never blocks, and it stays silent both on Opus
  and when the model cannot tell. Reviewer personas still all inherit the
  session's model, which is recorded as a limitation in `docs/future-work.md`
  (`skills/preflight/SKILL.md`).
- `preflight`'s no-subagent fallback is documented as an **unsupported path**.
  It still runs, so the skill degrades rather than failing, but it says the
  findings are weaker and it is recorded as a limitation -- sequential
  reviewers read each other and cannot preserve the isolation that makes a
  second opinion worth having (`skills/preflight/SKILL.md`,
  `docs/future-work.md`).
- `preflight`'s cycle 2 re-dispatch is no longer skippable on cost. An
  acceptance run talked itself out of re-dispatching because "re-spawning five
  agents adds cost, not signal", which is the unchecked self-assessment cycle 2
  exists to prevent -- the reviewer raised the finding and is the one who says
  whether the fix landed (`skills/preflight/SKILL.md`).
- Neither `preflight` nor `remember-persona` will record a persona described in
  material that says it is synthetic. Running the acceptance fixtures used to
  offer to write invented people into the user's real `personas.md`
  (`skills/preflight/SKILL.md`, `skills/remember-persona/SKILL.md`).
- `remember-persona` now matches the format the personas file already uses
  rather than imposing the template's, appends after the last entry instead of
  at the end of the file so trailing sections stay last, and no longer repeats
  what the file says about anyone other than the person being recorded. All
  three were found by watching it do the right thing while the skill text said
  otherwise (`skills/remember-persona/SKILL.md`).
- `compose` now routes a recipient the user describes inline to
  `remember-persona` when that person has no entry yet, and reports the write
  in its `Comment` block. Only what the user stated is passed on
  (`skills/compose/SKILL.md`).
- Context-link additions and removals now emit a Changelog line
  (`+link "<label>"` / `-link "<label>"`) and are reported by `project-catchup`,
  closing the one gap where a ledger change was invisible to it
  (`docs/ledger-format.md`, `skills/project-log/SKILL.md`,
  `skills/project-catchup/SKILL.md`).
- `compose`'s rewrite rules moved out of the skill into a shared
  `docs/rewrite-rules.md`, so `preflight` can apply the same contract. No
  behaviour change to `compose` (`skills/compose/SKILL.md`,
  `docs/rewrite-rules.md`).
- `docs/config-contract.md`'s who-writes-what table now splits `personas.md`
  into creation, which stays `setup-user`'s and is unchanged, and content,
  which belongs to `remember-persona`. It previously stated that Daikenja
  never edits the file. `skills/setup-user/SKILL.md` carries the matching
  boundary note, `templates/personas.md` now tells new users that Daikenja may
  append entries and how to spot them, and `README.md`'s "Where your data
  lives" table no longer credits `personas.md` to the user alone.

- Removed the non-overridable "never an em dash or en dash" rule from the
  default voice (`docs/voice.md`, `docs/config-contract.md`,
  `templates/writing-style.md`, `skills/thread/SKILL.md`). Absolute dates
  remain the only non-overridable rule. `docs/ledger-format.md`'s three-split
  parser bound is unchanged; only its justification was reworded.

### Documentation

- Documented that a local-marketplace install copies the repo at install
  time rather than referencing it live, and that `claude --plugin-dir .`
  remains the loop to use for development.
- `docs/README.md` now indexes all six contracts in `docs/`. It previously
  listed two, omitted `reading.md` and `substance-checks.md` entirely, and
  still carried a "Still to land" section for `voice.md`, which already
  ships.
- `docs/rewrite-rules.md` states that its no-invention rule outranks every
  rule in `docs/voice.md`, including the one marked non-overridable: a voice
  rule satisfiable only by adding a fact the source lacks is reported as
  unhonorable, not silently broken. `docs/voice.md` scopes "non-overridable"
  to mean only that no `writing-style.md` can disable the rule -- it does not
  rank the rule against other contracts. Neither file's behaviour changes;
  this writes down precedence that was previously resolved only by inference.

## [0.2.0] - 2026-08-15

Initial public release.

### Added

- Twelve skills: `thread`, `compose`, and `preflight` for writing a reply;
  `log` for writing a project's decision ledger; `catchup`, `summary`,
  `decisions`, and `gaps` for reading it; `meeting-review`, `doc-review`, and
  `self-review` for reviewing things; and `setup-user` for one-time,
  re-runnable setup.
- `docs/` contracts the skills implement: `voice.md` and `config-contract.md`
  for generated writing, `ledger-format.md` for the ledger's parsing contract,
  plus `reading.md` and `substance-checks.md`.
- `templates/` blank starting points (`daikenja.yaml`, `ledger.md`,
  `personas.md`, `writing-style.md`) copied out to a user's machine on setup.
- `tests/fixtures/` synthetic inputs the skills are exercised against by hand.

[Unreleased]: https://github.com/by-carlos/daikenja/compare/v0.15.0...HEAD
[0.15.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.15.0
[0.14.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.14.0
[0.13.2]: https://github.com/by-carlos/daikenja/releases/tag/v0.13.2
[0.13.1]: https://github.com/by-carlos/daikenja/releases/tag/v0.13.1
[0.12.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.12.0
[0.11.2]: https://github.com/by-carlos/daikenja/releases/tag/v0.11.2
[0.11.1]: https://github.com/by-carlos/daikenja/releases/tag/v0.11.1
[0.11.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.11.0
[0.10.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.10.0
[0.9.1]: https://github.com/by-carlos/daikenja/releases/tag/v0.9.1
[0.9.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.9.0
[0.8.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.8.0
[0.7.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.7.0
[0.6.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.6.0
[0.5.1]: https://github.com/by-carlos/daikenja/releases/tag/v0.5.1
[0.5.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.5.0
[0.4.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.4.0
[0.3.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.3.0
[0.2.0]: https://github.com/by-carlos/daikenja/releases/tag/v0.2.0
