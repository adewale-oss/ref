"""Print a loan decision for every applicant.

Usage: python decisions.py applicants.json
"""
import json
import sys

from lending.check import check


def main():
    with open(sys.argv[1], encoding="utf-8") as f:
        applicants = json.load(f)
    for a in applicants:
        approved, reason = check(a)
        verdict = "APPROVED" if approved else "DECLINED"
        print(f"{a['name']:<14} {verdict:<9} {reason}")


if __name__ == "__main__":
    main()
