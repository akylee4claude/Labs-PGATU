import csv
from pathlib import Path


CSV_PATH = Path(__file__).with_name("applicants.csv")
SCORE_FIELDS = ("rate_r", "rate_m", "rate_i", "rate_s")


def read_applicants():
    with CSV_PATH.open(encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            for field in SCORE_FIELDS:
                row[field] = int(row[field])
            yield row
