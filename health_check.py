#!/usr/bin/env python3
"""Monitor website uptime: checks URLs, logs status, optional desktop alerts."""

import argparse
import csv
import time
from datetime import datetime
from pathlib import Path

import requests

LOG_FILE = Path(__file__).parent / "uptime_log.csv"


def check_url(url: str, timeout: float) -> tuple[bool, int | str, float]:
    """Return (ok, status_code_or_error, response_seconds)."""
    start = time.monotonic()
    try:
        r = requests.get(url, timeout=timeout, allow_redirects=True,
                         headers={"User-Agent": "site-health-monitor/1.0"})
        elapsed = time.monotonic() - start
        return r.status_code < 400, r.status_code, elapsed
    except requests.exceptions.RequestException as e:
        return False, type(e).__name__, time.monotonic() - start


def log_row(url: str, ok: bool, status, seconds: float):
    new_file = not LOG_FILE.exists()
    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        if new_file:
            writer.writerow(["timestamp", "url", "status", "up", "response_s"])
        writer.writerow([datetime.now().isoformat(timespec="seconds"),
                         url, status, "UP" if ok else "DOWN", f"{seconds:.2f}"])


def main():
    parser = argparse.ArgumentParser(description="Check website uptime")
    parser.add_argument("urls", nargs="+", help="URLs to monitor")
    parser.add_argument("-t", "--timeout", type=float, default=10,
                        help="Request timeout in seconds (default: 10)")
    parser.add_argument("--watch", type=int, metavar="SECONDS",
                        help="Keep checking every N seconds until Ctrl+C")
    parser.add_argument("--no-log", action="store_true", help="Skip CSV logging")
    args = parser.parse_args()

    urls = [u if u.startswith(("http://", "https://")) else "https://" + u
            for u in args.urls]

    while True:
        print(f"\n{datetime.now():%Y-%m-%d %H:%M:%S}")
        for url in urls:
            ok, status, seconds = check_url(url, args.timeout)
            mark = "UP  " if ok else "DOWN"
            print(f"  [{mark}] {url:<45} {status!s:<20} {seconds:.2f}s")
            if not args.no_log:
                log_row(url, ok, status, seconds)

        if not args.watch:
            break
        try:
            time.sleep(args.watch)
        except KeyboardInterrupt:
            print("\nStopped.")
            break


if __name__ == "__main__":
    main()
