import csv
from decimal import Decimal


def load_readings(path):
    readings = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            usage = Decimal(row["current"]) - Decimal(row["previous"])
            if usage < 0:
                continue
            readings.append((row["account"], row["category"], usage))
    return readings
