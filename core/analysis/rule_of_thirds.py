import cv2

def analyze_rule_of_thirds(frame_path: str) -> dict:
    img = cv2.imread(frame_path)
    if img is None:
        raise ValueError(f"Cannot load frame: {frame_path}")

    h, w, _ = img.shape

    data = {
        "frame": frame_path,
        "width": w,
        "height": h,
        "grid": {
            "left_vertical": w / 3,
            "right_vertical": 2 * w / 3,
            "top_horizontal": h / 3,
            "bottom_horizontal": 2 * h / 3,
        }
    }

    return data
