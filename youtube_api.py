import os
from googleapiclient.discovery import build
from dotenv import load_dotenv

load_dotenv()

PLAYLIST_ID = "PLSyeCRTcPB-PEn3eUNEiTOLxS30CqCADL"
DELETED_TITLES = {"Deleted video", "Private video"}


def fetch_playlist_videos() -> list[dict]:
    api_key = os.getenv("YOUTUBE_API_KEY")
    youtube = build("youtube", "v3", developerKey=api_key)

    videos = []
    next_page_token = None

    while True:
        response = youtube.playlistItems().list(
            part="snippet,contentDetails",
            playlistId=PLAYLIST_ID,
            maxResults=50,
            pageToken=next_page_token,
        ).execute()

        for item in response.get("items", []):
            title = item["snippet"]["title"]
            video_id = item["contentDetails"]["videoId"]
            available = title not in DELETED_TITLES
            videos.append({"title": title, "id": video_id, "available": available})

        next_page_token = response.get("nextPageToken")
        if not next_page_token:
            break

    return videos
