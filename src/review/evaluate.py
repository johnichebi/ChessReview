from pathlib import Path
import csv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
path = PROJECT_ROOT / "data" / "results.csv"

def save_csv(game_id, color, depth, pa, ha, ca):
    header = ["game_id", "color", "depth", "plain_accuracy", "harmonic_accuracy", "cdc_accuracy"]
    row = [game_id, color, depth, pa, ha, ca]
    file_exists = path.exists()
    if file_exists:
        with path.open("r", newline="", encoding="utf-8") as f:
            reader = csv.reader(f)
            next(reader, None)
            for existing_row in reader:
                if (len (existing_row) >= 3
                    and existing_row[0] == str(game_id)
                    and existing_row[2] == str(depth)
                    and existing_row[1] == str(color)
                ):
                    return
    with path.open("a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(header)
        writer.writerow(row)
