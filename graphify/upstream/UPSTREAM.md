---
name: graphify
description: "Use for any question about a codebase, its architecture, file relationships, or project content — especially when graphify-out/ exists, where the question should be treated as a graphify query first. Turns any input (code, docs, papers, images, videos) into a persistent knowledge graph with god nodes, community detection, and query/path/explain tools."
---

# /graphify — curated upstream workflow

Condensed from the upstream entry point (Graphify-Labs/graphify,
pinned source `86c57be8204673c2a1b9849a3292a7dd3ab373d8`, `graphifyy` 0.9.92).
This file is **not verbatim upstream**: the long command blocks live in the
detail files listed at the end, so the hash in `upstream/SHA256SUMS`
no longer matches this file. The verbatim upstream reference files in
`references/` are untouched. Origin and adapter changes:
`../references/provenance.md`.

Turn any folder of code, docs, papers, images, or video into a navigable
knowledge graph with community detection and an honest audit trail
(EXTRACTED / INFERRED / AMBIGUOUS). Outputs: interactive HTML, GraphRAG-ready
JSON, and a plain-language `GRAPH_REPORT.md`. The graph is persistent across
sessions; community detection surfaces cross-document connections.

## Adapter overrides — read first

`SKILL.md` and `../references/computer-runtime.md` override this upstream
workflow where they conflict. The overrides that matter most:

- **Install:** do not run the upstream `uv tool install` / `pip install`
  step. Use the pinned checkout `.venv` interpreter and `.venv/bin/graphify`,
  and initialise the `graphify-out/.graphify_python` and `.graphify_root`
  sidecars with it.
- **Semantic extraction:** use the running Computer, not a Gemini key. Do
  not inspect `GEMINI_API_KEY` / `GOOGLE_API_KEY`, do not print the upstream
  key-setup tip, and do not install `graphifyy[gemini]`.
- **Builds:** always directed (`directed=True`). Use full rebuilds for
  changed inputs; the incremental `--update` path is not supported by this
  adapter.
- **No incidental setup:** do not enable watchers, commit hooks, MCP servers,
  or external database pushes (Neo4j / FalkorDB) as a side effect of a build.

## Usage

```
/graphify                                             # full pipeline on current directory
/graphify <path>                                      # full pipeline on a path
/graphify https://github.com/<owner>/<repo>           # clone, then full pipeline
/graphify https://github.com/<owner>/<repo> --branch <branch>
/graphify <url1> <url2> ...                           # clone each, merge into one cross-repo graph
/graphify <path> --mode deep                          # thorough extraction, richer INFERRED edges
/graphify <path> --update                             # upstream only — not supported by this adapter
/graphify <path> --directed                           # directed graph (source→target); adapter default
/graphify <path> --whisper-model medium               # larger Whisper model for transcription
/graphify <path> --cluster-only                       # rerun clustering on existing graph
/graphify <path> --no-viz                             # skip visualization, report + JSON only
/graphify <path> --html                               # no-op, HTML is the default
/graphify <path> --svg                                # also export graph.svg
/graphify <path> --graphml                            # export graph.graphml (Gephi, yEd)
/graphify <path> --neo4j | --falkordb                 # generate graphify-out/cypher.txt
/graphify <path> --neo4j-push <bolt> | --falkordb-push <url>  # push directly; never incidental
/graphify <path> --mcp                                # MCP stdio server; never incidental
/graphify <path> --watch                              # auto-rebuild on changes; never incidental
/graphify <path> --wiki                               # agent-crawlable wiki (index.md + one article per community)
/graphify <path> --obsidian [--obsidian-dir ~/vaults/my-project]
/graphify add <url> [--author "Name"] [--contributor "Name"]
/graphify query "<question>" [--dfs] [--budget 1500]  # BFS broad context; --dfs traces a path
/graphify path "AuthModule" "Database"                # shortest path between two concepts
/graphify explain "SwinTransformer"                   # plain-language explanation of a node
```

## When invoked

