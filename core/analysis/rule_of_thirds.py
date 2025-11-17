import cv2
import numpy as np
from pathlib import Path
import mediapipe as mp

# ------------------------------------------------------------
# Mediapipe Pose setup (static mode for single images)
# ------------------------------------------------------------
mp_pose = mp.solutions.pose

def detect_subject_with_mediapipe(img):
    """
    Detects human pose landmarks and returns the nose position
    as an approximate subject center.

    Returns:
        (x, y) or None if no person is detected.
    """
    with mp_pose.Pose(
        static_image_mode=True,
        enable_segmentation=False,
        min_detection_confidence=0.5
    ) as pose:

        results = pose.process(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

        if results.pose_landmarks:
            nose = results.pose_landmarks.landmark[mp_pose.PoseLandmark.NOSE]
            h, w, _ = img.shape

            return int(nose.x * w), int(nose.y * h)

    return None


def detect_subject_with_saliency(img):
    """
    Saliency fallback if Mediapipe fails.
    Returns (x, y).
    """
    saliency = cv2.saliency.StaticSaliencyFineGrained_create()
    success, saliency_map = saliency.computeSaliency(img)

    if not success:
        raise RuntimeError("Saliency computation failed")

    saliency_map = (saliency_map * 255).astype(np.uint8)
    _, _, _, max_loc = cv2.minMaxLoc(saliency_map)

    return max_loc  # (x, y)


def analyze_rule_of_thirds(frame_path: str) -> dict:
    img = cv2.imread(frame_path)
    if img is None:
        raise ValueError(f"Cannot load frame: {frame_path}")

    h, w, _ = img.shape

    # ------------------------------------------------------------
    # 1. Try Mediapipe Subject Detection
    # ------------------------------------------------------------
    print("MediaPipe Detection in Progress!!!")
    subject = detect_subject_with_mediapipe(img)

    # ------------------------------------------------------------
    # 2. Fallback to saliency if no person found
    # ------------------------------------------------------------
    if subject is None:
        subject = detect_subject_with_saliency(img)

    subject_x, subject_y = subject

    # normalized coordinates
    norm_x = subject_x / w
    norm_y = subject_y / h

    # ------------------------------------------------------------
    # 3. Thirds grid
    # ------------------------------------------------------------
    thirds_x = np.array([w / 3, 2 * w / 3])
    thirds_y = np.array([h / 3, 2 * h / 3])

    intersections = [(x, y) for x in thirds_x for y in thirds_y]

    # ------------------------------------------------------------
    # 4. Compute distance to nearest intersection
    # ------------------------------------------------------------
    distances = [
        np.hypot(subject_x - ix, subject_y - iy)
        for ix, iy in intersections
    ]

    d_min = min(distances)

    # maximum distance = half-diagonal
    max_dist = np.hypot(w, h) / 2

    score = 1 - (d_min / max_dist)
    score = float(np.clip(score, 0.0, 1.0))

    # ------------------------------------------------------------
    # 5. Build result structure
    # ------------------------------------------------------------
    result = {
        "frame": frame_path,
        "subject": {
            "x": int(subject_x),
            "y": int(subject_y),
            "norm_x": norm_x,
            "norm_y": norm_y,
        },
        "grid": {
            "left_vertical": w / 3,
            "right_vertical": 2 * w / 3,
            "top_horizontal": h / 3,
            "bottom_horizontal": 2 * h / 3,
        },
        "rule_of_thirds_score": score,
        "width": w,
        "height": h,
        "subject_source": "mediapipe" if subject else "saliency"
    }

    return result
