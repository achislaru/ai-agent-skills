# Finite Profile Batch

Use this workflow for an authorized, public TikTok profile and a bounded number
of its videos. The implementation does not support an unbounded profile run.

## Confirm the batch

Before downloading, confirm:

- the exact quoted profile URL;
- a finite positive maximum number of videos;
- an absolute output directory outside the installed skill;
- the Whisper model;
- transcription-only mode, unless the user explicitly opts in to Anthropic
  summarization.

If the user says "all", ask for a numeric cap. Do not silently choose a limit
or omit `--limit`.

## Run the public CLI

```bash
"/absolute/path/to/runtime/venv/bin/scrape-videos" profile \
  "https://www.tiktok.com/@username" \
  --limit 5 \
  --output "/absolute/path/to/output" \
  --whisper-model base
```

The parser rejects zero, negative, missing, or non-integer limits. Pass the URL
and output path as quoted arguments; never interpolate either into inline
Python, `eval`, command substitution, or generated shell source.

After the optional dependency is installed and the user accepts transcript
transmission, add `--anthropic-summary`. Without that flag, the command neither
requires an Anthropic key nor sends transcript text to Anthropic.

## Progress and reruns

The pipeline saves each completed video ID under `OUTPUT_DIR/.state/`. A rerun
with the same output directory skips those IDs by default. Read
[profile-state.md](profile-state.md) before using `--no-skip` or `--reset`.

One failed video does not erase completed outputs. At the end, verify and report
the requested cap, discovered count, completed URLs, failed URLs with errors,
all output paths, the model, and whether any transcript was transmitted.
