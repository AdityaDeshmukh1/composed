from pathlib import Path

def ensure_dirs():
    Path("data").mkdir(exist_ok=True)
    Path("data/input").mkdir(parents=True, exist_ok=True)
    Path("data/frames").mkdir(parents=True, exist_ok=True)
    Path("data/output").mkdir(parents=True, exist_ok=True)
