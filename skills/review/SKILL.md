---
name: review
description: 'Adversarially reviews outside source material — a document dump, an exported wiki, a standards set, a PR, a repository being ingested — for completeness, self-contradiction, impossible requirements, and unowned or undated rules. Use when the user says "review this dump", "review this PR", "ingest these standards", or hands over an external source and asks whether it is safe to trust or import.'
metadata:
  version: 1
  writes: docs/reviews/ in the current project, DIGEST.md in a reviewed repository, new entries in ~/.claude/daikenja/glossary.md
---

# Review

Adversarial review for material that arrived from outside this session and is
about to be trusted, imported, or built on: a document dump, an exported wiki,
a set of standards, a Confluence export, a PR, a repository pulled in
wholesale.

**Not for standalone documents meant for a human reader** (specs, runbooks,
READMEs) with no adversarial-content concern — that is the
`doc-review` skill: checklist-based, read-only. This skill exists for
the case `doc-review` doesn't cover: material that might be incomplete,
inconsistent, or actively wrong on the merits, at a scope wider than one
document.

## Reporting

**Prerequisite check, before anything else:** the Tensei register must be
active in this session. It comes from the `tensei` plugin, whose output style
switches itself on while the plugin is enabled, so its rules are already in
the session's instructions; an older machine may still load them from
`~/.claude/daikenja/tensei.md` through an import line. If neither is present
(no Tensei markers in the instructions and no readable file), stop: say in one
line that this skill requires the Tensei plugin, print the two lines below, and
do nothing else.

```
/plugin marketplace add https://github.com/by-carlos/claude-plugins
/plugin install tensei@carlos-plugins
```

Tensei fixes the register (💬 Answer, ℹ️ Notice, 📋 Report,
💡 Suggestion, ⚠️ Warning, ❓ Query) and the rule that markers apply to the
conversation and never inside a deliverable.

**This skill's deliverables are:**

- **The review file** (§5): `docs/reviews/<yyyyMMdd-HHmm>-<slug>.md` in the
  project the review is run from. It follows its own fixed shape and carries
  **no markers** — it outlives the session and is read by whoever comes back
  to the source later.
- **`DIGEST.md`**, only when the source is a repository this session can
  write into: a copy of the review file at that repo's root, so the digest
  travels with the source. Otherwise there is no second file.
- **The drafted comment** (§7), when the source has a place for one: a
  section inside the review file, never posted by this skill.

Everything else — the console report and the questions — is conversation
and carries the register. The console report is two parts (§7): a 📋
**Report:** Process block, which carries the register like any other report
of work performed, followed by the `daikenja:summary` template, whose four sections
are themselves marker-free; markers stay on the lines around it.

Three of this skill's rules bind even when a session is not running the full
procedure below, because they cost nothing and their absence is invisible
until it matters: **run the adversarial pass, not just the fidelity pass**,
**state explicitly what was NOT checked**, and **a blocked subject stops the
review**. In any review, comparison or gap analysis the *subject* (the source
being assessed) is distinct from the *references* (the sources it is assessed
against). If the subject cannot be read after two attempts, stop and say so
in one line — never continue on the references alone, and never substitute a
checklist of what the subject ought to contain: reference-derived reasoning
in the shape of an audit carries the authority of findings without having
earned it. A reference being unreadable is a scope caveat that goes in the
"not checked" line; the subject being unreadable is a blocker.

## Domain glossary

The source's own terms — acronyms, rule IDs, team names, terms of art — stay
in the findings and get glossed (§7). The glossary is where those glosses
come from, so the same term reads the same way in every review and nobody is
asked twice what it means.

- **Where it lives:** `~/.claude/daikenja/glossary.md`, created by
  `/daikenja:setup-user`. It is the user's own data: it stays on their machine, is never committed,
  never copied into a review file or a comment beyond the glosses actually
  used, and never quoted wholesale.
- **Optional, unlike Tensei.** If the file is absent the review runs
  without it: terms are glossed from the subject and the references alone,
  what can't be glossed becomes a checkpoint 2 question as below, the
  answers are not saved, and the Process block says "no glossary installed"
  in those words. Never create the file from here — that is
  `setup-user`'s job.
