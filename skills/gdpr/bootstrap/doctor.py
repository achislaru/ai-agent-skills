#!/usr/bin/env python3
"""Read-only diagnostics for the Sensitive Data Guard installation."""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

GDPR_DIR = Path(__file__).resolve().parents[1]
DEFAULT_RUNTIME = GDPR_DIR / ".runtime"
REQUIRED_IMPORTS = (
    "presidio_analyzer",
    "presidio_anonymizer",
    "spacy",
    "cryptography",
    "yaml",
    "click",
    "jsonschema",
    "sdg",
)


def runtime_dir() -> Path:
    return Path(os.environ.get("SDG_RUNTIME_DIR", DEFAULT_RUNTIME)).expanduser()


def bin_dir() -> Path:
    return Path(os.environ.get("SDG_BIN_DIR", Path.home() / ".local/bin")).expanduser()


def _result(ok: bool, detail: str, remediation: str = "", required: bool = True) -> dict:
    return {
        "ok": ok,
        "status": "ok" if ok else ("missing" if required else "warning"),
        "detail": detail,
        "remediation": remediation,
        "required": required,
    }


def _venv_python() -> Path:
    suffix = "Scripts/python.exe" if os.name == "nt" else "bin/python"
    return runtime_dir() / "venv" / suffix


def _run_python(code: str) -> subprocess.CompletedProcess[str] | None:
    python = _venv_python()
    if not python.is_file():
        return None
    return subprocess.run(
        [str(python), "-c", code], capture_output=True, text=True, timeout=30,
        check=False,
    )


def _skill_destinations(platform: str) -> dict[str, Path]:
    destinations: dict[str, Path] = {}
    if platform in ("codex", "both"):
        codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
        destinations["codex_skill"] = codex_home / "skills/sensitive-data-guard"
    if platform in ("claude-code", "both"):
        claude_home = Path(os.environ.get("CLAUDE_HOME", Path.home() / ".claude"))
        destinations["claude_skill"] = claude_home / "skills/sensitive-data-guard"
    return destinations


def _link_check(path: Path, expected: Path) -> dict:
    if not path.is_symlink():
        return _result(False, f"not installed at {path}", "run ./install.sh")
    try:
        actual = path.resolve(strict=True)
    except OSError as exc:
        return _result(False, f"broken link at {path}: {exc}", "run ./install.sh")
    ok = actual == expected.resolve()
    return _result(ok, f"{path} -> {actual}", "remove the conflicting link manually")


def _ollama_tags() -> tuple[dict | None, str]:
    url = os.environ.get("SDG_OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/")
    try:
        with urllib.request.urlopen(url + "/api/tags", timeout=3) as response:
            return json.loads(response.read()), url
    except Exception as exc:
        return None, f"{url}: {exc}"


def diagnose(platform: str, model: str) -> dict:
    checks: dict[str, dict] = {}
    version_ok = sys.version_info >= (3, 11)
    checks["bootstrap_python"] = _result(
        version_ok,
        f"Python {sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}",
        "install Python 3.11 or newer",
    )

    venv_python = _venv_python()
    checks["runtime"] = _result(
        venv_python.is_file(), str(venv_python), "run ./install.sh"
    )
    imports = _run_python("import " + ", ".join(REQUIRED_IMPORTS))
    checks["python_packages"] = _result(
        bool(imports and imports.returncode == 0),
        "all required Python packages import successfully" if imports and imports.returncode == 0
        else ((imports.stderr or imports.stdout).strip()[-300:] if imports else "runtime missing"),
        "run ./install.sh",
    )
    spacy = _run_python("import spacy; spacy.load('ro_core_news_lg')")
    checks["spacy_model"] = _result(
        bool(spacy and spacy.returncode == 0),
        "ro_core_news_lg is loadable" if spacy and spacy.returncode == 0
        else ((spacy.stderr or spacy.stdout).strip()[-300:] if spacy else "runtime missing"),
        "run ./install.sh",
    )

    ollama_cli = shutil.which("ollama")
    checks["ollama_cli"] = _result(
        bool(ollama_cli), ollama_cli or "ollama not found", "install Ollama"
    )
    tags, endpoint = _ollama_tags()
    checks["ollama_api"] = _result(
        tags is not None,
        f"reachable at {endpoint}" if tags is not None else f"not reachable: {endpoint}",
        "start Ollama on localhost",
    )
    models = [entry.get("name", "") for entry in (tags or {}).get("models", [])]
    has_model = any(name == model or name.startswith(model + ":") for name in models)
    checks["local_model"] = _result(
        has_model, f"{model} installed" if has_model else f"{model} not installed",
        f"ollama pull {model}",
    )

    runtime_bin = runtime_dir() / "venv" / ("Scripts" if os.name == "nt" else "bin")
    for executable in ("sdg", "sdg-ingest-hook"):
        name = executable + (".exe" if os.name == "nt" else "")
        checks[executable.replace("-", "_")] = _result(
            (runtime_bin / name).is_file(), str(runtime_bin / name), "run ./install.sh"
        )
        public = bin_dir() / executable
        checks["launcher_" + executable.replace("-", "_")] = _link_check(
            public, runtime_bin / name
        )

    expected = {
        "codex_skill": GDPR_DIR / "codex",
        "claude_skill": GDPR_DIR / "claude-code",
    }
    for key, destination in _skill_destinations(platform).items():
        checks[key] = _link_check(destination, expected[key])

    preflight = None
    sdg_executable = runtime_bin / ("sdg.exe" if os.name == "nt" else "sdg")
    if sdg_executable.is_file():
        try:
            preflight = subprocess.run(
                [str(sdg_executable), "preflight"], capture_output=True, text=True,
                timeout=30, check=False,
            )
        except Exception:
            preflight = None
    checks["certified_passport"] = _result(
        bool(preflight and preflight.returncode == 0),
        (preflight.stdout.strip()[-500:] if preflight else "not available"),
        f"sdg certify --model {model}",
    )

    required_failures = [name for name, item in checks.items()
                         if item["required"] and not item["ok"]]
    return {
        "schema": 1,
        "platform": platform,
        "ready": not required_failures,
        "runtime": str(runtime_dir()),
        "model": model,
        "checks": checks,
        "missing": required_failures,
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Diagnose Sensitive Data Guard")
    parser.add_argument("--platform", choices=("codex", "claude-code", "both"),
                        default="both")
    parser.add_argument("--model", default=os.environ.get("SDG_LOCAL_MODEL", "gemma3:27b"))
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--strict", action="store_true",
                        help="exit 2 when any required check fails")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    report = diagnose(args.platform, args.model)
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        for name, item in report["checks"].items():
            marker = "OK" if item["ok"] else "LIPSĂ"
            print(f"[{marker}] {name}: {item['detail']}")
        print("\nSistem pregătit." if report["ready"] else "\nRulează installerul pentru remediere.")
    return 2 if args.strict and not report["ready"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
