---
name: blotato-posting
description: "Post content to multiple social platforms via the Blotato API. Supports TikTok, Instagram Reels/Carousels, YouTube, X (Twitter) posts and threads, Threads, and LinkedIn."
---

# Blotato Posting Skill

Use this skill when you need to post content to social media platforms via the Blotato API.

## Mandatory Safety Gate

- Draft and validate the exact media, caption, accounts, and platforms before sending anything.
- Obtain action-time confirmation immediately before creating a post unless the current user request already names the exact content and destinations.
- Never print, log, commit, or place `BLOTATO_API_KEY` in command arguments visible to other users.
- A successful upload is not proof of publication; capture returned IDs and report partial failures per platform.

## Setup

1. Get a Blotato API key from your Blotato account dashboard.
2. Set the environment variable: `export BLOTATO_API_KEY="your_key_here"`
3. In your Blotato dashboard, connect the platforms you want to post to.

## Python Library Usage

```python
from post import post_to_platform

# LinkedIn
result = post_to_platform("linkedin", {
    "text": "Your post text here."
})

# X single post
result = post_to_platform("x", {
    "text": "Your tweet here."
})

# X thread
result = post_to_platform("x", {
    "type": "thread",
    "tweets": ["Thread opener", "Tweet 2", "Tweet 3"]
})

# TikTok
result = post_to_platform("tiktok", {
    "caption": "Caption with hashtags #ai",
    "script": "Spoken script for the video"
})

# Instagram Reel
result = post_to_platform("instagram", {
    "type": "reel",
    "caption": "Caption here"
})

# Instagram Carousel
result = post_to_platform("instagram", {
    "type": "carousel",
    "caption": "Caption here",
    "slides": ["Slide 1 text", "Slide 2 text", "Slide 3 text"]
})

# YouTube
result = post_to_platform("youtube", {
    "title": "Video Title Here",
    "description": "Full description text",
    "pinned_comment": "Optional pinned comment"
})

# Threads
result = post_to_platform("threads", {
    "text": "Your Threads post here."
})

# Check result
if result["status"] == "posted":
    print(f"Posted! ID: {result['post_id']}")
else:
    print(f"Failed: {result['error']}")
```

## CLI Usage

```bash
# LinkedIn
python3 post.py --platform linkedin --content '{"text": "Your post here."}'

# X thread
python3 post.py --platform x --content '{"type": "thread", "tweets": ["Tweet 1", "Tweet 2"]}'

# Dry run (prints payload, does not post)
python3 post.py --platform linkedin --content '{"text": "test"}' --dry-run
```

## Per-Platform Content Fields

See `platforms.md` for the full field reference. Quick summary:

| Platform | Required Fields |
|----------|----------------|
| tiktok | caption, script |
| instagram (reel) | caption |
| instagram (carousel) | caption, slides (list) |
| youtube | title, description |
| x (post) | text |
| x (thread) | tweets (list) |
| threads | text |
| linkedin | text |

## Response Format

Every call returns:

```json
{
  "platform": "linkedin",
  "status": "posted",
  "post_id": "abc123",
  "blotato_response": { ... }
}
```

`status` is one of: `"posted"` | `"failed"` | `"dry_run"`

On failure, `error` key is present with the reason.

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| `HTTP 401` | Bad API key | Check BLOTATO_API_KEY value |
| `HTTP 403` | Platform not connected | Connect platform in Blotato dashboard |
| `HTTP 400` | Invalid payload | Check required fields in platforms.md |
| `HTTP 429` | Rate limited | Wait and retry |
| `HTTP 5xx` | Blotato server error | Retry after a delay |
| `BLOTATO_API_KEY not set` | Missing env var | Set the env var |

## Files

| File | Purpose |
|------|---------|
| `post.py` | Core Blotato API library + CLI |
| `platforms.md` | Per-platform field reference and examples |
| `README.md` | Setup guide and quick-start examples |
