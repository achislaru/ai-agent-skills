# Short-Form Video Transcriber Project Guide

This project has one public executable, `scrape-videos`, with two bounded
workflows:

```text
scrape-videos single VIDEO_URL --output OUTPUT_DIR [options]
scrape-videos profile PROFILE_URL --limit POSITIVE_INTEGER --output OUTPUT_DIR [options]
```

There are no project slash-command workflows. Use only the documented
executable and subcommands.

## Runtime setup

Resolve the absolute project root from this file or `pyproject.toml`; do not
assume the caller opened Claude Code in that directory. Create the virtual
environment in the user's workspace and install from the resolved root:

```bash
TRANSCRIBER_SKILL_ROOT="/absolute/path/to/short-form-video-transcriber"
TRANSCRIBER_RUNTIME_ROOT="/absolute/path/to/workspace/.short-form-video-transcriber"

python3 -m venv "$TRANSCRIBER_RUNTIME_ROOT/venv"
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pip install "$TRANSCRIBER_SKILL_ROOT"
```

Dependency installation and a first-time Whisper model download require user
approval. ffmpeg must be on `PATH`.

## Safe CLI examples

Quote every URL and path. One video:

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/scrape-videos" single \
  "https://www.tiktok.com/@username/video/123456789" \
  --output "/absolute/path/to/output" \
  --whisper-model base
```

Finite profile batch:

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/scrape-videos" profile \
  "https://www.tiktok.com/@username" \
  --limit 5 \
  --output "/absolute/path/to/output" \
  --whisper-model base
```

Never accept an unbounded profile run. Do not place URLs inside inline Python,
`eval`, command substitution, or generated shell source.

## Summarization boundary

The default is local transcription only. It does not import the optional
Anthropic SDK, require `ANTHROPIC_API_KEY`, or send transcript content to an
external summarizer.

After explicit opt-in and disclosure, install the `api` extra, set
`ANTHROPIC_API_KEY` in the environment, and add `--anthropic-summary`. Never
expose the key as a command argument.

## Output and state

`--output` is mandatory. Transcription-only files are saved under
`OUTPUT_DIR/transcripts/`; optional summaries use topic directories. Processing
state is saved under `OUTPUT_DIR/.state/`. `--reset` removes that state, so use
it only after action-time confirmation. The CLI reports exact file paths,
failed URLs, and whether transcript text was transmitted.

## Testing

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pytest \
  "$TRANSCRIBER_SKILL_ROOT/tests/unit" -q
```
