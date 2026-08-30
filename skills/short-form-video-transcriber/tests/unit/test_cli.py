"""Tests for the bounded public CLI contract."""

from unittest.mock import MagicMock, patch

import pytest

from short_form_scraper.cli import build_parser, main


def test_single_requires_explicit_output(tmp_path):
    parser = build_parser()

    args = parser.parse_args(
        [
            "single",
            "https://www.tiktok.com/@user/video/123",
            "--output",
            str(tmp_path / "output"),
        ]
    )

    assert args.workflow == "single"
    assert args.anthropic_summary is False


@pytest.mark.parametrize("limit", ["0", "-1", "not-a-number"])
def test_profile_rejects_non_positive_or_invalid_limits(tmp_path, limit):
    parser = build_parser()

    with pytest.raises(SystemExit):
        parser.parse_args(
            [
                "profile",
                "https://www.tiktok.com/@user",
                "--limit",
                limit,
                "--output",
                str(tmp_path / "output"),
            ]
        )


def test_profile_requires_limit_and_output():
    parser = build_parser()

    with pytest.raises(SystemExit):
        parser.parse_args(["profile", "https://www.tiktok.com/@user"])


@patch("short_form_scraper.cli.PipelineRunner")
def test_main_defaults_to_transcription_only(
    mock_runner_class, tmp_path, monkeypatch
):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    mock_runner = MagicMock()
    mock_runner.run.return_value = []
    mock_runner_class.return_value = mock_runner
    output_dir = tmp_path / "chosen output"

    exit_code = main(
        [
            "single",
            "https://www.tiktok.com/@user/video/123",
            "--output",
            str(output_dir),
        ]
    )

    assert exit_code == 0
    settings = mock_runner_class.call_args.args[1]
    assert settings.summarize_with_anthropic is False
    assert settings.anthropic_api_key is None
    assert settings.output_dir == output_dir.resolve()
    assert settings.state_dir == output_dir.resolve() / ".state"


def test_anthropic_summary_requires_key(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)

    with pytest.raises(SystemExit) as exc_info:
        main(
            [
                "single",
                "https://www.tiktok.com/@user/video/123",
                "--output",
                str(tmp_path / "output"),
                "--anthropic-summary",
            ]
        )

    assert exc_info.value.code == 2


def test_settings_do_not_read_api_key_from_workspace_dotenv(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv("ANTHROPIC_API_KEY", raising=False)
    (tmp_path / ".env").write_text("ANTHROPIC_API_KEY=untrusted-workspace-key\n")

    from short_form_scraper.config import Settings

    assert Settings().anthropic_api_key is None
