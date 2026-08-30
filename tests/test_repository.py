from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import subprocess

import pytest

ROOT = Path(__file__).resolve().parents[1]
GDPR = ROOT / "skills/gdpr"
M2C1 = ROOT / "skills/m2c1"
CATALOG_INSTALLER = ROOT / "scripts/install_skill.py"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def frontmatter_name(skill_path: Path) -> str:
    lines = skill_path.read_text(encoding="utf-8").splitlines()
    assert lines and lines[0] == "---", skill_path
    for line in lines[1:]:
        if line == "---":
            break
        if line.startswith("name:"):
            return line.split(":", 1)[1].strip()
    raise AssertionError(f"Missing frontmatter name: {skill_path}")


def test_catalog_points_to_distributions():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    assert catalog["schema"] == 3
    assert "sources" not in catalog

    gdpr = next(item for item in catalog["skills"] if item["id"] == "gdpr")
    assert gdpr["platforms"]["codex"] == "skills/gdpr/codex"
    assert gdpr["platforms"]["claude-code"] == "skills/gdpr/claude-code"

    m2c1 = next(item for item in catalog["skills"] if item["id"] == "m2c1")
    assert m2c1["platforms"]["codex"] == "skills/m2c1/codex"
    assert m2c1["platforms"]["claude-code"] == "skills/m2c1/claude-code"

    one_big_feature = next(
        item for item in catalog["skills"] if item["id"] == "one-big-feature"
    )
    assert one_big_feature["platforms"] == {
        "claude-code": "skills/one-big-feature/claude-code",
        "codex": "skills/one-big-feature/codex",
    }


def test_catalog_entries_are_independent_and_complete():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    items = catalog["skills"]
    ids = [item["id"] for item in items]

    assert len(ids) == 45
    assert len(ids) == len(set(ids))
    assert all("source" not in item for item in items)
    assert len(list((ROOT / "skills").rglob("SKILL.md"))) == 48

    for item in items:
        assert (ROOT / item["path"]).is_dir(), item["id"]
        for platform, distribution_path in item["platforms"].items():
            skill_path = ROOT / distribution_path / "SKILL.md"
            assert skill_path.is_file(), (item["id"], distribution_path)
            expected_name = item.get("install_names", {}).get(platform, item["id"])
            assert frontmatter_name(skill_path) == expected_name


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


def test_third_party_notices_travel_with_each_distribution():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    assert (ROOT / "THIRD_PARTY_NOTICES.md").is_file()

    for item in catalog["skills"]:
        if item["id"] == "gdpr":
            continue
        for distribution_path in item["platforms"].values():
            folder = ROOT / distribution_path
            assert (folder / "LICENSE").is_file() or (
                folder / "THIRD_PARTY_LICENSE.md"
            ).is_file(), distribution_path

    for relative in (
        "skills/one-big-feature/claude-code/LICENSE",
        "skills/one-big-feature/codex/LICENSE",
    ):
        notice = (ROOT / relative).read_text(encoding="utf-8")
        assert "Copyright (c) 2026 Grand Amenium" in notice


def test_skills_are_not_nested_repositories():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    for item in catalog["skills"]:
        skill_root = ROOT / item["path"]
        assert not any(path.name == ".git" for path in skill_root.rglob(".git"))


def test_one_big_feature_codex_distribution():
    folder = ROOT / "skills/one-big-feature/codex"
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    assert skill.startswith("---\n")
    assert "name: one-big-feature" in skill
    assert ".codex/one-big-feature/<feature-slug>/" in skill
    assert (folder / "agents/openai.yaml").is_file()
    assert (folder / "commands/review-loop.md").is_file()
    assert (folder / "templates/final-approval-packet.md").is_file()


def test_cli_tools_are_individual_skills_with_separate_bootstrap():
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    cli_skill_ids = sorted(
        item["id"] for item in catalog["skills"] if item["id"].endswith("-cli")
    )
    assert len(cli_skill_ids) == 31
    for skill_id in cli_skill_ids:
        folder = ROOT / "skills" / skill_id
        assert frontmatter_name(folder / "SKILL.md") == skill_id
        assert (folder / "bootstrap/install-tool.sh").is_file()


def test_short_form_video_workflows_are_consolidated():
    folder = ROOT / "skills/short-form-video-transcriber"
    assert frontmatter_name(folder / "SKILL.md") == "short-form-video-transcriber"
    assert list(folder.rglob("SKILL.md")) == [folder / "SKILL.md"]
    assert (folder / "references/setup.md").is_file()
    assert (folder / "references/single-video.md").is_file()
    assert (folder / "references/profile-batch.md").is_file()
    assert (folder / "references/profile-state.md").is_file()


