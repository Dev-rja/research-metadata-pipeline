import csv
import os
from typing import List, Dict


def write_csv(output_dir: str, filename: str, rows: List[Dict]) -> None:
    if not rows:
        return

    os.makedirs(output_dir, exist_ok=True)
    file_path = os.path.join(output_dir, filename)

    # Remove existing file if it exists (Windows-safe)
    if os.path.exists(file_path):
        os.remove(file_path)

    with open(file_path, mode="w", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
