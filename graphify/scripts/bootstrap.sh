#!/usr/bin/env bash
set -euo pipefail

ROOT="${1:?Usage: bootstrap.sh /absolute/dedicated/runtime-directory}"
[[ "$ROOT" = /* ]] || { echo "Runtime path must be absolute." >&2; exit 2; }
EXPECTED=86c57be8204673c2a1b9849a3292a7dd3ab373d8
DEST="$ROOT/source"
mkdir -p "$ROOT"
if [[ ! -d "$DEST/.git" ]]; then
  [[ ! -e "$DEST" ]] || { echo "Refusing to replace an existing source directory." >&2; exit 2; }
  mkdir "$DEST"
  git -C "$DEST" init --quiet
  git -C "$DEST" remote add origin https://github.com/Graphify-Labs/graphify.git
  GIT_LFS_SKIP_SMUDGE=1 git -C "$DEST" fetch --depth 1 origin "$EXPECTED" >&2
  GIT_LFS_SKIP_SMUDGE=1 git -C "$DEST" checkout --detach FETCH_HEAD >&2
fi
[[ "$(git -C "$DEST" rev-parse HEAD)" = "$EXPECTED" ]] || {
  echo "Source revision does not match the pinned skill; use a fresh runtime directory." >&2
  exit 2
}
git -C "$DEST" diff --quiet HEAD -- || {
  echo "Pinned source has tracked modifications; use a fresh runtime directory." >&2
  exit 2
}
printf 'Pinned source: %s\nCommit: %s\n' "$DEST" "$EXPECTED"
