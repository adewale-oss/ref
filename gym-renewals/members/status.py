from datetime import date, timedelta
from decimal import Decimal

PRICES = {"monthly": Decimal("15000"), "quarterly": Decimal("40000"), "annual": Decimal("150000")}


def status(member):
    expiry = date.fromisoformat(member["expires"])
    today = date.today()
    if today < expiry - timedelta(days=7):
        return "active"
    if today <= expiry:
        return "expiring soon"
    if today <= expiry + timedelta(days=5):
        return "grace period"
    return "lapsed"


def renewal_due(member):
    price = PRICES[member["plan"]]
    if status(member) == "grace period":
        price = price * Decimal("1.10")
    return price.quantize(Decimal("0.01"))
