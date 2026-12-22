"""Print this month's water bill for every account.

Usage: python billing_run.py readings.csv
"""
import sys
from decimal import Decimal

from billing.bill import compute_bill
from billing.readings import load_readings


def main():
    grand = Decimal("0")
    for account, category, usage in load_readings(sys.argv[1]):
        try:
            charge, vat = compute_bill(category, usage)
        except ValueError as exc:
            print(f"{account:<8} SKIPPED  {exc}")
            continue
        total = charge + vat
        grand += total
        print(f"{account:<8} {category:<11} {usage:>4} m3  charge={charge:>11,.2f}  VAT={vat:>9,.2f}  total={total:>11,.2f}")
    print(f"Grand total: NGN {grand:,.2f}")


if __name__ == "__main__":
    main()
