# Leading Lines Detection Module

This module implements a complete, lightweight leading-lines detection pipeline for film and frame analysis. It is designed for interpretability, modularity, and extensibility, enabling experiments in composition analysis (vanishing points, geometric flow, framing cues, etc.).

## Overview

Leading lines are linear structures within an image that direct the viewer's attention toward important compositional elements, often converging toward a vanishing point.
This module extracts edges, detects candidate lines, filters and converts them into structured geometric objects, estimates a vanishing point, scores the lines by relevance, and optionally renders visual overlays.

The system is optimized for clarity rather than deep-learning accuracy—focusing on reproducible geometric logic.

---

# Pipeline Summary

The end-to-end process implemented in `pipeline.py`:

1. **Preprocess image** → grayscale, blur, Canny edges
2. **Detect lines** → Probabilistic Hough Transform
3. **Filter & convert** → length thresholds, edge strength, angle computation
4. **Estimate vanishing point** → pairwise line intersections → centroid
5. **Score lines** → length, edge strength, alignment to VP
6. **Return structured output** for visualization

The primary entry point:

```python
result = detect_leading_lines(image)
```

Returns:

```python
{
    "edges": np.ndarray,
    "raw_lines": [(x1,y1,x2,y2), ...],
    "filtered_lines": [Line(...), ...],
    "vanishing_point": (vx, vy) or None,
    "scored_lines": [Line(...), sorted by score],
}
```

---

# File-by-File Documentation

### **preprocessing.py**

Implements classic computer-vision preprocessing:

* Grayscale conversion
* Gaussian blur for noise reduction
* Canny edge detection
  Outputs a clean edge map for Hough-based geometric detection.

### **detector.py**

Wraps **Probabilistic Hough Transform (HoughLinesP)**:

* Uses strict thresholds to avoid spurious short segments
* Returns raw tuples `(x1, y1, x2, y2)`
  The goal is to detect candidate structural lines, not artistic curves.

### **filtering.py**

Converts raw Hough lines into `Line` dataclass instances with computed attributes:

* **length** (Euclidean)
* **angle** (arctangent orientation)
* **strength** (approximate edge confidence sampled along the segment)

Implements basic filtering (minimum length, edge strength).

### **geometry.py**

Estimates a **vanishing point** using pairwise line intersections:

* Compute intersections of all non-parallel line pairs
* Discard degenerate and parallel cases
* Return centroid of all intersection points

This provides a stable VP estimate in scenes with strong perspective cues.

### **scoring.py**

Assigns a normalized score to each line using three components:

1. **Length score**
   Longer lines contribute stronger compositional flow.
   `l_score = length / 100`.

2. **Strength score**
   Based on the Canny edge magnitude around the midpoint.
   Captures how "real" or "present" the line is.

3. **Alignment score**
   Measures angular similarity between the line direction and the direction from the line to the vanishing point.
   Smaller angular differences yield higher scores.

Each component is weighted:

```
score = 0.5 * length + 0.3 * strength + 0.2 * alignment
```

Scores are then **normalized** by dividing by the maximum score.

### **types.py**

Defines the core dataclass:

```python
@dataclass
class Line:
    x1, y1, x2, y2
    angle: float
    length: float
    strength: float
    score: float
```

A structured representation improves readability and avoids dictionary-based access.

### **visualize.py**

Provides utilities for rendering overlays:

* Draws line segments
* Draws vanishing point markers
* Integrates with the modular `detect_leading_lines` pipeline
* Final output can be saved for debugging or visualization

---

# Mathematical Logic

### **Line Angle**

```python
angle = atan2(y2 - y1, x2 - x1)
```

Gives orientation relative to the image coordinate system.

### **Line Strength**

Approximation:

* Sample midpoint of the line in the edge map
* Normalize by 255
  Captures local edge contrast.

### **Vanishing Point Calculation**

Intersection of two lines `(l1, l2)` is computed by solving the linear system formed by their parametric forms.
The VP is:

```
VP = mean(all_intersections)
```

This reduces noise by averaging many estimates.

### **Alignment Score**

Given a line angle `θ_line` and an angle from the line to the VP `θ_vp`:

```
diff = min(|θ_line - θ_vp|, 180 - |θ_line - θ_vp|)
alignment = max(0, 1 - diff / 45)
```

Perfect alignment → score = 1
~45° misalignment → score = 0

This captures compositional flow toward the VP.

---

# Goals and Intended Use

* Provide deterministic, interpretable leading-lines extraction.
* Bootstrap film-composition analysis without machine learning dependencies.
* Serve as a geometric baseline for datasets, research, or integration into higher-level pipelines.
* Support frame-by-frame overlay rendering for film studies, cinematography analysis, and shot composition tools.

---