- `/graphify --help` or `-h` with no other arguments: print the `## Usage`
  section above verbatim and stop. Run no commands, detect no files, do not
  default the path to `.`.
- **Fast path — existing graph:** if `graphify-out/graph.json` exists relative
  to the current working directory and the request is a natural-language
  question about the codebase (not an explicit rebuild: `--update`,
  `--cluster-only`, or a bare path/URL implying fresh extraction), skip Steps
  1–5 entirely and jump to the Query entry under `## Subcommands`. Run `graphify query "<question>"`
  immediately. Do not run detect, do not check corpus size, do not ask the
  user to narrow.
- No path given: use `.`. Do not ask the user for a path.
- A path starting with `https://github.com/` or `http://github.com/` is a
  GitHub URL: run Step 0 first.
- Follow the steps in order. Do not skip steps.

Substitutions used in every detail-file block: `INPUT_PATH` is the actual
scan path; `IS_DIRECTED` is `True` with `--directed` (always in this adapter)
and `False` otherwise — never leave the literal in code; `SPEC_PATH` is the
absolute path of the `extraction-spec.md` file in `upstream/references/`,
the same file in Steps B0 and B3; `CHUNK_PATH` is absolute, under
`$(pwd)/graphify-out/`;
in every bash block, `python3` means `$(cat graphify-out/.graphify_python)`.

## Pipeline