- **Grepped, never loaded.** `Grep` the file for the terms this review
  actually met, one case-insensitive pattern per term anchored on the entry
  shape (`^- \*\*<term>\*\*`). Never `Read` it whole: a glossary that loads
  into every session costs more than the questions it saves.
- **Entry shape — one line per term:**

  ```
  - **DBO** — database owner team, approves schema and pooling changes. [example-db · 2026-09-12 · Alex]
  ```

  The term in bold, an em dash, a gloss of **ten words or fewer**, then a
  bracket holding the project the term belongs to, the date the entry was
  written, and its source (a person, or a document and section). An entry
  nobody has confirmed adds `· unverified` inside the bracket.
- **A wrong entry is worse than a missing one** — it puts a confident, wrong
  gloss into a document that gets pasted to other people. So an `unverified`
  entry, or one whose project is not the one under review, is never used
  silently: it goes to checkpoint 2 (§6) as a question with the entry as its
  default.

## 0. Model floor

**The main thread runs on Opus or stronger.** It owns the parts a weaker
model gets wrong without noticing: the scope questions, the merge, the
severity calls. The chunk reads (§3) stay on Sonnet regardless.

After the Tensei check and before anything else, name the running model in
one line. If it is below
the floor, ask through `AskUserQuestion` whether to **stop and restart the
session on Opus (Recommended)** or **continue on this model**. Never switch
model mid-session: that pays a full-context rewrite, which is the cost the
restart avoids. If the user continues below the floor, the review file's
header records the model and the console report's Process block (§7) says so.

## 1. Scope the source

**First, name the subject and the references, and check that the subject
opens** — list it, or read just enough to prove access; the reading itself is
§3's. If it does not open — no access, wrong id, an MCP server not authorized — retry at
most once more, then stop per the binding rule above. Nothing below runs on
references alone.

Then settle, and state in one scope line before proceeding:

- **What is being ingested**: a git repository (can this session write a
  `DIGEST.md` into it — a clone under this session's control, or a
  read-only fetch?), a document/wiki export (a directory or archive of
  files), a standards set, a single page or PR. This decides whether
  `DIGEST.md` is written and how the source splits for fan-out (§3).
- **The references**, named. **Project context counts as a reference
  whenever the source is being ingested into this project**: its
  `CLAUDE.md`, its ledger if one exists, the docs the source would sit next
  to. List them in the scope line; ask only if which project applies is
  genuinely ambiguous.
- **The review intent**, one of: *trust and import* (is this safe to build
  on as-is), *gap analysis* (what is missing against the references), or
  *compare against our standards* (where does it contradict them). It
  changes the brief (§4) more than anything else; if the ask doesn't make it
  obvious, it is the first question at checkpoint 1.
- **Link policy**: links leading out of the subject are **not followed** and
  are listed under "not checked", unless the user says otherwise at
  checkpoint 1.
- **Prior review**: look in `docs/reviews/` for an earlier file on the same
  source (match on slug). If one exists, name it here; §5 diffs against it.
- **The output path**: `docs/reviews/<yyyyMMdd-HHmm>-<slug>.md`, the slug
  being the source's short name in kebab-case. Create the folder if absent.
- **Size**: how many files or documents, and how they will chunk.

## 2. Checkpoint 1 — questions before the read

**Obvious gaps get asked, once, in one dialog, before any subagent is
spawned.** The review is only as good as what the reviewer knew going in,
and a question answered now is cheaper than a chunk re-run later. Typical
gaps: which review intent applies; whether to follow links out of the
subject; what runtime, engine or platform the material is meant for; where
it will execute or be deployed; whether a tool or dependency it assumes is
actually installed; which references count.

Mechanics:

- One `AskUserQuestion` dialog, at most four questions, closed answers where
  possible. **Every question carries a default** — "proceed assuming X",
  labelled `(Recommended)` — so the whole dialog can be waved through in one
  click. A question with no sensible default is not a gap; it is a blocker
  and belongs in §1's stop rule.
- Ask only what would change findings. A detail that merely refines wording
  is an assumption stated in the review file's header, not a question.
- Nothing is spawned before the dialog returns. The answers go into the
  scope line and into every subagent's brief (§4).
- If the user has said not to ask, or every gap has an obvious default, skip
  the dialog and record the assumptions in the header instead.

## 3. Fan out the read, never read the source directly

