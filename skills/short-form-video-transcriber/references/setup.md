# Setup

Use this workflow only for environment checks or installation. Dependency
installation and first-time Whisper model downloads can use the network and
must be approved by the user.

## Resolve roots first

The package root is the absolute directory containing the loaded `SKILL.md`
and `pyproject.toml`. Do not infer it from the current working directory.

Choose a separate, writable runtime directory in the user's workspace:

```bash
TRANSCRIBER_SKILL_ROOT="/absolute/path/to/installed/short-form-video-transcriber"
TRANSCRIBER_RUNTIME_ROOT="/absolute/path/to/user-workspace/.short-form-video-transcriber"
```

All runtime output and the virtual environment belong in the selected
workspace, not in `TRANSCRIBER_SKILL_ROOT`.

## Read-only preflight

```bash
python3 --version
command -v ffmpeg
```

Require Python 3.10 or newer. If ffmpeg is missing, explain the appropriate
platform package-manager command and obtain approval before installing it.

## Base installation

After approval:

```bash
python3 -m venv "$TRANSCRIBER_RUNTIME_ROOT/venv"
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pip install "$TRANSCRIBER_SKILL_ROOT"
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/scrape-videos" --help
```

The base install supports local transcription and does not install or import
the Anthropic SDK. `yt-dlp` is included as a Python dependency, and ffmpeg must
remain available on `PATH`.

Whisper downloads the selected model on first use. Before that first run, state
the approximate model choice and obtain approval for the download. Start with
`base` unless the user requests a different speed/accuracy tradeoff.

## Optional Anthropic installation

Only after the user explicitly requests API summarization and accepts that the
transcript will be sent to Anthropic:

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pip install "$TRANSCRIBER_SKILL_ROOT[api]"
# Load ANTHROPIC_API_KEY from the user's approved credential manager.
test -n "${ANTHROPIC_API_KEY:-}"
```

Do not print the key or pass it as a CLI argument. The normal transcription
workflow needs no `.env` file and no API key.

## Verification

Installing the development extra is optional and also requires approval:

```bash
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pip install "$TRANSCRIBER_SKILL_ROOT[dev]"
"$TRANSCRIBER_RUNTIME_ROOT/venv/bin/python" -m pytest \
  "$TRANSCRIBER_SKILL_ROOT/tests/unit" -q
```

Finish by reporting the resolved skill root, runtime executable, ffmpeg path,
and whether the optional Anthropic extra was installed.
