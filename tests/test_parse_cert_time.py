import datetime as dt
import unittest

from tls_expiry_report.core import parse_cert_time


class TestParseCertTime(unittest.TestCase):
    def test_parse(self) -> None:
        parsed = parse_cert_time("Jun  1 12:00:00 2026 GMT")
        self.assertEqual(parsed.tzinfo, dt.timezone.utc)
        self.assertEqual(parsed.year, 2026)
        self.assertEqual(parsed.month, 6)
        self.assertEqual(parsed.day, 1)


if __name__ == "__main__":
    unittest.main()
