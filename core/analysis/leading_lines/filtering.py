import numpy as np
from .types import Line

def compute_angle(x1, y1, x2, y2):
    return np.degrees(np.arctan2(y2 - y1, x2 - x1))

def compute_length(x1, y1, x2, y2):
    return np.hypot(x2 - x1, y2 - y1)

def filter_and_convert(raw_lines, edges):
    lines = []
    for x1, y1, x2, y2 in raw_lines:
        length = compute_length(x1, y1, x2, y2)
        if length < 40:
            continue

        angle = compute_angle(x1, y1, x2, y2)

        # Simple edge strength
        strength = edges[int((y1+y2)/2), int((x1+x2)/2)] / 255.0

        lines.append(Line(
            x1=x1, y1=y1, x2=x2, y2=y2,
            angle=angle, length=length, strength=strength
        ))

    return lines
