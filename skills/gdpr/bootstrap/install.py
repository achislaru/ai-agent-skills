#!/usr/bin/env python3
"""Install the GDPR skill runtime and register platform-specific adapters."""
from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

GDPR_DIR = Path(__file__).resolve().parents[1]
CORE_DIR = GDPR_DIR / "core"
DEFAULT_RUNTIME = GDPR_DIR / ".runtime"


class InstallError(RuntimeError):
    pass


def runtime_dir() -> Path:
    return Path(os.environ.get("SDG_RUNTIME_DIR", DEFAULT_RUNTIME)).expanduser()


def bin_dir() -> Path:
    return Path(os.environ.get("SDG_BIN_DIR", Path.home() / ".local/bin")).expanduser()


def run(command: list[str], dry_run: bool = False, env: dict | None = None) -> None:
    print("+", " ".join(command))
    if not dry_run:
        subprocess.run(command, check=True, env=env)


def confirm(message: str, assume_yes: bool, dry_run: bool) -> None:
    if assume_yes or dry_run:
        return
    if not sys.stdin.isatty():
        raise InstallError(message + " Re-run with --yes after reviewing the changes.")
    answer = input(message + " [y/N] ").strip().lower()
    if answer not in ("y", "yes", "da", "d"):
        raise InstallError("Installation cancelled by user.")


def venv_python() -> Path:
    suffix = "Scripts/python.exe" if os.name == "nt" else "bin/python"
    return runtime_dir() / "venv" / suffix


def venv_bin(name: str) -> Path:
    folder = "Scripts" if os.name == "nt" else "bin"
    suffix = ".exe" if os.name == "nt" else ""
    return runtime_dir() / "venv" / folder / (name + suffix)


def ensure_link(destination: Path, source: Path, dry_run: bool) -> None:
    source = source.resolve()
    if destination.is_symlink():
        try:
            if destination.resolve(strict=True) == source:
                print(f"= {destination} already points to {source}")
                return
        except OSError:
            pass
        raise InstallError(f"Refusing to replace existing link: {destination}")
    if destination.exists():
        raise InstallError(f"Refusing to replace existing path: {destination}")
    print(f"+ link {destination} -> {source}")
    if not dry_run:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.symlink_to(source, target_is_directory=source.is_dir())


def install_python_runtime(dry_run: bool) -> None:
    if sys.version_info < (3, 11):
        raise InstallError("Python 3.11+ is required. Run the top-level install.sh.")
    python = venv_python()
    if not python.is_file():
        run([sys.executable, "-m", "venv", str(runtime_dir() / "venv")], dry_run)
    run([str(python), "-m", "pip", "install", "--upgrade", "pip"], dry_run)
    run([str(python), "-m", "pip", "install", "-e", str(CORE_DIR)], dry_run)
    probe = subprocess.run(
        [str(python), "-c", "import spacy; print(spacy.util.is_package('ro_core_news_lg'))"],
        capture_output=True, text=True, check=False,
    ) if not dry_run else None
    if dry_run or not probe or probe.stdout.strip() != "True":
        run([str(python), "-m", "spacy", "download", "ro_core_news_lg"], dry_run)


def ollama_reachable() -> bool:
    url = os.environ.get("SDG_OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/")
    try:
        with urllib.request.urlopen(url + "/api/tags", timeout=3):
            return True
    except Exception:
        return False


def ensure_ollama(assume_yes: bool, dry_run: bool) -> None:
    if shutil.which("ollama"):
        return
    system = platform.system()
    confirm("Ollama lipsește și va fi instalat la nivel de sistem.", assume_yes, dry_run)
    if system == "Darwin" and shutil.which("brew"):
        run(["brew", "install", "--cask", "ollama"], dry_run)
    elif system == "Linux":
        if dry_run:
            print("+ download official https://ollama.com/install.sh and run it with sh")
            return
        import tempfile
        with tempfile.NamedTemporaryFile(prefix="ollama-install-", suffix=".sh") as script:
            urllib.request.urlretrieve("https://ollama.com/install.sh", script.name)
            run(["sh", script.name])
    else:
        raise InstallError(
            "Automatic Ollama installation is supported on macOS with Homebrew and Linux. "
            "Install Ollama from https://ollama.com/download, then re-run this installer."
        )


