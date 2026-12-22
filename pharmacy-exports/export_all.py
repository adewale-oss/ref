"""Write the three pharmacy reports into a folder.

Usage: python export_all.py OUTPUT_FOLDER
"""
import json
import os
import sys

from exports.reports import export_expiring, export_low_stock, export_sales


def main():
    out = sys.argv[1]
    os.makedirs(out, exist_ok=True)
    with open("sales.json", encoding="utf-8") as f:
        sales = json.load(f)
    with open("stock.json", encoding="utf-8") as f:
        stock = json.load(f)
    export_sales(sales, os.path.join(out, "sales.csv"))
    export_low_stock(stock, os.path.join(out, "low_stock.csv"))
    export_expiring(stock, os.path.join(out, "expiring.csv"), "2027-04-01")
    print(f"3 reports written to {out}")


if __name__ == "__main__":
    main()
