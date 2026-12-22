"""Print each POS terminal's settlement for the day.

Usage: python settle_report.py transactions.csv
"""
import sys

from pos.loader import load_transactions
from pos.settlement import settle


def main():
    totals = settle(load_transactions(sys.argv[1]))
    for terminal in sorted(totals):
        t = totals[terminal]
        print(f"{terminal:<7} txns={t['count']:>2}  gross={t['gross']:>12,.2f}  fees={t['fees']:>9,.2f}  net={t['net']:>12,.2f}")


if __name__ == "__main__":
    main()
