# Upstream install and detect — verbatim step blocks

Verbatim blocks from the upstream entry point (graphifyy 0.9.92, pinned source
`86c57be8204673c2a1b9849a3292a7dd3ab373d8`). Substitute `INPUT_PATH` with the
actual path in every block. In this skill the Step 1 install block is
superseded: use the pinned checkout `.venv` interpreter from
`references/computer-runtime.md` instead of the `uv tool install` /
`pip install` below, and initialise the sidecars with it. The rest of this
file still applies.

## Step 0 — GitHub repos and multi-path merge

Only when the path is one or more `https://github.com/...` URLs, or several
local subfolders to merge. See `../upstream/references/github-and-merge.md`
for the clone, cross-repo merge, and monorepo flow, then continue with the
resolved local path. A plain local path skips this step.

## Step 1 — Ensure graphify is installed (upstream; superseded in this skill)

```bash
# Detect the correct Python interpreter (handles uv tool, pipx, venv, system installs)
PYTHON=""
GRAPHIFY_BIN=$(which graphify 2>/dev/null)
# 1. uv tool installs — most reliable on modern Mac/Linux
if [ -z "$PYTHON" ] && command -v uv >/dev/null 2>&1; then
    _UV_PY=$(uv tool run --from graphifyy python -c "import sys; print(sys.executable)" 2>/dev/null)
    if [ -n "$_UV_PY" ]; then PYTHON="$_UV_PY"; fi
fi
# 2. Read shebang from graphify binary (pipx and direct pip installs)
if [ -z "$PYTHON" ] && [ -n "$GRAPHIFY_BIN" ]; then
    _SHEBANG=$(head -1 "$GRAPHIFY_BIN" | tr -d '#!')
    case "$_SHEBANG" in
        *[!a-zA-Z0-9/_.@-]*) ;;
        *) "$_SHEBANG" -c "import graphify" 2>/dev/null && PYTHON="$_SHEBANG" ;;
    esac
fi
# 3. Fall back to python3
if [ -z "$PYTHON" ]; then PYTHON="python3"; fi
if ! "$PYTHON" -c "import graphify" 2>/dev/null; then
    if command -v uv >/dev/null 2>&1; then
        uv tool install --upgrade graphifyy -q 2>&1 | tail -3
        _UV_PY=$(uv tool run --from graphifyy python -c "import sys; print(sys.executable)" 2>/dev/null)
        if [ -n "$_UV_PY" ]; then PYTHON="$_UV_PY"; fi
    else
        "$PYTHON" -m pip install graphifyy -q 2>/dev/null \
          || "$PYTHON" -m pip install graphifyy -q --break-system-packages 2>&1 | tail -3
    fi
fi
# Write interpreter path for all subsequent steps (persists across invocations)
mkdir -p graphify-out
"$PYTHON" -c "import sys; open('graphify-out/.graphify_python', 'w', encoding='utf-8').write(sys.executable)"
# Save scan root so `graphify update` (no args) knows where to look next time.
# The scan path is passed through a quoted heredoc, never substituted into the
# command line itself: a bare `cd <path>` (or an unquoted heredoc, which
# still expands $()/backticks in its body) would let a malicious path execute
# as shell code the moment this line runs.
"$PYTHON" -c "import os, sys; out_path = os.path.abspath('graphify-out/.graphify_root'); os.chdir(sys.stdin.readline().rstrip('\n')); open(out_path, 'w', encoding='utf-8').write(os.getcwd())" <<'GRAPHIFY_ROOT_EOF'
INPUT_PATH
GRAPHIFY_ROOT_EOF
```

If the import succeeds, print nothing and move straight to Step 2.

**In every subsequent bash block, replace `python3` with
`$(cat graphify-out/.graphify_python)` to use the correct interpreter.**

## Step 2 — Detect files

```bash
$(cat graphify-out/.graphify_python) -c "
import json
from graphify.detect import detect
from pathlib import Path
from graphify.paths import out_path
from graphify.watch import _read_build_excludes, _read_build_gitignore
result = detect(Path('INPUT_PATH'), extra_excludes=_read_build_excludes(out_path()), gitignore=_read_build_gitignore(out_path()))
# Write the sidecar from Python, not a shell redirect, so the same block renders
# on PowerShell hosts without console-encoding drift (#2528).
Path('graphify-out/.graphify_detect.json').write_text(json.dumps(result, ensure_ascii=False), encoding=\"utf-8\")
print(f'Detected {result[\"total_files\"]} files')
"
```

Replace INPUT_PATH with the actual path the user provided. Do NOT cat or
print the JSON — read it silently and present a clean summary instead:

```
Corpus: X files · ~Y words
  code:     N files (.py .ts .go ...)
  docs:     N files (.md .txt ...)
  papers:   N files (.pdf ...)
  images:   N files
  video:    N files (.mp4 .mp3 ...)
```

Omit any category with 0 files from the summary.

Then act on it:

- If `total_files` is 0: stop with "No supported files found in [path]."
- If `skipped_sensitive` is non-empty: report the count and list the skipped
  file names, so a wrongly-flagged source or doc is visible and can be renamed
  or moved (#2106).
- If `total_words` > 2,000,000 OR `total_files` > 500: show the warning. Then
  compute the top 5 first-level subdirectories by file count:
  - Read `scan_root` from the detect JSON (always an absolute path to the
    resolved INPUT_PATH).
  - Concatenate all file lists across all types (`code`, `document`, `paper`,
    `image`, `video`).
  - Filter out any path that starts with `scan_root + "/graphify-out/"` to
    exclude converted sidecars.
  - For each file, strip the `scan_root` prefix and take the first path
    component. Files directly in `scan_root` with no subdirectory count
    as `(root)`.
  - If all files are in `(root)` with no subdirectories, do not ask to
    narrow — no subfolders exist. Instead suggest `--no-cluster` to skip the
    expensive clustering step and proceed.
  - Otherwise rank by count, show the top 5 with file counts, then ask which
    subfolder to run on. Wait for the user's answer before proceeding.
- Otherwise: proceed directly to Step 2.5 if video files were detected, or
  Step 3 if not.

## Step 2.5 — Video and audio

Skip this step entirely if `detect` returned zero `video` files. When the
corpus has video or audio, see `../upstream/references/transcribe.md` to
transcribe them to text first, then treat the transcripts as doc files in
Step 3.
