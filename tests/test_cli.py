"""Command-line integration tests for Text Cleaner."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "cleaner.py"


class CommandLineTests(unittest.TestCase):
    def run_cli(self, *args, input_text=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            input=input_text,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_reads_from_standard_input(self):
        result = self.run_cli(input_text="one   two\n\n\nthree")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "one two\n\nthree\n")
        self.assertEqual(result.stderr, "")

    def test_reads_input_file(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.txt"
            source.write_text("one   two", encoding="utf-8")

            result = self.run_cli(str(source))

        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "one two\n")

    def test_writes_output_file(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input.txt"
            destination = Path(directory) / "cleaned.txt"
            source.write_text("one   two", encoding="utf-8")

            result = self.run_cli(str(source), "--output", str(destination))

            self.assertEqual(result.returncode, 0)
            self.assertEqual(destination.read_text(encoding="utf-8"), "one two\n")
            self.assertEqual(result.stdout, "")

    def test_missing_input_file_returns_error(self):
        result = self.run_cli("this-file-does-not-exist.txt")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(result.stdout, "")
        self.assertIn("Error:", result.stderr)


if __name__ == "__main__":
    unittest.main()
