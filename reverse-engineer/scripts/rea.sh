#!/usr/bin/env bash
set -euo pipefail
ROOT="${1:?Usage: rea.sh /absolute/runtime-directory <REA arguments...>}"
shift
[[ "$ROOT" = /* ]] || { echo "Runtime path must be absolute." >&2; exit 2; }
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"

# Command-first invocation prevents global options from hiding the updater.
case "${1:-}" in
  update) echo "REA is pinned to 6.5.0. Update the skill and lockfile through code review." >&2; exit 2 ;;
  -h|--help|--version|--mcp)
    if [[ $# -ne 1 ]]; then echo "Use a standalone flag or put the REA command before its options." >&2; exit 2; fi
    ;;
  -*) echo "Put the REA command before its options." >&2; exit 2 ;;
esac

for manifest in package.json package-lock.json; do
  if ! cmp -s "$SCRIPT_DIR/../assets/runtime/$manifest" "$ROOT/$manifest"; then
    echo "Runtime $manifest does not match the pinned skill. Provision a dedicated runtime." >&2
    exit 2
  fi
done

[[ -f "$ROOT/.rea-node" ]] || { echo "Run provision.sh for this runtime directory first." >&2; exit 3; }
IFS= read -r NODE < "$ROOT/.rea-node"
[[ -x "$NODE" ]] || { echo "Selected Node no longer exists; rerun provision.sh." >&2; exit 3; }
ENTRY="$ROOT/node_modules/rea-agents/scripts/rea.mjs"
[[ -f "$ENTRY" ]] || { echo "Run provision.sh for this runtime directory first." >&2; exit 3; }
INSTALLED_VERSION="$("$NODE" -p 'require(process.argv[1]).version' "$ROOT/node_modules/rea-agents/package.json")"
if [[ "$INSTALLED_VERSION" != "6.5.0" ]]; then
  echo "Installed REA version does not match the 6.5.0 pin. Provision a dedicated runtime." >&2
  exit 2
fi
PATH="$(dirname "$NODE"):$PATH"
export PATH
exec "$NODE" "$ENTRY" "$@"
