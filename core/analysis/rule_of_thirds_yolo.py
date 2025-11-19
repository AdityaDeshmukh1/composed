import cv2
import numpy as np
from ultralytics import YOLO

# Load once
yolo_model = YOLO("yolov8n.pt")


def analyze_rule_of_thirds_yolo(frame_path: str) -> dict:
    """
    YOLO-only rule-of-thirds analysis.
    Always uses:
        - YOLO bbox center
        - YOLO bbox coordinates
        - Computes rule-of-thirds score from bbox center
    """
    img = cv2.imread(frame_path)
    if img is None:
        raise ValueError(f"Cannot load frame: {frame_path}")

    h, w, _ = img.shape

    # ---------------------------
    # 1. YOLO detection
    # ---------------------------
    results = yolo_model(img, verbose=False)[0]
    boxes = results.boxes

    if boxes is None or len(boxes) == 0:
        return {
            "frame": frame_path,
            "subject": None,
            "bbox": None,
            "rule_of_thirds_score": 0.0,
            "width": w,
            "height": h,
            "grid": {
                "left_vertical": w / 3,
                "right_vertical": 2 * w / 3,
                "top_horizontal": h / 3,
                "bottom_horizontal": 2 * h / 3,
            },
            "subject_source": "none",
        }

    # pick largest subject
    max_area = 0
    chosen = None

    for box in boxes:
        x1, y1, x2, y2 = box.xyxy[0]
        area = (x2 - x1) * (y2 - y1)

        if area > max_area:
            max_area = area
            chosen = (x1, y1, x2, y2)

    x1, y1, x2, y2 = map(int, chosen)

    # bbox center
    cx = int((x1 + x2) / 2)
    cy = int((y1 + y2) / 2)

    # ---------------------------
    # 2. Rule of thirds scoring
    # ---------------------------
    thirds_x = np.array([w / 3, 2 * w / 3])
    thirds_y = np.array([h / 3, 2 * h / 3])

    intersections = [(x, y) for x in thirds_x for y in thirds_y]
    distances = [np.hypot(cx - ix, cy - iy) for ix, iy in intersections]
    d_min = min(distances)

    max_dist = np.hypot(w, h) / 2
    score = 1 - (d_min / max_dist)
    score = float(np.clip(score, 0.0, 1.0))

    # ---------------------------
    # 3. Return clean result
    # ---------------------------
    return {
        "frame": frame_path,
        "subject": {"x": cx, "y": cy},
        "bbox": {"x1": x1, "y1": y1, "x2": x2, "y2": y2},
        "grid": {
            "left_vertical": w / 3,
            "right_vertical": 2 * w / 3,
            "top_horizontal": h / 3,
            "bottom_horizontal": 2 * h / 3,
        },
        "rule_of_thirds_score": score,
        "width": w,
        "height": h,
        "subject_source": "yolo",
    }
