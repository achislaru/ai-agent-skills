#!/usr/bin/env python3
"""
Blotato multi-platform video posting skill.

Uploads a local video file to Blotato and posts it to social platforms.
Supported platforms: instagram, youtube, twitter (X), tiktok, threads

Account IDs are set via environment variables — find yours in your Blotato dashboard.

Environment variables:
    BLOTATO_API_KEY                  required — your Blotato API key
    BLOTATO_ACCOUNT_ID_INSTAGRAM     account ID for Instagram
    BLOTATO_ACCOUNT_ID_YOUTUBE       account ID for YouTube
    BLOTATO_ACCOUNT_ID_TWITTER       account ID for X/Twitter
    BLOTATO_ACCOUNT_ID_TIKTOK        account ID for TikTok
    BLOTATO_ACCOUNT_ID_THREADS       account ID for Threads

Library usage:
    from post import post_video
    result = post_video(
        video_path="/path/to/video.mp4",
        platforms=["instagram", "youtube", "twitter"],
        caption="Your caption here #hashtag",
        youtube_title="Your YouTube title",  # required for YouTube
        youtube_description="Description...",
    )

CLI usage:
    python3 post.py --video /path/to/video.mp4 --platforms instagram youtube twitter \\
        --caption "Your caption" --youtube-title "Your title" --dry-run

Returns a dict (or JSON via CLI):
    {
      "instagram": {"status": "posted", "submission_id": "...", "error": null},
      "youtube":   {"status": "posted", "submission_id": "...", "error": null},
      "twitter":   {"status": "failed", "submission_id": null,  "error": "..."},
    }
"""

import argparse
import json
import os
import sys
import urllib.request
import urllib.error

BLOTATO_BASE_URL = "https://backend.blotato.com/v2"

VALID_PLATFORMS = {"instagram", "youtube", "twitter", "tiktok", "threads"}

ACCOUNT_ID_ENV = {
    "instagram": "BLOTATO_ACCOUNT_ID_INSTAGRAM",
    "youtube":   "BLOTATO_ACCOUNT_ID_YOUTUBE",
    "twitter":   "BLOTATO_ACCOUNT_ID_TWITTER",
    "tiktok":    "BLOTATO_ACCOUNT_ID_TIKTOK",
    "threads":   "BLOTATO_ACCOUNT_ID_THREADS",
}


# ---------------------------------------------------------------------------
# Step 1: Upload video to Blotato storage
# ---------------------------------------------------------------------------

