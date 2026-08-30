#!/usr/bin/env bash
# Stop hook for one explicitly configured Claude project.

set -euo pipefail

CLAUDE_BASE="${CLAUDE_HOME:-$HOME/.claude}"
SCRIPT_DIR="$(CDPATH= cd -P -- "$(dirname -- "$0")" && pwd -P)"
CONFIG="${DREAM_CONFIG:-$CLAUDE_BASE/dream/config}"
STATE_DIR="$(dirname -- "$CONFIG")"

config_value() {
    local key="$1"
    sed -n "s/^${key}=//p" "$CONFIG" | tail -n 1
}

if ! bash "$SCRIPT_DIR/should-dream.sh" 2>/dev/null; then
    # A missing/invalid scope and an interval that has not elapsed both fail
    # closed. A manual run can surface the detailed diagnostic.
    exit 0
fi

PROJECT_DIR="$(config_value DREAM_PROJECT_DIR)"
MEMORY_PATH="$(config_value DREAM_MEMORY_PATH)"
if [[ -z "$PROJECT_DIR" || -z "$MEMORY_PATH" ]]; then
    exit 0
fi

umask 077
mkdir -p "$STATE_DIR/logs"
LOG_FILE="$STATE_DIR/logs/dream-$(date +%Y%m%d-%H%M%S).log"
PROMPT="Run the Dream memory consolidation skill at $SCRIPT_DIR/SKILL.md for exactly one configured project. Read transcripts only below $PROJECT_DIR/sessions and edit memory only below $MEMORY_PATH. Do not inspect any other directory below $CLAUDE_BASE/projects. Back up the selected memory directory, perform a dry-run review first, and preserve secrets and unrelated conversation content."

nohup claude -p "$PROMPT" \
    --allowedTools "Read,Write,Edit,Bash,Glob,Grep" \
    > "$LOG_FILE" 2>&1 &

echo "Dream consolidation started for $PROJECT_DIR (PID: $!)"
exit 0
