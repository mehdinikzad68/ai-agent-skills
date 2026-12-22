# Matt Pocock Skills — Grill Me / Grilling

## Provenance and scope

- **Source:** `github.com/mattpocock/skills` (owner: Matt Pocock), MIT License, Copyright (c) 2026 Matt Pocock. Full license text in `LICENSE` beside this file.
- **Installed from commit:** `6634aff3416b6cd9cc6ac825ab68349096ff35eb` (HEAD, 2026-12-19 08:54:59 UTC; "GitLab template: glab mr note create (#1629)"). Verified from the live repository on 2026-12-19.
- **Scope of this install:** only two upstream skills — `grill-me` (`skills/productivity/grill-me/SKILL.md`) and `grilling` (`skills/productivity/grilling/SKILL.md`). The rest of the upstream plugin (27 skills, including `grill-with-docs`, `wayfinder`, `to-spec`, `ask-matt`, `prototype`, `triage`, `domain-modeling`) is **not** installed. Where the guide below mentions one of those, it is a pointer to upstream, not an installed skill.
- **Merged into one Muse skill:** upstream ships `grill-me` as a one-line front door that calls `grilling`. In Muse there is no cross-skill call, so both are merged into this single file: §2 is the `grill-me` entry point, §3 is the `grilling` engine. `grill-me` cannot work without `grilling`, and here it never has to — they are the same file.

## Muse adaptation (what changed from upstream, and why)

- **Frontmatter removed.** Upstream `SKILL.md` files carry Claude Code frontmatter (`name`, `description`, `disable-model-invocation`). Muse convention is a frontmatter-free `SKILL.md` beside a `skill.yaml`; the metadata now lives in `skill.yaml`.
- **`disable-model-invocation: true` preserved as a rule, not a flag.** `grill-me` is user-invoked only: the agent must never start a `grill-me` session on its own. `grilling` (the engine) may be reached for by the agent when a plan, decision, or idea needs stress-testing, or when another skill needs an interview.
- **"Call the Skill tool with `grilling`"** (the entire upstream body of `grill-me`) is replaced by §3 of this file: load the grilling method below and run it.
- **"Dispatch a sub-agent"** means Muse subagent delegation, and only for fact-finding (reading files, checking the environment). Decisions are never delegated.
- **"Add this to your global `CLAUDE.md`"** (one-question-at-a-time opt-out) has no `CLAUDE.md` in Muse; the equivalent is a standing instruction from the user, recorded the same way as any other standing rule.
- **`agents/openai.yaml` files omitted.** They are display metadata for OpenAI agents (`display_name`, `short_description`); Muse does not use them.
- **Language.** The round format (`❓` / `➡️`) is kept exactly as upstream. Explanations to the user follow Vision's standing rule: standard formal Persian.

## 1. When to use

- The user has a loose idea (a feature, a product direction, a business call, a piece of writing) and wants it sharpened before anything is built.
- The user types `/grill-me` or `/grilling`, or uses any "grill" trigger phrase.
- A plan, design, or decision has not been fully thought through and quiet assumptions are the main risk.
- Start in a fresh conversation, not on top of a plan an agent already wrote. Reach for it as soon as the idea is worth taking seriously, long before it is worked out. Vagueness is not a reason to wait — the session exists to remove it. If the thing can already be specified precisely, grilling is not needed.

## 2. `grill-me` — the user-invoked entry point

- **User-invoked only.** Never start a `grill-me` session unprompted.
- **Stateless.** It writes no files and leaves no workspace behind. The only result is a clearer version of the idea.
- **Subject need not be code.** Business decisions, writing, what to do next — anything that cannot be thought through clearly alone.
- **Run the grilling engine (§3)** for the whole session.

## 3. `grilling` — the interview engine

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. The _decisions_ are the user's: put each to them and wait.

The session is done when the frontier is empty: every branch of the design tree visited, every fact looked up, nothing left silently assumed. **Do not act on it until the user confirms you have reached a shared understanding.**

## 4. Guardrails and known failure modes

- **Passivity is the main failure mode.** Answering "agreed" to forty questions produces a plan the agent wrote and the user nodded at. The user owns the scope: push back on questions, say when scope drifts, answer "I don't know" and mean it. A session with no pushback is a session that was not needed.
- **Ungrillable questions.** "One long form or three pages?" and "how should this interaction feel?" cannot be answered by talking. When one is hit, stop grilling, build the throwaway version, look at it, then come back and answer in one line. Sessions grow too long when an ungrillable question is talked through instead.
- **Scope too big.** If the session runs toward hundreds of questions, the scope is too large: break the work into smaller pieces first, then grill each one.
- **The frontier is chosen by judgement, not computed from a graph.** Two questions can land in one round and only later turn out to be dependent. The guard is the user saying so; that reopens the affected branch in the next round.
- **The recommendation can argue against the question as worded**, so agreeing with the recommendation can mean answering "no" to the question. When that happens, answer the recommendation and say so.
- **One question at a time is a supported opt-out**, not a workaround: on the user's request, ask one question per round instead of the whole frontier.
- **Never answer your own decisions.** An agent running `grilling` that answers its own questions has broken the skill. There is no async mode: a grilling session nobody answers produces the agent's opinion, not the user's.
- **Use the best model available.** Grilling depends on the model's own knowledge of how systems break; implementation afterwards can use a cheaper model.

## 5. Review record (2026-12-19)

- **Static scan — SkillSpector v2.13.9, `--no-llm`:**
  - `grill-me`: **0/100, LOW, SAFE**, no issues. 2 files (`SKILL.md`, `agents/openai.yaml`), 100% coverage, no executable scripts.
  - `grilling`: **8/100, LOW, SAFE**, 1 MEDIUM flag — EA2 (Autonomous Decision Making) at `SKILL.md:28`, confidence 80%. Manual read of the flagged line: it dispatches a sub-agent only to look up a fact from the environment; the same passage reserves all decisions to the user ("put each to them and wait") and the session forbids acting until the user confirms shared understanding. **Verdict on the flag: false positive in context; no change needed.** No other flags; no secrets, network calls, or code execution in either skill.
- **Manual three-lens review:**
  - _Security:_ no file writes (`grill-me` is stateless; `grilling` writes nothing), no external calls, no executable content, no credentials. Clean.
  - _Quality:_ method is complete and self-consistent (design tree, frontier, rounds, recommended answers, confirmation gate); limits are documented upstream (frontier by judgement, recommendation/wording mismatch, weaker models skipping the gate).
  - _Fit for Muse:_ merges cleanly into one skill file; adaptations are listed above; no conflict with installed skills (no `grill-me`/`grilling` skill existed before this install).
- **Fuller guidance:** `references/grill-me-guide.md` and `references/grilling-guide.md` (adapted from upstream `docs/productivity/grill-me.md` and `docs/productivity/grilling.md`).
