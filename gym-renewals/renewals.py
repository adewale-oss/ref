"""Print every member's status and renewal price.

Usage: python renewals.py members.json
"""
import json
import sys
from collections import Counter

from members.status import renewal_due, status


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        members = json.load(f)
    counts = Counter()
    for m in members:
        s = status(m)
        counts[s] += 1
        print(f"{m['name']:<13} {m['plan']:<9} {m['expires']}  {s:<13} due NGN {renewal_due(m):>10,.2f}")
    print(", ".join(f"{k}: {v}" for k, v in sorted(counts.items())))


if __name__ == "__main__":
    main()