**The main thread never opens the original source files.** Reading a large
dump directly into this session's context is exactly the failure this
procedure exists to prevent: the context fills with raw material and every
later turn pays for it. Delegation is not optional here; it is the mechanism
that keeps the review affordable at all.

- **Split the source** into chunks a subagent can read in one pass — by
  directory, by document, or by logical section for a single large file.
- **Spawn one subagent per chunk, on Sonnet.** The fan-out step does not need
  top-tier reasoning: Sonnet costs much less, and the per-chunk read is the
  expensive, repeated part of this procedure. The main thread (Opus, §0) does the merge in §5.
- **Give each subagent the two-layer brief** (§4), the scope line and the
  checkpoint 1 answers, and tell it explicitly to **write its report to a
  file in the session scratchpad, not return it inline** — capped at roughly
  150 lines. Chunk reports never land in the repo. A subagent that returns
  its findings as the tool result instead of a file defeats the purpose: the
  point is keeping the raw material and the verbose per-chunk output out of
  this session's context, not just the model tier.
- Collect the subagents' report file paths. Don't read the files directly
  either, beyond what's needed to merge them in §5 — the review file is what
  reunites the findings, not a second full read.

## 4. The two-layer brief (give this to every subagent)

Run two layers on the assigned chunk, always:

1. **Fidelity/structure check** — is the material complete, internally
   consistent, correctly carried over from wherever it came from (no
   truncation, no encoding damage, no section that references content this
   chunk doesn't contain).
2. **Adversarial correctness pass on the content itself**, at least sampled
   — impossible requirements, self-contradictions, category errors,
   platform-specific clauses posing as neutral/universal, orphaned or
   dateless ownership (a rule or decision with no one accountable for it and
   no date it was made). The review intent from §1 sets the emphasis: *trust
   and import* weighs what would mislead a reader; *gap analysis* weighs what
   the references require and the chunk lacks; *compare against our
   standards* weighs direct contradictions with the named references.

**Every finding carries three things**: a severity, a location, and a short
quote.

- **Severity** is one of **Blocker** (trusting this as-is causes harm or a
  wrong decision), **Major** (wrong or missing on the merits, but a reader
  who knows it can work around it), **Minor** (wording, structure, hygiene).
  Same scale in every review, so files compare across time.
- **Location** is the file and line, section heading, or page anchor —
  whatever lets the next reader jump there.
- **Quote** is the offending text, under 25 words, verbatim. One exception:
  a credential, token, card number or personal data is never quoted. Write
  `[redacted]` in its place and report the exposure as a finding.

**Hard faults are raised unprompted** — a subagent doesn't wait to be asked
whether something is wrong; anything in category 2 above that would mislead
a reader who trusted this chunk goes in the report whether or not it was the
specific thing being looked for.

**Questions raised**: anything the chunk cannot resolve without an answer
from the user — an environment detail, a link that would need following, a
reference that isn't in the brief — goes in its own section of the chunk
report, phrased as a question with the finding it would change. These feed
checkpoint 2 (§6); the subagent does not guess.

**Terms not glossed by the chunk**: every domain term a finding relies on
that the chunk itself never explains — an acronym, a rule ID, a team name, a
term of art — goes in its own list in the chunk report, one line each: the
term, and the finding it appears in. The subagent does not look the term up
and does not invent a gloss; the list is what the main thread checks against
the domain glossary.

**State what was NOT checked**, per chunk: sections skipped, links not
followed, assumptions made about content this chunk references but doesn't
contain, anything the 150-line cap forced out. An unstated scope exclusion
is a defect of the review, not a courtesy omission — this applies at the
chunk level exactly as it does to the merged review.

## 5. Merge into the review file

Synthesize the subagents' report files into the review file at the path
fixed in §1, and copy it to `DIGEST.md` only when §1 said the source is a
writable repository. A `DIGEST.md` already there that is not an earlier
review from this skill is never overwritten without asking. The file has this
shape, in this order:

- **Header**: subject, references, review intent, model the main thread ran
  on, chunk count and subagent model, prior review file if any, assumptions
  carried from checkpoint 1.
- **Findings**, grouped **Blocker → Major → Minor**, ranked within each
  group; each with its location and quote. Hard faults from any chunk sit
  first among the Blockers — these are what a later reader most needs to
  see before trusting the source. **No pass/fail verdict.** A clean result
  is stated as what was read and what was not found there, not as "passed"
  or a score.
- **Questions raised**, merged from every chunk, each with the finding it
  would change. Empty section omitted.
- **Terms**, merged from every chunk's unglossed-term list and deduplicated:
  each term with its gloss and where the gloss came from (the glossary
  entry's bracket, a reference, or a checkpoint 2 answer), or marked
  **unresolved**. Empty section omitted.
- **What was NOT checked**, merged from every chunk's own section plus
  anything the merge itself couldn't reconcile (e.g. two chunks disagreeing
  about content neither fully contains), plus the links not followed —
  mandatory, never omitted even when every chunk reported a clean pass.
- **Re-review delta**, only when §1 found a prior review: findings from the
  prior file marked **resolved**, **still open**, or **new**, matched by
  location and quote. The prior file is read by the main thread for this
  step only; it is small and already a digest.

  **A still-open finding keeps the higher of the two severities**, and the
  delta names both — "Blocker in the 09:40 review, Major here; carried as
  Blocker." A finding doesn't get quieter because a second pass read it in a
  different light; it gets quieter because someone fixed it. Reconcile this
  *before* writing Findings, so the two sections can't disagree about the same
  item.
- **Draft comment**, only when §7's suggestion applies: the text ready to
  post, in the target's own conventions, no markers.

**The main thread reads only this file to build its console report** —
never the original chunks or the per-subagent report files beyond what §3's
merge required. If the file turns out incomplete, that's a defect to fix by
re-running the affected chunk's subagent, not by the main thread reading the
source itself to patch the gap.

## 6. Checkpoint 2 — questions after the merge

If the review file's **Questions raised** section is non-empty, first
answer what the references already answer — a grep of the project, a look
at the ledger — and record the answer next to the question. What remains
goes to the user through one `AskUserQuestion` dialog before reporting,
each with a default the same way as checkpoint 1. **Only the chunks whose findings an answer
changes are re-run**; the rest of the file stands. A full second iteration
by default would double the cost of every review, so the re-run set is named
in one line before spawning. If every answer confirms the default, nothing
re-runs and the section stays in the file as the record of what was
assumed.

**Unglossed terms go through the same checkpoint**, which therefore runs when
the Terms section is non-empty even if Questions raised is empty. Grep the domain glossary
(see **Domain glossary**) for each term in the review file's Terms section.
A verified entry for the project under review is the gloss — record it and
ask nothing. A term a reference already defines is answered from the
reference, the same way as any other question. What remains — a miss, an
`unverified` entry, an entry from another project — joins the same
`AskUserQuestion` dialog as "what does <term> mean here?", with the entry
as the default when there is one. More than four such terms are asked as one
open question listing them, not as a run of dialogs. A term glossed here
never re-runs a chunk: a gloss changes how a finding reads, not what it
found.

**Answers feed the glossary.** When the glossary file exists, append each
term the user defined at this checkpoint as a new entry in the shape above:
the gloss cut to ten words or fewer, the project, today's date, and the user
as the source. Confirming an `unverified` entry rewrites that one line
without the mark. Only what the user said is written — a gloss inferred from
the source stays in the review file and never enters the glossary. Then run

```
python3 "${CLAUDE_PLUGIN_ROOT}/skills/review/scripts/glossary_lint.py" ~/.claude/daikenja/glossary.md
```

(the script sits next to this file at `scripts/glossary_lint.py` if
`${CLAUDE_PLUGIN_ROOT}` does not resolve; use `python` where that is the
interpreter's name, as on Windows) and fix any line it rejects before
moving on. The ten-word cap is the only thing keeping the glossary from
turning into a wiki, so it is checked, not trusted.

The console report is never produced before this checkpoint has either run
or been found empty.

## 7. Report to the user

The console report has two parts, in this order: a **Process block**, then the
`daikenja:summary` template.

### Process block — first, and marked

A 📋 **Report:** before the template, saying how the review was run: the main
thread's model and whether it met the floor (§0), chunk count and subagent
model, which chunks re-ran after checkpoint 2, how the glossary was used
(terms glossed from it, entries appended, or "no glossary installed"), and
anything that went wrong mechanically — a subagent that returned inline instead of writing a file, a
report that blew the line cap, a source that needed a second attempt to open.

**It goes first** because the user is usually switching context back into a
review they started some time ago, and wants to know what just happened before
reading what was found. It **carries the register**, because it is conversation
about work performed rather than part of the deliverable.

**Nothing in it appears inside the template.** This block is where the cost
line, the model tiers and the fan-out mechanics live, and they live *only*
here — the template is what gets pasted elsewhere, where none of it means
anything.

### The template — in plain words

`daikenja:summary` is typed-only, so this skill cannot invoke it. Everything
needed from its template is given here.

Plain words is not a tone, it is two bans and a substitution:

- **Process vocabulary is banned from the template outright** — fan-out,
  chunk, subagent, glob, the compiler, model names, Sonnet, Opus, scratchpad,
  main thread. It describes how the review was performed, not what is wrong
  with the material, and it belongs in the Process block above.
- **Severity words stay, as labels, not as prose.** Blocker, Major and Minor
  are the ranking and must be visible — see the item shape below.
- **Domain vocabulary stays and gets glossed.** The source's acronyms, rule
  IDs and terms of art are the evidence; stripping them makes a finding
  unactionable. `daikenja:summary`'s glossing rule applies: five words or fewer, in
  parentheses, on first use. The gloss comes from the review file's Terms
  section, shortened to fit; a term still **unresolved** there is written
  with "(undefined in source)" instead of a guess.

The four sections:

- **Context**: **the first sentence is the action, not the grade.** What the
  reader should do — "Land PR #45 before this one; everything else here is
  editorial." Not "whether it is safe to trust as-is", which invites a hedging
  paragraph and collides with the no-verdict rule below. Then the review
  file's path as a link. Under 50 words, per the template.
- **Numbered findings**: Blockers and Majors, ranked, one per item; Minors
  collapsed into one item naming their count and pointing to the file. **This
  skill fixes its own item shape**, per `daikenja:summary`'s item-shape allowance,
  replacing its 20-word budget:

  > 1. **[Blocker] Pooling draft contradicts a rule already in force** — bans
  >    transaction pool mode (one connection reused per transaction);
  >    DB-SEC-006 allows it with owner approval. *(pooling draft, §4)*

  Severity label in brackets, first, always. Location in italics, last,
  always. Body under 30 words. **One titled line per finding, never a
  paragraph** — a finding that won't fit is two findings.
- **Recommendation**: only when there is one to make.
- **Notes**: the "not checked" line, verbatim from the file, **required even
  when nothing else in the report is**, plus any assumption carried from
  checkpoint 1. Scope caveats only — the cost and model lines are in the
  Process block now, and repeating them here is the mistake this split fixes.

**No pass/fail verdict here either** — a clean review is reported as what was
read and what wasn't found, same as the file. If nothing of substance turned
up, say so in one unmarked line; the file path and the "not checked" line still print,
since those are mandatory regardless of outcome.

A hard fault outranks everything else in the report and is stated before any
other finding, per the unprompted rule in §4 — never buried under minor
issues by rank order alone.

**Context may not contradict a Blocker.** If any finding in the report or in
the re-review delta (§5) is carried as a Blocker, Context cannot open with an
action that assumes it away. The two most common forms of this are "nothing
blocks the merge" printed above a finding the prior review called a Blocker,
and an action sentence that quietly drops the condition the Blocker imposes.
Reconcile per §5 before writing Context, not after.

**Then, when the source has a place for feedback**, a 💡 **Suggestion:** to
post the drafted comment from the review file — a PR review comment for a
PR, a page comment for a Confluence page, a thread reply for a Slack
message. Made once, after the report, with the draft's location. **This
skill never posts it**: posting is a separate, explicit request from the
user, handled outside this skill and never assumed from the suggestion.

## Failure cases

| Situation | What to do |
|---|---|
| The main thread is running below the Opus floor | **Ask before anything else.** Stop-and-restart on Opus is the recommended option; continuing is allowed but recorded in the file header and the report's Process block (§7). Never switch model mid-session. |
| The subject cannot be read (no access, wrong id, MCP server not authorized) | **Stop.** One line naming the subject and why it is unreadable. Retry at most once. Never continue on the references alone or substitute a checklist of what the subject ought to contain — that output reads like findings and is not. |
| A checkpoint 1 gap has no sensible default | It is not a question, it is a blocker: stop per the rule above and say what is missing. A dialog whose default is "guess" produces a review built on a guess. |
| The user says not to ask questions | Skip both checkpoints; every assumption goes in the review file's header and any question a chunk raises stays in **Questions raised** unanswered. |
| The source is too small to fan out (a single short document, one page, one PR) | Skip §3's split; one subagent (still Sonnet, still writing to the scratchpad) runs the full two-layer brief on the whole thing. The review file and report shape stay the same. |
| The source is a repository this session can write into | Write the review file under `docs/reviews/` as always **and** copy it to `DIGEST.md` at the repo root; say so in the scope line. |
| `docs/reviews/` does not exist in the project | Create it. The path is the contract; the folder's absence is not a reason to write elsewhere. |
| A subagent returns its findings inline instead of writing a file | Treat the response as non-compliant with the brief: have it rewritten to a scratchpad file before merging. Don't quietly accept the inline text just to move forward — that's the exact pattern this procedure exists to avoid. |
| A subagent's report exceeds the ~150-line cap | Accept it rather than discard findings, but flag the overrun in the merge step and consider whether the chunk should have been split further next time. |
| Two chunks' subagents disagree about content that spans both | Record the disagreement in the review file's "not checked" section rather than silently picking one — the main thread does not resolve it by reading the source itself. |
| A checkpoint 2 answer changes findings in several chunks | Re-run only those chunks, named in one line first; never the whole fan-out. |
| The user asks for the review's outcome before the review file is written | Decline to summarize verbally from partial subagent output; the file is what gets read, and the report is built from it, not from memory of the fan-out. |
| A hard fault surfaces in one chunk but the others come back clean | Still report it first, unprompted, ranked above the clean chunks' non-findings. A clean majority never demotes a hard fault. |
| This pass rates a finding lower than the prior review did | Carry the **higher** severity and name both in the re-review delta (§5). A finding gets quieter when someone fixes it, never because a second pass read it differently. |
| Context is about to say the source is safe while a Blocker stands | Reconcile first (§5), then rewrite Context around the condition the Blocker imposes. A report that answers "can I merge this?" two different ways is worse than one that says no. |
| A finding needs more than 30 words to state | It is two findings. Split it. Never let an item grow into a paragraph — that collapses the ranking, which is the only thing telling a cold reader what matters. |
| A finding can only be stated using process vocabulary (fan-out, glob, the compiler) | It is not a finding about the source, it is a fact about the run. Move it to the Process block. If something genuinely is wrong with the material, restate it in the source's own terms. |
| The cost line or model tier is about to appear in Notes | Move it to the Process block. Notes carries scope caveats only, and the template is what gets pasted where none of that means anything. |
| A prior review exists but its findings carry no location or quote (older format) | Diff on titles only and say so in the re-review delta; don't invent matches. |
| The user asks to post the drafted comment | That is outside this skill: acknowledge, and handle it as its own explicit write with its own confirmation. The suggestion never doubles as consent. |
| The request is for a standalone document review with no adversarial-content concern | This is `doc-review`'s territory, not this skill's — say so and suggest it instead of running the fan-out procedure unnecessarily. |
| `~/.claude/daikenja/glossary.md` is missing | Not a blocker, unlike Tensei. Run without it, ask about unglossed terms at checkpoint 2, save nothing, and say "no glossary installed" in the Process block. Never create the file. |
| A glossary entry exists but is `unverified`, or belongs to another project | Never use it silently. Ask at checkpoint 2 with the entry as the default; a confirmation rewrites the line without the mark, or adds a new line for this project. |
| The user says not to ask questions and terms are unglossed | Use verified entries for this project only; every other term is written "(undefined in source)" and listed as unresolved in the review file. Nothing is appended. |
| `glossary_lint.py` rejects a line this review just appended | Shorten or fix that line and re-run. Never leave a rejected line in place, and never edit a line this review did not write. |
| The glossary holds a term whose gloss the source contradicts | That is a finding about the source or a stale entry, and the user decides which: ask at checkpoint 2, never pick silently. |
| Tensei is not active (no plugin style, no `~/.claude/daikenja/tensei.md`) | Stop with the install lines from **Reporting** above. No fallback to inline rules. |
