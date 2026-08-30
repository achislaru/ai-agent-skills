#!/usr/bin/env bash
set -euo pipefail

SKILL_DIRECTORY="$(CDPATH= cd -P -- "$(dirname -- "$0")" && pwd -P)"
REPOSITORY_ROOT="$(CDPATH= cd -P -- "$SKILL_DIRECTORY/../.." && pwd -P)"

exec "$REPOSITORY_ROOT/install-skill.sh" \
  --skill reminder-processor \
  --platform claude-desktop-cowork \
  "$@"
