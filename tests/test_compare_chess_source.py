from __future__ import annotations

import importlib.util
import tempfile
import unittest
import zipfile
from pathlib import Path

MODULE_PATH = Path(__file__).with_name("compare_chess_source.py")
spec = importlib.util.spec_from_file_location("compare_chess_source", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
assert spec and spec.loader
spec.loader.exec_module(module)


class SourceComparisonTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.archive = self.root / "baseline.zip"
        self.candidate = self.root / "candidate.html"
        self.baseline = b"<html>\n<title>Cyber Chess 2</title>\n</html>\n"
        with zipfile.ZipFile(self.archive, "w", compression=zipfile.ZIP_STORED) as z:
            z.writestr(module.MEMBER, self.baseline)

    def tearDown(self):
        self.temp.cleanup()

    def test_identical_candidate_has_no_delta(self):
        self.candidate.write_bytes(self.baseline)
        result = module.compare(self.archive, self.candidate)
        self.assertTrue(result["identical"])
        self.assertEqual(result["delta_bytes"], 0)
        self.assertIsNone(result["first_difference"])

    def test_added_suffix_reports_exact_byte_delta(self):
        suffix = b"<!-- preserved change -->"
        self.candidate.write_bytes(self.baseline + suffix)
        result = module.compare(self.archive, self.candidate)
        self.assertFalse(result["identical"])
        self.assertEqual(result["delta_bytes"], len(suffix))
        self.assertEqual(result["first_difference"], len(self.baseline))

    def test_changed_byte_reports_offset(self):
        changed = bytearray(self.baseline)
        changed[7] = ord("X")
        self.candidate.write_bytes(changed)
        result = module.compare(self.archive, self.candidate)
        self.assertEqual(result["first_difference"], 7)
        self.assertEqual(result["delta_bytes"], 0)

    def test_truncated_candidate_reports_first_missing_byte(self):
        self.candidate.write_bytes(self.baseline[:-1])
        result = module.compare(self.archive, self.candidate)
        self.assertFalse(result["identical"])
        self.assertEqual(result["delta_bytes"], -1)
        self.assertEqual(result["first_difference"], len(self.baseline) - 1)

    def test_non_utf8_candidate_is_rejected(self):
        self.candidate.write_bytes(bytes([255]))
        with self.assertRaises(UnicodeDecodeError):
            module.compare(self.archive, self.candidate)


if __name__ == "__main__":
    unittest.main()
