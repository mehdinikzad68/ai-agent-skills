# Graphify provenance

- Creator: Safi Shamsi and the Graphify contributors.
- Repository: https://github.com/Graphify-Labs/graphify
- Pinned source: `86c57be8204673c2a1b9849a3292a7dd3ab373d8`.
- Runtime package at that revision: `graphifyy` 0.9.92.
- Original entry point: `graphify/skill-agents.md`.
- Licenses: Apache-2.0, with MIT portions retained in `upstream/LICENSE-MIT`.
- Copyright and attribution: retained verbatim in `upstream/NOTICE`.

The entry point is preserved as `upstream/UPSTREAM.md`, and the complete `graphify/skills/agents/references/` directory is preserved as `upstream/references/`. `upstream/SHA256SUMS` records all retained upstream bytes, using paths relative to the package root.

The adapter adds marketplace metadata and task-local source provisioning. Installation uses the pinned checkout's frozen `uv.lock`; semantic extraction uses Computer rather than a separate model API.

Changed inputs use full rebuilds because the evaluated incremental path lost an unchanged cross-file relationship. Directed builds, raw extraction preservation, and source checks constrain interpretation; they do not make the upstream graph lossless.

`scripts/prepare_preview.py` writes a separate HTML copy with in-memory theme preferences and a stacked narrow-screen layout. Original exports and upstream source remain unchanged. The preview retains the upstream version-pinned, integrity-checked vis-network CDN dependency.
