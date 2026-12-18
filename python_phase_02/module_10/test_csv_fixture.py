import csv


def test_csv_records(sample_csv_file):
    with open(sample_csv_file, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        rows = list(reader)
    assert len(rows) == 2
    assert rows[0]["name"] == "Rahul"
