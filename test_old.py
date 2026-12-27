"""The three tests that came with the program. Leave them as they are."""

import csv
from pathlib import Path
import tempfile
import unittest

from export_records import FIELDS, export_records
from summary_readings import summarise


class ExportTests(unittest.TestCase):
    def test_writes_rows_in_position_order(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "source.csv"
            output = Path(folder) / "output.csv"
            source.write_text(
                "record_id,position,reading,label\n"
                "rec-b,2,2.5,Room B\n"
                "rec-a,1,1.5,Room A\n",
                encoding="utf-8",
            )
            self.assertEqual(export_records(source, output), 2)
            with output.open(encoding="utf-8", newline="") as result:
                reader = csv.DictReader(result)
                self.assertEqual(reader.fieldnames, list(FIELDS))
                rows = list(reader)
            self.assertEqual([row["record_id"] for row in rows], ["rec-a", "rec-b"])
            self.assertEqual([row["label"] for row in rows], ["Room A", "Room B"])

    def test_empty_file_keeps_header(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "source.csv"
            output = Path(folder) / "output.csv"
            source.write_text("record_id,position,reading,label\n", encoding="utf-8")
            self.assertEqual(export_records(source, output), 0)
            with output.open(encoding="utf-8", newline="") as result:
                self.assertEqual(list(csv.reader(result)), [list(FIELDS)])


class SummaryTests(unittest.TestCase):
    def test_numeric_range(self):
        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "measurements.csv"
            source.write_text(
                "record_id,position,reading,label\n"
                "a,1,2.500,A\n"
                "b,2,10.000,B\n"
                "c,3,-1.250,C\n",
                encoding="utf-8",
            )
            self.assertEqual(
                summarise(source),
                "Records: 3\nLowest reading: -1.250\nHighest reading: 10.000\n",
            )


if __name__ == "__main__":
    unittest.main()
