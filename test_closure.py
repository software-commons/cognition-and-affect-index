"""CAI-01 development closure preserves the scientific screen and its limits."""
import csv
from collections import Counter
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parent
RESEARCH = ROOT / "research"


def rows(name):
    return list(map(json.loads, (RESEARCH / name).read_bytes().splitlines()))


class Closure(unittest.TestCase):
    def test_bounded_search(self):
        logs = rows("queries.jsonl")
        self.assertEqual(Counter(q["area"] for q in logs if q["state"] == "searched"),
                         dict(C1=30, C2=42, C3=36, C4=30, C5=30, C6=42))
        self.assertEqual(sum(len(q["ids"]) for q in logs), 3551)
        self.assertEqual(Counter(r["decision"] for r in rows("candidates.jsonl")),
                         {"excluded": 3360, "unresolved": 8})

    def test_access_is_separate_from_disposition(self):
        with (RESEARCH / "access-needed.csv").open(encoding="utf-8", newline="") as stream:
            access = list(csv.DictReader(stream))
        decisions = json.loads((RESEARCH / "decisions.json").read_bytes())
        pending = {r["area"] + "-" + r["ids"][0]: r for r in rows("candidates.jsonl")
                   if r["decision"] == "unresolved"}
        self.assertCountEqual([entry["key"] for entry in access], list(pending))
        self.assertEqual(set(pending), {k for k, v in decisions.items() if v[0] == "unresolved"})
        for entry in access:
            key = entry["key"]
            self.assertEqual(entry["access"], "access-limited")
            self.assertEqual(pending[key]["reason"], decisions[key][1])
            self.assertTrue(entry["reconsider_when"].strip())
            self.assertIn(key.split("-")[1], (RESEARCH / entry["history"]).read_text(encoding="utf-8"))
