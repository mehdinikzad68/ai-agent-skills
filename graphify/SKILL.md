# Graphify

Use the original Graphify extraction, analysis, and export pipeline. Preserve the distinction between source evidence, inferred relationships, and graph layout.

1. Read `references/computer-runtime.md`. Run `bash <skill-directory>/scripts/bootstrap.sh <absolute-runtime-directory>` and install the pinned checkout with `uv sync --project <runtime>/source --frozen --no-dev`. Use that checkout's `.venv/bin/python` and `.venv/bin/graphify`, not a global installation.
2. Read `<runtime>/source/graphify/skill-agents.md` in full. Its references live under `<runtime>/source/graphify/skills/agents/references/`. Replace only the installation and host-specific steps described here; follow the actual structural and semantic extraction workflow.
3. Establish the authorized corpus and exclude generated outputs, runtime directories, secrets, and unrelated data. Use the running Computer model for semantic extraction, not a third-party model API. Do not inspect API-key environment variables or print the upstream key-setup suggestion.
4. Build with directed edges. Preserve the original extraction JSON, relation types, confidence, source paths, and source locations alongside the analyzed graph. Use full rebuilds for changed inputs in this version; the incremental path is not supported by this adapter.
5. Export the graph JSON, `GRAPH_REPORT.md`, and upstream HTML. For a Computer preview, run `<runtime>/source/.venv/bin/python <skill-directory>/scripts/prepare_preview.py <original.html> <separate-preview/index.html>`. Inspect the resulting preview and retain the original exports unchanged.
6. Answer the user's questions against the source files and typed edges, not just visual proximity or shortest paths. Report skipped files, parser failures, extraction limits, and any relationship lost during graph reduction.

## Interpretation and scope

- A graph path is not necessarily a call chain. Imports, containment, candidate dynamic calls, and actual calls have different meanings; communities are heuristics, not verified subsystem boundaries.
- The directed graph can still collapse parallel relationships. Use the preserved extraction JSON and source when that distinction matters; do not claim complete call-graph fidelity.
- Do not enable watchers, hooks, global installations, external database pushes, or MCP servers as an incidental setup step.
- The preview adapter changes only transient theme storage and small-screen layout. It does not fix extraction, add missing metadata, or establish that an inference is true.

Read `references/provenance.md` for origin and adapter changes. Retain all three upstream license/notice files in redistributed source.
