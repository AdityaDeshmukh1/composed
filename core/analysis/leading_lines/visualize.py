import cv2

def draw_lines(image, lines, color=(0,255,0)):
    out = image.copy()
    for l in lines:
        cv2.line(out, (l.x1, l.y1), (l.x2, l.y2), color, 2)
    return out
