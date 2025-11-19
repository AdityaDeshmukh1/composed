import cv2
import numpy as np
from pathlib import Path


def draw_rule_of_thirds_overlay(frame_path: str, analysis: dict, output_path: str):
    img = cv2.imread(frame_path)
    if img is None:
        raise ValueError(f"Cannot load frame: {frame_path}")

    h, w, _ = img.shape

    # 1. Extract subject info
    subject = analysis["subject"]
    bbox = analysis["bbox"]
    score = analysis["rule_of_thirds_score"]

    if subject is None or bbox is None:
        cv2.putText(
            img,
            "No Subject Detected",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.0,
            (0, 0, 255),
            2,
        )
    else:
        cx, cy = subject["x"], subject["y"]
        x1, y1 = bbox["x1"], bbox["y1"]
        x2, y2 = bbox["x2"], bbox["y2"]

        # 2. Draw bbox
        cv2.rectangle(img, (x1, y1), (x2, y2), (0, 255, 0), 3)

        # 3. Draw center point
        cv2.circle(img, (cx, cy), 6, (0, 255, 0), -1)

    # 4. Draw grid
    grid = analysis["grid"]
    lv = int(grid["left_vertical"])
    rv = int(grid["right_vertical"])
    th = int(grid["top_horizontal"])
    bh = int(grid["bottom_horizontal"])

    grid_color = (80, 180, 255)
    cv2.line(img, (lv, 0), (lv, h), grid_color, 1)
    cv2.line(img, (rv, 0), (rv, h), grid_color, 1)
    cv2.line(img, (0, th), (w, th), grid_color, 1)
    cv2.line(img, (0, bh), (w, bh), grid_color, 1)

    # 5. Draw score
    cv2.putText(
        img,
        f"Rule of Thirds Score: {score:.2f}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0,
        (255, 255, 255),
        2,
    )

    # 6. Save output
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), img)
