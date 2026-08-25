#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"

find_python() {
  for candidate in python3.13 python3.12 python3.11 python3; do
    if command -v "$candidate" >/dev/null 2>&1 &&
       "$candidate" -c 'import sys; raise SystemExit(sys.version_info < (3, 11))'; then
      command -v "$candidate"
      return 0
    fi
  done
  return 1
}

PYTHON_BIN="$(find_python || true)"
if [[ -z "$PYTHON_BIN" ]]; then
  AUTO_YES=false
  for argument in "$@"; do
    [[ "$argument" == "--yes" ]] && AUTO_YES=true
  done
  if [[ "$AUTO_YES" != true ]]; then
    echo "Python 3.11+ lipsește. Instalarea de sistem necesită acord; rulează din nou cu --yes." >&2
    exit 2
  fi
  case "$(uname -s)" in
    Darwin)
      if command -v brew >/dev/null 2>&1; then
        brew install python@3.11
      else
        echo "Instalează Python 3.11+ de pe https://www.python.org/downloads/ și reia." >&2
        exit 2
      fi
      ;;
    Linux)
      if command -v apt-get >/dev/null 2>&1; then
        sudo apt-get update
        sudo apt-get install -y python3 python3-venv
      elif command -v dnf >/dev/null 2>&1; then
        sudo dnf install -y python3.11
      else
        echo "Instalează Python 3.11+ cu managerul distribuției și reia." >&2
        exit 2
      fi
      ;;
    *)
      echo "Instalarea automată Python este disponibilă pentru macOS și Linux/WSL." >&2
      exit 2
      ;;
  esac
  PYTHON_BIN="$(find_python || true)"
fi

if [[ -z "$PYTHON_BIN" ]]; then
  echo "Python 3.11+ nu a putut fi instalat." >&2
  exit 2
fi

exec "$PYTHON_BIN" "$ROOT_DIR/skills/gdpr/bootstrap/install.py" "$@"
