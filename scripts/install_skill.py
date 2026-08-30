#!/usr/bin/env python3
"""Install one catalog skill by creating a non-destructive symlink."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import re
import sys


REPOSITORY_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = REPOSITORY_ROOT / "catalog.json"

# Only distributions supported by the former selective installer have a known
# legacy location.  Keeping this map explicit prevents a dangling symlink from
# an unrelated checkout or a different skill from being treated as migratable.
LEGACY_RELATIVE_SOURCES = {
    ("autoresearch-anything", "claude-code"): "skills/agent-architects/upstream/autoresearch-anything",
    ("blotato-posting", "claude-code"): "skills/agent-architects/upstream/blotato-posting",
    ("dream", "claude-code"): "skills/agent-architects/upstream/dream-skill",
    ("gws-meta-workflows", "claude-code"): "skills/agent-architects/upstream/gws-meta-workflows",
    ("multi-openclaw-agents", "openclaw"): "skills/agent-architects/upstream/multi-openclaw-agents",
    ("multimodal-rag", "claude-code"): "skills/agent-architects/upstream/multimodal-rag",
    ("one-big-feature", "claude-code"): "skills/agent-architects/upstream/one-big-feature",
    ("one-big-feature", "codex"): "skills/agent-architects/codex/one-big-feature",
    ("programmatic-mcp", "claude-code"): "skills/agent-architects/upstream/programmatic-mcp-skill",
    ("reminder-processor", "claude-desktop-cowork"): "skills/agent-architects/upstream/reminder-processor-skill/reminder-processor",
    ("skill-optimizer", "claude-code"): "skills/agent-architects/upstream/skill-optimizer",
    ("social-media-insights", "claude-code"): "skills/agent-architects/upstream/social-media-insights",
}


class InstallError(RuntimeError):
    """Raised when a requested installation is invalid or unsafe."""


def load_catalog() -> dict:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))


def catalog_item(skill_id: str) -> dict:
    matches = [item for item in load_catalog()["skills"] if item["id"] == skill_id]
    if not matches:
        raise InstallError(f"Skill necunoscut: {skill_id}")
    if len(matches) != 1:
        raise InstallError(f"ID duplicat în catalog: {skill_id}")
    return matches[0]


def source_for(skill_id: str, platform: str) -> Path:
    item = catalog_item(skill_id)
    relative = item.get("platforms", {}).get(platform)
    if relative is None:
        supported = ", ".join(sorted(item.get("platforms", {}))) or "niciuna"
        raise InstallError(
            f"Platformă neacceptată pentru {skill_id}: {platform}. "
            f"Disponibile: {supported}"
        )

    source = (REPOSITORY_ROOT / relative).resolve()
    try:
        source.relative_to(REPOSITORY_ROOT.resolve())
    except ValueError as error:
        raise InstallError(f"Calea din catalog iese din repository: {relative}") from error

    if not source.is_dir() or not (source / "SKILL.md").is_file():
        raise InstallError(f"Distribuție incompletă: {relative}")
    return source


def install_name_for(skill_id: str, platform: str) -> str:
    item = catalog_item(skill_id)
    return validate_install_name(
        item.get("install_names", {}).get(platform, skill_id)
    )


def validate_install_name(value: str) -> str:
    if not re.fullmatch(r"[a-z0-9][a-z0-9._-]*", value):
        raise InstallError(f"Nume de instalare nesigur în catalog: {value!r}")
    return value


def platform_root(platform: str, environment: dict[str, str] | None = None) -> Path:
    env = os.environ if environment is None else environment
    user_home = Path(env.get("HOME", str(Path.home())))

    if platform == "codex":
        return Path(env.get("CODEX_HOME", str(user_home / ".codex"))) / "skills"
    if platform in {"claude-code", "claude-desktop-cowork"}:
        return Path(env.get("CLAUDE_HOME", str(user_home / ".claude"))) / "skills"
    if platform == "openclaw":
        return Path(env.get("OPENCLAW_HOME", str(user_home / ".openclaw"))) / "skills"
    raise InstallError(f"Platformă necunoscută: {platform}")


def resolved_link_target(destination: Path) -> Path:
    raw_target = Path(os.readlink(destination))
    if not raw_target.is_absolute():
        raw_target = destination.parent / raw_target
    return raw_target.resolve(strict=False)


def legacy_source_for(skill_id: str, platform: str) -> Path | None:
    relative = LEGACY_RELATIVE_SOURCES.get((skill_id, platform))
    if relative is None:
        return None
    return (REPOSITORY_ROOT / relative).resolve(strict=False)


def is_expected_legacy_link(destination: Path, legacy_source: Path | None) -> bool:
    if legacy_source is None or not destination.is_symlink() or destination.exists():
        return False
    return resolved_link_target(destination) == legacy_source.resolve(strict=False)


def ensure_link(
    destination: Path,
    source: Path,
    dry_run: bool,
    legacy_source: Path | None = None,
) -> str:
    if destination.is_symlink():
        if resolved_link_target(destination) == source.resolve():
            return f"Deja instalat: {destination}"
        if is_expected_legacy_link(destination, legacy_source):
            if dry_run:
                return (
                    f"[dry-run] înlocuire link legacy {destination}\n"
                    f"[dry-run] ln -s {source} {destination}"
                )
            destination.unlink()
        else:
            target = os.readlink(destination)
            raise InstallError(
                f"Refuz să înlocuiesc linkul existent: {destination} -> {target}"
            )
    elif destination.exists():
        raise InstallError(f"Refuz să înlocuiesc calea existentă: {destination}")

    if dry_run:
        return (
            f"[dry-run] mkdir -p {destination.parent}\n"
            f"[dry-run] ln -s {source} {destination}"
        )

    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.symlink_to(source, target_is_directory=True)
    return f"Instalat: {destination} -> {source}"


def list_skills() -> str:
    grouped: dict[str, list[str]] = {}
    for item in load_catalog()["skills"]:
        for platform in item.get("platforms", {}):
            grouped.setdefault(platform, []).append(item["id"])

    lines: list[str] = []
    for platform in sorted(grouped):
        lines.append(f"{platform}:")
        lines.extend(f"  {skill_id}" for skill_id in sorted(grouped[platform]))
        lines.append("")
    return "\n".join(lines).rstrip()


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Instalează un skill individual din catalog prin symlink sigur."
    )
    parser.add_argument("--list", action="store_true", help="afișează skill-urile")
    parser.add_argument("--skill", help="ID-ul skill-ului din catalog")
    parser.add_argument("--platform", help="platforma distribuției")
    parser.add_argument("--dry-run", action="store_true", help="nu scrie pe disc")
    parser.add_argument(
        "--migrate-legacy",
        action="store_true",
        help="permite înlocuirea linkului vechi exact pentru skill-ul selectat",
    )
    args = parser.parse_args(argv)

    if not args.list and (not args.skill or not args.platform):
        parser.error("--skill și --platform sunt obligatorii fără --list")
    return args


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        if args.list:
            print(list_skills())
            return 0

        source = source_for(args.skill, args.platform)
        destination = platform_root(args.platform) / install_name_for(
            args.skill, args.platform
        )
        legacy_source = (
            legacy_source_for(args.skill, args.platform)
            if args.migrate_legacy
            else None
        )
        print(ensure_link(destination, source, args.dry_run, legacy_source))
        return 0
    except InstallError as error:
        print(str(error), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
