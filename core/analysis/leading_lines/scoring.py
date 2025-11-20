import numpy as np

def score_lines(lines, vanishing_point):
    vx, vy = vanishing_point or (None, None)

    for line in lines:
        # Length contribution
        l_score = line.length / 100.0

        # Strength contribution
        s_score = line.strength

        # Alignment to vanishing point
        if vanishing_point is not None:
            dx = vx - line.x1
            dy = vy - line.y1
            angle_to_vp = np.degrees(np.arctan2(dy, dx))

            diff = abs(angle_to_vp - line.angle)
            diff = min(diff, 180 - diff)  # smallest difference

            align_score = max(0, 1 - diff / 45)
        else:
            align_score = 0

        line.score = 0.5*l_score + 0.3*s_score + 0.2*align_score

    # Normalize
    max_score = max((l.score for l in lines), default=1)
    for l in lines:
        l.score /= max_score

    return sorted(lines, key=lambda x: x.score, reverse=True)
