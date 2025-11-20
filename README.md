# Composed

A film composition analysis tool using OpenCV and heuristics.

# Composition Techniques requiring Geometry / AI

| Technique                  | Detectible by                          | Requires AI / Semantic? |
| -------------------------- | -------------------------------------- | ----------------------- |
| Rule of Thirds             | Yes (positions)                        | No                      |
| Leading Lines              | Yes (edge detection, Hough)            | No                      |
| Frame within a Frame       | Yes (shape detection)                  | No                      |
| Symmetry and Patterns      | Yes (contours, textures)               | No                      |
| Centered Composition       | Yes (bounding box analysis)            | No                      |
| Golden Ratio               | Yes (geometric approximation)          | No                      |
| Balanced Composition       | Yes (spatial analysis)                 | No                      |
| Subject Focus              | Yes (object detection)                 | Yes                     |
| Emotion / Mood             | No (requires scene understanding)      | Yes                     |
| Camera Angle / Perspective | Yes (pose and scene geometry analysis) | Yes                     |
| Depth / Scene Layers       | Yes (semantic segmentation)            | Yes                     |
| Color & Contrast Mood      | Yes (color analysis)                   | Yes                     |
| Storytelling / Narrative   | No (high-level scene understanding)    | Yes                     |

# References

https://web.cecs.pdx.edu/~fliu/papers/ism2011.pdf
https://www.geeksforgeeks.org/python/line-detection-python-opencv-houghline-method/