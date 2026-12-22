from decimal import ROUND_HALF_UP, Decimal

KOBO = Decimal("0.01")


def compute_bill(category, usage):
    """Return (charge, vat) in naira for one account's monthly usage in m3."""
    if category == "residential":
        billed = max(usage, Decimal("5"))
        charge = Decimal("500") + billed * Decimal("180")
    elif category == "commercial":
        billed = max(usage, Decimal("20"))
        charge = Decimal("1500") + billed * Decimal("350")
    elif category == "industrial":
        billed = max(usage, Decimal("100"))
        charge = Decimal("5000") + billed * Decimal("420")
    else:
        raise ValueError(f"unknown category: {category}")
    vat = charge * Decimal("0.075")
    return charge.quantize(KOBO, rounding=ROUND_HALF_UP), vat.quantize(KOBO, rounding=ROUND_HALF_UP)
