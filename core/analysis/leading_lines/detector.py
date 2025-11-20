import cv2

def detect_lines(edges):
    """
    Probabilistic Hough Transform.
    Returns list of (x1,y1,x2,y2).
    """
    raw = cv2.HoughLinesP(
        edges,
        rho=1,
        theta=3.14/180,
        threshold=60,
        minLineLength=40,
        maxLineGap=8
    )
    if raw is None:
        return []
    return [tuple(l[0]) for l in raw]
