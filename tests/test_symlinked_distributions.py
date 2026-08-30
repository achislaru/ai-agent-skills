import json
import os
from pathlib import Path
import stat
import subprocess

import pytest


ROOT = Path(__file__).resolve().parents[1]


def command_environment(tmp_path: Path) -> dict[str, str]:
    environment = os.environ.copy()
    environment.update(
        {
            "HOME": str(tmp_path / "home"),
            "CODEX_HOME": str(tmp_path / "codex"),
            "CLAUDE_HOME": str(tmp_path / "claude"),
            "OPENCLAW_HOME": str(tmp_path / "openclaw"),
            "PYTHONDONTWRITEBYTECODE": "1",
        }
    )
    return environment


@pytest.mark.parametrize(
    ("platform", "home_name", "install_name"),
    [
        ("codex", "codex", "sensitive-data-guard"),
        ("claude-code", "claude", "sensitive-data-guard"),
    ],
)
def test_gdpr_wrapper_resolves_repository_through_catalog_symlink(
    tmp_path, platform, home_name, install_name
):
    environment = command_environment(tmp_path)
    destination = tmp_path / home_name / "skills" / install_name
    destination.parent.mkdir(parents=True)
    destination.symlink_to(ROOT / "skills/gdpr" / platform, target_is_directory=True)

    result = subprocess.run(
        ["bash", str(destination / "install.sh"), "--dry-run"],
        capture_output=True,
        text=True,
        env=environment,
        timeout=30,
    )

    assert result.returncode == 0, result.stderr
    assert "Planul de instalare" in result.stdout
    assert "No such file or directory" not in result.stderr
    assert destination.is_symlink()


@pytest.mark.parametrize(
    ("platform", "home_name", "install_name"),
    [
        ("codex", "codex", "m2c1-codex"),
        ("claude-code", "claude", "m2c1"),
    ],
)
def test_m2c1_wrapper_resolves_repository_through_catalog_symlink(
    tmp_path, platform, home_name, install_name
):
    environment = command_environment(tmp_path)
    destination = tmp_path / home_name / "skills" / install_name
    destination.parent.mkdir(parents=True)
    destination.symlink_to(ROOT / "skills/m2c1" / platform, target_is_directory=True)

    result = subprocess.run(
        ["bash", str(destination / "install.sh"), "--dry-run"],
        capture_output=True,
        text=True,
        env=environment,
        timeout=10,
    )

    assert result.returncode == 0, result.stderr
    assert "Deja instalat:" in result.stdout
    assert "No such file or directory" not in result.stderr
    assert destination.is_symlink()


def test_reminder_wrapper_resolves_repository_through_catalog_symlink(tmp_path):
    environment = command_environment(tmp_path)
    destination = tmp_path / "claude/skills/reminder-processor"
    destination.parent.mkdir(parents=True)
    destination.symlink_to(
        ROOT / "skills/reminder-processor", target_is_directory=True
    )

    result = subprocess.run(
        ["bash", str(destination / "setup.sh"), "--dry-run"],
        capture_output=True,
        text=True,
        env=environment,
        timeout=10,
    )

    assert result.returncode == 0, result.stderr
    assert "Deja instalat:" in result.stdout
    assert "No such file or directory" not in result.stderr
    assert destination.is_symlink()


def install_dream_symlink(tmp_path: Path) -> tuple[Path, Path, dict[str, str]]:
    environment = command_environment(tmp_path)
    claude_home = Path(environment["CLAUDE_HOME"])
    skill_link = claude_home / "skills/dream"
    skill_link.parent.mkdir(parents=True)
    skill_link.symlink_to(ROOT / "skills/dream", target_is_directory=True)
    project_dir = claude_home / "projects/selected-project"
    (project_dir / "sessions").mkdir(parents=True)
    (project_dir / "memory").mkdir()
    return skill_link, project_dir, environment


def test_dream_auto_is_idempotent_through_catalog_symlink_and_keeps_state_external(
    tmp_path,
):
    skill_link, project_dir, environment = install_dream_symlink(tmp_path)
    command = [
        "bash",
        str(skill_link / "install.sh"),
        "--auto",
        "--project-dir",
        str(project_dir),
    ]

    first = subprocess.run(
        command,
        capture_output=True,
        text=True,
        env=environment,
        timeout=10,
    )
    second = subprocess.run(
        command,
        capture_output=True,
        text=True,
        env=environment,
        timeout=10,
    )

    assert first.returncode == 0, first.stderr
    assert second.returncode == 0, second.stderr
    assert skill_link.is_symlink()
    assert skill_link.resolve() == (ROOT / "skills/dream").resolve()
    assert not (ROOT / "skills/dream/.dream-config").exists()

    claude_home = Path(environment["CLAUDE_HOME"])
    config_path = claude_home / "dream/config"
    config = config_path.read_text(encoding="utf-8")
    assert f"DREAM_PROJECT_DIR={project_dir.resolve()}" in config
    assert f"DREAM_MEMORY_PATH={(project_dir / 'memory').resolve()}" in config
    assert stat.S_IMODE(config_path.stat().st_mode) == 0o600

    settings = json.loads(
        (claude_home / "settings.json").read_text(encoding="utf-8")
    )
    dream_hooks = [
        entry
        for entry in settings["hooks"]["Stop"]
        if "dream-hook.sh" in entry.get("command", "")
    ]
    assert len(dream_hooks) == 1
    assert str(config_path) in dream_hooks[0]["command"]


def test_dream_interval_check_ignores_sibling_project_timestamps(tmp_path):
    skill_link, selected_project, environment = install_dream_symlink(tmp_path)
    claude_home = Path(environment["CLAUDE_HOME"])
    sibling_project = claude_home / "projects/sibling-project"
    (sibling_project / "memory").mkdir(parents=True)
    (sibling_project / "sessions").mkdir()

    install = subprocess.run(
        [
            "bash",
            str(skill_link / "install.sh"),
            "--auto",
            "--project-dir",
            str(selected_project),
        ],
        capture_output=True,
        text=True,
        env=environment,
        timeout=10,
    )
    assert install.returncode == 0, install.stderr

    now = int(subprocess.check_output(["date", "+%s"], text=True).strip())
    (selected_project / "memory/.last-dream").write_text(
        f"{now}\n", encoding="utf-8"
    )
    (sibling_project / "memory/.last-dream").write_text(
        f"{now - 90_000}\n", encoding="utf-8"
    )

    check = subprocess.run(
        ["bash", str(skill_link / "should-dream.sh")],
        capture_output=True,
        text=True,
        env=environment,
        timeout=10,
    )
    assert check.returncode == 1


def test_dream_auto_requires_explicit_project_before_writing_state(tmp_path):
    skill_link, _, environment = install_dream_symlink(tmp_path)

    result = subprocess.run(
        ["bash", str(skill_link / "install.sh"), "--auto"],
        capture_output=True,
        text=True,
        env=environment,
        timeout=10,
    )

    assert result.returncode == 2
    assert "requires --project-dir" in result.stderr
    claude_home = Path(environment["CLAUDE_HOME"])
    assert not (claude_home / "dream/config").exists()
    assert not (claude_home / "settings.json").exists()


def test_dream_instructions_keep_single_project_scope_and_do_not_self_edit():
    instructions = (ROOT / "skills/dream/SKILL.md").read_text(encoding="utf-8")

    assert "~/.claude/projects/*/sessions" not in instructions
    assert "delete this section" not in instructions.lower()
    assert ".dream-config" not in instructions
    assert "~/.claude/dream/config" in instructions
