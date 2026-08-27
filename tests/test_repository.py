from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import subprocess

import pytest

ROOT = Path(__file__).resolve().parents[1]
GDPR = ROOT / "skills/gdpr"
M2C1 = ROOT / "skills/m2c1"
AGENT_ARCHITECTS = ROOT / "skills/agent-architects"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_catalog_points_to_two_distributions():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    gdpr = next(item for item in catalog["skills"] if item["id"] == "gdpr")
    assert gdpr["platforms"]["codex"] == "skills/gdpr/codex"
    assert gdpr["platforms"]["claude-code"] == "skills/gdpr/claude-code"

    m2c1 = next(item for item in catalog["skills"] if item["id"] == "m2c1")
    assert m2c1["platforms"]["codex"] == "skills/m2c1/codex"
    assert m2c1["platforms"]["claude-code"] == "skills/m2c1/claude-code"

    community = next(
        item for item in catalog["skills"] if item["id"] == "agent-architects"
    )
    assert community["platforms"]["codex"].endswith("codex/one-big-feature")
    assert community["path"] == "skills/agent-architects"


@pytest.mark.parametrize("platform", ["codex", "claude-code"])
def test_skill_distribution_is_complete(platform):
    folder = GDPR / platform
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    assert skill.startswith("---\n")
    assert "name: sensitive-data-guard" in skill
    assert (folder / "install.sh").is_file()
    assert (folder / "scripts/doctor.py").is_file()
    assert (folder / "references/protocol-authoring.md").is_file()


def test_installer_refuses_to_replace_existing_path(tmp_path):
    installer = load_module("sdg_installer", GDPR / "bootstrap/install.py")
    destination = tmp_path / "installed"
    destination.write_text("user data", encoding="utf-8")
    source = tmp_path / "source"
    source.write_text("source", encoding="utf-8")
    with pytest.raises(installer.InstallError, match="Refusing"):
        installer.ensure_link(destination, source, dry_run=False)
    assert destination.read_text(encoding="utf-8") == "user data"


def test_installer_accepts_matching_link(tmp_path):
    installer = load_module("sdg_installer_link", GDPR / "bootstrap/install.py")
    source = tmp_path / "source"
    source.mkdir()
    destination = tmp_path / "installed"
    destination.symlink_to(source, target_is_directory=True)
    installer.ensure_link(destination, source, dry_run=False)
    assert destination.resolve() == source.resolve()


def test_doctor_is_read_only_in_empty_home(tmp_path, monkeypatch):
    doctor = load_module("sdg_doctor", GDPR / "bootstrap/doctor.py")
    monkeypatch.setenv("HOME", str(tmp_path))
    monkeypatch.setenv("SDG_RUNTIME_DIR", str(tmp_path / "runtime"))
    monkeypatch.setenv("SDG_BIN_DIR", str(tmp_path / "bin"))
    monkeypatch.setenv("CODEX_HOME", str(tmp_path / "codex"))
    monkeypatch.setenv("CLAUDE_HOME", str(tmp_path / "claude"))
    monkeypatch.setenv("SDG_OLLAMA_URL", "http://127.0.0.1:9")
    before = list(tmp_path.rglob("*"))
    report = doctor.diagnose("both", "missing-model:test")
    after = list(tmp_path.rglob("*"))
    assert before == after
    assert report["ready"] is False
    assert "runtime" in report["missing"]


def test_no_real_identity_markers_in_repository():
    prohibited = ("1990101" + "123456", "2000000" + "000000")
    for path in ROOT.rglob("*"):
        excluded = {".git", ".test-venv", ".venv", ".runtime"}
        if path.is_file() and not (excluded & set(path.parts)):
            try:
                text = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            assert not any(value in text for value in prohibited), path


@pytest.mark.parametrize(
    ("platform", "skill_name"),
    [("codex", "m2c1-codex"), ("claude-code", "m2c1")],
)
def test_m2c1_distribution_is_complete(platform, skill_name):
    folder = M2C1 / platform
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    assert skill.startswith("---\n")
    assert f"name: {skill_name}" in skill
    assert (folder / "install.sh").is_file()


