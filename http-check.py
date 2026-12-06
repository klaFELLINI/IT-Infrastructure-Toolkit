#!/usr/bin/env python3
"""Check a single HTTP(S) endpoint without following redirects."""

import argparse
import http.client
import math
import sys
import time
from urllib.parse import urlsplit


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="HTTP or HTTPS URL without credentials")
    parser.add_argument("--timeout", type=float, default=5, help="socket timeout in seconds (default: 5)")
    parser.add_argument("--expect", type=int, default=200, help="expected HTTP status (default: 200)")
    args = parser.parse_args()
    if not math.isfinite(args.timeout) or args.timeout <= 0:
        parser.error("--timeout must be a finite positive number")
    if not 100 <= args.expect <= 599:
        parser.error("--expect must be between 100 and 599")

    try:
        url = urlsplit(args.url)
        host, port = url.hostname, url.port
    except ValueError:
        parser.error("invalid URL")
    if url.scheme not in ("http", "https") or not host or url.username is not None:
        parser.error("provide an HTTP(S) URL without credentials")
    target = url.path or "/"
    if url.query:
        target += "?" + url.query
    connection_class = http.client.HTTPSConnection if url.scheme == "https" else http.client.HTTPConnection
    connection = connection_class(host, port, timeout=args.timeout)
    start = time.monotonic()
    try:
        connection.request("GET", target, headers={"User-Agent": "IT-Infrastructure-Toolkit"})
        status = connection.getresponse().status
    except (OSError, ValueError, http.client.HTTPException) as error:
        print(f"HTTP check failed ({type(error).__name__})", file=sys.stderr)
        return 1
    finally:
        connection.close()

    elapsed_ms = (time.monotonic() - start) * 1000
    print(f"HTTP {status}, expected {args.expect}, headers received in {elapsed_ms:.0f} ms")
    return 0 if status == args.expect else 1


if __name__ == "__main__":
    sys.exit(main())
