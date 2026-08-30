# Explicit Video URLs

Use this workflow for one or more TikTok video URLs supplied by the user.

## Confirm scope

Before downloading, confirm:

- every exact video URL;
- that the user is authorized to download it;
- an absolute output directory outside the installed skill;
- the Whisper model;
- whether processing is transcription-only, which is the default.

If the user requests Anthropic summaries, disclose that transcript text will
leave the local machine and obtain explicit opt-in before adding the flag.

## Run the public CLI

Use the `scrape-videos` executable from the runtime environment created during
setup. Quote the URL and output path:

```bash
"/absolute/path/to/runtime/venv/bin/scrape-videos" single \
  "https://www.tiktok.com/@username/video/123456789" \
  --output "/absolute/path/to/output" \
  --whisper-model base
```

For multiple URLs, run this command once per URL. Do not construct inline
Python, use `eval`, or splice URL text into executable source. Continue after
an individual failure only when the user requested the multi-URL batch.

After disclosed opt-in and optional dependency setup, API summarization uses
the same command with one additional flag:

```bash
"/absolute/path/to/runtime/venv/bin/scrape-videos" single \
  "https://www.tiktok.com/@username/video/123456789" \
  --output "/absolute/path/to/output" \
  --whisper-model base \
  --anthropic-summary
```

## Expected outputs

In transcription-only mode, the CLI creates:

```text
/absolute/path/to/output/
  transcripts/
    transcript_<video-id>.txt
    audio_<video-id>.<audio-extension>
  .state/
    processed.json
    progress.json
```

With Anthropic summaries, the transcript, audio, and summary are stored under
the returned topic directory and `INDEX.md` is updated at the output root.

Verify each printed file exists and is readable. Report the source URL, exact
paths, model, any failure, and whether the transcript was sent to Anthropic.
