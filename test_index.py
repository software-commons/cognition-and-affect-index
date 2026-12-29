import unittest
from copy import deepcopy

from commons_engine import DataError, Engine, UnsupportedOperation, digest, encode, parse
from jsonschema import ValidationError

from build import ROOT, SCOPE, SOURCE, build, project


class Draft(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (ROOT / "fixtures/knowledge.json").read_bytes()
        cls.engine = Engine.open(ROOT / "fixtures")
        cls.rows = parse(SOURCE.read_bytes())
        cls.cases = parse((ROOT / "fixtures/cases.json").read_bytes())

    def test_rebuild(self):
        self.assertEqual(self.raw, build())
        self.assertEqual(self.raw, build())

    def test_cases(self):
        for case in self.cases:
            with self.subTest(inputs=case["inputs"]):
                answer = self.engine.run(case["operation"], **case["inputs"])
                expect = case["expect"]
                self.assertEqual(answer["status"], expect["status"])
                self.assertNotEqual(answer["status"], "qualified")
                if "sha256" in expect:
                    self.assertEqual(digest(encode(answer["value"])), expect["sha256"])
                else:
                    self.assertEqual(answer["value"], expect["value"])
                self.assertIn(case["inputs"]["id"], answer["trace"][0]["evidence"])

    def test_discovery_and_roundtrip(self):
        self.assertEqual(set(self.engine.describe()["operations"]), {"assess", "retrieve", "transfer"})
        for key, row in self.rows.items():
            result = self.engine.run("retrieve", id=key)
            source = result["trace"][0]["evidence"][key]
            self.assertEqual(source["locator"], f"fixtures/scenarios.json#/{key}")
            for field, fact in result["value"]["facts"].items():
                self.assertEqual(row[field], fact["value"])
                self.assertEqual([key], fact["evidence"])
        self.assertEqual(set(r["area"] for r in self.rows.values()), {f"C{i}" for i in range(1, 7)})

    def test_substitution(self):
        args = dict(self.cases[4]["inputs"], response="click time")
        self.assertIn("unsupported inference", self.engine.run("assess", **args)["value"])
        del args["response"]
        with self.assertRaises(DataError):
            self.engine.run("assess", **args)
        with self.assertRaises(DataError):
            self.engine.run("retrieve", id="absent")

    def test_scope(self):
        args = {k: self.rows["warning"][k] for k in SCOPE}
        for key in SCOPE:
            result = self.engine.run("transfer", id="warning", **{**args, key: "other"})
            self.assertEqual(result["value"], "mismatch: " + key)

    def test_measurement_boundary(self):
        for capability in ("certify", "aggregate", "combined-score"):
            with self.assertRaises(UnsupportedOperation):
                self.engine.run(capability, id="warning")
        args = {k: self.rows["warning"][k] for k in SCOPE}
        for state in ("incompatible", "unqualified", "qualified"):
            with self.assertRaises(DataError):
                self.engine.run("transfer", id="warning", measurement=state, **args)
        self.assertEqual(self.engine.run("transfer", id="warning", **args)["status"], "unqualified")

    def test_external_dependency(self):
        # Exercise the reader's actual external-reference path using only a
        # disposable synthetic peer. No invented pin enters the draft package.
        peer = project({"latency": dict(self.rows["latency"], links=[])})
        peer["dataset"] = "synthetic-peer"
        other = Engine(peer)
        pin = dict(dataset=peer["dataset"], edition=peer["edition"], digest=other.identity["sha256"])
        doc = parse(self.raw)
        warning = next(row for row in doc["records"] if row["id"] == "warning")
        warning["links"].append(dict(relation="requires", id="latency",
                                     evidence=["warning"], external=pin))
        doc["requires"].append("traverse")
        doc["rules"]["operations"]["inspect-peer"] = dict(
            kind="traverse", relation="requires", evidence=["fixture-policy"],
            explanation="Inspect the mock dependency without certifying comparability.")
        altered = Engine(dict(peer, edition="0.2.0-draft"))
        for refs, resolved, status in (([], False, "unresolved"), ([altered], False, "unresolved"),
                                       ([other], True, "unqualified")):
            with self.subTest(status=status, references=len(refs)):
                reader = Engine(doc, references=refs)
                result = reader.run("inspect-peer", id="warning")
                self.assertEqual(result["status"], status)
                self.assertEqual(result["value"][0]["resolved"], resolved)
                self.assertEqual(len(result["trace"]), 2 if resolved else 1)
                record = reader.run("retrieve", id="warning")["value"]
                self.assertEqual(record["facts"]["indicator"]["value"], self.rows["warning"]["indicator"])
        pin["edition"] = "2.0.0"
        with self.assertRaisesRegex(DataError, "differs"):
            Engine(doc, references=[other])

    def test_evidence(self):
        doc = parse(self.raw)
        doc["evidence"]["warning"]["status"] = "withdrawn"
        with self.assertRaises(DataError):
            Engine(doc, sha256=self.engine.identity["sha256"])
        answer = Engine(doc).run("assess", **self.cases[4]["inputs"])
        self.assertEqual((answer["status"], answer["value"]), ("unresolved", None))
        del doc["evidence"]["warning"]
        with self.assertRaises(DataError):
            Engine(doc)

    def test_admission(self):
        rows = deepcopy(self.rows)
        rows["warning"]["state"] = "supported"
        with self.assertRaises(ValidationError):
            project(rows)

    def test_compatible_additions(self):
        rows = deepcopy(self.rows)
        rows["voice"] = dict(rows["warning"], label="Spoken warning", setting="voice lab")
        doc = project(rows)
        doc["edition"] = doc["rules"]["edition"] = "0.2.0-draft"
        doc["rules"]["operations"]["in-setting"] = dict(
            kind="rule", inputs={"requested": "string"}, output="boolean",
            expression={"eq": [{"input": "requested"}, {"field": "setting"}]},
            explanation="Compare setting labels only.", evidence=["fixture-policy"])
        reader = Engine(doc)
        self.assertIn("in-setting", reader.describe()["operations"])
        self.assertIs(reader.run("in-setting", id="voice", requested="voice lab")["value"], True)
        self.assertIs(reader.run("in-setting", id="warning", requested="voice lab")["value"], False)
        self.assertEqual(reader.run("retrieve", id="warning")["value"],
                         self.engine.run("retrieve", id="warning")["value"])
