"""Independent synthetic demonstration; no client data."""
import csv
from pathlib import Path

def clean_data(path):
    with open(path, newline="", encoding="utf-8") as f:
        records = list(csv.DictReader(f))
    cleaned = {}
    for row in records:
        # Keep the first record for each synthetic prospect ID.
        if row["prospect_id"] in cleaned:
            continue
        for field in ("role", "company_stage"):
            row[field] = row[field].strip() or "Unknown"
        for field in ("connected", "messaged", "replied", "meeting_booked"):
            row[field] = int(row[field])
        assert row["connected"] >= row["messaged"] >= row["replied"] >= row["meeting_booked"]
        cleaned[row["prospect_id"]] = row
    return list(cleaned.values())

if __name__ == "__main__":
    data = Path(__file__).resolve().parents[1] / "Data" / "Synthetic_Prospect_Data.csv"
    rows = clean_data(data)
    print("Unique prospects:", len(rows))
    print("Replies:", sum(r["replied"] for r in rows))
