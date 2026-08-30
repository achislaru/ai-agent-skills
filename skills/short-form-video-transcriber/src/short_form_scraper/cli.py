"""Command-line interface for local video transcription."""

import argparse
import sys
from pathlib import Path
from typing import Sequence

from .config import Settings
from .pipeline.runner import PipelineRunner


def positive_int(value: str) -> int:
    """Parse a finite positive batch limit."""
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc

    if parsed < 1:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return parsed


def _add_common_arguments(parser: argparse.ArgumentParser) -> None:
    parser.add_argument(
        "--output",
        type=Path,
        required=True,
        help="Explicit output directory; processing state is stored in OUTPUT/.state",
    )
    parser.add_argument(
        "--whisper-model",
        choices=["tiny", "base", "small", "medium", "large"],
        help="Local Whisper model size (default: base or WHISPER_MODEL)",
    )
    parser.add_argument(
        "--anthropic-summary",
        action="store_true",
        help=(
            "Opt in to sending transcripts to Anthropic for summaries; requires "
            "the optional api dependency and ANTHROPIC_API_KEY"
        ),
    )
    parser.add_argument(
        "--reset",
        action="store_true",
        help="Delete saved processing state under OUTPUT/.state before this run",
    )
    parser.add_argument(
        "--no-skip",
        action="store_true",
        help="Process videos even when their IDs are already in saved state",
    )


def build_parser() -> argparse.ArgumentParser:
    """Build the public CLI parser."""
    parser = argparse.ArgumentParser(
        description=(
            "Download authorized TikTok videos and transcribe them locally with "
            "Whisper. Anthropic summarization is opt-in."
        ),
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  scrape-videos single "https://www.tiktok.com/@user/video/123" --output "/absolute/path/to/output"

  scrape-videos profile "https://www.tiktok.com/@user" --limit 5 --output "/absolute/path/to/output"

  scrape-videos single "https://www.tiktok.com/@user/video/123" --output "/absolute/path/to/output" --anthropic-summary
        """,
    )

    subparsers = parser.add_subparsers(dest="workflow", required=True)

    single = subparsers.add_parser(
        "single", help="Process one explicit TikTok video URL"
    )
    single.add_argument("video_url", help="Authorized TikTok video URL")
    _add_common_arguments(single)

    profile = subparsers.add_parser(
        "profile", help="Process a finite batch from one TikTok profile"
    )
    profile.add_argument("profile_url", help="Authorized TikTok profile URL")
    profile.add_argument(
        "--limit",
        type=positive_int,
        required=True,
        help="Maximum number of videos to process (positive integer)",
    )
    _add_common_arguments(profile)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Run the CLI and return a process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    output_dir = args.output.expanduser().resolve()
    settings_kwargs = {
        "output_dir": output_dir,
        "state_dir": output_dir / ".state",
        "skip_existing": not args.no_skip,
        "summarize_with_anthropic": args.anthropic_summary,
    }
    if args.whisper_model:
        settings_kwargs["whisper_model"] = args.whisper_model

    try:
        settings = Settings(**settings_kwargs)
    except Exception as exc:
        print(f"Error loading settings: {exc}", file=sys.stderr)
        return 2

    if args.anthropic_summary and not settings.anthropic_api_key:
        parser.error(
            "--anthropic-summary requires ANTHROPIC_API_KEY in the environment"
        )

    source_url = args.video_url if args.workflow == "single" else args.profile_url
    runner = PipelineRunner(source_url, settings)

    if args.anthropic_summary:
        try:
            runner.summarizer
        except (RuntimeError, ValueError) as exc:
            print(f"Anthropic summarization is unavailable: {exc}", file=sys.stderr)
            return 2

    if args.reset:
        runner.reset_state()

    try:
        if args.workflow == "single":
            results = runner.run(single_video_url=args.video_url)
        else:
            results = runner.run(limit=args.limit)
    except Exception as exc:
        print(f"Processing failed before a video completed: {exc}", file=sys.stderr)
        return 1

    success = sum(1 for result in results if result.status.value == "complete")
    failed = sum(1 for result in results if result.status.value == "failed")

    print(f"\nOutput root: {output_dir}")
    print(
        "Transcript transmission: sent to Anthropic for summarization"
        if args.anthropic_summary
        else "Transcript transmission: none; transcription-only mode"
    )
    print(f"Complete: {success} processed, {failed} failed")

    if failed:
        print("Failed videos:")
        for result in results:
            if result.status.value == "failed":
                print(f"  - {result.metadata.url}: {result.error}")

    if not results:
        print("No new videos to process (all selected videos were already done).")

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
