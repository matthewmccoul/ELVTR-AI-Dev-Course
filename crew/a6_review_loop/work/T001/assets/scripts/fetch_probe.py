#!/usr/bin/env python3
"""Probe a free itch.io asset page: list candidate download links (no login, no payment).

Standard library only. Prints findings; downloads nothing except the HTML pages.
"""
import re
import sys
import urllib.request

PAGES = [
    "https://quaternius.itch.io/universal-base-characters/purchase",
]

UA = "Mozilla/5.0 (asset-curator probe; standard library)"


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.status, resp.headers.get("Content-Type", ""), resp.read()


def main():
    for url in PAGES:
        try:
            status, ctype, body = fetch(url)
        except Exception as exc:  # report, do not hide
            print("FETCH FAILED", url, type(exc).__name__, str(exc)[:200])
            continue
        text = body.decode("utf-8", errors="replace")
        print("URL", url, "status", status, "type", ctype, "bytes", len(body))
        links = sorted(set(re.findall(r'href="([^"]*(?:file|download|upload)[^"]*)"', text)))
        for link in links[:60]:
            print("LINK", link)
        forms = re.findall(r'<form[^>]*action="([^"]*)"', text)
        for f in sorted(set(forms))[:20]:
            print("FORM", f)
        csrf = re.findall(r'name="csrf_token" value="([^"]*)"', text)
        print("CSRF_PRESENT", bool(csrf))
    return 0


if __name__ == "__main__":
    sys.exit(main())
