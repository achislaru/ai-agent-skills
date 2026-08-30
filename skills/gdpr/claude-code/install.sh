#!/usr/bin/env bash
set -euo pipefail
ROOT_DIR="$(CDPATH= cd -P -- "$(dirname -- "$0")/../../.." && pwd -P)"
exec "$ROOT_DIR/install.sh" --platform claude-code "$@"
