#!/usr/bin/env bash
set -euo pipefail

REPOSITORY_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"

if ! command -v python3 >/dev/null 2>&1; then
  echo "Python 3 este necesar pentru citirea catalogului." >&2
  exit 2
fi

exec python3 "$REPOSITORY_ROOT/scripts/install_skill.py" "$@"
