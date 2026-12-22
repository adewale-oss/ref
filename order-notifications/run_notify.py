"""Send a 'shipped' SMS for every shipped order that has not been notified.

Usage: python run_notify.py orders.json
"""
import json
import sys

from notify.service import notify_orders


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        orders = json.load(f)
    sent = notify_orders(orders)
    print(f"{sent} notifications sent")


if __name__ == "__main__":
    main()
