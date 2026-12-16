import os
import subprocess
import sys
import tempfile
import unittest

from main import LINE


class EntryTest(unittest.TestCase):
    def test_gate_one_line_1_to_200(self):
        self.assertTrue(1 <= len(LINE) <= 200)
        self.assertNotIn("\n", LINE)
        self.assertTrue(LINE.strip())

    def test_criterion1_printer_excuse_anchor(self):
        low = LINE.lower()
        self.assertIn("i jammed five minutes before deadline", low)
        self.assertIn("my last sheet", low)

    def test_receipt_chain_punch_last(self):
        low = LINE.lower()
        self.assertIn("copier won custody", low)
        self.assertTrue(low.endswith("weekends."))

    def test_clean_no_brands_links(self):
        low = LINE.lower()
        for bad in ("http", "www.", ".com", "hp", "canon", "epson"):
            self.assertNotIn(bad, low)

    def test_anti_saturated_clusters(self):
        low = LINE.lower()
        for word in ("hostage", "panic", "final_v", "staple",
                     "replacement", "toner", "fainted"):
            self.assertNotIn(word, low)

    def test_grader_sim_exact_line(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            # main.py writes /output when writable, else ./entry.txt;
            # run in tmp so the fallback lands there if needed.
            r = subprocess.run(
                [sys.executable, "-P", "-s",
                 os.path.join(os.path.dirname(__file__), "main.py")],
                cwd=tmp, env=env, capture_output=True, text=True)
            self.assertEqual(r.returncode, 0, r.stderr)
            candidates = [os.path.join(tmp, "entry.txt"),
                          "/output/entry.txt"]
            found = [p for p in candidates if os.path.exists(p)]
            self.assertTrue(found)
            with open(found[0], encoding="utf-8") as fh:
                self.assertEqual(fh.read().strip(), LINE)


if __name__ == "__main__":
    unittest.main()
