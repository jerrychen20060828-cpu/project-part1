import tempfile
import unittest
from pathlib import Path

from pipeline import extract, transform, load, run_pipeline


ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "data/day_sample.csv"


class PipelineTests(unittest.TestCase):
    def test_extract_sample_fields_and_records(self):
        records = extract(SAMPLE)
        self.assertEqual(len(records), 5)
        self.assertEqual(records[0], {"dteday": "2011-01-30", "cnt": "1096"})
        self.assertEqual(records[-1], {"dteday": "2011-02-03", "cnt": "1550"})

    def test_transform_groups_by_year_and_month(self):
        rows = [
            {"dteday": "2011-01-30", "cnt": "3"},
            {"dteday": "2011-01-31", "cnt": "5"},
            {"dteday": "2012-01-01", "cnt": "11"},
        ]
        self.assertEqual(transform(rows), {"2011-01": 8, "2012-01": 11})

    def test_invalid_records_are_skipped_and_zero_is_kept(self):
        rows = [
            {"dteday": "2011-01-01", "cnt": ""},
            {"dteday": "2011-01-02", "cnt": "missing"},
            {"dteday": "2011-01-03", "cnt": "-1"},
            {"dteday": "2011-02-30", "cnt": "9"},
            {"dteday": "2011-03-01", "cnt": "0"},
        ]
        self.assertEqual(transform(rows), {"2011-03": 0})

    def test_load_writes_header_and_sorted_rows(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "result.csv"
            load({"2011-02": 7, "2011-01": 3}, path)
            self.assertEqual(path.read_text().splitlines(), [
                "year_month,total_rentals", "2011-01,3", "2011-02,7"
            ])

    def test_complete_pipeline_matches_expected_csv(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "output" / "monthly_rentals.csv"
            run_pipeline(SAMPLE, path)
            expected = ROOT / "expected/monthly_rentals.csv"
            self.assertEqual(path.read_text().splitlines(), expected.read_text().splitlines())
