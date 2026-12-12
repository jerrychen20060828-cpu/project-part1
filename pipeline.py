"""Summarize daily Capital Bikeshare rentals by calendar month."""

import pandas as pd


def extract(input_path):
    """Read the daily CSV, keeping the date and count as raw text."""
    # Keep blanks and integer text unchanged until transform checks each row.
    data = pd.read_csv(input_path, dtype=str, keep_default_na=False)
    missing_columns = {"dteday", "cnt"} - set(data.columns)
    if missing_columns:
        raise ValueError("The input CSV needs columns named dteday and cnt.")

    records = []
    for day, count in zip(data["dteday"], data["cnt"]):
        records.append({"dteday": day, "cnt": count})
    return records


def transform(records):
    """Skip invalid dates and counts, then sum valid counts by year and month."""
    totals = {}
    for row in records:
        day_text = (row["dteday"] or "").strip()
        count_text = (row["cnt"] or "").strip()
        if len(day_text) != 10 or not count_text:
            continue
        try:
            day = pd.to_datetime(day_text, errors="raise")
            count = int(count_text)
        except ValueError:
            continue
        # A parsed date must match the original YYYY-MM-DD spelling.
        if count < 0 or str(day)[:10] != day_text:
            continue
        month = day_text[:7]
        totals[month] = totals.get(month, 0) + count
    return totals


def load(totals, output_path):
    """Write one row per month in chronological order."""
    rows = []
    for month in sorted(totals):
        rows.append([month, totals[month]])
    result = pd.DataFrame(rows, columns=["year_month", "total_rentals"])
    result.to_csv(output_path, index=False)


def run_pipeline(input_path, output_path):
    records = extract(input_path)
    totals = transform(records)
    load(totals, output_path)


if __name__ == "__main__":
    run_pipeline("data/day_sample.csv", "output/monthly_rentals.csv")
