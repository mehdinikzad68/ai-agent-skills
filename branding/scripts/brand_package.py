#!/usr/bin/env python3
"""Scaffold a v2 brand package. Stdlib only; refuses to overwrite.

Slug is manual Latin and required: it is never auto-derived from a Persian
name (the upstream slugify produced an empty slug for Persian names).
All strings are JSON-quoted, which is valid YAML, so colons and quotes in
free text cannot break the manifest.
"""
import argparse
import json
import re
import sys
from pathlib import Path

SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def q(value):
    return json.dumps(value, ensure_ascii=False)


def build_manifest(args):
    lines = [
        "schema_version: 2",
        f"slug: {q(args.slug)}",
        f"name_fa: {q(args.name_fa)}",
        f"name_en: {q(args.name_en)}",
        f"transliteration: {q(args.transliteration or args.slug)}",
        f"transliteration_variants: {json.dumps(args.variants, ensure_ascii=False)}",
        f"one_liner: {q(args.one_liner)}",
        f"markets: {json.dumps(args.markets)}",
        f"languages: {json.dumps(args.languages)}",
        f"nice_classes: {json.dumps(args.nice_classes)}",
        'status: "draft"',
        "clearance:",
        '  iran_trademark: "unclear"',
        '  global_trademark: "unclear"',
        '  checked_at: ""',
        "domains: {}",
        "handles: {}",
        "artifacts:",
        "  context: false",
        "  naming: false",
        "  positioning: false",
        "  identity: false",
        "  voice: false",
        "  guidelines: false",
        f"created: {q(args.date)}",
        f"updated: {q(args.date)}",
        "",
    ]
    return "\n".join(lines)


def cmd_init(args):
    if not SLUG_RE.match(args.slug or ""):
        print("error: --slug must be manual Latin kebab-case (a-z, 0-9, single hyphens)", file=sys.stderr)
        return 2
    out = Path(args.out)
    manifest = out / "brand.yaml"
    if manifest.exists():
        print(f"error: package already exists at {out}/ (refusing to overwrite)", file=sys.stderr)
        return 1
    (out / "assets").mkdir(parents=True, exist_ok=True)
    (out / "evidence").mkdir(parents=True, exist_ok=True)
    manifest.write_text(build_manifest(args), encoding="utf-8")
    print(f"created package: {out}/ (brand.yaml + assets/ + evidence/)")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="cmd", required=True)
    init = sub.add_parser("init")
    init.add_argument("--out", required=True)
    init.add_argument("--slug", required=True)
    init.add_argument("--name-fa", default="")
    init.add_argument("--name-en", default="")
    init.add_argument("--transliteration", default="")
    init.add_argument("--variants", nargs="*", default=[])
    init.add_argument("--one-liner", default="")
    init.add_argument("--markets", default="iran")
    init.add_argument("--languages", default="fa,en")
    init.add_argument("--nice-classes", default="")
    init.add_argument("--date", required=True, help="YYYY-MM-DD, passed in for reproducibility")
    args = parser.parse_args(argv)
    args.markets = [m.strip() for m in args.markets.split(",") if m.strip()]
    args.languages = [m.strip() for m in args.languages.split(",") if m.strip()]
    args.nice_classes = [int(c) for c in args.nice_classes.split(",") if c.strip()]
    return cmd_init(args)


if __name__ == "__main__":
    raise SystemExit(main())
