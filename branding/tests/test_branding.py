import io
import sys
import tempfile
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import brand_package
import check_availability as ca

try:
    import yaml
except ImportError:
    yaml = None


class FakeResponse:
    def __init__(self, status, body=b""):
        self.status = status
        self._body = body

    def read(self, _n=-1):
        return self._body

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False


def opener_for(code, body=b""):
    def _open(req, timeout=15):
        if code is None:
            raise urllib.error.URLError("down")
        if code >= 400:
            raise urllib.error.HTTPError(req.full_url, code, "err", {}, io.BytesIO(b""))
        return FakeResponse(code, body)
    return _open


class TestPackage(unittest.TestCase):
    def test_persian_name_with_manual_slug_and_colon(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = str(Path(tmp) / "brand")
            rc = brand_package.main([
                "init", "--out", out, "--slug", "hoshdad",
                "--name-fa", "هوش‌داد", "--one-liner", "دستیار حقوقی: پرستاران",
                "--date", "2026-12-10",
            ])
            self.assertEqual(rc, 0)
            text = (Path(out) / "brand.yaml").read_text(encoding="utf-8")
            self.assertIn('slug: "hoshdad"', text)
            if yaml:
                data = yaml.safe_load(text)
                self.assertEqual(data["name_fa"], "هوش‌داد")
                self.assertEqual(data["one_liner"], "دستیار حقوقی: پرستاران")
                self.assertEqual(data["languages"], ["fa", "en"])
            # Refuses overwrite.
            rc2 = brand_package.main(["init", "--out", out, "--slug", "hoshdad", "--date", "2026-12-10"])
            self.assertEqual(rc2, 1)

    def test_empty_or_persian_slug_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            for slug in ["", "هوش‌داد", "-bad", "a--b"]:
                rc = brand_package.main(["init", "--out", tmp, f"--slug={slug}", "--date", "2026-12-10"])
                self.assertEqual(rc, 2, slug)


class TestAvailability(unittest.TestCase):
    def test_ir_label_rules(self):
        self.assertIsNotNone(ca.validate_label("ab", "ir"))          # too short for .ir
        self.assertIsNotNone(ca.validate_label("-abc", "ir"))        # leading hyphen
        self.assertIsNotNone(ca.validate_label("a--b", "ir"))        # doubled hyphen
        self.assertIsNotNone(ca.validate_label("هوشداد", "ir"))      # Persian label
        self.assertIsNone(ca.validate_label("hoshdad", "ir"))

    def test_rdap_three_states(self):
        self.assertEqual(ca.rdap_status("x", "com", opener_for(404))[0], "available")
        self.assertEqual(ca.rdap_status("x", "com", opener_for(200))[0], "taken")
        self.assertEqual(ca.rdap_status("x", "com", opener_for(403))[0], "unclear")
        self.assertEqual(ca.rdap_status("x", "com", opener_for(429))[0], "unclear")
        self.assertEqual(ca.rdap_status("x", "com", opener_for(None))[0], "unclear")

    def test_handles_three_states(self):
        self.assertEqual(ca.check_handle("x", "github", opener_for(404))["status"], "available")
        self.assertEqual(ca.check_handle("x", "github", opener_for(403))["status"], "unclear")
        self.assertEqual(ca.check_handle("x", "instagram", opener_for(404))["status"], "unclear")
        body = b'<div class="tgme_page_title">X</div>'
        self.assertEqual(ca.check_handle("x", "telegram", opener_for(200, body))["status"], "taken")
        self.assertEqual(ca.check_handle("x", "telegram", opener_for(200, b""))["status"], "unclear")

    def test_whois_ir_conservative(self):
        class FakeSock:
            def __init__(self, payload):
                self._payload = payload
                self._sent = False

            def sendall(self, _data):
                pass

            def recv(self, _n):
                if self._sent:
                    return b""
                self._sent = True
                return self._payload

            def __enter__(self):
                return self

            def __exit__(self, *exc):
                return False

        free = lambda addr, timeout=15: FakeSock(b"%ERROR:101: No entries found")
        taken = lambda addr, timeout=15: FakeSock(b"domain: x.ir\nholder: someone")
        vague = lambda addr, timeout=15: FakeSock(b"unexpected answer")
        self.assertEqual(ca.whois_ir("x", free)[0], "available")
        self.assertEqual(ca.whois_ir("x", taken)[0], "taken")
        self.assertEqual(ca.whois_ir("x", vague)[0], "unclear")


if __name__ == "__main__":
    unittest.main()
