import cv2
import numpy as np
from pathlib import Path

def draw_rule_of_thirds_overlay(frame_path: str, analysis: dict, output_path: str):
    """
    Draws the rule-of-thirds grid, subject point, nearest intersection,
    and score on the frame.

    Args:
        frame_path: str - input frame file
        analysis: dict - output of analyze_rule_of_thirds()
        output_path: str - where to save annotated frame
    """

    img = cv2.imread(frame_path)
    if img is None:
        raise ValueError(f"Cannot load frame: {frame_path}")

    h, w, _ = img.shape

    # ------------------------------------------------------------
    # Extract data from analysis dict
    # ------------------------------------------------------------
    sx = analysis["subject"]["x"]
    sy = analysis["subject"]["y"]
    score = analysis["rule_of_thirds_score"]

    grid = analysis["grid"]
    lv = int(grid["left_vertical"])
    rv = int(grid["right_vertical"])
    th = int(grid["top_horizontal"])
    bh = int(grid["bottom_horizontal"])

    # ------------------------------------------------------------
    # Draw Rule of Thirds Grid
    # ------------------------------------------------------------
    color_grid = (80, 180, 255)   # light orange
    thickness = 1

    # vertical lines
    cv2.line(img, (lv, 0), (lv, h), color_grid, thickness)
    cv2.line(img, (rv, 0), (rv, h), color_grid, thickness)

    # horizontal lines
    cv2.line(img, (0, th), (w, th), color_grid, thickness)
    cv2.line(img, (0, bh), (w, bh), color_grid, thickness)

    # ------------------------------------------------------------
    # Draw subject point
    # ------------------------------------------------------------
    color_subject = (0, 255, 0)  # green
    cv2.circle(img, (sx, sy), radius=6, color=color_subject, thickness=-1)

    # ------------------------------------------------------------
    # Draw nearest intersection point
    # ------------------------------------------------------------
    intersections = [
        (lv, th), (rv, th),
        (lv, bh), (rv, bh)
    ]

    # Determine nearest intersection
    dists = [np.hypot(sx - ix, sy - iy) for ix, iy in intersections]
    nearest = intersections[np.argmin(dists)]

    color_nearest = (0, 0, 255)  # red
    cv2.circle(img, nearest, radius=10, color=color_nearest, thickness=2)

    # ------------------------------------------------------------
    # Write score text
    # ------------------------------------------------------------
    txt = f"Rule of Thirds Score: {score:.2f}"
    cv2.putText(
        img, txt, (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.0, (255, 255, 255), 2, cv2.LINE_AA
    )

    # ------------------------------------------------------------
    # Save annotated frame
    # ------------------------------------------------------------
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), img)