def ensure_ollama_running(dry_run: bool) -> None:
    if ollama_reachable():
        return
    system = platform.system()
    if system == "Darwin":
        run(["open", "-a", "Ollama"], dry_run)
    elif shutil.which("ollama"):
        print("+ start `ollama serve` in the background")
        if not dry_run:
            log = (runtime_dir() / "ollama.log").open("a", encoding="utf-8")
            subprocess.Popen(["ollama", "serve"], stdout=log, stderr=log,
                             start_new_session=True)
    if not dry_run:
        for _ in range(30):
            if ollama_reachable():
                return
            time.sleep(1)
        raise InstallError("Ollama did not become reachable on http://127.0.0.1:11434")


def model_installed(model: str) -> bool:
    url = os.environ.get("SDG_OLLAMA_URL", "http://127.0.0.1:11434").rstrip("/")
    try:
        import json
        with urllib.request.urlopen(url + "/api/tags", timeout=3) as response:
            names = [item.get("name", "") for item in json.loads(response.read()).get("models", [])]
        return any(name == model or name.startswith(model + ":") for name in names)
    except Exception:
        return False


def install_model(model: str, assume_yes: bool, dry_run: bool) -> None:
    if model_installed(model):
        return
    confirm(f"Modelul local {model} lipsește și poate necesita mulți GB.", assume_yes, dry_run)
    run(["ollama", "pull", model], dry_run)


def register(platform_name: str, dry_run: bool) -> None:
    public_bin = bin_dir()
    ensure_link(public_bin / "sdg", venv_bin("sdg"), dry_run)
    ensure_link(public_bin / "sdg-ingest-hook", venv_bin("sdg-ingest-hook"), dry_run)
    if platform_name in ("codex", "both"):
        codex_home = Path(os.environ.get("CODEX_HOME", Path.home() / ".codex"))
        ensure_link(codex_home / "skills/sensitive-data-guard", GDPR_DIR / "codex", dry_run)
    if platform_name in ("claude-code", "both"):
        claude_home = Path(os.environ.get("CLAUDE_HOME", Path.home() / ".claude"))
        ensure_link(claude_home / "skills/sensitive-data-guard", GDPR_DIR / "claude-code", dry_run)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Install Sensitive Data Guard")
    parser.add_argument("--platform", choices=("codex", "claude-code", "both"),
                        default="both")
    parser.add_argument("--model", default=os.environ.get("SDG_LOCAL_MODEL", "gemma3:27b"))
    parser.add_argument("--yes", action="store_true")
    parser.add_argument("--skip-model", action="store_true")
    parser.add_argument("--skip-certify", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    try:
        print("Diagnostic inițial (doar citire):")
        subprocess.run(
            [sys.executable, str(GDPR_DIR / "bootstrap/doctor.py"),
             "--platform", args.platform, "--model", args.model],
            check=False,
        )
        print("\nInstalare/remediere:")
        install_python_runtime(args.dry_run)
        ensure_ollama(args.yes, args.dry_run)
        if not args.skip_model:
            ensure_ollama_running(args.dry_run)
            install_model(args.model, args.yes, args.dry_run)
        register(args.platform, args.dry_run)
        if not args.skip_certify:
            run([str(venv_bin("sdg")), "certify", "--model", args.model], args.dry_run)
        print("\nPlanul de instalare a fost verificat; nu s-a modificat nimic."
              if args.dry_run else
              "\nInstalarea Sensitive Data Guard este completă.")
        print(f"Adaugă {bin_dir()} în PATH dacă `sdg` nu este găsit.")
        return 0
    except (InstallError, subprocess.CalledProcessError, OSError) as exc:
        print(f"INSTALARE OPRITĂ: {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
