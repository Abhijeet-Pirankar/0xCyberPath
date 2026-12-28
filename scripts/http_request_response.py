#!/usr/bin/env python3
"""
Simple HTTP Request/Response demo.
Usage: python3 http_request_response.py <url>
"""
import sys
import requests

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 http_request_response.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    print(f"[REQUEST] GET {url}")

    try:
        r = requests.get(url, timeout=10, headers={"User-Agent": "0xCyberPath-Lab/1.0"})
    except Exception as e:
        print(f"[ERROR] {e}")
        return

    print(f"[RESPONSE] Status: {r.status_code}")
    print("\n--- Response Headers ---")
    for k, v in r.headers.items():
        print(f"{k}: {v}")

    print("\n--- Response Body (first 500 chars) ---")
    print(r.text[:500])

if __name__ == "__main__":
    main()
