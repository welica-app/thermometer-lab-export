"""Helps your tests. You do not have to read or change it."""
import csv
import tempfile
import unittest
from pathlib import Path

from export_records import export_records


class ExportTest(unittest.TestCase):
    def export(self, text):
        """Save the text as a file, let the program copy it, and give back the rows of the copy."""
        with tempfile.TemporaryDirectory() as folder:
            source, copy = Path(folder) / "source.csv", Path(folder) / "copy.csv"
            source.write_text(text, encoding="utf-8")
            export_records(source, copy)
            with copy.open(encoding="utf-8", newline="") as file:
                return list(csv.DictReader(file))
