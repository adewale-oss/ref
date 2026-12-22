from decimal import Decimal


def taxable_income(gross):
    gross = Decimal(str(gross))
    relief = max(Decimal("200000"), gross * Decimal("0.01")) + gross * Decimal("0.20")
    pension = gross * Decimal("0.08")
    return max(gross - relief - pension, Decimal("0"))
