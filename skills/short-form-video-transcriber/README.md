# Short-Form Video Transcriber

Version 1.0.0 is a standalone TikTok transcription skill with one command-line
entrypoint: `scrape-videos`. It downloads authorized videos with `yt-dlp`,
extracts audio with ffmpeg, and transcribes locally with Whisper.

Anthropic summarization is optional. It is disabled by default, so ordinary
transcription requires neither the Anthropic SDK nor an API key.

## Requirements

- Python 3.10 or newer;
- ffmpeg on `PATH`;
- network access to the user-authorized TikTok URLs;
- disk space for audio, transcripts, state, and the selected Whisper model.

## Install from the skill directory

Resolve `TRANSCRIBER_SKILL_ROOT` to the absolute directory containing this
README and `pyproject.toml`. Put the virtual environment in a user-selected
workspace rather than inside the installed skill:

```bash
TRANSCRIBER_SKILL_ROOT="/absolute/path/to/short-form-video-transcriber"
TRANSCRIBER_RUNTIME_ROOT="/absolute/path/to/workspace/.short-form-video-transcriber"

python3 -m venv "$TRANSCRIBER_RUNTIME_ROOT/venv"
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pip install "$TRANSCRIBER_SKILL_ROOT"
```

Package installation and the first Whisper model download may use the network;
review and approve those actions first.

## Transcription-only commands

Process one explicit video URL:

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/scrape-videos" single \
  "https://www.tiktok.com/@username/video/123456789" \
  --output "/absolute/path/to/output" \
  --whisper-model base
```

Process at most five videos from one profile:

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/scrape-videos" profile \
  "https://www.tiktok.com/@username" \
  --limit 5 \
  --output "/absolute/path/to/output" \
  --whisper-model base
```

`profile` always requires a finite positive `--limit`. `--output` is required
for both workflows.

## Optional Anthropic summaries

Only after the user opts in to sending transcript text to Anthropic, install
the extra and provide the key through the environment:

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pip install "$TRANSCRIBER_SKILL_ROOT[api]"
export ANTHROPIC_API_KEY="your_key"
```

Then add `--anthropic-summary` to either command. Do not put the key in a
command argument.

## Outputs

In default transcription-only mode:

```text
OUTPUT_DIR/
  transcripts/
    transcript_<video-id>.txt
    audio_<video-id>.mp3
  .state/
    processed.json
    progress.json
```

With `--anthropic-summary`, each transcript, audio file, and summary is placed
under the returned topic directory, and `OUTPUT_DIR/INDEX.md` links the summary
files. The CLI prints the absolute paths it created and states whether any
transcript was transmitted.

## Tests

Install the development extra only when needed, then run the tests by absolute
skill-root path:

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pip install "$TRANSCRIBER_SKILL_ROOT[dev]"
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pytest \
  "$TRANSCRIBER_SKILL_ROOT/tests/unit" -q
```
