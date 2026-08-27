#!/usr/bin/env bash
set -euo pipefail

SOURCE_ROOT="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
PLATFORM=""
DRY_RUN=false

usage() {
  cat <<'EOF'
Utilizare: ./skills/m2c1/install.sh --platform codex|claude-code|both [--dry-run]

Opțiuni:
  --platform  Platforma pe care se instalează skill-ul.
  --dry-run   Afișează modificările fără să scrie pe disc.
  -h, --help  Afișează acest ajutor.
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --platform)
      [[ $# -ge 2 ]] || { echo "Lipsește valoarea pentru --platform." >&2; exit 2; }
      PLATFORM="$2"
      shift 2
      ;;
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Opțiune necunoscută: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

case "$PLATFORM" in
  codex|claude-code|both) ;;
  *)
    echo "--platform trebuie să fie codex, claude-code sau both." >&2
    exit 2
    ;;
esac

install_link() {
  local source_path="$1"
  local destination_path="$2"
  local parent_path
  parent_path="$(dirname -- "$destination_path")"

  if [[ -L "$destination_path" ]]; then
    local current_target
    current_target="$(readlink "$destination_path")"
    if [[ "$current_target" == "$source_path" ]]; then
      echo "Deja instalat: $destination_path"
      return 0
    fi
    echo "Refuz să înlocuiesc linkul existent: $destination_path -> $current_target" >&2
    return 3
  fi

  if [[ -e "$destination_path" ]]; then
    echo "Refuz să înlocuiesc calea existentă: $destination_path" >&2
    return 3
  fi

  if [[ "$DRY_RUN" == true ]]; then
    echo "[dry-run] mkdir -p $parent_path"
    echo "[dry-run] ln -s $source_path $destination_path"
    return 0
  fi

  mkdir -p "$parent_path"
  ln -s "$source_path" "$destination_path"
  echo "Instalat: $destination_path -> $source_path"
}

if [[ "$PLATFORM" == "codex" || "$PLATFORM" == "both" ]]; then
  CODEX_BASE="${CODEX_HOME:-$HOME/.codex}"
  install_link "$SOURCE_ROOT/codex" "$CODEX_BASE/skills/m2c1-codex"
fi

if [[ "$PLATFORM" == "claude-code" || "$PLATFORM" == "both" ]]; then
  CLAUDE_BASE="${CLAUDE_HOME:-$HOME/.claude}"
  install_link "$SOURCE_ROOT/claude-code" "$CLAUDE_BASE/skills/m2c1"
fi
