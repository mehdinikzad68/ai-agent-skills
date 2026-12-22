# Ontology Anything

Purpose: turn files and folders into a verified, schema-grounded ontology with exact provenance, using the stateless Rust engine. Every accepted fact keeps its source (exact quote, file, line); every fact without provenance goes to `held` with a reason and never silently enters memory. The engine is stateless: one input in, verified facts out, nothing kept between requests.

## When to use it
- Verified knowledge ingestion with provenance (code and structured data, offline).
- Building a retrieval index for the brain alongside FTS5 and `memory-vectors.db`.
- Checking a single fact against its source before it is trusted.

Not for:
- Writing to live memory (that is slice 3, owner-gated; this skill never writes `memory_entries` or `knowledge_docs`).
- Prose, images, audio or video extraction without a model decision (D4 is open; default is local Ollama, owner order required).
- Docs ingestion offline (Markdown/text is graphify's ingestion role per the slice-0 verdict; see the measured scope below).
- Graph storage, querying (Cypher/SPARQL), full-text search or Obsidian export (that is auto-ontology-mcp or your own store, not this engine).
- Starting the server, installing the agent skill into agent paths, or enabling watchers/hooks/MCP servers as side steps.

## Measured scope — v0.1.0 (slices 0–2, 2026-12-20; overrides README claims)
- Offline extraction eats only Python code. On the slice-0 corpus (8 files) it ate 3/8 (Python only) and rejected md/txt/csv/json with "this step needs a model". On the slice-1 corpus (627 Python files, agent-os-self) it extracted 627/627, 11,285 entities + 28,741 relations, 0 model calls, $0.
- Sampling on slice 1: 50/50 facts with complete correct provenance; independent re-read 20/20; replay byte-identical.
- Retrieval on the slice-2 golden set (12 questions): graph/code recall@1 0.875 vs literal 0.75; FTS5/memory 1.0; vector adds nothing on 4 rows. No evidence for a new vector store (sqlite-vec/Chroma) — build on landed FTS5 + `memory-vectors.db`.
- The CSV/JSON gap is open in both tools. Do not claim offline coverage the measurements do not support.

## Tool (pinned)
- Binary: release v0.1.0 (`ontology-anything-v0.1.0-x86_64-unknown-linux-gnu`), SHA-256 verified against `SHA256SUMS.txt`; `--version` → 0.1.0. Repo: `gogoymh/ontology-anything`, Apache-2.0. Do NOT `cargo install` and do NOT install rustup; reuse the pinned binary.
- Subcommands: `extract`, `serve`, `doctor`, `strategies`, `skill`, `ossie`. `strategies` lists 17 built-in strategies; the measured runs used `grounded_v17`.
- `doctor` shows missing dependencies (no `OPENROUTER_API_KEY`, no ffmpeg, agent skill not installed).

## Procedure
1. Define the corpus first, with explicit boundaries (paths, suffixes, exclusions). Exclude secrets, generated output, runtime folders, and other projects' data. Record the boundary and the per-suffix counts before any run.
2. Run the extract offline into a separate folder, outside live memory:
   `ontology-anything extract <corpus> --offline --merge -f property_graph -o <out>/oa-property-graph.json`
   and the same with `-f json_ld`. JSON goes to stdout, logs to stderr (`-v` for progress). A folder walk writes one JSON line per file; `--merge` unifies the folder into one graph. Exit 0 = all extracted; exit 3 = partial (some files failed — record which).
3. Map the output to an intermediate table (entity, type, relation, source, page/line/offset, confidence) in the separate folder.
4. Sample facts against their sources: each sampled fact is read at its stated file+line and marked true/false. Acceptance: ≥90% sampled facts with complete correct provenance; 0 facts without provenance in the accepted graph (all others to `held` with a reason); model calls offline = 0.
5. Verify: replay the extract (byte-identical output); independent re-read of 20 sampled facts; zero new rows in `memory_entries`/`knowledge_docs` (checked on a DB copy before/after, never on the live DB).

## Output and provenance contract
- Formats (`-f`): `property_graph` (JSON: `meta`, `schema`, `entities`, `relations`, `proposed_extensions`; contract 1.2), `json_ld`, `turtle`, `neo4j_csv`, `graphml`, `mermaid`, `auto_ontology_mcp`.
- Every entity and relation carries lineage: `source_blake3` (hash of the input bytes), `strategy`, `models` (`deterministic` when no model was called), `accepted_by` (`symbolic_parser`, `exact_quote_verifier`, `fuzzy_quote_verifier`, …). In `property_graph`/`json_ld` it is `lineage`; each fact's `provenance` holds the exact quote, file and line with `verified: true`.
- `meta` must read `ai_calls: 0`, `cost_usd: 0.0`, `model_used: deterministic`, `provider: offline` for an offline run. If `ai_calls` is not 0, the run was not offline — stop and report.

## Hard rules
- Read-only: never write to live memory, never touch the registry (owner-only), never change the Agent OS repo, never open a PR/merge/production.
- No model calls offline and no API keys: never set `OPENROUTER_API_KEY` for an offline run; a hosted model needs a separate owner decision (D4).
- No server: `serve` (HTTP :8080, gRPC :50051) starts only on an explicit owner order. No Docker build as a side step.
- No `skill install` into agent paths (the canonical skill lives in `~/workspace/custom-skills/` and syncs via the syncer; the sync itself is a separate owner-ordered step).
- No watchers, hooks, global installations, external database pushes, or MCP servers as incidental setup steps.
- A listing is not availability: the README's offline claims are claims, not measurements — the measured scope above governs.
