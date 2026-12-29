"""Consumer checks on the actual provisional projection."""
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from commons_engine import DataError, Engine, digest, encode, parse
from research_build import CLAIM, ROOT, SCOPE, build, project


class Report(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = (ROOT / "research/knowledge.json").read_bytes()
        cls.reader = Engine.open(ROOT / "research")
        cls.args = dict(id="warning", target="sample", method="paired-target-acceptance-and-distractor-rejection",
                        response="paired yes/no judgments",
                        interpretation="selected intended meaning and rejected distractor")

    def test_replay(self):
        self.assertEqual(build(), self.raw)
        self.assertEqual(build(), self.raw)
        self.assertEqual(set(self.reader.describe()["operations"]), {"retrieve", "assess", "transfer"})

    def test_trace(self):
        result = self.reader.run("retrieve", id="warning")
        self.assertEqual(result["status"], "unqualified")
        facts = result["value"]["facts"]
        self.assertEqual(facts["indicator"]["value"], "31.6% pre-training, 73.6% post-training")
        link = result["trace"][0]["evidence"][CLAIM]
        self.assertEqual(link["locator"], "sces:claim/" + CLAIM)
        claim = (ROOT / f"sces/records/claim/{CLAIM}--{link['revision']}.json").read_bytes()
        self.assertEqual(parse(claim)["statement"], facts["statement"]["value"])
        reviewers = set()
        for path in (ROOT / "sces/records/verification").glob("warning-pairs-*.json"):
            review = parse(path.read_bytes())
            self.assertEqual(digest(claim), review["claim_sha256"])
            reviewers.add(review["run"]["execution"])
            self.assertEqual(review["acquisitions"][0]["locator"], facts["source"]["value"])
        self.assertEqual(len(reviewers), 2)

    def test_challenges(self):
        cases = [({}, "reported sample result only"),
                 ({"response": "click times alone"}, "unsupported inference"),
                 ({"interpretation": "understood unaided"}, "unsupported inference"),
                 ({"method": "activation latency"}, "unsupported inference"),
                 ({"target": "this person", "interpretation": "felt anxious"}, "abstain")]
        for changes, prefix in cases:
            answer = self.reader.run("assess", **{**self.args, **changes})
            self.assertEqual(answer["status"], "unqualified")
            self.assertTrue(answer["value"].startswith(prefix))
            self.assertIn("distractor", answer["value"])
            self.assertIn(CLAIM, answer["trace"][0]["evidence"])
        with self.assertRaises(DataError):
            self.reader.run("assess", id="warning")

    def test_prompt(self):
        fields = self.reader.run("retrieve", id="permission")["value"]["facts"]
        self.assertEqual(fields["area"]["value"], "C6")
        self.assertIn("unspecified", fields["conditions"]["value"][0])
        args = dict(id="permission", target="sample", method="scenario-think-aloud-and-interview",
                    response="qualitative comments", interpretation="some adults considered the prompt unnecessary")
        self.assertIn("reported sample result", self.reader.run("assess", **args)["value"])
        for unsupported in ("adopted", "reported frustration after interruption", "urgent response"):
            answer = self.reader.run("assess", **dict(args, interpretation=unsupported))
            self.assertIn("unsupported inference", answer["value"])

    def test_transfer(self):
        fields = self.reader.run("retrieve", id="warning")["value"]["facts"]
        args = {k: fields[k]["value"] for k in SCOPE}
        self.assertIn("unestablished", self.reader.run("transfer", id="warning", **args)["value"])
        for k in SCOPE:
            answer = self.reader.run("transfer", id="warning", **{**args, k: "different"})
            self.assertEqual("mismatch: " + k in answer["value"], k != "expertise")
            self.assertIn("unresolved field unstratified: expertise", answer["value"])
        answer = self.reader.run("transfer", id="warning", **dict(args, window="one year", instrument="v2"))
        for k in ("instrument", "window"):
            self.assertIn("mismatch: " + k, answer["value"])

    def test_fail_closed(self):
        for state in ("conflicting", "withdrawn", "unknown", "insufficient", "inapplicable"):
            doc = parse(self.raw)
            doc["evidence"][CLAIM]["status"] = state
            with self.assertRaises(DataError):
                Engine(doc, sha256=self.reader.identity["sha256"])
            result = Engine(doc).run("assess", **self.args)
            self.assertIn(result["status"], ("unresolved", "conflicting"))
            self.assertIsNone(result["value"])
        with TemporaryDirectory() as d:
            dest = Path(d)
            copytree(ROOT / "sces", dest / "sces")
            (dest / "research").mkdir()
            for name in ("inputs.json", "mappings.json"):
                (dest / "research" / name).write_bytes((ROOT / "research" / name).read_bytes())
            self.assertEqual(encode(project(dest)), self.raw)
            (dest / "sces/artifacts/lesch-review.jsonl").write_bytes(b"{}")
            with self.assertRaises(ValueError):
                project(dest)
