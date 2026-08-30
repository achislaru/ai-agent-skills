#!/usr/bin/env bash
set -euo pipefail
SOURCE_ROOT="$(CDPATH= cd -P -- "$(dirname -- "$0")/.." && pwd -P)"
exec "$SOURCE_ROOT/install.sh" --platform claude-code "$@"
