import numpy as np

def estimate_vanishing_point(lines):
    """
    Basic: intersect pairs of non-parallel lines.
    More advanced algorithms can go here.
    """
    points = []

    def intersect(l1, l2):
        x1,y1,x2,y2 = l1.x1, l1.y1, l1.x2, l1.y2
        x3,y3,x4,y4 = l2.x1, l2.y1, l2.x2, l2.y2

        denom = (x1-x2)*(y3-y4) - (y1-y2)*(x3-x4)
        if abs(denom) < 1e-6:
            return None

        Px = ((x1*y2 - y1*x2)*(x3-x4) - (x1-x2)*(x3*y4 - y3*x4)) / denom
        Py = ((x1*y2 - y1*x2)*(y3-y4) - (y1-y2)*(x3*y4 - y3*x4)) / denom
        return Px, Py

    for i in range(len(lines)):
        for j in range(i+1, len(lines)):
            pt = intersect(lines[i], lines[j])
            if pt is not None:
                points.append(pt)

    if not points:
        return None

    p = np.mean(points, axis=0)
    return tuple(p)
