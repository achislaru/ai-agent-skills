#!/usr/bin/env bash
# Return 0 only when the configured project's consolidation interval elapsed.

set -euo pipefail

CLAUDE_BASE="${CLAUDE_HOME:-$HOME/.claude}"
CONFIG="${DREAM_CONFIG:-$CLAUDE_BASE/dream/config}"

config_value() {
    local key="$1"
    sed -n "s/^${key}=//p" "$CONFIG" | tail -n 1
}

if [[ ! -f "$CONFIG" ]]; then
    echo "Dream scope is not configured: $CONFIG" >&2
    exit 2
fi

PROJECT_DIR="$(config_value DREAM_PROJECT_DIR)"
MEMORY_TYPE="$(config_value DREAM_MEMORY_TYPE)"
MEMORY_PATH="$(config_value DREAM_MEMORY_PATH)"

if [[ -z "$PROJECT_DIR" || ! -d "$PROJECT_DIR" ]]; then
    echo "Configured Dream project directory is missing: $PROJECT_DIR" >&2
    exit 2
fi

PROJECTS_ROOT="$CLAUDE_BASE/projects"
if [[ ! -d "$PROJECTS_ROOT" ]]; then
    echo "Claude projects directory is missing: $PROJECTS_ROOT" >&2
    exit 2
fi
PROJECTS_ROOT="$(CDPATH= cd -P -- "$PROJECTS_ROOT" && pwd -P)"
PROJECT_DIR="$(CDPATH= cd -P -- "$PROJECT_DIR" && pwd -P)"
if [[ "$(dirname -- "$PROJECT_DIR")" != "$PROJECTS_ROOT" ]]; then
    echo "Dream is restricted to one direct child of $PROJECTS_ROOT" >&2
    exit 2
fi

case "$MEMORY_TYPE" in
    native)
        MEMORY_PATH="$PROJECT_DIR/memory"
        ;;
    openclaw|project-root)
        if [[ -z "$MEMORY_PATH" || ! -d "$MEMORY_PATH" ]]; then
            echo "Configured Dream memory path is missing: $MEMORY_PATH" >&2
            exit 2
        fi
        MEMORY_PATH="$(CDPATH= cd -P -- "$MEMORY_PATH" && pwd -P)"
        ;;
    *)
        echo "Unsupported Dream memory type: $MEMORY_TYPE" >&2
        exit 2
        ;;
esac

LAST_DREAM_FILE="$MEMORY_PATH/.last-dream"
if [[ ! -f "$LAST_DREAM_FILE" ]]; then
    echo "Dream conditions met for $PROJECT_DIR: first run"
    exit 0
fi

LAST_DREAM="$(<"$LAST_DREAM_FILE")"
if [[ ! "$LAST_DREAM" =~ ^[0-9]+$ ]]; then
    echo "Invalid Dream timestamp: $LAST_DREAM_FILE" >&2
    exit 2
fi

NOW="$(date +%s)"
ELAPSED=$(( NOW - LAST_DREAM ))
if (( ELAPSED < 0 )); then
    echo "Dream timestamp is in the future: $LAST_DREAM_FILE" >&2
    exit 2
fi
HOURS_ELAPSED=$(( ELAPSED / 3600 ))

if (( HOURS_ELAPSED < 24 )); then
    exit 1
fi

echo "Dream conditions met for $PROJECT_DIR: ${HOURS_ELAPSED}h elapsed"
exit 0
