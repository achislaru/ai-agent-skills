#!/usr/bin/env bash
# Multimodal RAG Knowledge Base - non-destructive setup

set -euo pipefail

MMRAG_DIR="${MMRAG_DIR:-$HOME/.mmrag}"
CONFIG_FILE="$MMRAG_DIR/config.json"
VENV_DIR="${MMRAG_VENV_DIR:-$MMRAG_DIR/venv}"
SCRIPT_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
INSTALL_DEPS=false

usage() {
    cat <<'EOF'
Usage: setup.sh [--install-deps]

Without flags, verify an existing isolated Python environment and write only
non-secret settings. --install-deps explicitly creates ~/.mmrag/venv and
installs requirements there. The script never installs system packages.

Set MMRAG_PYTHON to use another already-isolated Python environment.
GEMINI_API_KEY must be supplied at command runtime through the environment or
an external credential manager; it is never written to config.json.
EOF
}

while [[ $# -gt 0 ]]; do
    case "$1" in
        --install-deps) INSTALL_DEPS=true; shift ;;
        -h|--help) usage; exit 0 ;;
        *) echo "Unknown option: $1" >&2; usage >&2; exit 2 ;;
    esac
done

echo "=== Multimodal RAG Knowledge Base Setup ==="
echo ""

echo "[1/5] Checking Python..."
if ! command -v python3 >/dev/null 2>&1; then
    echo "ERROR: Python 3.10+ is required. Install it separately, then retry." >&2
    exit 1
fi
if ! python3 -c 'import sys; raise SystemExit(sys.version_info < (3, 10))'; then
    echo "ERROR: Python 3.10+ is required." >&2
    exit 1
fi
PYTHON_VERSION="$(python3 -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')"
echo "  Found Python $PYTHON_VERSION"

echo "[2/5] Creating data directories and non-secret config..."
mkdir -p "$MMRAG_DIR"/chromadb "$MMRAG_DIR"/media "$MMRAG_DIR"/logs
python3 - "$CONFIG_FILE" <<'PY'
import json
import os
import sys
from pathlib import Path

path = Path(sys.argv[1])
try:
    config = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
except (OSError, json.JSONDecodeError) as error:
    raise SystemExit(f"ERROR: Cannot read existing config {path}: {error}")

# Remove credentials written by older setup versions before dependency checks.
# Runtime accepts only the environment, so a legacy value must not survive a
# setup rerun even when the isolated runtime still needs to be installed.
config.pop("gemini_api_key", None)
defaults = {
    "default_collection": "default",
    "embedding_dimensions": 768,
    "video_chunk_seconds": 120,
    "video_overlap_seconds": 30,
    "text_chunk_size": 4000,
    "text_chunk_overlap": 200,
    "gemini_model": "gemini-2.5-flash",
    "embedding_model": "gemini-embedding-2-preview",
}
for key, value in defaults.items():
    config.setdefault(key, value)

temporary = path.with_suffix(path.suffix + ".tmp")
temporary.write_text(json.dumps(config, indent=2) + "\n", encoding="utf-8")
os.chmod(temporary, 0o600)
temporary.replace(path)
PY
echo "  Non-secret config saved to $CONFIG_FILE"

echo "[3/5] Checking isolated Python dependencies..."
if [[ "$INSTALL_DEPS" == true ]]; then
    echo "  Creating isolated environment at $VENV_DIR"
    python3 -m venv "$VENV_DIR"
    "$VENV_DIR/bin/python" -m pip install --requirement "$SCRIPT_DIR/requirements.txt"
fi

PYTHON_BIN="${MMRAG_PYTHON:-$VENV_DIR/bin/python}"
if [[ ! -x "$PYTHON_BIN" ]]; then
    echo "ERROR: Isolated environment not found: $PYTHON_BIN" >&2
    echo "Run again with --install-deps, or set MMRAG_PYTHON to an existing isolated Python." >&2
    exit 2
fi
if ! "$PYTHON_BIN" -c 'import chromadb; from google import genai; import docx, pptx, openpyxl'; then
    echo "ERROR: Required packages are missing from $PYTHON_BIN." >&2
    echo "Run again with --install-deps to install them into $VENV_DIR." >&2
    exit 2
fi
echo "  Dependencies are available in $PYTHON_BIN"

echo "[4/5] Checking FFmpeg..."
if command -v ffmpeg >/dev/null 2>&1; then
    echo "  FFmpeg found at $(command -v ffmpeg)"
else
    echo "  FFmpeg is missing. Video and audio ingestion will be unavailable." >&2
    echo "  Install it separately with your approved system package workflow, then rerun setup." >&2
fi

echo "[5/5] Checking runtime credential..."
if [[ -n "${GEMINI_API_KEY:-}" ]]; then
    echo "  GEMINI_API_KEY is available in the current environment (value not displayed or stored)."
else
    echo "  GEMINI_API_KEY is not set. Ingest and query commands will remain disabled." >&2
    echo "  Configure it through your shell environment or credential manager before use." >&2
fi

echo ""
echo "Verifying isolated runtime..."
"$PYTHON_BIN" - "$MMRAG_DIR/chromadb" <<'PY'
import sys
import chromadb
from google import genai  # noqa: F401

chromadb.PersistentClient(path=sys.argv[1])
print("  chromadb: OK")
print("  google-genai: OK")
print("  ChromaDB persistent storage: OK")
PY

echo ""
echo "=== Setup complete ==="
echo "Runtime: $PYTHON_BIN"
echo "Usage:"
echo "  $PYTHON_BIN $SCRIPT_DIR/mmrag.py ingest /path/to/file"
echo "  $PYTHON_BIN $SCRIPT_DIR/mmrag.py query \"your question\""
echo "  $PYTHON_BIN $SCRIPT_DIR/mmrag.py status"
