import os
from googleapiclient.discovery import build
from dotenv import load_dotenv
import yt_dlp

load_dotenv()

# 1. Match this exactly to your .env file
API_KEY = "AIzaSyDOPgxdSpuQHxCZuz4ro69rlv8VWBdTWDU" #os.getenv("YOUTUBE_API_KEY") 
print(API_KEY)
PLAYLIST_ID = "PLSyeCRTcPB-PEn3eUNEiTOLxS30CqCADL"

youtube = build("youtube", "v3", developerKey=API_KEY)

videos = [] # Move this OUTSIDE the loop so it doesn't reset
next_page_token = None

while True:
    request = youtube.playlistItems().list(
        part='snippet,contentDetails',
        playlistId=PLAYLIST_ID,
        maxResults=50, # 2. Max limit is 50
        pageToken=next_page_token # 3. Pass the token here
    )
    response = request.execute()

    for item in response.get('items', []):
        video_title = item['snippet']['title']
        video_id = item['contentDetails']['videoId']
        videos.append({'title': video_title, 'id': video_id})

    next_page_token = response.get('nextPageToken')
    
    # Break if there are no more pages
    if not next_page_token:
        break

# Using enumerate() is cleaner than managing 'i' manually
def download_youtube_audio(url,output_folder="downloads"):

    if not os.path.exists(output_folder):
        os.makedirs(output_folder)
    
    ydl_opts = {
        'format': 'bestaudio/best',  # Get the best quality audio
        'outtmpl': f'{output_folder}/%(title)s.%(ext)s',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',   # Convert to MP3
            'preferredquality': '192', # Bitrate
        }]
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])

for i, video in enumerate(videos, 1):
    print(f"{i}. Title: {video['title']} \n   (ID: {video['id']})")
    download_youtube_audio(f"https://www.youtube.com/watch?v={video['id']}")    


