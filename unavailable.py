from youtube_api import fetch_playlist_videos

REASON_MAP = {
    "Deleted video": "Deleted",
    "Private video": "Private",
}

videos = fetch_playlist_videos()
unavailable = [v for v in videos if not v["available"]]

if not unavailable:
    print("No unavailable videos found.")
else:
    print(f"{len(unavailable)} unavailable video(s):\n")
    for v in unavailable:
        reason = REASON_MAP.get(v["title"], v["title"])
        print(f"  [{reason}] https://youtube.com/watch?v={v['id']}")
