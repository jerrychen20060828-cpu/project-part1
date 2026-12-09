"""Summarize daily Capital Bikeshare rentals by calendar month."""

import csv
from datetime import date
from pathlib import Path


def extract(input_path):
    """Read the daily CSV, keeping the date and count as raw text."""
    with open(input_path, newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source)
        if not {"dteday", "cnt"}.issubset(reader.fieldnames or []):
            raise ValueError("The input CSV needs columns named dteday and cnt.")
        return [{"dteday": row["dteday"], "cnt": row["cnt"]} for row in reader]


def transform(records):
    """Skip invalid dates and counts, then sum valid counts by year and month."""
    totals = {}
    for row in records:
        day_text = (row["dteday"] or "").strip()
        count_text = (row["cnt"] or "").strip()
        try:
            day = date.fromisoformat(day_text)
            count = int(count_text)
        except ValueError:
            continue
        if count < 0 or day.isoformat() != day_text:
            continue
        month = day.isoformat()[:7]
        totals[month] = totals.get(month, 0) + count
    return totals


def load(totals, output_path):
    """Write one row per month in chronological order."""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", newline="", encoding="utf-8") as destination:
        writer = csv.writer(destination)
        writer.writerow(["year_month", "total_rentals"])
        for month in sorted(totals):
            writer.writerow([month, totals[month]])


def run_pipeline(input_path, output_path):
    records = extract(input_path)
    totals = transform(records)
    load(totals, output_path)


if __name__ == "__main__":
    run_pipeline("data/day_sample.csv", "output/monthly_rentals.csv")
