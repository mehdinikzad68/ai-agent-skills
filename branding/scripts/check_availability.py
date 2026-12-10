#!/usr/bin/env python3
"""Domain/handle availability screening. Stdlib only, JSON output.

Three-state verdicts only: available / taken / unclear. Network errors,
403/429 and ambiguous answers are always "unclear" — never converted into
a verdict. Candidate names are sent to whois/RDAP/GitHub/npm/Telegram;
nothing else leaves the machine and nothing is registered.
"""
import argparse
import json
import re
import socket
import sys
import urllib.error
import urllib.request
from datetime import datetime, timezone

LABEL_RE = re.compile(r"^[a-z0-9]([a-z0-9-]*[a-z0-9])?$")
DEFAULT_TLDS = ["ir", "com", "co", "io", "ai", "app", "dev", "net", "org"]


def validate_label(name, tld):
    """Return an error string, or None when the label is registrable-shaped."""
    if not LABEL_RE.match(name or "") or "--" in name:
        return "label must be Latin letters/digits with single internal hyphens"
    if tld == "ir" and not (3 <= len(name) <= 63):
        return ".ir label must be 3-63 characters (IRNIC rule)"
    if len(name) > 63:
        return "label must be at most 63 characters"
    return None


def http_status(url, opener=None):
    """HTTP status code, or None on any network failure."""
    opener = opener or urllib.request.urlopen
    req = urllib.request.Request(url, headers={"User-Agent": "branding-skill-check/1.0"})
    try:
        with opener(req, timeout=15) as resp:
            return resp.status, resp.read(65536).decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        return exc.code, ""
    except Exception:
        return None, ""


def rdap_status(name, tld, opener=None):
    code, _ = http_status(f"https://rdap.org/domain/{name}.{tld}", opener)
    if code == 404:
        return "available", "RDAP 404"
    if code == 200:
        return "taken", "RDAP 200"
    return "unclear", f"RDAP {code if code else 'network error'}"


def whois_ir(name, connector=None):
    """Conservative .ir whois interpretation; ambiguity is unclear."""
    connector = connector or socket.create_connection
    try:
        with connector(("whois.nic.ir", 43), timeout=15) as sock:
            sock.sendall(f"{name}.ir\r\n".encode())
            chunks = []
            while True:
                data = sock.recv(4096)
                if not data:
                    break
                chunks.append(data)
        text = b"".join(chunks).decode("utf-8", "replace").lower()
    except Exception as exc:
        return "unclear", f"whois error: {type(exc).__name__}"
    if "no entries found" in text or "%error:101" in text:
        return "available", "whois: no entries"
    if "not available for registration" in text:
        return "taken", "whois: not available for registration"
    if "domain:" in text and "holder" in text:
        return "taken", "whois: registered holder present"
    return "unclear", "whois: ambiguous answer"


def check_domain(name, tld, opener=None, connector=None):
    error = validate_label(name, tld)
    if error:
        return {"domain": f"{name}.{tld}", "status": "unclear", "evidence": f"invalid: {error}"}
    if tld == "ir":
        status, evidence = whois_ir(name, connector)
    else:
        status, evidence = rdap_status(name, tld, opener)
    return {"domain": f"{name}.{tld}", "status": status, "evidence": evidence}


def check_handle(name, platform, opener=None):
    if platform == "instagram":
        return {"platform": platform, "handle": name, "status": "unclear",
                "evidence": "script cannot judge Instagram; check in a browser"}
    if platform == "telegram":
        code, body = http_status(f"https://t.me/{name}", opener)
        if code == 200 and "tgme_page_title" in body:
            return {"platform": platform, "handle": name, "status": "taken", "evidence": "public profile found"}
        return {"platform": platform, "handle": name, "status": "unclear",
                "evidence": "no public profile found; verify in app"}
    urls = {
        "github": f"https://github.com/{name}",
        "npm": f"https://registry.npmjs.org/{name}",
        "pypi": f"https://pypi.org/project/{name}/",
    }
    if platform not in urls:
        return {"platform": platform, "handle": name, "status": "unclear", "evidence": "unknown platform"}
    code, _ = http_status(urls[platform], opener)
    if code == 404:
        status = "available"
    elif code == 200:
        status = "taken"
    else:
        status = "unclear"
    return {"platform": platform, "handle": name, "status": status,
            "evidence": f"HTTP {code if code else 'network error'}"}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("name", help="Latin label / handle to check")
    parser.add_argument("--tlds", default=",".join(DEFAULT_TLDS))
    parser.add_argument("--handles", default="")
    args = parser.parse_args(argv)
    name = args.name.strip().lower()
    result = {
        "name": name,
        "checked_at": datetime.now(timezone.utc).isoformat(),
        "domains": [check_domain(name, t.strip().lower())
                    for t in args.tlds.split(",") if t.strip()],
        "handles": [check_handle(name, h.strip().lower())
                    for h in args.handles.split(",") if h.strip()],
        "note": "Screening only; unclear means unverified, and available is not a registration guarantee.",
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
