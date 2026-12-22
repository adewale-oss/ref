import csv
from datetime import date
from decimal import ROUND_HALF_UP, Decimal


def leave_report(path, year=2026):
    lines = []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            start = date.fromisoformat(row["start_date"])
            if start.year < year:
                months = 12
            elif start.year == year:
                months = 12 - start.month + 1
            else:
                months = 0
            entitlement = (Decimal("20") * months / 12 * 2).quantize(Decimal("1"), rounding=ROUND_HALF_UP) / 2
            carried = min(Decimal(row["carried_over"]), Decimal("5"))
            taken = Decimal(row["taken"])
            balance = entitlement + carried - taken
            flag = "  OVERDRAWN" if balance < 0 else ""
            lines.append(
                f"{row['name']:<15} entitled={entitlement:>5.1f}  carried={carried:>4.1f}  "
                f"taken={taken:>4.1f}  balance={balance:>5.1f}{flag}"
            )
    return lines
