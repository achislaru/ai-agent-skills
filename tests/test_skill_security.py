from __future__ import annotations

import ast
import json
import os
from pathlib import Path
import stat
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "sources/agent-architects/manifest.json"
MMRAG = ROOT / "skills/multimodal-rag"


def cli_skill_ids() -> list[str]:
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    source = next(item for item in manifest["imported"] if item["id"] == "cli-agent-tools")
    return source["skill_ids"]


def frontmatter_description(text: str) -> str:
    lines = text.splitlines()
    assert lines and lines[0] == "---"
    for line in lines[1:]:
        if line == "---":
            break
        if line.startswith("description:"):
            return line.split(":", 1)[1].strip()
    raise AssertionError("Missing frontmatter description")


def fenced_code(text: str) -> str:
    inside = False
    lines: list[str] = []
    for line in text.splitlines():
        if line.startswith("```"):
            inside = not inside
        elif inside:
            lines.append(line)
    assert not inside, "Unclosed code fence"
    return "\n".join(lines).lower()


def test_cli_skills_have_discriminating_routing_and_credential_boundaries():
    skill_ids = cli_skill_ids()
    assert len(skill_ids) == 31

    prohibited_examples = (
        "gh auth " + "token",
        "fly auth " + "token",
        "turso auth " + "token",
        "db tokens " + "create",
        "api-keys " + "create",
        "password " + "create",
        "config add-" + "authtoken",
        "login --api-" + "key",
        "login --" + "token",
        "authorization:" + '"bearer',
        "--auth " + "token",
        "pass=" + "secret",
        "--basic-" + "auth=",
        "--cookies-from-" + "browser",
        "secrets set " + "my_secret",
        "variables             # list variables",
    )
    promotional_terms = (
        "blazing fast",
        "feature-rich",
        "human-friendly",
        "best-in-class",
        "zero-credential",
        "ai-agent ready",
    )

    for skill_id in skill_ids:
        path = ROOT / "skills" / skill_id / "SKILL.md"
        text = path.read_text(encoding="utf-8")
        description = frontmatter_description(text)
        examples = fenced_code(text)

        assert description.startswith("Use when"), path
        assert "Do not use" in description, path
        assert not any(term in description.lower() for term in promotional_terms), path
        assert "Do not run commands that reveal or mint credentials" in text, path
        assert "Browser/device login and reused browser profiles are credentialed access" in text, path
        assert not any(example in examples for example in prohibited_examples), path


def test_stripe_listen_is_restricted_to_a_trusted_terminal():
    text = (ROOT / "skills/stripe-cli/SKILL.md").read_text(encoding="utf-8")
    normalized = " ".join(text.split())
    assert "prints a webhook signing secret" in text
    assert "trusted local terminal" in text
    assert "Do not run or capture it in an agent-visible terminal" in normalized


def test_blotato_cli_does_not_accept_api_key_argument():
    source = (ROOT / "skills/blotato-posting/post.py").read_text(encoding="utf-8")
    assert 'add_argument("--api-key"' not in source
    assert "BLOTATO_API_KEY" in source


def test_multimodal_rag_setup_is_explicit_isolated_and_non_secret():
    setup = (MMRAG / "scripts/setup.sh").read_text(encoding="utf-8")

    assert "--install-deps" in setup
    assert 'python3 -m venv "$VENV_DIR"' in setup
    assert '-m pip install --requirement "$SCRIPT_DIR/requirements.txt"' in setup
    assert 'config.pop("gemini_api_key", None)' in setup
    assert '"gemini_api_key":' not in setup
    assert "pip3 install" not in setup
    assert "python3 -m pip install" not in setup
    assert "--user" not in setup
    assert "brew install" not in setup
    assert "apt-get install" not in setup


def test_multimodal_rag_entrypoint_is_a_remote_processing_router():
    skill = (MMRAG / "SKILL.md").read_text(encoding="utf-8")
    normalized = " ".join(skill.split())
    assert len(skill.splitlines()) < 150
    assert "references/setup-and-operations.md" in skill
    assert (MMRAG / "references/setup-and-operations.md").is_file()
    assert "Never describe it as fully local or offline" in normalized
    assert "automatic/proactive ingestion" in skill


def test_multimodal_rag_setup_removes_legacy_key_without_persisting_runtime_key(
    tmp_path,
):
    setup = (MMRAG / "scripts/setup.sh").read_text(encoding="utf-8")
    marker = 'python3 - "$CONFIG_FILE" <<\'PY\'\n'
    embedded = setup.split(marker, 1)[1].split("\nPY\n", 1)[0]
    config_path = tmp_path / "config.json"
    config_path.write_text(
        json.dumps({"gemini_api_key": "legacy-value", "custom": "preserved"}),
        encoding="utf-8",
    )
    environment = os.environ.copy()
    environment["GEMINI_API_KEY"] = "runtime-only-value"

    subprocess.run(
        [sys.executable, "-", str(config_path)],
        input=embedded,
        text=True,
        check=True,
        env=environment,
    )

    config = json.loads(config_path.read_text(encoding="utf-8"))
    assert "gemini_api_key" not in config
    assert "runtime-only-value" not in config_path.read_text(encoding="utf-8")
    assert config["custom"] == "preserved"
    assert stat.S_IMODE(config_path.stat().st_mode) == 0o600


def test_multimodal_rag_setup_purges_legacy_key_before_runtime_check(tmp_path):
    setup_path = MMRAG / "scripts/setup.sh"
    config_path = tmp_path / "config.json"
    config_path.write_text(
        json.dumps({"gemini_api_key": "legacy-value"}),
        encoding="utf-8",
    )
    environment = os.environ.copy()
    environment.update(
        {
            "HOME": str(tmp_path),
            "MMRAG_DIR": str(tmp_path),
            "MMRAG_PYTHON": str(tmp_path / "missing-venv/bin/python"),
            "GEMINI_API_KEY": "runtime-only-value",
        }
    )

    result = subprocess.run(
        ["bash", str(setup_path)],
        text=True,
        capture_output=True,
        env=environment,
    )

    assert result.returncode == 2
    assert "gemini_api_key" not in json.loads(config_path.read_text(encoding="utf-8"))
    assert "runtime-only-value" not in result.stdout
    assert "runtime-only-value" not in result.stderr


def test_multimodal_rag_runtime_ignores_legacy_config_key(monkeypatch):
    source = (MMRAG / "scripts/mmrag.py").read_text(encoding="utf-8")
    tree = ast.parse(source)
    function = next(
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "get_api_key"
    )
    module = ast.Module(
        body=[ast.Import(names=[ast.alias(name="os")]), ast.Import(names=[ast.alias(name="sys")]), function],
        type_ignores=[],
    )
    ast.fix_missing_locations(module)
    namespace: dict[str, object] = {}
    exec(compile(module, str(MMRAG / "scripts/mmrag.py"), "exec"), namespace)
    get_api_key = namespace["get_api_key"]

    monkeypatch.setenv("GEMINI_API_KEY", "runtime-value")
    assert get_api_key({"gemini_api_key": "legacy-value"}) == "runtime-value"

    monkeypatch.delenv("GEMINI_API_KEY")
    with pytest.raises(SystemExit):
        get_api_key({"gemini_api_key": "legacy-value"})
