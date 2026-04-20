#!/usr/bin/env bash
# Usage: ./scripts/rename.sh OldName NewName
# Renames product name across all code and docs.
set -euo pipefail

OLD="${1:-ClariScribe}"
NEW="${2:?Usage: $0 OldName NewName}"

echo "Replacing '$OLD' → '$NEW' everywhere…"

grep -rl --exclude-dir={node_modules,.git,.next,pgdata,redisdata,ollama-data} "$OLD" . \
  | xargs -I{} sed -i "s/${OLD}/${NEW}/g" {} || true

echo "Done. Review changes with 'git diff'."
