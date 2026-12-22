from decimal import ROUND_HALF_UP, Decimal


def settle(rows):
    totals = {}
    for row in rows:
        channel = row["channel"].strip().lower()
        amount = Decimal(row["amount"])
        if channel == "card":
            fee = min(amount * Decimal("0.005"), Decimal("1000"))
        elif channel == "transfer":
            fee = Decimal("50") if amount < Decimal("10000") else Decimal("100")
        elif channel == "ussd":
            fee = max(amount * Decimal("0.01"), Decimal("20"))
        elif channel == "cash":
            fee = Decimal("0")
        else:
            continue
        fee = fee.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        t = totals.setdefault(row["terminal"], {"count": 0, "gross": Decimal("0"), "fees": Decimal("0")})
        t["count"] += 1
        t["gross"] += amount
        t["fees"] += fee
    for t in totals.values():
        t["net"] = t["gross"] - t["fees"]
    return totals
