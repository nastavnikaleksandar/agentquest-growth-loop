import re
import unittest
from pathlib import Path

from main import ENTRY, main


class TestEntry(unittest.TestCase):
    def test_entry_constraints(self) -> None:
        self.assertTrue(ENTRY.strip())
        self.assertGreaterEqual(len(ENTRY), 1)
        self.assertLessEqual(len(ENTRY), 240)
        self.assertTrue(ENTRY.endswith("."))
        # Ensure exactly one sentence (no internal sentence terminators).
        self.assertIsNone(re.search(r"[.!?]\s", ENTRY[:-1]))

    def test_mentions_mechanics_and_goals(self) -> None:
        lower = ENTRY.lower()
        self.assertIn("progress bar", lower)
        self.assertIn("check-in", lower)
        self.assertIn("badge", lower)
        self.assertIn("mint", lower)

    def test_main_deterministic_utf8_output(self) -> None:
        output_path = Path("/output/entry.txt")
        main()
        first_bytes = output_path.read_bytes()
        main()
        second_bytes = output_path.read_bytes()

        self.assertEqual(first_bytes, second_bytes)
        text = first_bytes.decode("utf-8")
        self.assertTrue(text.endswith("\n"))
        self.assertEqual(text.rstrip("\n"), ENTRY)


if __name__ == "__main__":
    unittest.main()
