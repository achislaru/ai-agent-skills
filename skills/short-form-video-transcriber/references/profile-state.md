# Processing State

The CLI stores idempotency state under the explicitly selected output root:

```text
OUTPUT_DIR/.state/
  processed.json
  progress.json
```

`processed.json` contains completed video IDs. `progress.json` records the most
recent phase and processed IDs. This is processing state, not an account or
saved-profile manager; every CLI invocation still requires an explicit video
or profile URL.

## Inspect state safely

Resolve the exact output directory first, then use read-only commands:

```bash
ls -la "/absolute/path/to/output/.state"
sed -n '1,200p' "/absolute/path/to/output/.state/processed.json"
sed -n '1,200p' "/absolute/path/to/output/.state/progress.json"
```

Do not read state from an assumed current directory.

## Rerun behavior

- Default: completed video IDs are skipped.
- `--no-skip`: process selected videos again but preserve the existing state
  files.
- `--reset`: delete `processed.json` and `progress.json` under the selected
  `OUTPUT_DIR/.state/` before running.

Reset is destructive. Resolve the exact state directory, show it to the user,
and obtain action-time confirmation before running a command such as:

```bash
"/absolute/path/to/runtime/venv/bin/scrape-videos" profile \
  "https://www.tiktok.com/@username" \
  --limit 5 \
  --output "/absolute/path/to/output" \
  --reset
```

Do not manually edit JSON with interpolated inline Python. If state is corrupt,
prefer the bounded `--reset` behavior after confirmation. Report what was reset
and whether prior transcript and audio files were preserved; `--reset` removes
state files, not organized outputs.
