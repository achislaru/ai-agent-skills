#!/usr/bin/env bash
set -euo pipefail

PACK_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
SKILL_NAME=""
PLATFORM=""
DRY_RUN=false
LIST_ONLY=false

usage() {
  cat <<'EOF'
Utilizare:
  ./skills/agent-architects/install.sh --list
  ./skills/agent-architects/install.sh --skill NUME --platform PLATFORM [--dry-run]

Platforme: codex, claude-code, openclaw
EOF
}

list_skills() {
  cat <<'EOF'
codex:
  one-big-feature

claude-code:
  autoresearch-anything
  blotato-posting
  dream
  gws-meta-workflows
  multimodal-rag
  one-big-feature
  programmatic-mcp
  reminder-processor
  skill-optimizer
  social-media-insights

openclaw:
  multi-openclaw-agents

manual/project collections:
  cli-agent-tools
  short-form-video-transcriber
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --list) LIST_ONLY=true; shift ;;
    --skill) [[ $# -ge 2 ]] || exit 2; SKILL_NAME="$2"; shift 2 ;;
    --platform) [[ $# -ge 2 ]] || exit 2; PLATFORM="$2"; shift 2 ;;
    --dry-run) DRY_RUN=true; shift ;;
    -h|--help) usage; exit 0 ;;
    *) echo "Opțiune necunoscută: $1" >&2; usage >&2; exit 2 ;;
  esac
done

if [[ "$LIST_ONLY" == true ]]; then
  list_skills
  exit 0
fi

[[ -n "$SKILL_NAME" && -n "$PLATFORM" ]] || { usage >&2; exit 2; }

SOURCE_PATH=""
DESTINATION_NAME="$SKILL_NAME"

case "$PLATFORM:$SKILL_NAME" in
  codex:one-big-feature) SOURCE_PATH="$PACK_ROOT/codex/one-big-feature" ;;
  claude-code:autoresearch-anything) SOURCE_PATH="$PACK_ROOT/upstream/autoresearch-anything" ;;
  claude-code:blotato-posting) SOURCE_PATH="$PACK_ROOT/upstream/blotato-posting" ;;
  claude-code:dream) SOURCE_PATH="$PACK_ROOT/upstream/dream-skill" ;;
  claude-code:gws-meta-workflows) SOURCE_PATH="$PACK_ROOT/upstream/gws-meta-workflows" ;;
  claude-code:multimodal-rag) SOURCE_PATH="$PACK_ROOT/upstream/multimodal-rag" ;;
  claude-code:one-big-feature) SOURCE_PATH="$PACK_ROOT/upstream/one-big-feature" ;;
  claude-code:programmatic-mcp) SOURCE_PATH="$PACK_ROOT/upstream/programmatic-mcp-skill" ;;
  claude-code:reminder-processor) SOURCE_PATH="$PACK_ROOT/upstream/reminder-processor-skill/reminder-processor" ;;
  claude-code:skill-optimizer) SOURCE_PATH="$PACK_ROOT/upstream/skill-optimizer" ;;
  claude-code:social-media-insights) SOURCE_PATH="$PACK_ROOT/upstream/social-media-insights" ;;
  openclaw:multi-openclaw-agents) SOURCE_PATH="$PACK_ROOT/upstream/multi-openclaw-agents" ;;
  *) echo "Combinație neacceptată: $PLATFORM / $SKILL_NAME" >&2; list_skills >&2; exit 2 ;;
esac

case "$PLATFORM" in
  codex) PLATFORM_ROOT="${CODEX_HOME:-$HOME/.codex}/skills" ;;
  claude-code) PLATFORM_ROOT="${CLAUDE_HOME:-$HOME/.claude}/skills" ;;
  openclaw) PLATFORM_ROOT="${OPENCLAW_HOME:-$HOME/.openclaw}/skills" ;;
  *) echo "Platformă necunoscută: $PLATFORM" >&2; exit 2 ;;
esac

DESTINATION_PATH="$PLATFORM_ROOT/$DESTINATION_NAME"

if [[ -L "$DESTINATION_PATH" ]]; then
  CURRENT_TARGET="$(readlink "$DESTINATION_PATH")"
  if [[ "$CURRENT_TARGET" == "$SOURCE_PATH" ]]; then
    echo "Deja instalat: $DESTINATION_PATH"
    exit 0
  fi
  echo "Refuz să înlocuiesc linkul existent: $DESTINATION_PATH -> $CURRENT_TARGET" >&2
  exit 3
fi

if [[ -e "$DESTINATION_PATH" ]]; then
  echo "Refuz să înlocuiesc calea existentă: $DESTINATION_PATH" >&2
  exit 3
fi

if [[ "$DRY_RUN" == true ]]; then
  echo "[dry-run] mkdir -p $PLATFORM_ROOT"
  echo "[dry-run] ln -s $SOURCE_PATH $DESTINATION_PATH"
  exit 0
fi

mkdir -p "$PLATFORM_ROOT"
ln -s "$SOURCE_PATH" "$DESTINATION_PATH"
echo "Instalat: $DESTINATION_PATH -> $SOURCE_PATH"
