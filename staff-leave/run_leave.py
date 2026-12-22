"""Print every employee's 2026 leave balance.

Usage: python run_leave.py staff_leave.csv
"""
import sys

from leave.report import leave_report


def main():
    for line in leave_report(sys.argv[1]):
        print(line)


if __name__ == "__main__":
    main()
