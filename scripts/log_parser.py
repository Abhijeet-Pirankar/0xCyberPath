#!/usr/bin/env python3
"""
Simple Log Parser — counts keywords in a log file.
Usage: python3 log_parser.py <logfile>
"""
import sys

KEYWORDS = [
    "Failed password",
    "denied",
    "ERROR",
    "404",
    "AccessDenied",
    "Unauthorized",
]

def analyze(path):
    counts = {k: 0 for k in KEYWORDS}
    total = 0

    try:
        with open(path, "r", errors="ignore") as f:
            for line in f:
                total += 1
                for k in KEYWORDS:
                    if k.lower() in line.lower():
                        counts[k] += 1
    except FileNotFoundError:
        print(f"File not found: {path}")
        return

    print(f"Total lines: {total}")
    print("\nKeyword counts:")
    for k, v in counts.items():
        print(f"  {k}: {v}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 log_parser.py <logfile>")
        sys.exit(1)
    analyze(sys.argv[1])
