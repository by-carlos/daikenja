# Reviewing things

[Home](../../README.md) · [Install](install.md) · [Commands](commands.md) · [Writing](writing.md) · [Ledger](ledger.md) · **Reviewing** · [Your data](your-data.md) · [Slack bot](slack-bot.md) · [FAQ](faq.md) · [Why](why.md)

> **In short:** six skills that read something and report on it, without
> rewriting it. A meeting transcript becomes proposed ledger entries; a
> document gets a checklist review; outside material is checked before you
> trust it; a thread or page is checked against what the project already
> decided; a thread you took part in gets private coaching on your own moves;
> and a subject gets written up in a fixed summary format.

| You have... | Run | You get back |
|---|---|---|
| A meeting transcript | `/daikenja:meeting-review` | Decisions, action items and open questions, proposed for the ledger |
| A document you are about to share | `/daikenja:doc-review` | A list of findings against a fixed checklist |
| Outside material you are about to trust or import | `/daikenja:review` | Ranked findings, saved in `docs/reviews/` |
| A thread or page making claims | `/daikenja:judgement` | Which claims the ledger settles, which are plain fact, which are presented as settled but not established |
| A thread you were part of | `/daikenja:self-review` | Private coaching on how you handled it |
| Something to write up for a reader who was not there | `/daikenja:summary` | A short answer, a numbered list, and a recommendation if there is one |

## Meeting transcripts: `meeting-review`

Type `/daikenja:meeting-review`, then paste a transcript or give a file path.
It starts only when you type the command: pasting a transcript on its own
does not start it, and with the [Tensei plugin](https://github.com/by-carlos/tensei) installed
Claude offers the command in one line. `meeting-review` sorts what was said into decisions, action items with owners and dates, and questions left
open. Decisions become `DECISIONS.md` entries -- the rule and why, while who
closed it stays in the report; action items and open questions both become
open items in `open.md`, with their owner. It then asks whether to log them,
and on your yes `project-log` shows the exact lines and waits for a second
yes.

It is strict about what counts:

- **A suggestion is not a decision.** Something is settled when it was closed
  out loud and nobody objected.
- **It never invents an owner.** An action item belongs to whoever accepted it.
- **It reports positions, not behaviour.** Who talked over whom is not its
  business.
- Every item keeps the speaker and a short quote, so you can challenge any call
  it made.

## Documents: `doc-review`

`/daikenja:doc-review`, or "review this doc", checks a document before you
publish or share it: unclear sentences, hard reading for non-native speakers,
undefined terms, rules nobody enforces, undated decisions, missing owners,
contradictions, and content that is stale on its face.

**It reports and never rewrites.** A clean document gets a short report, not a
padded one.

## Outside material: `review`

`/daikenja:review`, or "review this dump", "review this PR" or "ingest these
standards", checks material that came from somewhere else before you trust it,
import it or build on it: a document dump, an exported wiki, a standards set, a
pull request, a repository. It looks for what is missing, contradicts itself,
cannot be done, has no owner or date, or is wrong on the merits. For a document
you are about to share yourself, use `doc-review`.

- **It needs the [Tensei plugin](https://github.com/by-carlos/tensei)**, and
  stops with the install lines without it.
- **It asks you to run it on Opus or stronger**, and reads the material through
  Sonnet subagents. A large source costs accordingly.
- **It asks questions** before reading, and again afterwards if something is
  still open. Each one has a default.
- **It writes files without asking:** the findings go to
  `docs/reviews/<date>-<name>.md` in the project you run it from, plus a
  `DIGEST.md` copy at the root of a reviewed repository it can write to.
- **Findings are ranked** Blocker, Major or Minor, each with a location and a
  quote, and the report says what was not checked. There is no pass or fail.
- **It uses your glossary** (`~/.claude/daikenja/glossary.md`), if you have
  one, and adds the terms you define when it asks.
- It can draft a comment for the source. It never posts it.

## Claims against the ledger: `judgement`

`/daikenja:judgement` takes a thread or a document and
tells you three things: which parts a recorded decision already settles, which
are plain fact, and which are presented as settled but not established. It
reads every `DECISIONS.md` of the project, across all its repositories, and
names a decision by its topic and repository, such as "the cutover-day
decision (harbor)".

By default it answers you in the conversation. Add the word `message` --
`/daikenja:judgement message` -- to get a shareable "AI review summary" to paste
into a pull request or a channel instead. Either way it is read-only: no reply drafted, nothing
logged.

## Your own part in a thread: `self-review`

`/daikenja:self-review` looks at a thread you took part in and coaches you on
your own moves, with evidence from the thread.

- **Every finding is about you.** Other people appear only as the situation you
  were responding to, never as the subject of a finding.
- **It builds findings only from what you could see.** Nothing from a private
  channel you were not in is quoted to you. What it reads is processed by
  Claude, like anything else in the session.
- **It writes nothing** and produces nothing you could paste anywhere.

It runs only when you type it.

## A fixed summary format: `summary`

`/daikenja:summary`, optionally followed by a subject, writes up the subject, or
the conversation so far, in one skimmable shape: a short context that already
holds the answer, a numbered list, then a recommendation and notes only when
there is something to say. It is written for a reader who was not there, so you
can paste it elsewhere.

It runs only when you type it: asking Claude to "summarize this" gets an
ordinary answer. It needs the
[Tensei plugin](https://github.com/by-carlos/tensei), looks terms up in your
glossary and writes nothing. For an overview of a project's ledger, use
[`project-summary`](ledger.md) instead.
