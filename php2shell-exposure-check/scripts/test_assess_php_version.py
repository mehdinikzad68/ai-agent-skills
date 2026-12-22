#!/usr/bin/env python3
"""Offline regression tests. Makes no network requests."""

import unittest

from assess_php_version import FIXED, assess


class VersionTriageTests(unittest.TestCase):
    def test_each_supported_branch_boundary(self):
        for (major, minor), patch in FIXED.items():
            for delta, expected in (
                (-1, "affected_upstream_version"),
                (0, "meets_baseline_upstream_fix"),
                (1, "meets_baseline_upstream_fix"),
            ):
                with self.subTest(branch=(major, minor), delta=delta):
                    result = assess(f"{major}.{minor}.{patch + delta}", "upstream")
                    self.assertEqual(result["classification"], expected)
                    self.assertEqual(result["host_verdict"], "not_determined")

    def test_numeric_not_lexical_comparison(self):
        self.assertEqual(assess("8.3.9", "upstream")["classification"], "affected_upstream_version")
        self.assertEqual(assess("8.3.100", "upstream")["classification"], "meets_baseline_upstream_fix")

    def test_vendor_and_unknown_are_not_upstream(self):
        for provenance in ("unknown", "vendor"):
            for version in ("8.3.6-0ubuntu0.24.04.13", "8.1.2-1ubuntu2.28", "8.5.12"):
                with self.subTest(version=version, provenance=provenance):
                    self.assertEqual(assess(version, provenance)["classification"], "needs_verification")

    def test_no_implicit_suffix_or_branch_assumptions(self):
        versions = (
            "8.5.12RC1", "8.5.12-dev", "8.3.6-0ubuntu0.24.04.13", "PHP 8.5.12",
            "8.3", "latest", "", "8.5.12\n", "08.5.12", "5.4.0", "7.4.33",
            "8.1.99", "8.6.0", "9.0.0",
        )
        for version in versions:
            with self.subTest(version=version):
                self.assertEqual(assess(version, "upstream")["classification"], "needs_verification")

    def test_unknown_is_default(self):
        self.assertEqual(assess("8.3.35")["classification"], "needs_verification")


if __name__ == "__main__":
    unittest.main()
