---
name: summary
description: 'Emits a fixed, skimmable summary format — Context, numbered findings, optional Conclusion and Notes. Runs only when the user types its command.'
metadata:
  version: 1
disable-model-invocation: true
---

# Summary format

A fixed output template, used only when the user types its command. It exists because
some subjects (a decision with several factors, a research pass, a comparison
of options) are better read as a scannable structure than as prose — but only
when asked for by name, not as the default for every summarization request.

**Trigger discipline:** this is an opt-in format, not a general-purpose
summarizer. It runs only when typed, as `/daikenja:summary [subject]`. A later
bare "summarize this" or "can you sum that up" gets a normal, freeform
response — reusing this template unasked is the wrong failure mode, not a safe
default.

**Length:** the section budgets below govern this response, in place of any
default brevity rule (a short-answer default, a word cap with an offer to
expand). The template is printed in the conversation, not moved to a file for
being long. Tone, confidence and sourcing rules still apply inside the format,
as does mirroring the user's language. **Tensei's markers are the one
exception**: they stay outside the template, per **Reporting** below.

**Audience — the template is written for a reader who was not in this
session.** The four sections get quoted and pasted elsewhere, so anything that
only resolves in this conversation breaks there. No "as you asked", no "the
earlier review", no "the point above", no back-reference to a turn: name the
thing, restate the fact, give the date. This rule governs the template only;
the lines around it are conversation and may refer to the session freely.

**Gloss what the subject didn't define.** Any term the subject itself doesn't
explain — an acronym, an internal identifier, house jargon, a domain term of
art — gets a gloss of five words or fewer in parentheses on first use:
*transaction pool mode (one connection reused per transaction)*, *DBO
(database owner team)*. The gloss is part of the item and doesn't count
against its word budget. Never drop a term to avoid glossing it: the term is
usually the evidence, and a summary that removes it can't be acted on.

**Where a gloss comes from.** First the subject and this session. Then, if
`~/.claude/daikenja/glossary.md` exists — the domain glossary `/daikenja:setup-user`
creates; its entry shape is defined in `daikenja:review`'s
**Domain glossary** section — `Grep` it for the term (`^- \*\*<term>\*\*`,
case-insensitive) and shorten the entry's gloss to fit. Never `Read` the
file whole, and never write to it from here: `daikenja:review` is the only skill
that appends entries. An entry marked `unverified`, or one whose project is
not the subject's, may still be used, but the gloss then ends in a question
mark — *DBO (database owner team?)* — and Notes says which terms were
glossed from unconfirmed entries. With no file, or no entry, and nothing in
the subject to go on, write *(undefined in source)* instead of a guess. The
glossary is the user's own data: nothing from it appears in the output
beyond the glosses actually used.

**PII/PCI check:** before producing output, scan the subject matter for
credentials, keys, tokens, card numbers, SSNs, or other PII/PCI. If present,
open with a one-line ⚠️ **Warning:** before continuing, per standing policy.

**Subject:** if invoked with an argument (`/daikenja:summary the auth refactor`),
summarize that. With no argument, summarize the current conversation or
working context.

**Too thin to summarize:** if the subject is a single fact or one-line answer,
say so in one line and answer plainly — don't pad a one-fact answer into the
full template.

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

**This skill's deliverable is the template itself.** The four sections below
are what the user reads, quotes and pastes elsewhere, so **no marker ever
appears inside them** — not in Context, not on a numbered item, not in
Conclusion or Notes. Markers belong only to the lines *around* the template:
the PII warning above, the too-thin one-liner, a ℹ️ **Notice:** when the
subject rests on a premise the summary would otherwise repeat uncorrected.

Tensei's headline-first rule is already met by Context, which *is* the
compressed answer. Nothing else in Tensei restructures this format.

## Output structure

Emit sections in this exact order. Don't label them "Section 1/2/3/4" — use
natural headers (or none) as shown below.

1. **Context** — under 50 words. **The answer itself, compressed** — what the
   solution looks like, what the verdict is, what was found. Not a recap of
   the conversation, not "this is a summary of X and why it matters." If the
   user read only this paragraph, they should already know the substance; the
   numbered list is the detail behind it. No header needed, or a light one
   like "Context."

