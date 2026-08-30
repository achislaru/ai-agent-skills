"""Tests for transcription-first pipeline behavior."""

import sys
from unittest.mock import MagicMock, patch

import pytest

from short_form_scraper.config import Settings
from short_form_scraper.models import ProcessingStatus, VideoMetadata
from short_form_scraper.organizer.output import OutputOrganizer
from short_form_scraper.pipeline.runner import PipelineRunner


def test_profile_run_requires_finite_positive_limit(tmp_path):
    settings = Settings(
        output_dir=tmp_path / "output",
        state_dir=tmp_path / "state",
    )
    runner = PipelineRunner("https://www.tiktok.com/@user", settings)

    with pytest.raises(ValueError, match="finite positive limit"):
        runner.run()


def test_default_pipeline_does_not_import_or_call_anthropic(tmp_path):
    settings = Settings(
        anthropic_api_key=None,
        output_dir=tmp_path / "output",
        state_dir=tmp_path / "state",
        summarize_with_anthropic=False,
    )
    runner = PipelineRunner("https://www.tiktok.com/@user", settings)

    source_audio = tmp_path / "downloaded.mp3"
    source_audio.write_bytes(b"audio")
    runner._downloader = MagicMock()
    runner._downloader.download.return_value = source_audio
    runner._transcriber = MagicMock()
    runner._transcriber.transcribe.return_value = "Local transcript"
    runner._organizer = OutputOrganizer(settings.output_dir)

    metadata = VideoMetadata(
        id="123",
        url="https://www.tiktok.com/@user/video/123",
        title="Test video",
    )

    # If the default path imports this optional module, Python will fail here.
    with patch.dict(sys.modules, {"short_form_scraper.summarizer.claude": None}):
        result = runner._process_video(metadata, 0, 1, set())

    assert result.status is ProcessingStatus.COMPLETE
    assert result.transcript == "Local transcript"
    assert result.summary is None
    assert result.topic == "transcripts"
    assert result.output_paths["transcript"].is_file()
    assert result.output_paths["audio"].is_file()
    assert runner._summarizer is None
