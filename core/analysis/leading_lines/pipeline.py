from .preprocessing import preprocess_image
from .detector import detect_lines
from .filtering import filter_and_convert
from .geometry import estimate_vanishing_point
from .scoring import score_lines


def detect_leading_lines(image):
    """
    Full leading-lines detection pipeline.
    Returns a structured dict containing all intermediate outputs.
    This ensures compatibility with visualization functions.
    """

    edges = preprocess_image(image)           # np.ndarray
    raw = detect_lines(edges)                 # raw Hough lines
    lines = filter_and_convert(raw, edges)    # cleaned lines (list)
    vp = estimate_vanishing_point(lines)      # (x, y) or None
    scored = score_lines(lines, vp)           # list of scored lines

    return {
        "edges": edges,
        "raw_lines": raw,
        "filtered_lines": lines,
        "vanishing_point": vp,
        "scored_lines": scored,
    }
