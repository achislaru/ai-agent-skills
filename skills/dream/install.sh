#!/usr/bin/env bash
# Install Dream and, with explicit project scope, enable its persistent hook.

set -euo pipefail

CLAUDE_BASE="${CLAUDE_HOME:-$HOME/.claude}"
SKILL_DIR="$CLAUDE_BASE/skills/dream"
SETTINGS_FILE="$CLAUDE_BASE/settings.json"
STATE_DIR="$CLAUDE_BASE/dream"
CONFIG_FILE="$STATE_DIR/config"
SCRIPT_DIR="$(CDPATH= cd -P -- "$(dirname -- "$0")" && pwd -P)"

RED='\033[0;31m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m'

info() { echo -e "${BLUE}[INFO]${NC} $1"; }
ok() { echo -e "${GREEN}[OK]${NC} $1"; }
err() { echo -e "${RED}[ERR]${NC} $1" >&2; }

usage() {
    cat <<'EOF'
Usage:
  bash install.sh
  bash install.sh --auto --project-dir PATH [--memory-type TYPE] [--memory-path PATH]
  bash install.sh --uninstall

Options:
  --auto               Enable the persistent Stop hook after installing.
  --project-dir PATH   Exact Claude project-state directory to process. It must
                       be one directory directly below CLAUDE_HOME/projects.
  --memory-type TYPE   native (default), openclaw, or project-root.
  --memory-path PATH   Required for openclaw/project-root; ignored for native.
  --uninstall          Remove the installed skill and its Stop hook.
  -h, --help           Show this help.
EOF
}

physical_directory() {
    CDPATH= cd -P -- "$1" && pwd -P
}

install_skill() {
    info "Installing dream skill to $SKILL_DIR"

    if [[ -d "$SKILL_DIR" ]] &&
       [[ "$(physical_directory "$SKILL_DIR")" == "$SCRIPT_DIR" ]]; then
        ok "Skill already installed from this source."
        return 0
    fi

    if [[ -e "$SKILL_DIR" || -L "$SKILL_DIR" ]]; then
        err "Refusing to overwrite an existing Dream installation: $SKILL_DIR"
        return 3
    fi

    mkdir -p "$SKILL_DIR"
    cp "$SCRIPT_DIR/SKILL.md" "$SKILL_DIR/SKILL.md"
    mkdir -p "$SKILL_DIR/references"
    cp "$SCRIPT_DIR/references/consolidation-procedure.md" \
       "$SKILL_DIR/references/consolidation-procedure.md"
    cp "$SCRIPT_DIR/should-dream.sh" "$SKILL_DIR/should-dream.sh"
    cp "$SCRIPT_DIR/dream-hook.sh" "$SKILL_DIR/dream-hook.sh"
    chmod +x "$SKILL_DIR/should-dream.sh" "$SKILL_DIR/dream-hook.sh"
    ok "Skill installed. Use /dream to run it manually."
}

configure_scope() {
    local requested_project="$1"
    local memory_type="$2"
    local requested_memory="$3"
    local projects_root project_dir memory_path

    if [[ -z "$requested_project" ]]; then
        err "--auto requires --project-dir so transcripts are never scanned across projects."
        return 2
    fi

    projects_root="$CLAUDE_BASE/projects"
    if [[ ! -d "$projects_root" ]]; then
        err "Claude projects directory not found: $projects_root"
        return 2
    fi

    if [[ "$requested_project" != /* ]]; then
        requested_project="$projects_root/$requested_project"
    fi
    if [[ ! -d "$requested_project" ]]; then
        err "Project-state directory not found: $requested_project"
        return 2
    fi

    projects_root="$(physical_directory "$projects_root")"
    project_dir="$(physical_directory "$requested_project")"
    case "$project_dir/" in
        "$projects_root"/*/) ;;
        *)
            err "Project scope must be below $projects_root: $project_dir"
            return 2
            ;;
    esac
    if [[ "$(dirname -- "$project_dir")" != "$projects_root" ]]; then
        err "Select one project directory directly below $projects_root."
        return 2
    fi

    case "$memory_type" in
        native)
            memory_path="$project_dir/memory"
            mkdir -p "$memory_path"
            ;;
        openclaw|project-root)
            if [[ -z "$requested_memory" || ! -d "$requested_memory" ]]; then
                err "--memory-path must name an existing directory for $memory_type."
                return 2
            fi
            memory_path="$(physical_directory "$requested_memory")"
            ;;
        *)
            err "--memory-type must be native, openclaw, or project-root."
            return 2
            ;;
    esac

    if [[ "$project_dir" == *$'\n'* || "$memory_path" == *$'\n'* ]]; then
        err "Project and memory paths cannot contain newlines."
        return 2
    fi

    umask 077
    mkdir -p "$STATE_DIR"
    local temporary_config="$CONFIG_FILE.tmp.$$"
    {
        printf 'DREAM_PROJECT_DIR=%s\n' "$project_dir"
        printf 'DREAM_MEMORY_TYPE=%s\n' "$memory_type"
        printf 'DREAM_MEMORY_PATH=%s\n' "$memory_path"
    } > "$temporary_config"
    mv "$temporary_config" "$CONFIG_FILE"
    chmod 600 "$CONFIG_FILE"
    ok "Scope saved outside the installed skill: $CONFIG_FILE"
}