def test_m2c1_preserves_upstream_and_codex_adaptation():
    attribution = (M2C1 / "UPSTREAM.md").read_text(encoding="utf-8")
    assert "3edd0fbf53b3c0eb704664de36658e8953482bad" in attribution
    assert (M2C1 / "claude-code/orchestration-workflow.md").is_file()
    assert (M2C1 / "claude-code/artifact-templates/task-file.md").is_file()
    assert (M2C1 / "codex/references/workflow.md").is_file()
    assert (M2C1 / "codex/agents/openai.yaml").is_file()
    assert not any(path.name == ".git" for path in M2C1.rglob(".git"))


@pytest.mark.parametrize("platform", ["codex", "claude-code", "both"])
def test_m2c1_installer_dry_run_is_read_only(tmp_path, platform):
    codex_home = tmp_path / "codex"
    claude_home = tmp_path / "claude"
    result = subprocess.run(
        [
            "bash",
            str(M2C1 / "install.sh"),
            "--platform",
            platform,
            "--dry-run",
        ],
        check=True,
        capture_output=True,
        text=True,
        env={
            "PATH": "/usr/bin:/bin",
            "HOME": str(tmp_path),
            "CODEX_HOME": str(codex_home),
            "CLAUDE_HOME": str(claude_home),
        },
    )
    assert "[dry-run]" in result.stdout
    assert not codex_home.exists()
    assert not claude_home.exists()


def test_agent_architects_manifest_has_audited_inventory():
    manifest = json.loads(
        (AGENT_ARCHITECTS / "manifest.json").read_text(encoding="utf-8")
    )
    imported = manifest["imported"]
    references = manifest["references_only"]
    assert len(imported) == 13
    assert len(references) == 11
    assert len({item["id"] for item in imported + references}) == 24
    assert all(item["license"] == "MIT" for item in imported)
    assert all(len(item["commit"]) == 40 for item in imported)
    assert sum(item["reason"] == "no-license" for item in references) == 6


def test_agent_architects_snapshots_are_complete_and_not_nested_repos():
    manifest = json.loads(
        (AGENT_ARCHITECTS / "manifest.json").read_text(encoding="utf-8")
    )
    for item in manifest["imported"]:
        snapshot = AGENT_ARCHITECTS / "upstream" / item["id"]
        if item["id"] == "programmatic-mcp":
            snapshot = AGENT_ARCHITECTS / "upstream/programmatic-mcp-skill"
        elif item["id"] == "reminder-processor":
            snapshot = AGENT_ARCHITECTS / "upstream/reminder-processor-skill"
        assert snapshot.is_dir(), item["id"]
    assert not any(path.name == ".git" for path in AGENT_ARCHITECTS.rglob(".git"))


def test_agent_architects_one_big_feature_codex_distribution():
    folder = AGENT_ARCHITECTS / "codex/one-big-feature"
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    assert skill.startswith("---\n")
    assert "name: one-big-feature" in skill
    assert ".codex/one-big-feature/<feature-slug>/" in skill
    assert (folder / "agents/openai.yaml").is_file()
    assert (folder / "commands/review-loop.md").is_file()
    assert (folder / "templates/final-approval-packet.md").is_file()


@pytest.mark.parametrize(
    ("skill", "platform"),
    [
        ("one-big-feature", "codex"),
        ("autoresearch-anything", "claude-code"),
        ("multi-openclaw-agents", "openclaw"),
    ],
)
def test_agent_architects_installer_dry_run_is_read_only(tmp_path, skill, platform):
    codex_home = tmp_path / "codex"
    claude_home = tmp_path / "claude"
    openclaw_home = tmp_path / "openclaw"
    result = subprocess.run(
        [
            "bash",
            str(AGENT_ARCHITECTS / "install.sh"),
            "--skill",
            skill,
            "--platform",
            platform,
            "--dry-run",
        ],
        check=True,
        capture_output=True,
        text=True,
        env={
            "PATH": "/usr/bin:/bin",
            "HOME": str(tmp_path),
            "CODEX_HOME": str(codex_home),
            "CLAUDE_HOME": str(claude_home),
            "OPENCLAW_HOME": str(openclaw_home),
        },
    )
    assert "[dry-run]" in result.stdout
    assert not codex_home.exists()
    assert not claude_home.exists()
    assert not openclaw_home.exists()