@pytest.mark.parametrize(
    ("skill", "platform"),
    [
        ("one-big-feature", "codex"),
        ("autoresearch-anything", "claude-code"),
        ("multi-openclaw-agents", "openclaw"),
        ("reminder-processor", "claude-desktop-cowork"),
        ("aws-cli", "claude-code"),
    ],
)
def test_catalog_installer_dry_run_is_read_only(tmp_path, skill, platform):
    codex_home = tmp_path / "codex"
    claude_home = tmp_path / "claude"
    openclaw_home = tmp_path / "openclaw"
    result = subprocess.run(
        [
            "bash",
            str(ROOT / "install-skill.sh"),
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


def test_catalog_installer_refuses_to_replace_existing_path(tmp_path):
    installer = load_module("catalog_installer_existing", CATALOG_INSTALLER)
    source = tmp_path / "source"
    source.mkdir()
    destination = tmp_path / "installed"
    destination.write_text("user data", encoding="utf-8")

    with pytest.raises(installer.InstallError, match="Refuz"):
        installer.ensure_link(destination, source, dry_run=False)
    assert destination.read_text(encoding="utf-8") == "user data"


def test_catalog_installer_accepts_matching_link(tmp_path):
    installer = load_module("catalog_installer_matching", CATALOG_INSTALLER)
    source = tmp_path / "source"
    source.mkdir()
    destination = tmp_path / "installed"
    destination.symlink_to(source, target_is_directory=True)

    message = installer.ensure_link(destination, source, dry_run=False)
    assert message.startswith("Deja instalat:")
    assert destination.resolve() == source.resolve()


@pytest.mark.parametrize(
    "install_name",
    ["../escape", "/absolute", "nested/name", r"nested\\name", ""],
)
def test_catalog_installer_rejects_unsafe_install_name(install_name):
    installer = load_module(
        f"catalog_installer_unsafe_{abs(hash(install_name))}", CATALOG_INSTALLER
    )
    with pytest.raises(installer.InstallError, match="nesigur"):
        installer.validate_install_name(install_name)


def test_catalog_installer_refuses_dangling_symlink(tmp_path):
    installer = load_module("catalog_installer_dangling", CATALOG_INSTALLER)
    source = tmp_path / "new-source"
    source.mkdir()
    destination = tmp_path / "installed"
    retired_target = tmp_path / "retired/source"
    destination.symlink_to(retired_target, target_is_directory=True)

    with pytest.raises(installer.InstallError, match="Refuz"):
        installer.ensure_link(destination, source, dry_run=False)
    assert destination.readlink() == retired_target


def test_social_media_preflight_is_offline_and_live_runs_are_bounded(tmp_path):
    folder = ROOT / "skills/social-media-insights"
    pipeline = (folder / "pipeline.sh").read_text(encoding="utf-8")
    assert "--allow-live-apify" in pipeline
    assert "--max-posts" in pipeline
    assert "MAX_POSTS <= 50" in pipeline
    assert "APIFY_API_KEY" in pipeline
    assert "~/.config/ai-keys" not in pipeline
    assert (folder / "requirements.txt").is_file()

    result = subprocess.run(
        ["bash", str(folder / "test-isolated.sh")],
        cwd=tmp_path,
        check=True,
        capture_output=True,
        text=True,
        env={"PATH": "/usr/bin:/bin", "HOME": str(tmp_path)},
    )
    assert "live Apify test skipped" in result.stdout
    assert not (tmp_path / "output").exists()


def test_reminder_completion_uses_stable_identifier():
    skill = (ROOT / "skills/reminder-processor/SKILL.md").read_text(
        encoding="utf-8"
    )
    assert "set taskId to id of aTask" in skill
    assert "whose id is" in skill
    assert "name contains" not in skill
    assert "partial_task_title" not in skill


def test_gws_meta_workflows_are_self_contained():
    folder = ROOT / "skills/gws-meta-workflows"
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    references = {
        "inbox-triage.md",
        "meeting-prep.md",
        "client-onboarding.md",
        "weekly-digest.md",
        "email-security-scan.md",
        "scheduling-conflicts.md",
    }
    assert len(skill.splitlines()) < 180
    assert "gws help" in skill
    assert "git clone" not in skill
    assert "~/.claude/skills/gws-" not in skill
    assert {path.name for path in (folder / "references").glob("*.md")} == references
    assert all(f"references/{name}" in skill for name in references)


def test_multi_openclaw_skill_routes_to_bundled_references():
    folder = ROOT / "skills/multi-openclaw-agents"
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    assert len(skill.splitlines()) < 180
    for reference in (
        "docs/workspace-architecture.md",
        "docs/routing-and-bindings.md",
        "docs/telegram-multi-bot-setup.md",
    ):
        assert reference in skill
        assert (folder / reference).is_file()
    docs = "\n".join(
        path.read_text(encoding="utf-8") for path in (folder / "docs").glob("*.md")
    )
    assert "123456789:ABCdef" not in docs
    assert "--token \"YOUR_BOT_TOKEN\"" not in docs
    assert "cp ~/.openclaw/agents/main/agent/auth-profiles.json" not in docs


def test_programmatic_mcp_has_bounded_router_and_no_auto_install_examples():
    folder = ROOT / "skills/programmatic-mcp"
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    assert len(skill.splitlines()) < 180
    assert "references/client-patterns.md" in skill
    assert (folder / "references/client-patterns.md").is_file()
    published = "\n".join(
        path.read_text(encoding="utf-8")
        for path in folder.rglob("*")
        if path.is_file() and path.suffix in {".md", ".py", ".js"}
    )
    assert "-- npx -y" not in published


def test_dream_entrypoint_routes_to_scoped_procedure():
    folder = ROOT / "skills/dream"
    skill = (folder / "SKILL.md").read_text(encoding="utf-8")
    installer = (folder / "install.sh").read_text(encoding="utf-8")
    reference = folder / "references/consolidation-procedure.md"
    assert len(skill.splitlines()) < 150
    assert "references/consolidation-procedure.md" in skill
    assert reference.is_file()
    assert "references/consolidation-procedure.md" in installer
    assert "scan transcripts belonging to other projects" in skill


def test_public_tree_has_no_retired_branding_or_backlinks():
    forbidden = (
        "agent" + " architects",
        "agent" + "-architects",
        "skoo" + "l.com/" + "agent" + "-architects",
        "github.com/" + "grandamenium",
    )
    excluded = {".git", ".test-venv", ".venv", ".runtime"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or excluded & set(path.parts):
            continue
        try:
            text = path.read_text(encoding="utf-8").lower()
        except UnicodeDecodeError:
            continue
        assert not any(value in text for value in forbidden), path
