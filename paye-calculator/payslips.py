"""Print monthly PAYE for every employee.

Usage: python payslips.py staff.csv
"""
import csv
import sys
from decimal import ROUND_HALF_UP, Decimal

from payroll.relief import taxable_income
from payroll.tax import annual_tax


def main():
    with open(sys.argv[1], newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            gross = Decimal(row["gross_annual"])
            taxable = taxable_income(gross)
            monthly = (annual_tax(taxable) / 12).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
            print(f"{row['name']:<14} gross/month={gross / 12:>12,.2f}  taxable/yr={taxable:>14,.2f}  PAYE/month={monthly:>10,.2f}")


if __name__ == "__main__":
    main()
