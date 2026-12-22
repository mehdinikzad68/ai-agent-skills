# Computer runtime

Use the upstream public CLI through this skill's launcher rather than editing another agent client's configuration. This adapter pins the skill and runtime together at `rea-agents@6.5.0`; a global or separately installed REA binary is not a substitute.

## Provision once per workspace

Choose an absolute, dedicated directory in the current workspace:

```sh
bash <skill-directory>/scripts/provision.sh /absolute/workspace/.rea-6.5.0
bash <skill-directory>/scripts/rea.sh /absolute/workspace/.rea-6.5.0 --version
```

`provision.sh` reuses a supported `REA_NODE` or `node` on PATH. On Linux x64/arm64, if neither is supported, it downloads official Node 24.11.1 into the selected directory and checks its published SHA-256. It installs the bundled npm lockfile with lifecycle scripts disabled. It does not alter global tools or register MCP. Other hosts need a caller-provided supported Node.

The bundled `assets/runtime/package.json` and `package-lock.json` are installation inputs, not an embedded REA runtime. A fresh workspace still needs network access. A preexisting nonmatching runtime directory is refused rather than overwritten.

The launcher checks both installation inputs against the bundled copies and verifies the installed REA package version before execution. It rejects the upstream `update` command; dependency changes must go through a reviewed update to this skill and its lockfile, not an in-session upgrade or `npx` fallback. These checks prevent accidental version drift, not malicious changes to a writable workspace.

## Invoke the public CLI

Read each command's help and schema before composing inputs. Put the command before its options; only standalone `--help`, `-h`, `--version` and `--mcp` flags are accepted without a command:

```sh
bash <skill-directory>/scripts/rea.sh /absolute/workspace/.rea-6.5.0 capture-browser-scenario --help
bash <skill-directory>/scripts/rea.sh /absolute/workspace/.rea-6.5.0 capture-browser-scenario --schema
bash <skill-directory>/scripts/rea.sh /absolute/workspace/.rea-6.5.0 analyze-javascript-application /absolute/target/path --format json > evidence.json
```

Use `--format json` and preserve the full output. Do not treat a terminal preview as complete Evidence. CLI Evidence can be supplied inline to downstream inspection/comparison commands according to their installed schemas.

Local CLI/stdio execution is not a network sandbox. Authorized browser/provider routes can use the network; the adapter does not add an egress firewall or file-access isolation.

## Browser route

Read `upstream/reverse-engineer-anything/references/runtime-observation.md` before browser analysis.

- Existing browser: obtain a genuinely accessible literal-port loopback CDP endpoint, list its eligible targets, and select the authorized one. Do not guess private host endpoints or extract login secrets.
- Disposable browser: use the installed `capture-browser-scenario` schema with `browser.mode: "launch"` and an explicitly selected Chromium executable, if supported by that schema. Declare the target URL, origins, and actions.
- Authenticate using the user's normal supported browser/connector flow when needed. Never copy cookies or credentials into an ad hoc browser just to make a demo work.
- Figma and similar canvas apps can have sparse DOM/accessibility output. Save screenshots and measurable before/after observations; text inventory alone does not recover canvas semantics.
- A generic browser test on an owned fixture proves the route, not the third-party target.

Native analysis needs a selected installed provider, such as Ghidra plus its compatible Java. Device workflows need their actual device connection. Inspect and report the specific missing dependency rather than installing all upstream providers.

Node 24.11.1 supports the basic pinned runtime but not REA's optional SQLite inspection route, which requires newer Node as documented upstream.
