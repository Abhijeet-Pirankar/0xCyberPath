#!/usr/bin/env python3
"""
Simple port scanner for learning purposes.
Usage: python3 port_scanner.py <target-ip>
"""
import socket
import sys

def scan_port(host, port):
    try:
        s = socket.socket()
        s.settimeout(0.5)
        s.connect((host, port))
        s.close()
        return True
    except Exception:
        return False

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 port_scanner.py <target-ip>")
        return
    host = sys.argv[1]
    common_ports = [21, 22, 23, 25, 53, 80, 110, 143, 443, 3306, 8080]
    print(f"Scanning {host}...")
    for port in common_ports:
        if scan_port(host, port):
            print(f"[OPEN] {port}")

if __name__ == "__main__":
    main()
