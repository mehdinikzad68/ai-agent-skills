#!/usr/bin/env bash
set -euo pipefail

ROOT="${1:?Usage: provision.sh /absolute/dedicated/runtime-directory}"
[[ "$ROOT" = /* ]] || { echo "Runtime path must be absolute." >&2; exit 2; }
SKILL="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
mkdir -p "$ROOT"

supports_node() {
  "$1" -e 'const [a,b,c]=process.versions.node.split(".").map(Number); process.exit((a===22&&b>=19)||(a===24&&b>=11)||a>=26?0:1)' >/dev/null 2>&1
}

NODE="${REA_NODE:-$(command -v node || true)}"
if [[ -z "$NODE" ]] || ! supports_node "$NODE"; then
  if [[ -x "$ROOT/node/bin/node" ]] && supports_node "$ROOT/node/bin/node"; then
    NODE="$ROOT/node/bin/node"
  else
    [[ "$(uname -s)" = Linux ]] || { echo "Set REA_NODE to a supported Node executable on this host." >&2; exit 3; }
    case "$(uname -m)" in
      x86_64) ARCH=x64 ;;
      aarch64|arm64) ARCH=arm64 ;;
      *) echo "Unsupported automatic Node provisioning architecture." >&2; exit 3 ;;
    esac
    VERSION=v24.11.1
    ARCHIVE="node-$VERSION-linux-$ARCH.tar.xz"
    CACHE="$(mktemp -d "$ROOT/.node-download.XXXXXX")"
    trap 'rm -rf -- "$CACHE"' EXIT
    curl --fail --location --proto '=https' --tlsv1.2 --retry 2 \
      "https://nodejs.org/dist/$VERSION/$ARCHIVE" -o "$CACHE/$ARCHIVE"
    curl --fail --location --proto '=https' --tlsv1.2 --retry 2 \
      "https://nodejs.org/dist/$VERSION/SHASUMS256.txt" -o "$CACHE/SHASUMS256.txt"
    (
      cd "$CACHE"
      awk -v name="$ARCHIVE" '$2 == name {print}' SHASUMS256.txt > selected.sha256
      [[ "$(wc -l < selected.sha256)" -eq 1 ]] || exit 4
      sha256sum -c selected.sha256
    )
    [[ ! -e "$ROOT/node" ]] || { echo "Refusing to replace existing Node directory." >&2; exit 4; }
    mkdir "$ROOT/node"
    tar -xJf "$CACHE/$ARCHIVE" --strip-components=1 -C "$ROOT/node"
    NODE="$ROOT/node/bin/node"
  fi
fi
NODE="$(realpath "$NODE")"
PATH="$(dirname "$NODE"):$PATH"
export PATH
command -v npm >/dev/null || { echo "npm is missing from the selected Node environment." >&2; exit 3; }

for FILE in package.json package-lock.json; do
  if [[ -e "$ROOT/$FILE" ]]; then
    cmp -s "$ROOT/$FILE" "$SKILL/assets/runtime/$FILE" || {
      echo "Refusing to overwrite a nonmatching $FILE; select a new dedicated runtime directory." >&2
      exit 4
    }
  else
    cp "$SKILL/assets/runtime/$FILE" "$ROOT/$FILE"
  fi
done

if ! "$NODE" -e 'const p=process.argv[1];try{process.exit(require(p).version==="6.5.0"?0:1)}catch{process.exit(1)}' \
  "$ROOT/node_modules/rea-agents/package.json"; then
  npm ci --prefix "$ROOT" --ignore-scripts --no-audit --no-fund
fi
"$NODE" "$ROOT/node_modules/rea-agents/scripts/rea.mjs" --version
printf '%s\n' "$NODE" > "$ROOT/.rea-node"
printf 'Runtime ready: %s\nNode: %s\n' "$ROOT" "$("$NODE" --version)"
