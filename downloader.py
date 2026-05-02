import os
import yt_dlp

OUTPUT_FOLDER = "Downloads"


def download_audio(video: dict, progress_hook) -> bool:
    """Returns True on success, False on failure."""
    url = f"https://www.youtube.com/watch?v={video['id']}"

    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": f"{OUTPUT_FOLDER}/%(title)s.%(ext)s",
        "quiet": True,
        "no_warnings": True,
        "progress_hooks": [progress_hook],
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }],
    }

    os.makedirs(OUTPUT_FOLDER, exist_ok=True)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        return True
    except yt_dlp.utils.DownloadError:
        return False
