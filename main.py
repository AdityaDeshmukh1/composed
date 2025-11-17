from utils.paths import ensure_dirs
from core.frames.youtube import download_youtube_video
from core.frames.extractor import normalize_video, extract_frames
from core.analysis.rule_of_thirds import analyze_rule_of_thirds
import json

def run_local_pipeline(url: str):
    ensure_dirs()

    print("Step 1: Downloading video...")
    video_path = download_youtube_video(url)

    print("Step 2: Normalizing video...")
    normalized = normalize_video(video_path)

    print("Step 3: Extracting frames...")
    frames = extract_frames(normalized, fps=1)

    print(f"Extracted {len(frames)} frames. Analyzing first frame...")

    result = analyze_rule_of_thirds(frames[0])
    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    run_local_pipeline("https://youtu.be/DTGNlk2cXa0")
