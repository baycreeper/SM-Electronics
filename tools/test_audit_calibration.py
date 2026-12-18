import tempfile
import unittest
from pathlib import Path

from audit_calibration import audit_table, audit_tune


class AuditTests(unittest.TestCase):
    def setUp(self):
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.path = Path(td.name) / "export.xml"

    def table(self, x="1000 2000", y="10 20", z="1 2 3 4"):
        self.path.write_text(
            '<tableData xmlns="urn:test"><table cols="2" rows="2">'
            '<xAxis>{}</xAxis><yAxis>{}</yAxis><zValues>{}</zValues>'
            '</table></tableData>'.format(x, y, z), encoding="utf-8")
        return audit_table(self.path)

    def test_valid(self):
        self.assertEqual(self.table(), ((2, 2), []))

    def test_duplicate_axis(self):
        dims, warnings = self.table(x="1000 1000")
        self.assertEqual(dims, (2, 2))
        self.assertEqual(len(warnings), 1)
        self.assertIn("not strictly increasing", warnings[0])

    def test_bad_dimensions(self):
        with self.assertRaisesRegex(ValueError, "expected 4"):
            self.table(z="1 2 3")

    def test_nonfinite(self):
        with self.assertRaisesRegex(ValueError, "non-finite"):
            self.table(z="1 2 nan 4")

    def test_tune_metadata(self):
        self.path.write_text(
            '<msq xmlns="urn:test"><versionInfo firmwareInfo="Example" signature="example 1"/></msq>',
            encoding="utf-8")
        self.assertEqual(audit_tune(self.path), "Example (example 1)")

    def test_missing_metadata(self):
        self.path.write_text("<msq/>", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing firmware metadata"):
            audit_tune(self.path)


if __name__ == "__main__":
    unittest.main()
