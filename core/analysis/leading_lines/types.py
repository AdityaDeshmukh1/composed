from dataclasses import dataclass

@dataclass
class Line:
    x1: int
    y1: int
    x2: int
    y2: int
    angle: float
    length: float
    strength: float = 0.0
    score: float = 0.0
