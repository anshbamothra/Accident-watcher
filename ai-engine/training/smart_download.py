import os
import yt_dlp

BASE_DIR = "../dataset/videos"

SEARCH_TERMS = {
    "accident": "cctv traffic accident compilation",
    "normal": "cctv traffic normal driving"
}

def download_videos(query, folder, max_videos=3):
    os.makedirs(folder, exist_ok=True)

    ydl_opts = {
        "format": "mp4[height<=360]/best[height<=360]",
        "outtmpl": os.path.join(folder, "%(id)s.%(ext)s"),
        "quiet": True
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        search_url = f"ytsearch{max_videos}:{query}"
        ydl.download([search_url])


for label in SEARCH_TERMS:
    print(f"Downloading {label} videos...")
    download_videos(SEARCH_TERMS[label],
                    os.path.join(BASE_DIR, label))

print("Smart Video Download Completed")
