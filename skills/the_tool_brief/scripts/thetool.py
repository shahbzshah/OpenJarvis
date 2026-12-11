#!/usr/bin/env python3
"""Fetch The-Tool for Jarvis.

Usage: thetool.py brief | scan ["keyword one|keyword two"]
Reads THE_TOOL_API_KEY from the environment (passed through by the
shell_exec step). Prints the endpoint's JSON response and nothing else.
Never prints the key.
"""
import json
import os
import sys
import urllib.error
import urllib.request

BASE = "https://app-green-ten-35.vercel.app"
KEY = os.environ.get("THE_TOOL_API_KEY", "")


def call(method, path, body=None):
    if not KEY:
        print("ERROR: THE_TOOL_API_KEY is not set in the Jarvis server environment.")
        sys.exit(1)
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(
        BASE + path,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {KEY}",
            "Content-Type": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=240) as resp:
            print(resp.read().decode())
    except urllib.error.HTTPError as exc:
        print(f"ERROR: The-Tool returned HTTP {exc.code}: {exc.read().decode()[:300]}")
        sys.exit(1)
    except Exception as exc:  # noqa: BLE001 - report and fail, never hang
        print(f"ERROR: could not reach The-Tool: {exc}")
        sys.exit(1)


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "brief"
    if mode == "brief":
        call("GET", "/api/jarvis/brief")
    elif mode == "scan":
        raw = sys.argv[2] if len(sys.argv) > 2 else ""
        # Empty, or an unrendered {keywords} placeholder, means "default".
        keywords = (
            [k.strip() for k in raw.split("|") if k.strip()]
            if raw and not raw.startswith("{")
            else None
        )
        call("POST", "/api/jarvis/scan", {"keywords": keywords} if keywords else {})
    else:
        print(f"ERROR: unknown mode {mode!r}")
        sys.exit(1)


if __name__ == "__main__":
    main()
