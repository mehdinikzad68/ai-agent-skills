# Reverse engineer

Use the existing REA workflow, not a replacement investigation methodology.

## Start with the upstream skill

1. Read `upstream/reverse-engineer-anything/UPSTREAM.md` in full. This is the unmodified upstream SKILL.md, renamed only to avoid a second install entry point. Its relative links resolve inside `upstream/reverse-engineer-anything/`; the complete upstream skill and six reference guides are preserved.
2. Identify the user's exact target and bounded outcome. Record which evidence is available: shipped artifact, live behavior, documentation, or implementation source. Do not silently substitute another application.
3. Read `references/computer-runtime.md` and use this skill's `scripts/rea.sh` launcher with `rea-agents@6.5.0` provisioned from the bundled lockfile. Do not substitute a global or other existing REA runtime, run `rea update`, or change the dependency pins. Run `scripts/provision.sh` only when dependency installation is within scope; importing this skill does not register an MCP server.
4. Follow the upstream target route and read only its relevant reference guides. Save complete REA Evidence before deriving summaries. Record target identity, tool version, actions, coverage limits, and any source code consulted.
5. For a requested reconstruction, implement the bounded behavior, compare it with the actual target on changed inputs, and deliver an editable result. Use `references/reconstruction-gate.md` before calling a reconstruction or demonstration verified.

## Non-negotiable boundaries

- Inspect only authorized targets and data. A license for REA does not license a third-party application, its assets, or public redistribution.
- Keep original inputs unchanged. Do not execute unknown binaries, alter accounts, control hardware, or expose private data merely because static inspection was authorized.
- Label provenance precisely: **binary-based**, **observed-behavior**, **source-assisted**, or **documentation-based**. A screenshot match is not recovered behavior.
- A connector login or ordinary browser tool is not automatically a CDP connection usable by REA. If the actual target cannot be reached, preserve the blocker and continue independent work without relabeling it as verified target analysis.
- Native/device/provider support is conditional. Do not advertise that every upstream route works in Computer.

For upstream origin, immutable package identity, and attribution, read `references/provenance.md`. Keep `upstream/LICENSE` with redistributed copies.
