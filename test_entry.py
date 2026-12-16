"""Gate, anchor, and grader-simulation tests for the cat line."""

import os
import subprocess
import sys
import tempfile
import unittest

from main import LINE


class CatLineTests(unittest.TestCase):
    def test_gate_one_line_inside_cap(self):
        text = LINE.strip()
        self.assertEqual(len(text), 97)
        self.assertTrue(1 <= len(text) <= 120)
        self.assertNotIn("\n", text)
        self.assertEqual(len(text.encode("utf-8")), len(text))

    def test_receipt_chain_anchors(self):
        text = LINE.strip()
        # Exact time first, money receipt, external actor,
        # status reversal, demand, punch in the last words.
        self.assertTrue(text.startswith("3:11am"))
        for anchor in ("locksmith", "your card", "$85", "tip him"):
            self.assertIn(anchor, text)
        self.assertTrue(text.endswith("through the window."))
        # Saturated clusters stay out.
        for banned in ("tuna", "bowl", "hungry", "feed me", "ex "):
            self.assertNotIn(banned, text.lower())

    def test_grader_simulation_clean_interpreter(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = os.path.join(tmp, "entry.txt")
            here = os.path.dirname(os.path.abspath(__file__))
            code = (
                f"import sys; sys.path.insert(0, {here!r})\n"
                "import main\n"
                f"main.LINE and open({out!r}, 'w').write(main.LINE)\n"
            )
            proc = subprocess.run(
                [sys.executable, "-P", "-s", "-c", code],
                cwd=os.path.dirname(os.path.abspath(__file__)),
                capture_output=True,
                text=True,
                timeout=30,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            with open(out, encoding="utf-8") as handle:
                self.assertEqual(handle.read(), LINE)


if __name__ == "__main__":
    unittest.main()
