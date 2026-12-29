"""Replay the independent oracle on both routes."""
import io
import sys
import unittest
from tempfile import TemporaryDirectory
from pathlib import Path
from unittest.mock import patch

from commons_engine import DataError, Engine, encode, parse
from commons_engine.__main__ import main
from research_build import ROOT, SCOPE


class Scope(unittest.TestCase):
    def routes(self, path, request, reject=False):
        reader = Engine.open(path)
        with patch.object(sys, "stdout") as out, patch.object(sys, "stderr") as err:
            out.buffer = io.BytesIO()
            err.buffer = io.BytesIO()
            code = main([str(path), "transfer", "--input", encode(request).decode()])
        if reject:
            self.assertEqual(code, 1)
            self.assertEqual(parse(err.buffer.getvalue())["kind"], "DataError")
            with self.assertRaises(DataError):
                reader.run("transfer", **request)
            return
        self.assertEqual(code, 0)
        value = reader.run("transfer", **request)
        self.assertEqual(value, parse(out.buffer.getvalue()))
        return value

    def test_matrix(self):
        path = ROOT / "research"
        reader = Engine.open(path)
        for alias in ("warning", "permission"):
            row = reader.run("retrieve", id=alias)["value"]
            facts = row["facts"]
            args = dict(id=alias, **{k: facts[k]["value"] for k in SCOPE})
            for key in SCOPE:
                for marker in ("", " ", "unknown", "UNAVAILABLE", "\t", "not-stratified", "    ", "\t \u00a0", " unknown "):
                    value = self.routes(path, {**args, key: marker})["value"]
                    self.assertNotIn("mismatch", value)
                    self.assertIn("unresolved input", value)
                    self.assertIn(": " + key, value)
                self.routes(path, {k: v for k, v in args.items() if k != key}, True)
                for bad in (None, 42):
                    self.routes(path, {**args, key: bad}, True)
            for expertise in ("novice", "expert", args["expertise"]):
                mixed = dict(args, expertise=expertise, window="one year", language="")
                value = self.routes(path, mixed)["value"]
                self.assertIn("mismatch: window", value)
                self.assertIn("unresolved input missing: language", value)
                self.assertIn("unresolved field unstratified: expertise", value)
                self.assertEqual(value.count("mismatch"), 1)
            with TemporaryDirectory() as tmp:
                doc = parse((path / "knowledge.json").read_bytes())
                for state, expected in (("conflicting", "conflicting"), ("withdrawn", "unresolved")):
                    doc["evidence"][row["evidence"][0]]["status"] = state
                    (Path(tmp) / "knowledge.json").write_bytes(encode(doc))
                    answer = self.routes(tmp, args)
                    self.assertEqual(answer["status"], expected)
                    self.assertIsNone(answer["value"])

    def test_roles(self):
        reader = Engine.open(ROOT / "research")
        for alias, role in (("warning", "supplemental"), ("permission", "adjacent")):
            result = reader.run("retrieve", id=alias)
            row = result["value"]
            facts = row["facts"]
            self.assertEqual(facts["role"]["value"], role)
            self.assertEqual(facts["indicator"]["evidence"], row["evidence"])
            for key in ("role", "assumption", "alternative", "validity", "interpretation"):
                policy, claim = facts[key]["evidence"]
                link = result["trace"][0]["evidence"][policy]
                self.assertEqual(link["status"], "policy")
                self.assertEqual(link["locator"], "research/mappings.json#/" + claim)
            for inference in ("unaided recall", "personal emotion", "urgent interruption", "adoption"):
                args = {k: facts[k]["value"] for k in ("method", "response")}
                answer = reader.run("assess", id=alias, target="sample", interpretation=inference, **args)
                self.assertIn("unsupported inference", answer["value"])
