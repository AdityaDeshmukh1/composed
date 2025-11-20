import cv2
import numpy as np

def preprocess_image(image):
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()

    blurred = cv2.GaussianBlur(gray, (5, 5), 1.2)

    edges = cv2.Canny(blurred, 80, 160)
    return edges
