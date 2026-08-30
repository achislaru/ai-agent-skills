---
name: blotato-posting
description: Post one local MP4 video to one or more connected Instagram, YouTube, X/Twitter, TikTok, or Threads accounts through Blotato. Use for an explicitly approved multi-platform video post; not for text posts, threads, carousels, LinkedIn, scheduling, or account management.
---

# Blotato Video Posting

Use the bundled `post.py` entrypoint. It uploads one local video once, then
submits a video post to each requested platform.

## Before posting

1. Resolve the skill directory from the loaded `SKILL.md`; do not assume the
   user's current directory contains `post.py`.
2. Confirm the exact absolute MP4 path, caption, platforms, and connected
   account IDs. For YouTube, also confirm the title and description when they
   should differ from the shared caption.
3. Require `BLOTATO_API_KEY` and each selected platform's
   `BLOTATO_ACCOUNT_ID_*` value in the environment. Never put the API key in a
   command argument, output, log, or committed file.
4. Run `--dry-run` first and inspect every generated payload. A dry run does
   not upload or publish.
5. Immediately before the real command, obtain confirmation for the exact
   payloads and destinations unless the current user request already provides
   that action-time authorization.

## CLI

From any directory, invoke the absolute path to the bundled script:

```bash
python3 "/absolute/path/to/blotato-posting/post.py" \
  --video "/absolute/path/to/video.mp4" \
  --platforms instagram youtube twitter \
  --caption "Approved caption" \
  --youtube-title "Approved YouTube title" \
  --youtube-description "Approved YouTube description" \
  --dry-run
```

After inspecting the JSON and receiving posting authorization, repeat the same
command without `--dry-run`.

Valid platform identifiers are `instagram`, `youtube`, `twitter`, `tiktok`,
and `threads`. Use `twitter`, not `x`. The CLI is video-only and requires
`--video`, `--platforms`, and `--caption`. YouTube title defaults to the first
60 caption characters, and its description defaults to the caption.

Prefer environment-based account IDs. The script also accepts `--account-ids`
as a JSON object for an intentional per-run override. The CLI accepts the API
key only through `BLOTATO_API_KEY`; it never accepts a secret-bearing argument.

## Python API

For code that already imports the bundled module, the only public posting
function is `post_video`:

```python
from post import post_video

results = post_video(
    video_path="/absolute/path/to/video.mp4",
    platforms=["instagram", "youtube"],
    caption="Approved caption",
    youtube_title="Approved YouTube title",
    dry_run=True,
)
```

It returns a dictionary keyed by platform. Each result has `status`
(`posted`, `failed`, or `dry_run`), `submission_id`, and `error`; dry-run
results also include `payload`.

## Completion

Report each platform separately. Preserve every returned submission ID, call
out partial failures, and do not describe an upload or submission ID as proof
that a post is publicly visible.