| Step | What happens |
|---|---|
| 0 | GitHub URLs / multi-path merge only. Clone, merge, resolve a local path. See `references/github-and-merge.md`. Plain local paths skip it. |
| 1 | Interpreter. Upstream detects a Python (uv tool, binary shebang, `python3`) and installs `graphifyy` if needed; this adapter replaces that with the pinned `.venv`. Either way, write `graphify-out/.graphify_python` and save the scan root to `graphify-out/.graphify_root` through a quoted heredoc (a bare `cd` or unquoted heredoc would let a malicious path execute as shell code). |
| 2 | Detect. `graphify.detect.detect` over the scan path, with build excludes and gitignore; write `.graphify_detect.json` from Python, not a shell redirect (#2528). Present a silent-read summary — `Corpus: X files · ~Y words`, with code/docs/papers/images/video counts, omitting zero categories — never cat the JSON. Stop on 0 files; report `skipped_sensitive` files by name (#2106); over 2,000,000 words or 500 files, warn and rank the top 5 first-level subdirectories, ask which subfolder to run on, and wait — unless everything is in `(root)`, in which case suggest `--no-cluster` and proceed. |
| 2.5 | Video/audio only if video files were detected. Transcribe first (see `references/transcribe.md`), then treat transcripts as docs in Step 3. |
| 3 | Extract. Two parts, run in parallel: **A** structural AST extraction for code (deterministic, free); **B** semantic extraction for docs, papers, images via parallel subagents. `--mode deep` passes `DEEP_MODE=true` to every subagent in B2. Code-only corpora skip B entirely but still write an empty `.graphify_semantic.json`, or Part C fails with `FileNotFoundError`. |
| 3A | AST: `extract(code_files, cache_root=INPUT_PATH, root=INPUT_PATH)` — `root=` anchors node ids and `source_file`; without it the anchor falls back to `cache_root` and renames every node (#3727). Writes `.graphify_ast.json`. |
| 3B | Semantic: check the cache first (B0, content files only — code is already AST), split uncached files into 20–25-file chunks with each image alone and same-directory files together (B1), dispatch all subagents in one message with the `extraction-spec.md` prompt verbatim (B2), then collect, cache, and merge (B3). Print a timing estimate first (`ceil(uncached/22)` agents, ~45 s per batch). A chunk file on disk is the success signal; a missing chunk means a read-only subagent — warn, never silently skip. If more than half the chunks fail, stop and re-run with `general-purpose` subagents. After each agent call, write its real token counts from the tool result's `usage` field into the chunk JSON before merging (chunk JSONs carry placeholder zeros). Cache entries are stamped with the extraction prompt (#1939); a stale `.graphify_cached.json` is deleted, never merged (#1392). |
| 3C | Merge AST + semantic into `.graphify_extract.json`, AST nodes first, semantic deduplicated by id. Stamp every semantic node and edge `_origin: 'semantic'` — without it, a doc node whose `source_location` looks like `L12` reads as AST and the next update deletes it (#2843). |
| 4 | Build, cluster, analyze, output. `build_from_json(extraction, root=INPUT_PATH, directed=IS_DIRECTED)` with `root=` matching the `--update` runbook (#1361). Guard before any write: an empty graph must not clobber a good `graph.json` / report / analysis sidecar — stop on `ERROR: Graph is empty`. Cluster, score cohesion, find god nodes, surprising connections, and suggested questions (placeholder labels first). Export `graph.json` **first**: the #479 shrink-guard returns `False` and writes nothing when the new graph is smaller than the existing one — only then write `GRAPH_REPORT.md` and `.graphify_analysis.json`, or the report would describe a graph `graph.json` does not contain (#1392). |
| 4.5 | Graph health check (read-only, never aborts): `diagnose_extraction` surfaces edge collapse, dangling/missing endpoints, and self-loops. A warning goes in the final summary; the graph is still usable. |
| 5 | Label communities: read `.graphify_analysis.json`, name each community in 2–5 plain words (e.g. "Attention Mechanism"), regenerate the report and questions with the real labels, save `.graphify_labels.json`, and re-export `graph.json` so nodes carry `community_name` (#2490). If the shrink-guard still refuses, surface it — do not force past it. |
| 6 | HTML always unless `--no-viz` (`graphify export html`, auto-aggregating above 5,000 nodes). Obsidian vault only with `--obsidian` (default `graphify-out/obsidian`, or `--dir` with `--obsidian-dir`). |
| 6b–8 | Wiki, Neo4j, FalkorDB, SVG, GraphML, MCP, and the token-reduction benchmark run only on their flags (benchmark also when `total_words` > 5,000). See `references/exports.md`. Run `--wiki` before Step 9 cleanup, while `.graphify_labels.json` still exists. |
| 9 | Manifest, cost, cleanup, report. Save the manifest with `root=INPUT_PATH` (#1417); stamp only semantic files that actually produced output, so a failed chunk is re-queued instead of marked done forever (#2015); clear stale `semantic_hash` on dispatched-but-unstamped files (#1948); scan the raw full corpus so newly excluded files are dropped, not treated as deletions (#1908). Append the run to `graphify-out/cost.json` and print this run and all-time token totals. Delete the `.graphify_*.json` sidecars, chunk files, and `.needs_update`. |

## After the build

Tell the user `Graph complete. Outputs in <absolute path>/graphify-out/` with
`graph.html`, `GRAPH_REPORT.md`, `graph.json`, and `obsidian/` only if
`--obsidian` was given, plus the sponsor line
(https://github.com/sponsors/safishamsi). If the directory is inside a git
repository, add one line to the report: `graphify-out/` was written into the
working tree, so unless the repository already ignores it, it will show in
`git status`; the user can add `graphify-out/` to `.gitignore`, or commit
only the outputs their team should share
(https://docs.graphify.com/guides/team-workflows).

Paste only the God Nodes, Surprising Connections, and Suggested Questions
sections of `GRAPH_REPORT.md` into chat — never the full report. Then offer
to explore: pick the single most interesting suggested question (most
community boundaries crossed, or most surprising bridge node) and ask,
"The most interesting question this graph can answer: **[question]**. Want me
to trace it?" If yes, run `/graphify query "[question]"`, walk through the
answer with the graph structure, and end each answer with a natural follow-up
("this connects to X — want to go deeper?"). The graph is the map; after the
pipeline, be the guide.

## Subcommands

- **Interpreter guard:** before `--update`, `--cluster-only`, `query`, `path`,
  `explain`, or `add`, check `graphify-out/.graphify_python` exists; if it is
  missing, re-resolve the interpreter first (verbatim block in
  `../references/upstream-finish.md`). This adapter re-resolves to the pinned
  `.venv/bin/python`.
- **`--update` / `--cluster-only`:** `--update` re-extracts only new/changed
  files; `--cluster-only` reruns clustering on the existing graph. See
  `references/update.md`.
- **Query:** when `graphify-out/graph.json` exists, answer from the graph,
  not by rebuilding: `graphify query "<question>"`. Expand the question
  against the graph's own vocabulary first, so a wording mismatch does not
  collapse the answer to noise. If the CLI is unavailable, fall back to an
  inline NetworkX traversal of `graph.json`. Answer only from what the graph
  output contains, and quote `source_location` when citing a specific fact.
  BFS/DFS modes, `--budget`, the NetworkX fallback, `save-result` feedback,
  and the `path` / `explain` flows: see `references/query.md`.
- **Add / watch:** `/graphify add <url>` fetches a URL into the corpus;
  `--watch` auto-rebuilds on file changes. Neither is part of the default
  build: see `references/add-watch.md`.
- **Commit hook / AGENTS.md:** installing the post-commit auto-rebuild hook
  or wiring graphify into a project's `AGENTS.md`: see
  `references/hooks.md`.

## Honesty Rules

- Never invent an edge. If unsure, use AMBIGUOUS.
- Never skip the corpus check warning.
- Always show token cost in the report.
- Never hide cohesion scores behind symbols — show the raw number.
- Never run HTML viz on a graph with more than 5,000 nodes without warning the user.

## Detail Files

- `../references/upstream-install-detect.md` — verbatim Step 0–2.5 blocks: interpreter detection/install, scan-root sidecar, detect call, corpus summary and large-corpus narrowing. Open with `muse.read` when running Steps 0–2.
- `../references/upstream-extract.md` — verbatim Step 3 blocks: AST extraction, semantic fast path, cache check (B0), chunking (B1), subagent dispatch (B2), collect/cache/merge (B3), and the AST+semantic merge (Part C). Open with `muse.read` when running Step 3.
- `../references/upstream-build-label.md` — verbatim Steps 4, 4.5, and 5 blocks: build/cluster/analyze/export, health check, and community labelling. Open with `muse.read` when running Steps 4–5.
- `../references/upstream-finish.md` — verbatim Step 6, Steps 6b–8, and Step 9 blocks, the interpreter guard for subcommands, and the final report / explore text. Open with `muse.read` when running Steps 6–9 or a subcommand.
- `references/github-and-merge.md` — clone, cross-repo merge, and monorepo flow (Step 0). Open with `muse.read` for GitHub URLs or multi-path runs.
- `references/transcribe.md` — video/audio transcription (Step 2.5). Open with `muse.read` when video files were detected.
- `references/extraction-spec.md` — exact subagent extraction prompt: JSON schema, node-ID rules, confidence rubric, hyperedge, and vision rules (Step B2). Open with `muse.read` only when dispatching semantic subagents.
- `references/exports.md` — wiki, Neo4j, FalkorDB, SVG, GraphML, MCP, and benchmark exports (Steps 6b–8). Open with `muse.read` only when one of those flags is present.
- `references/update.md` — `--update` and `--cluster-only` flows. Open with `muse.read` only for those subcommands (upstream only; `--update` is not supported by this adapter).
- `references/query.md` — vocabulary expansion, BFS/DFS modes, `--budget`, NetworkX fallback, `save-result`, `path`, and `explain`. Open with `muse.read` for any query, path, or explain run.
- `references/add-watch.md` — `add` and `--watch` flows. Open with `muse.read` only for those.
- `references/hooks.md` — commit hook and native AGENTS.md integration. Open with `muse.read` only when asked to install them.
- `../references/provenance.md` — origin, pinned source, licenses, and adapter changes. Open with `muse.read` when the provenance or the verbatim/adapter boundary is in question.
- `../references/computer-runtime.md` — pinned-checkout provisioning, Computer semantic extraction, full-rebuild rule, and preview copy. Open with `muse.read` before running the pipeline in this skill.
