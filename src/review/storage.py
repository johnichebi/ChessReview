import json 
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"

def analysis_path(game_id, depth):
    return PROCESSED_DIR / f"{game_id}_d{depth}.json"

def save_analysis(moves, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    file_path = PROCESSED_DIR / path
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(moves, f, indent=2)

def load_analysis(path):
    file_path = PROCESSED_DIR / path
    with file_path.open("r", encoding="utf-8") as f:
        moves = json.load(f)
    return moves