def upload_video(video_path, api_key):
    """
    Upload a local video file to Blotato's storage via presigned URL.

    Returns (public_url, error_string).
    On success: (public_url, None)
    On failure: (None, error_string)
    """
    filename = os.path.basename(video_path)

    # Get presigned upload URL
    url = f"{BLOTATO_BASE_URL}/media/uploads"
    body = json.dumps({"filename": filename}).encode("utf-8")
    req = urllib.request.Request(
        url, data=body, method="POST",
        headers={"blotato-api-key": api_key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        return None, f"failed to get presigned URL: {e}"

    presigned_url = data.get("presignedUrl")
    public_url = data.get("publicUrl")
    if not presigned_url or not public_url:
        return None, f"unexpected response from /media/uploads: {data}"

    # Upload file via PUT
    file_size = os.path.getsize(video_path)
    with open(video_path, "rb") as f:
        upload_req = urllib.request.Request(
            presigned_url, data=f, method="PUT",
            headers={"Content-Type": "video/mp4", "Content-Length": str(file_size)},
        )
        try:
            with urllib.request.urlopen(upload_req, timeout=120) as resp:
                if resp.status not in (200, 204):
                    return None, f"upload returned HTTP {resp.status}"
        except urllib.error.HTTPError as e:
            return None, f"upload failed: HTTP {e.code}"
        except Exception as e:
            return None, f"upload failed: {e}"

    return public_url, None


# ---------------------------------------------------------------------------
# Step 2: Build per-platform post payload
# ---------------------------------------------------------------------------

def _build_payload(platform, account_id, public_url, caption,
                   youtube_title=None, youtube_description=None):
    """Build the Blotato POST /posts payload for a given platform."""

    if platform == "instagram":
        return {
            "post": {
                "accountId": account_id,
                "content": {
                    "mediaUrls": [public_url],
                    "text": caption,
                    "platform": "instagram",
                },
                "target": {
                    "targetType": "instagram",
                    "mediaType": "reel",
                    "shareToFeed": True,
                },
            }
        }

    if platform == "youtube":
        title = youtube_title or caption[:60]
        description = youtube_description or caption
        return {
            "post": {
                "accountId": account_id,
                "content": {
                    "mediaUrls": [public_url],
                    "text": description,
                    "platform": "youtube",
                },
                "target": {
                    "targetType": "youtube",
                    "title": title,
                    "privacyStatus": "public",
                    "shouldNotifySubscribers": True,
                    "containsSyntheticMedia": False,
                },
            }
        }

    if platform == "twitter":
        return {
            "post": {
                "accountId": account_id,
                "content": {
                    "mediaUrls": [public_url],
                    "text": caption,
                    "platform": "twitter",
                },
                "target": {"targetType": "twitter"},
            }
        }

    if platform == "tiktok":
        return {
            "post": {
                "accountId": account_id,
                "content": {
                    "mediaUrls": [public_url],
                    "text": caption,
                    "platform": "tiktok",
                },
                "target": {
                    "targetType": "tiktok",
                    "privacyLevel": "PUBLIC_TO_EVERYONE",
                    "disabledComments": False,
                    "disabledDuet": False,
                    "disabledStitch": False,
                    "isAiGenerated": False,
                },
            }
        }

    if platform == "threads":
        return {
            "post": {
                "accountId": account_id,
                "content": {
                    "mediaUrls": [public_url],
                    "text": caption,
                    "platform": "threads",
                },
                "target": {"targetType": "threads"},
            }
        }

    raise ValueError(f"unknown platform: {platform}")


# ---------------------------------------------------------------------------
# Step 3: Submit post to Blotato
# ---------------------------------------------------------------------------

def _submit_post(api_key, payload):
    """POST to Blotato /posts. Returns (submission_id, error_string)."""
    url = f"{BLOTATO_BASE_URL}/posts"
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url, data=body, method="POST",
        headers={"blotato-api-key": api_key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            submission_id = data.get("postSubmissionId") or data.get("id")
            return str(submission_id) if submission_id else None, None
    except urllib.error.HTTPError as e:
        raw = ""
        try:
            raw = e.read().decode("utf-8")
        except Exception:
            pass
        return None, f"HTTP {e.code}: {raw[:200]}"
    except Exception as e:
        return None, str(e)


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------

def post_video(video_path, platforms, caption,
               api_key=None, account_ids=None,
               youtube_title=None, youtube_description=None,
               dry_run=False):
    """
    Upload a video and post it to one or more platforms via Blotato.

    Args:
        video_path (str):        Path to a local .mp4 file.
        platforms (list[str]):   Platforms to post to. Valid: instagram, youtube, twitter, tiktok, threads.
        caption (str):           Caption / text for all platforms.
        api_key (str):           Blotato API key. Falls back to BLOTATO_API_KEY env var.
        account_ids (dict):      {platform: account_id}. Falls back to BLOTATO_ACCOUNT_ID_* env vars.
        youtube_title (str):     YouTube title (max 60 chars). Falls back to first 60 chars of caption.
        youtube_description(str):YouTube description. Falls back to caption.
        dry_run (bool):          If True, skips upload and API calls, prints payloads only.

    Returns:
        dict keyed by platform:
            {"status": "posted"|"failed"|"dry_run", "submission_id": str|None, "error": str|None}
    """
    resolved_key = api_key or os.environ.get("BLOTATO_API_KEY", "")
    if not resolved_key and not dry_run:
        return {p: {"status": "failed", "submission_id": None,
                    "error": "No API key. Set BLOTATO_API_KEY or pass api_key=."} for p in platforms}

    # Resolve account IDs
    resolved_ids = dict(account_ids or {})
    for p in platforms:
        if p not in resolved_ids:
            env_val = os.environ.get(ACCOUNT_ID_ENV.get(p, ""), "")
            if env_val:
                resolved_ids[p] = env_val

    results = {}

    # Upload video once (shared across all platforms)
    public_url = None
    if not dry_run:
        public_url, upload_err = upload_video(video_path, resolved_key)
        if upload_err:
            return {p: {"status": "failed", "submission_id": None,
                        "error": f"upload failed: {upload_err}"} for p in platforms}

    for platform in platforms:
        platform = platform.lower().strip()

        if platform not in VALID_PLATFORMS:
            results[platform] = {"status": "failed", "submission_id": None,
                                 "error": f"unknown platform '{platform}'"}
            continue

        account_id = resolved_ids.get(platform, "")
        if not account_id and not dry_run:
            results[platform] = {"status": "failed", "submission_id": None,
                                 "error": f"no account ID. Set {ACCOUNT_ID_ENV[platform]} env var."}
            continue

        try:
            payload = _build_payload(
                platform, account_id, public_url or "DRY_RUN_URL",
                caption, youtube_title, youtube_description,
            )
        except Exception as e:
            results[platform] = {"status": "failed", "submission_id": None, "error": str(e)}
            continue

        if dry_run:
            results[platform] = {"status": "dry_run", "submission_id": None,
                                 "error": None, "payload": payload}
            continue

        submission_id, err = _submit_post(resolved_key, payload)
        if err:
            results[platform] = {"status": "failed", "submission_id": None, "error": err}
        else:
            results[platform] = {"status": "posted", "submission_id": submission_id, "error": None}

    return results


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(
        description="Upload a video and post it to social platforms via Blotato.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Post to Instagram, YouTube, and X (requires account ID env vars)
  python3 post.py --video video.mp4 --platforms instagram youtube twitter \\
      --caption "Your caption #hashtag" \\
      --youtube-title "Your YouTube title"

  # Dry run — print payloads without posting
  python3 post.py --video video.mp4 --platforms instagram twitter \\
      --caption "Test caption" --dry-run

  # Override account IDs inline
  python3 post.py --video video.mp4 --platforms instagram \\
      --caption "Caption" --account-ids '{"instagram": "38828"}'

Required env vars:
  BLOTATO_API_KEY
  BLOTATO_ACCOUNT_ID_INSTAGRAM   (if posting to instagram)
  BLOTATO_ACCOUNT_ID_YOUTUBE     (if posting to youtube)
  BLOTATO_ACCOUNT_ID_TWITTER     (if posting to twitter/X)
  BLOTATO_ACCOUNT_ID_TIKTOK      (if posting to tiktok)
  BLOTATO_ACCOUNT_ID_THREADS     (if posting to threads)
        """,
    )
    parser.add_argument("--video", required=True, help="Path to local .mp4 video file")
    parser.add_argument("--platforms", required=True, nargs="+",
                        help="Platforms: instagram youtube twitter tiktok threads")
    parser.add_argument("--caption", required=True, help="Caption for all platforms")
    parser.add_argument("--youtube-title", default=None, help="YouTube title (max 60 chars)")
    parser.add_argument("--youtube-description", default=None, help="YouTube description")
    parser.add_argument("--account-ids", default=None,
                        help='JSON dict of account IDs, e.g. \'{"instagram": "38828"}\'')
    parser.add_argument("--api-key", default=None, help="Blotato API key (overrides env var)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print payloads without uploading or posting")
    args = parser.parse_args()

    account_ids = {}
    if args.account_ids:
        try:
            account_ids = json.loads(args.account_ids)
        except json.JSONDecodeError as e:
            print(json.dumps({"error": f"invalid --account-ids JSON: {e}"}))
            sys.exit(1)

    results = post_video(
        video_path=args.video,
        platforms=args.platforms,
        caption=args.caption,
        api_key=args.api_key,
        account_ids=account_ids,
        youtube_title=args.youtube_title,
        youtube_description=args.youtube_description,
        dry_run=args.dry_run,
    )

    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
