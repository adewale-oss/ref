import csv
from decimal import Decimal


def export_sales(sales, path):
    totals = {}
    for s in sales:
        qty, revenue = totals.get(s["drug"], (0, Decimal("0")))
        totals[s["drug"]] = (qty + s["qty"], revenue + s["qty"] * Decimal(s["unit_price"]))
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Drug", "Qty", "Revenue"])
        total_qty, total_revenue = 0, Decimal("0")
        for drug in sorted(totals):
            qty, revenue = totals[drug]
            writer.writerow([drug, qty, f"{revenue:.2f}"])
            total_qty += qty
            total_revenue += revenue
        writer.writerow(["TOTAL", total_qty, f"{total_revenue:.2f}"])


def export_low_stock(stock, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Drug", "Qty", "Reorder level"])
        count = 0
        for item in sorted(stock, key=lambda i: i["drug"]):
            if item["qty"] <= item["reorder_level"]:
                writer.writerow([item["drug"], item["qty"], item["reorder_level"]])
                count += 1
        writer.writerow(["TOTAL", count, ""])


def export_expiring(stock, path, before):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Drug", "Expiry", "Qty", "Stock value"])
        total = Decimal("0")
        for item in sorted(stock, key=lambda i: i["expiry"]):
            if item["expiry"] < before:
                value = item["qty"] * Decimal(item["unit_cost"])
                writer.writerow([item["drug"], item["expiry"], item["qty"], f"{value:.2f}"])
                total += value
        writer.writerow(["TOTAL", "", "", f"{total:.2f}"])
