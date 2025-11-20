import cv2
from pathlib import Path

def draw_leading_lines_overlay(frame_path: str, analysis: dict, output_path: str):
    """
    Draws:
        - filtered lines (white)
        - scored lines (green, thicker)
        - vanishing point (red)
    """

    img = cv2.imread(frame_path)
    if img is None:
        raise ValueError(f"Cannot load image: {frame_path}")

    filtered = analysis.get("filtered_lines", [])
    scored   = analysis.get("scored_lines", [])
    vp       = analysis.get("vanishing_point", None)

    # ------------------------
    # Draw filtered lines (white)
    # ------------------------
    for line in filtered:
        cv2.line(
            img,
            (int(line.x1), int(line.y1)),
            (int(line.x2), int(line.y2)),
            (255, 255, 255),
            1,
        )

    # ------------------------
    # Draw scored lines (green)
    # ------------------------
    for line in scored:
        cv2.line(
            img,
            (int(line.x1), int(line.y1)),
            (int(line.x2), int(line.y2)),
            (0, 255, 0),
            2,
        )

    # ------------------------
    # Draw vanishing point
    # ------------------------
    if vp is not None:
        vx, vy = map(int, vp)
        cv2.circle(img, (vx, vy), 6, (0, 0, 255), -1)
        cv2.putText(
            img,
            "VP",
            (vx + 8, vy + 8),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 0, 255),
            2,
        )

    # ------------------------
    # Save
    # ------------------------
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    cv2.imwrite(str(output_path), img)