2. **Numbered list** — the substance. This is the required core of the format.
   Items are whatever the subject calls for: facts, reasons, alternatives,
   issues, actions, risks, findings. Item count is unbounded — as many as the
   subject genuinely has, no padding to hit a round number, no truncating to
   fit one. Each item: a **bolded one-line title**, then an explanation under
   20 words, on the same line.

   **A skill that emits this template may fix its own item shape in place of
   that budget** — a severity prefix, a location, a required citation — and
   when it does, its shape governs and this budget doesn't apply. What never
   changes is that an item is one titled line, not a paragraph. A budget a
   caller genuinely can't meet gets abandoned silently and the format
   collapses into prose, which is the failure this allowance exists to
   prevent; the caller states its shape instead of quietly overrunning.

3. **Conclusion / recommendation** — under 50 words. Include *only* when
   there's a real conclusion, recommendation, or verdict to state. Omit this
   section entirely for purely descriptive summaries — never emit an empty or
   filler version of it.

4. **Notes** — free-form prose, up to ~250 words. Caveats, uncertainty,
   confidence levels, adjacent risks, anything worth flagging that wasn't
   directly asked for. Include only when it adds real value; omit silently
   otherwise.

Sections 1 and 2 are always required. Sections 3 and 4 are conditional — cut
them rather than leave a weak or empty version.

## Worked example

**Subject:** "give me a summary of switching this repo's CI from Travis to
GitHub Actions"

> **Context**
> Port `.travis.yml` to a GitHub Actions job matrix, re-add secrets by hand,
> rewrite the cache config, swap the README badge. Four discrete changes; the
> cache rewrite is the only non-mechanical one.
>
> 1. **Config format differs** — `.travis.yml` steps map to a YAML job matrix
>    under `.github/workflows/`, not a 1:1 port.
> 2. **Secrets need re-adding** — Travis env vars aren't copied automatically;
>    each must be re-entered as a GitHub Actions secret.
> 3. **Build cache behaves differently** — Actions caches by key+path, so the
>    old Travis cache config needs rewriting, not just moving.
> 4. **Badge URL changes** — the README status badge points at Travis; it'll
>    silently show stale state until swapped.
>
> **Recommendation**
> Migrate now — the old Travis builds no longer run for this repo, so there's
> no working baseline to protect. Budget for the cache rewrite; it's the part
> most likely to eat time.
>
> **Notes**
> Confidence is high on the config/secrets/badge points (mechanical, well
> documented). The cache-behavior claim is likely rather than certain — worth
> a quick check against GitHub's actions/cache docs before relying on it for a
> large build.

## Failure cases

| Situation | What to do |
|---|---|
| A later bare "summarize this" after this format was used | Answer freeform. Reusing the template unasked is the wrong failure mode, not a safe default. |
| The subject is one fact or a one-line answer | One line saying so, then the plain answer. No template, no markers. |
| The subject contains credentials, keys, tokens or PII/PCI | One-line ⚠️ **Warning:** first, then continue. Never quote the secret itself into the summary. |
| `/daikenja:summary` invoked with an argument naming something absent from the session | **Stop.** One line naming what was asked for and that there is nothing on it here. Never summarize a subject reconstructed from guesswork — the same blocked-subject rule `review` applies to reviews. |
| An item needs a term the subject never defines | Gloss it in five words or fewer, in parentheses, on first use. Never leave a bare acronym or internal identifier in a section that gets pasted elsewhere, and never drop the term to avoid the gloss. |
| A section is about to say "as you asked", "the earlier review", or "the point above" | Restate the fact instead. The template is read by someone who wasn't in the session, and a back-reference is unresolvable there. |
| An item genuinely can't fit the 20-word budget | If a calling skill fixed its own item shape, use that shape. Otherwise split it into two items. Never let it grow into a paragraph — prose is the failure mode, not length. |
| There is no real conclusion or recommendation | Omit section 3 entirely. Never emit a filler version. |
| Nothing worth flagging beyond the findings | Omit section 4 silently. |
| Tensei is not active (no plugin style, no `~/.claude/daikenja/tensei.md`) | Stop with the install lines from **Reporting** above. No fallback to inline rules. |
