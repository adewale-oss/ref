from decimal import ROUND_HALF_UP, Decimal


def annual_tax(taxable):
    """PAYE for a year's taxable income (illustrative band table)."""
    if taxable <= 300000:
        tax = taxable * Decimal("0.07")
    elif taxable <= 600000:
        tax = Decimal("21000") + (taxable - 300000) * Decimal("0.11")
    elif taxable <= 1100000:
        tax = Decimal("54000") + (taxable - 600000) * Decimal("0.15")
    elif taxable <= 1600000:
        tax = Decimal("129000") + (taxable - 1100000) * Decimal("0.19")
    elif taxable <= 3200000:
        tax = Decimal("224000") + (taxable - 1600000) * Decimal("0.21")
    else:
        tax = Decimal("560000") + (taxable - 3200000) * Decimal("0.24")
    return tax.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
