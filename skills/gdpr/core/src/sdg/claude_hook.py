"""Claude Code UserPromptSubmit pre-gate for remote-channel attachments."""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

_PATH = re.compile(r"[~./\w-]+/[\w./-]+\.\w+")


def _channel_for(path: str) -> str:
    lowered = path.lower()
    if "telegram-images" in lowered or "telegram" in lowered:
        return "telegram"
    if "slack-files" in lowered or "slack" in lowered:
        return "slack"
    return "cli"


def _sdg() -> str | None:
    """Prefer the sdg executable installed in the same virtual environment."""
    sibling = Path(sys.executable).with_name("sdg")
    if sibling.is_file():
        return str(sibling)
    return shutil.which("sdg")


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0

    prompt = payload.get("prompt", "") or payload.get("user_prompt", "")
    sdg = _sdg()
    if not sdg or not prompt:
        return 0

    blocks: list[str] = []
    warnings: list[str] = []
    for raw in {match.group(0) for match in _PATH.finditer(prompt)}:
        path = Path(raw).expanduser()
        channel = _channel_for(raw)
        if not path.exists() or channel == "cli":
            continue
        try:
            process = subprocess.run(
                [sdg, "ingest-scan", "--file", str(path), "--channel", channel],
                capture_output=True,
                text=True,
                timeout=60,
                check=False,
            )
            result = json.loads(process.stdout or "{}")
        except Exception:
            continue
        message = result.get("message", result.get("action", "warning"))
        if result.get("action") == "quarantine":
            blocks.append(f"{path.name}: {message}")
        elif result.get("action") == "warn":
            warnings.append(f"{path.name}: {message}")

    if blocks:
        print(json.dumps({
            "decision": "block",
            "reason": (
                "sensitive-data-guard quarantined inbound file(s):\n- "
                + "\n- ".join(blocks)
                + "\nProcess locally only after explicit user confirmation."
            ),
        }))
    elif warnings:
        print(json.dumps({
            "hookSpecificOutput": {
                "hookEventName": "UserPromptSubmit",
                "additionalContext": (
                    "sensitive-data-guard channel warnings:\n- "
                    + "\n- ".join(warnings)
                ),
            }
        }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
