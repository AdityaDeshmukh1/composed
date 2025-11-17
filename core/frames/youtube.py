import yt_dlp
from pathlib import Path
import os

def download_youtube_video(url: str, output_dir: str = "data/input") -> str:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    ydl_opts = {
        # Always download a single 720p MP4 file if available
        "format": "best[height<=720][ext=mp4]/best[height<=720]",
        "merge_output_format": "mp4",
        "outtmpl": f"{output_dir}/%(title)s.%(ext)s",
        "quiet": False,  # show progress
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        file_path = ydl.prepare_filename(info)

    # Ensure .mp4 extension
    if not file_path.endswith(".mp4"):
        new_path = file_path.rsplit(".", 1)[0] + ".mp4"
        os.rename(file_path, new_path)
        file_path = new_path

    return file_path
