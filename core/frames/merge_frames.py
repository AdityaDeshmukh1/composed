import subprocess
from pathlib import Path

def merge_frames(
    frames_dir: str = "data/annotated",
    output_video: str = "data/output/merged.mp4",
    fps: int = 30
) -> str:
    frames_dir = Path(frames_dir)
    output_video = Path(output_video)

    output_video.parent.mkdir(parents=True, exist_ok=True)

    # Use same pattern as extraction: frame_00001.jpg, frame_00002.jpg ...
    input_pattern = str(frames_dir / "frame_%03d.jpg")

    cmd = [
        "ffmpeg",
        "-framerate", str(fps),
        "-i", input_pattern,
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "22",
        "-pix_fmt", "yuv420p",
        "-y",
        str(output_video)
    ]

    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return str(output_video)
