# Computer runtime

Provision outside the corpus so Graphify cannot ingest its own runtime:

```bash
bash <skill-directory>/scripts/bootstrap.sh <runtime>
uv sync --project <runtime>/source --frozen --no-dev
<runtime>/source/.venv/bin/python -c "import importlib.metadata; print(importlib.metadata.version('graphifyy'))"
```

Use `<runtime>/source/.venv/bin/python` as `PYTHON` in the upstream workflow and `<runtime>/source/.venv/bin/graphify` for CLI queries. Replace upstream's floating `uv tool install --upgrade` / `pip install` step completely. Initialize upstream's output/interpreter sidecars as documented, using this interpreter and the authorized corpus.

Read `<runtime>/source/graphify/skill-agents.md` and its references in `graphify/skills/agents/references/`. Use Computer for semantic chunks. Do not inspect provider credentials, emit the upstream key-setup suggestion, or install optional model-provider backends.

## Changed inputs and graph meaning

Do not use `--update`, `graphify update`, or watches. Preserve the previous output outside the corpus and run the full extraction/build path into a fresh output directory. Explicitly exclude old outputs and generated artifacts. A passing graph-health check did not detect the incremental relationship loss in evaluation.

Use directed construction, but retain raw structural and semantic JSON before reduction. The upstream graph may collapse parallel relationships, and the viewer does not expose every source/type field. For call-path questions, check source/target direction, relation, confidence, and the source files themselves.

Do not represent unsupported parser coverage, missing document conversions, or zero-initialized token counters as successful coverage or measured zero cost.

## Preview copy

After upstream HTML export:

```bash
<runtime>/source/.venv/bin/python <skill-directory>/scripts/prepare_preview.py \
  <upstream-output/graph.html> <separate-preview/index.html>
```

The script refuses in-place edits and unexpected template structure. It replaces only the known theme-storage statements and adds narrow-screen layout rules. It preserves graph data, attribution, CDN integrity, and the original file. Inspect the preview at desktop and narrow widths before delivery; this adapter does not repair extraction or validate graph semantics.
