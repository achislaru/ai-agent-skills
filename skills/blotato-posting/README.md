# Blotato Video Posting

This standalone skill posts one local MP4 video to one or more social accounts
through the Blotato API. The bundled implementation supports Instagram Reels,
YouTube videos/Shorts, X/Twitter video posts, TikTok videos, and Threads video
posts.

It does **not** implement text-only posts, X threads, carousels, LinkedIn,
scheduling, or account management.

## Requirements

- Python 3.8 or newer; `post.py` uses only the standard library.
- A Blotato API key.
- A connected Blotato account ID for every selected platform.
- A local MP4 video that you are authorized to publish.

Set credentials in the environment:

```bash
export BLOTATO_API_KEY="your_blotato_api_key"
export BLOTATO_ACCOUNT_ID_INSTAGRAM="12345"
export BLOTATO_ACCOUNT_ID_YOUTUBE="12346"
export BLOTATO_ACCOUNT_ID_TWITTER="12347"
export BLOTATO_ACCOUNT_ID_TIKTOK="12348"
export BLOTATO_ACCOUNT_ID_THREADS="12349"
```

Set only the account IDs for the platforms you intend to use. Avoid passing an
API key on the command line, where it can be exposed in process listings or
logs.

## Command line

Run a dry run before any real post:

```bash
python3 "/absolute/path/to/blotato-posting/post.py" \
  --video "/absolute/path/to/video.mp4" \
  --platforms instagram youtube twitter \
  --caption "Approved caption" \
  --youtube-title "Approved YouTube title" \
  --youtube-description "Approved YouTube description" \
  --dry-run
```

The dry run prints the per-platform JSON payloads without uploading or posting.
After reviewing those payloads and confirming the destinations, remove
`--dry-run` to submit them.

Required arguments are:

- `--video`: path to one local MP4 file;
- `--platforms`: one or more of `instagram`, `youtube`, `twitter`, `tiktok`,
  or `threads`;
- `--caption`: shared post text.

Optional YouTube arguments are `--youtube-title` and
`--youtube-description`. Without them, the title is the first 60 caption
characters and the description is the full caption. `--account-ids` accepts a
JSON object for an intentional per-run account override; environment variables
are preferred.

## Python API

`post.py` exposes one posting function:

```python
from post import post_video

results = post_video(
    video_path="/absolute/path/to/video.mp4",
    platforms=["instagram", "youtube", "twitter"],
    caption="Approved caption",
    youtube_title="Approved YouTube title",
    youtube_description="Approved YouTube description",
    dry_run=True,
)
```

The video is uploaded once on a real run and reused for all selected platform
submissions. Results are keyed by platform:

```json
{
  "instagram": {
    "status": "posted",
    "submission_id": "abc123",
    "error": null
  },
  "twitter": {
    "status": "failed",
    "submission_id": null,
    "error": "HTTP 401: Unauthorized"
  }
}
```

Possible statuses are `posted`, `failed`, and `dry_run`. A submission ID means
Blotato accepted the request; verify public visibility separately when that
matters.

## Files

- `SKILL.md` contains agent operating instructions and posting guardrails.
- `post.py` is the video-posting library and CLI.
