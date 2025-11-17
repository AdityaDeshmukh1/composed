import subprocess
from pathlib import Path

def normalize_video(input_video: str, output_dir: str = "data/input") -> str:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = str(output_dir / "normalized.mp4")

    cmd = [
        "ffmpeg",
        "-i", input_video,
        "-vf", "scale=1280:-1",
        "-r", "30",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "22",
        "-c:a", "aac",
        "-y",
        output_path,
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return output_path


def extract_frames(video_path: str, fps: int = 1, output_dir: str = "data/frames") -> list:
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    pattern = str(output_dir / "frame_%05d.jpg")

    cmd = [
        "ffmpeg",
        "-i", video_path,
        "-vf", f"fps={fps}",
        pattern,
        "-y"
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    frames = sorted(output_dir.glob("*.jpg"))
    return [str(f) for f in frames]
