# Manuscript Terminology Lock & Humanizer

Distilled on install (2026-12-04) from the 14-file package `Academic/Humanizer-Article/SpectraMiner-Humanization-Jan2026/` (Master Index, Modular Prompts, Quick Reference, Example Walkthrough, AI Disclosure, and the Rules-File set). The package's central invention is the **Terminology Lock File (TLF)**: before any rewriting, the manuscript's non-negotiable terms and numbers are locked, so polishing can never silently change the science.

## Core protocol (the "Brain" workflow — Humanizer v2.1)

1. **Lock first.** If the manuscript has no TLF, build one before touching prose (shape below). If it has one, load it and treat it as law for the whole session.
2. **Diagnose.** Read the section once and name the AI-pattern problems found (uniform sentence rhythm, staged openers, voice imbalance, inflated phrasing) — the Example Walkthrough method: diagnosis before rewrite, shown to the user for non-trivial sections.
3. **Rewrite section by section** under that section's rules (below). Never process a whole manuscript in one pass.
4. **Verify against the lock.** After rewriting, mechanically check: every locked term appears in its exact locked form; every locked number is byte-identical (never rounded, never re-formatted); no new number, claim, or citation appeared.
5. **Report.** Return the rewritten section plus a short change note: patterns fixed, and explicit confirmation that the lock check passed — or the discrepancy, if it did not.

## The TLF — required shape
1. **Primary concepts** — exact phrases to use verbatim (e.g. for SpectraMiner: "human-in-the-loop AI framework", "PCHIP interpolation", "regulatory-grade accuracy").
2. **Statistical metrics & performance data** — exact format, with the standing rule: **numbers are never rounded, converted, or "tidied"**.
3. **Chemical compounds** — case rules (lowercase mid-sentence, etc.).
4. **Chemical / technical classes** — standardised nomenclature.
5. **Regulatory & standards terms** — exact forms.
The worked reference instance is `references/spectraminer-tlf.md`.

## Section rules (condensed from Rules-File)

**Abstract** — Follow the specified sentence-rhythm pattern; open with a substantive finding or problem statement. Forbidden: staged/generic openers ("In recent years…", "It is well known that…") and any opener that could head any paper. Data integrated into sentences, not listed.

**Introduction & Discussion** — Voice: 70–80% active. Introduction follows the funnel: field → gap → this work, each step narrower. Discussion interprets, compares, and limits — it does not re-list results.

**Methods** — Passive voice is correct and expected (50–60% passive): the actor is irrelevant, the procedure is the subject. Active (40–50%) for deliberate design choices ("We selected…"). Precision and reproducibility outrank style.

**Results** — Long sentences (30–35 words) are acceptable and often necessary when a result, its condition, and its value belong together. Follow the data-presentation patterns: finding first, then the numbers that carry it, then the comparison. No interpretation beyond one bridging clause — interpretation lives in Discussion.

**All sections** — Examples Gallery principle: prefer a shown before/after over an abstract rule when teaching a fix; keep the writer's real voice, remove only the machine patterns.

## Non-negotiable rules
- A locked number changed by even one digit is a critical error, not an edit. If the source number looks wrong, flag it — never silently fix it.
- No invented data, references, or methods detail may enter during polishing. A gap is marked, not filled.
- Human authorship is real: the output is an edited draft for the author's review, and the AI-disclosure statement (below) must match what was actually done — never overstate or understate the AI's role.

## AI-use disclosure
When the manuscript is headed to a journal, include or update its disclosure using `references/ai-disclosure.md`: name the tools and versions, what they were used for (language editing vs code help), the human-oversight statement, and place it where the target journal requires (policies differ — Nature Portfolio, Science/AAAS, Elsevier, Springer, Wiley, ACS summarised in the reference). Run the pre-submission checklist there before declaring the manuscript submission-ready.

## Boundaries
- General prose (non-scientific): use `humanizer`. Manuscript drafting and submission structure: `scientific-writing` / `supervisor-aligned-scientific-writing`. This skill governs *how existing scientific prose is rewritten without changing its content*.
- It never applies to someone else's manuscript under review — that is `peer-review` / `journal-referee-review`, where rewriting the text is out of scope.