install_auto_trigger() {
    info "Setting up the scoped Stop hook in $SETTINGS_FILE"
    mkdir -p "$(dirname -- "$SETTINGS_FILE")"
    if [[ ! -f "$SETTINGS_FILE" ]]; then
        printf '{}\n' > "$SETTINGS_FILE"
    fi

    python3 - "$SETTINGS_FILE" "$SKILL_DIR/dream-hook.sh" "$CONFIG_FILE" <<'PYEOF'
import json
import os
from pathlib import Path
import shlex
import sys

settings_path = Path(sys.argv[1])
hook_path = Path(sys.argv[2])
config_path = Path(sys.argv[3])

with settings_path.open(encoding="utf-8") as handle:
    settings = json.load(handle)
if not isinstance(settings, dict):
    raise SystemExit("Claude settings must contain a JSON object")

hooks = settings.setdefault("hooks", {})
if not isinstance(hooks, dict):
    raise SystemExit("Claude settings 'hooks' must be a JSON object")
stop_hooks = hooks.setdefault("Stop", [])
if not isinstance(stop_hooks, list):
    raise SystemExit("Claude settings 'hooks.Stop' must be a JSON array")

command = (
    f"DREAM_CONFIG={shlex.quote(str(config_path))} "
    f"bash {shlex.quote(str(hook_path))}"
)
matching = [
    entry for entry in stop_hooks
    if isinstance(entry, dict) and "dream-hook.sh" in str(entry.get("command", ""))
]
if matching:
    matching[0]["type"] = "command"
    matching[0]["command"] = command
    for duplicate in matching[1:]:
        stop_hooks.remove(duplicate)
else:
    stop_hooks.append({"type": "command", "command": command})

temporary = settings_path.with_name(f".{settings_path.name}.dream-{os.getpid()}.tmp")
with temporary.open("w", encoding="utf-8") as handle:
    json.dump(settings, handle, indent=2)
    handle.write("\n")
os.replace(temporary, settings_path)
PYEOF

    ok "Auto-trigger configured for one explicit project."
}

remove_auto_trigger() {
    if [[ ! -f "$SETTINGS_FILE" ]]; then
        return 0
    fi

    python3 - "$SETTINGS_FILE" <<'PYEOF'
import json
import os
from pathlib import Path
import sys

settings_path = Path(sys.argv[1])
with settings_path.open(encoding="utf-8") as handle:
    settings = json.load(handle)

hooks = settings.get("hooks")
if isinstance(hooks, dict) and isinstance(hooks.get("Stop"), list):
    hooks["Stop"] = [
        entry for entry in hooks["Stop"]
        if not (
            isinstance(entry, dict)
            and "dream-hook.sh" in str(entry.get("command", ""))
        )
    ]
    if not hooks["Stop"]:
        del hooks["Stop"]
    if not hooks:
        del settings["hooks"]

temporary = settings_path.with_name(f".{settings_path.name}.dream-{os.getpid()}.tmp")
with temporary.open("w", encoding="utf-8") as handle:
    json.dump(settings, handle, indent=2)
    handle.write("\n")
os.replace(temporary, settings_path)
PYEOF
}

uninstall() {
    info "Removing dream skill"
    if [[ -L "$SKILL_DIR" ]]; then
        rm "$SKILL_DIR"
    elif [[ -d "$SKILL_DIR" ]]; then
        rm -rf "$SKILL_DIR"
    fi
    remove_auto_trigger
    ok "Dream skill and hook removed. Scoped state remains at $STATE_DIR."
}

AUTO=false
UNINSTALL=false
PROJECT_DIR=""
MEMORY_TYPE="native"
MEMORY_PATH=""

while [[ $# -gt 0 ]]; do
    case "$1" in
        --auto)
            AUTO=true
            shift
            ;;
        --project-dir)
            [[ $# -ge 2 ]] || { err "Missing value for --project-dir"; exit 2; }
            PROJECT_DIR="$2"
            shift 2
            ;;
        --memory-type)
            [[ $# -ge 2 ]] || { err "Missing value for --memory-type"; exit 2; }
            MEMORY_TYPE="$2"
            shift 2
            ;;
        --memory-path)
            [[ $# -ge 2 ]] || { err "Missing value for --memory-path"; exit 2; }
            MEMORY_PATH="$2"
            shift 2
            ;;
        --uninstall)
            UNINSTALL=true
            shift
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        *)
            err "Unknown option: $1"
            usage >&2
            exit 2
            ;;
    esac
done

if [[ "$UNINSTALL" == true ]]; then
    if [[ "$AUTO" == true || -n "$PROJECT_DIR" || -n "$MEMORY_PATH" ]]; then
        err "--uninstall cannot be combined with installation options."
        exit 2
    fi
    uninstall
    exit 0
fi

if [[ "$AUTO" == true ]]; then
    configure_scope "$PROJECT_DIR" "$MEMORY_TYPE" "$MEMORY_PATH"
fi
install_skill
if [[ "$AUTO" == true ]]; then
    install_auto_trigger
else
    info "To enable the hook, rerun with --auto and one exact --project-dir."
fi
