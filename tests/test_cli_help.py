import subprocess
import sys
import unittest


class TestCliHelp(unittest.TestCase):
    def test_help_flag(self) -> None:
        result = subprocess.run(
            [sys.executable, "-m", "tls_expiry_report", "--help"],
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, msg=result.stderr)
        self.assertIn("usage", result.stdout.lower())


if __name__ == "__main__":
    unittest.main()
