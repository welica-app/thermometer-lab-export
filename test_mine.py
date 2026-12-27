"""Your tests. Run them with: python3 -m unittest test_mine"""
from helper import ExportTest


class MyTests(ExportTest):
    # An example. Copy it, give the copy a new name, and change what goes in and what you expect.
    # The name must start with test_
    def test_a_label_with_a_comma_stays_whole(self):
        # What goes in: the names of the columns, then one record.
        rows = self.export(
            'record_id,position,reading,label\n'
            'rec-1,1,1.5,"Bench, north"\n'
        )
        # rows[0] is the first record of the copy. First what you expect, then what you got.
        self.assertEqual("Bench, north", rows[0]["label"])
