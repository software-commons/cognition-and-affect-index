"""A first identifier is a lookup handle, never an approval."""
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from tools import inventory, screen


class Screen(unittest.TestCase):
    def test_current_and_changed(self):
        key = "C2-123"
        row = dict(area="C2", ids=["123"], title="warning", abstract="", doi="", cue="warning")
        review = {key: dict(fingerprint=screen.fingerprint(row), decision="excluded", reason="different-task")}

        def state(**changes):
            return inventory.decisions({key: dict(row, **changes)}, review)[0]["decision"]

        self.assertEqual(state(), "excluded")
        for change in (dict(ids=["123", "W1"], doi="10.1/example", abstract="trained"),
                       dict(doi="10.1/other"), dict(ids=["123", "W1"]), dict(abstract="new"),
                       dict(sources=["new"]), dict(title="changed"), dict(cue="")):
            self.assertEqual(state(**change), "unresolved")
        with patch.object(Path, "read_bytes", return_value=b"next rule"):
            self.assertEqual(state(), "unresolved")
        self.assertEqual(inventory.decisions({key: row}, {})[0]["decision"], "unresolved")

    def test_editions(self):
        records = {str(i): dict(title=t, doi=d) for i, (t, d) in enumerate([
            ("", "a"), ("!!!", ""), ("文", ""), ("Pilot", "b"), ("Pilot!", "c"),
            ("Pilot", ""), ("Pilot", ""), ("New", "d"), ("New!", ""),
            ("Later report", "D")])}
        groups = screen.group_records(records, {"C6": records})
        self.assertEqual(len(groups), 8)
        self.assertEqual(groups["C6-7"]["ids"], ["7", "8", "9"])
        for i in range(7):
            self.assertEqual(groups[f"C6-{i}"]["ids"], [str(i)])

    def test_inventory(self):
        folder = Path(__file__).parent / "research"
        reviews = json.loads((folder / "reviews.json").read_bytes())
        rows = list(map(json.loads, (folder / "candidates.jsonl").read_bytes().splitlines()))
        self.assertEqual(len(rows), len(reviews))
        for key, decision in json.loads((folder / "decisions.json").read_bytes()).items():
            self.assertEqual(decision, [reviews[key]["decision"], reviews[key]["reason"]])
        for row in rows:
            key = row["area"] + "-" + row["ids"][0]
            self.assertEqual(reviews[key], {k: row[k] for k in ("fingerprint", "decision", "reason")})
        for group in json.loads((folder / "lineages.json").read_bytes()):
            self.assertGreaterEqual(len(group["keys"]), 2)
            self.assertFalse(group["independent"])
            for key in group["keys"]:
                self.assertNotEqual(reviews[key]["decision"], "included")
