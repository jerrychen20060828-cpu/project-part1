from pipeline import extract, transform, load, run_pipeline


SAMPLE = "data/day_sample.csv"


def test_extract_sample_fields_and_records():
    records = extract(SAMPLE)
    assert len(records) == 5
    assert records[0] == {"dteday": "2011-01-30", "cnt": "1096"}
    assert records[-1] == {"dteday": "2011-02-03", "cnt": "1550"}


def test_transform_groups_by_year_and_month():
    rows = [
        {"dteday": "2011-01-30", "cnt": "3"},
        {"dteday": "2011-01-31", "cnt": "5"},
        {"dteday": "2012-01-01", "cnt": "11"},
    ]
    assert transform(rows) == {"2011-01": 8, "2012-01": 11}


def test_invalid_records_are_skipped_and_zero_is_kept():
    rows = [
        {"dteday": "2011-01-01", "cnt": ""},
        {"dteday": "2011-01-02", "cnt": "missing"},
        {"dteday": "2011-01-03", "cnt": "-1"},
        {"dteday": "2011-02-30", "cnt": "9"},
        {"dteday": "2011/02/01", "cnt": "4"},
        {"dteday": "2011-02-01", "cnt": "1.5"},
        {"dteday": "", "cnt": "8"},
        {"dteday": "2011-03-01", "cnt": "0"},
    ]
    assert transform(rows) == {"2011-03": 0}


def test_load_writes_header_and_sorted_rows():
    path = "output/test_load.csv"
    load({"2011-02": 7, "2011-01": 3}, path)
    with open(path, encoding="utf-8") as result:
        rows = result.read().splitlines()
    assert rows == ["year_month,total_rentals", "2011-01,3", "2011-02,7"]


def test_complete_pipeline_matches_expected_csv():
    path = "output/test_pipeline.csv"
    run_pipeline(SAMPLE, path)
    with open(path, encoding="utf-8") as result:
        actual = result.read().splitlines()
    with open("expected/monthly_rentals.csv", encoding="utf-8") as reference:
        expected = reference.read().splitlines()
    assert actual == expected


if __name__ == "__main__":
    test_extract_sample_fields_and_records()
    test_transform_groups_by_year_and_month()
    test_invalid_records_are_skipped_and_zero_is_kept()
    test_load_writes_header_and_sorted_rows()
    test_complete_pipeline_matches_expected_csv()
    print("All 5 checks passed.")
