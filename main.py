from utils.paths import ensure_dirs
from core.frames.youtube import download_youtube_video
from core.frames.extractor import normalize_video, extract_frames
from core.frames.merge_frames import merge_frames
from core.analysis.rule_of_thirds_yolo import analyze_rule_of_thirds_yolo
from core.visualization.rule_of_thirds_overlay import draw_rule_of_thirds_overlay
import json

def test_composition_technique(technique_fn, frame):
    return technique_fn(frame)

def run_local_pipeline(url: str):
    ensure_dirs()

    # print("Step 1: Downloading video...")
    # video_path = download_youtube_video(url)

    # print("Step 2: Normalizing video...")
    # normalized = normalize_video(video_path)

    print("Step 3: Extracting frames...")
    frames = extract_frames("data/input/normalized.mp4", fps=2)
    all_results = []

    for i, frame in enumerate(frames):
        # result = analyze_rule_of_thirds_yolo(frame)
        result = test_composition_technique(analyze_rule_of_thirds_yolo, frame)
        all_results.append(result)

        draw_rule_of_thirds_overlay(frame, result, f"data/annotated/frame_{i:03d}.jpg")

    print(json.dumps(all_results, indent=4))

    print("Step 4: Merging frames back to video...")
    merge_frames()

if __name__ == "__main__":
    run_local_pipeline("https://www.youtube.com/watch?v=QlpqP0ytl4M")
