import subprocess
import sys
import unittest
from importlib.metadata import version


class VersionTest(unittest.TestCase):
    def test_version_without_a_subcommand(self):
        result = subprocess.run(
            [sys.executable, "-m", "dsider", "--version"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout.strip(), f"dsider {version('dsider')}")
