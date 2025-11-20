from utils.paths import ensure_dirs
from core.frames.youtube import download_youtube_video
from core.frames.extractor import normalize_video, extract_frames
from core.frames.merge_frames import merge_frames
from core.analysis.rule_of_thirds_yolo import analyze_rule_of_thirds_yolo
from core.visualization.rule_of_thirds_overlay import draw_rule_of_thirds_overlay
from core.analysis.leading_lines import detect_leading_lines
from core.visualization.leading_lines_overlay import draw_leading_lines_overlay
from pathlib import Path
import json
import cv2


def test_composition_technique(technique_fn, frame):
    return technique_fn(frame)


def frames_exist(path="data/frames"):
    p = Path(path)
    return p.exists() and any(p.glob("*.jpg"))


def load_frame(path):
    return cv2.imread(path)


def run_local_pipeline(url: str):
    ensure_dirs()

    # print("Step 1: Downloading video...")
    # video_path = download_youtube_video(url)

    # print("Step 2: Normalizing video...")
    # normalized = normalize_video(video_path)

    print("Step 3: Extracting frames...")
    frames_dir = "data/frames"

    if frames_exist(frames_dir):
        print("Frames already exist. Skipping extraction...")
        frames = sorted(Path(frames_dir).glob("*.jpg"))
        frames = [str(f) for f in frames]
    else:
        frames = extract_frames("data/input/normalized.mp4", fps=2)

    all_results = []

    # Create annotated output directory for leading lines
    annotated_dir = Path("data/annotated/leading_lines")
    annotated_dir.mkdir(parents=True, exist_ok=True)

    for i, frame_path in enumerate(frames):
        frame = load_frame(frame_path)

        if frame is None:
            raise ValueError(f"Failed to load frame at: {frame_path}")

        print(f"Step 4: Running Composition Analysis on frame_{i}...")

        # ---- Leading Lines Analysis ----
        result = test_composition_technique(detect_leading_lines, frame)
        all_results.append(result)

        # ---- Leading Lines Overlay ----
        annotated_path = annotated_dir / f"leading_{i:03d}.jpg"
        draw_leading_lines_overlay(
            frame_path=frame_path,
            analysis=result,
            output_path=str(annotated_path)
        )

        # draw_rule_of_thirds_overlay(frame, result, f"data/annotated/frame_{i:03d}.jpg")

    # print(json.dumps(all_results, indent=4))

    # print("Step 5: Merging frames back to video...")
    # merge_frames()


if __name__ == "__main__":
    run_local_pipeline("https://www.youtube.com/watch?v=QlpqP0ytl4M")
    print("Success !!!")
