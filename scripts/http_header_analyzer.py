#!/usr/bin/env python3
"""
HTTP Security Header Analyzer
Usage: python3 http_header_analyzer.py <url>
"""
import sys
import requests

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "Strict-Transport-Security",
    "X-Content-Type-Options",
    "Referrer-Policy",
]

def analyze(url):
    try:
        r = requests.get(url, timeout=10)
    except Exception as e:
        print(f"Error: {e}")
        return

    print(f"URL: {url}")
    print(f"Status: {r.status_code}")
    print("\nSecurity Headers:")
    for h in SECURITY_HEADERS:
        if h in r.headers:
            print(f"[OK] {h}: {r.headers[h]}")
        else:
            print(f"[MISSING] {h}")

    print("\nAll Headers:")
    for k, v in r.headers.items():
        print(f"{k}: {v}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python3 http_header_analyzer.py <url>")
        sys.exit(1)
    analyze(sys.argv[1])
