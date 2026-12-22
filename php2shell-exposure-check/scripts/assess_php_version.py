#!/usr/bin/env python3
"""Offline PHP2Shell upstream-version triage; not a live vulnerability scanner."""

import argparse
import json
import re

BASELINE_DATE = "2026-10-21"
FIXED = {(8, 2): 35, (8, 3): 36, (8, 4): 27, (8, 5): 12}
ADVISORIES = {
    "CVE-2026-109618": "https://github.com/php/php-src/security/advisories/GHSA-w8hw-w9fx-j79w",
    "CVE-2026-109619": "https://github.com/php/php-src/security/advisories/GHSA-6wmf-4rv5-p3rp",
}


def assess(version, provenance="unknown"):
    result = {
        "input_version": version,
        "provenance": provenance,
        "baseline_date": BASELINE_DATE,
        "classification": "needs_verification",
        "reason": "",
        "cves": list(ADVISORIES),
        "advisories": ADVISORIES,
        "host_verdict": "not_determined",
    }
    if provenance != "upstream":
        result["reason"] = (
            "Establish exact build/package provenance and vendor fixes for both CVEs; "
            "do not apply upstream version thresholds to backported packages."
        )
        return result
    match = re.fullmatch(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)", version)
    if not match:
        result["reason"] = "Not a plain stable upstream x.y.z version; inspect build provenance."
        return result
    major, minor, patch = map(int, match.groups())
    minimum = FIXED.get((major, minor))
    if minimum is None:
        result["reason"] = (
            "Branch outside the verified upstream baseline; obtain current upstream/vendor "
            "guidance. Legacy and future branches are not presumed safe."
        )
        return result
    result["baseline_fixed_release"] = f"{major}.{minor}.{minimum}"
    if patch < minimum:
        result["classification"] = "affected_upstream_version"
        result["reason"] = "Below the fixed release in this upstream branch for both CVEs."
    else:
        result["classification"] = "meets_baseline_upstream_fix"
        result["reason"] = (
            "Meets the baseline branch threshold; verify current advisories, authentic build, "
            "serving SAPI and every worker/replica before calling a deployment patched."
        )
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", required=True, help="Exact version; do not strip vendor suffixes")
    parser.add_argument("--provenance", choices=("unknown", "upstream", "vendor"), default="unknown")
    args = parser.parse_args()
    print(json.dumps(assess(args.version, args.provenance), indent=2))


if __name__ == "__main__":
    main()
