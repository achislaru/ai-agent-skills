#!/usr/bin/env bash
set -euo pipefail
SOURCE_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)"
exec "$SOURCE_ROOT/install.sh" --platform claude-code "$@"
