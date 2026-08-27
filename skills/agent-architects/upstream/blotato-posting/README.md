# Blotato Posting Skill

A Python skill for posting videos to multiple social platforms via the [Blotato](https://blotato.com) API. Upload once, post everywhere. Built for AI agents.

Supports: Instagram Reels, YouTube Shorts, X/Twitter, TikTok, Threads.

## How it works

1. Uploads your video to Blotato's storage via presigned URL
2. Posts to each platform using the correct per-platform payload format
3. Returns a result dict with submission IDs and error details per platform

## Requirements

- Python 3.8+ (no external dependencies — stdlib only)
- A Blotato account with API access: [blotato.com](https://blotato.com)
- Your Blotato account IDs (find them in your Blotato dashboard under each connected account)

## Setup

Set your API key and account IDs as environment variables:

```bash
export BLOTATO_API_KEY="your_blotato_api_key"

# Set only the platforms you're using
export BLOTATO_ACCOUNT_ID_INSTAGRAM="12345"
export BLOTATO_ACCOUNT_ID_YOUTUBE="12346"
export BLOTATO_ACCOUNT_ID_TWITTER="12347"
export BLOTATO_ACCOUNT_ID_TIKTOK="12348"
export BLOTATO_ACCOUNT_ID_THREADS="12349"
```

Find your account IDs by going to Blotato → Settings → Connected Accounts.

## Quick Start

### Python

```python
from post import post_video

results = post_video(
    video_path="video.mp4",
    platforms=["instagram", "youtube", "twitter"],
    caption="Your caption here #ai #agents #claudecode",
    youtube_title="Your YouTube video title",           # max 60 chars
    youtube_description="Full description for YouTube." # optional
)

print(results)
# {
#   "instagram": {"status": "posted", "submission_id": "abc123", "error": null},
#   "youtube":   {"status": "posted", "submission_id": "def456", "error": null},
#   "twitter":   {"status": "posted", "submission_id": "ghi789", "error": null}
# }
```

### Command Line

```bash
# Post to Instagram, YouTube, and X
python3 post.py \
  --video video.mp4 \
  --platforms instagram youtube twitter \
  --caption "Your caption #ai #agents" \
  --youtube-title "Your YouTube title"

# Dry run — prints payloads without uploading or posting
python3 post.py \
  --video video.mp4 \
  --platforms instagram twitter \
  --caption "Test caption" \
  --dry-run

# Override account IDs inline (useful for testing)
python3 post.py \
  --video video.mp4 \
  --platforms instagram \
  --caption "Caption" \
  --account-ids '{"instagram": "38828"}'
```

## Response Format

```json
{
  "instagram": {"status": "posted",  "submission_id": "abc123", "error": null},
  "youtube":   {"status": "posted",  "submission_id": "def456", "error": null},
  "twitter":   {"status": "failed",  "submission_id": null,     "error": "HTTP 401: Unauthorized"}
}
```

Status values: `posted` | `failed` | `dry_run`

## Platform Notes

| Platform | API name | Notes |
|----------|----------|-------|
| Instagram | `instagram` | Posts as Reel, shared to feed |
| YouTube | `youtube` | Posts as Short if under 60s |
| X / Twitter | `twitter` | Use `twitter` not `x` in the API |
| TikTok | `tiktok` | Public, comments/duet/stitch enabled by default |
| Threads | `threads` | Requires Threads account connected in Blotato |

## Adding to an Agent

Drop `post.py` into your agent's skill directory and call it from your posting workflow:

```python
import subprocess, json, os

result = subprocess.run(
    ["python3", "post.py",
     "--video", video_path,
     "--platforms", "instagram", "youtube", "twitter",
     "--caption", caption,
     "--youtube-title", youtube_title],
    capture_output=True, text=True,
    env={**os.environ, "BLOTATO_API_KEY": api_key}
)
results = json.loads(result.stdout)
```

## Files

| File | Purpose |
|------|---------|
| `post.py` | Core posting library + CLI |
| `platforms.md` | Per-platform field reference |
| `SKILL.md` | Agent-readable skill instructions |

## License

MIT
