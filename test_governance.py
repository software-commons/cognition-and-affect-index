"""Bootstrap controls. Publication requires a separate reviewed transition."""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import unittest
from unittest.mock import patch

from commons_engine import parse
from tools import protect

ROOT = Path(__file__).resolve().parent


class Governance(unittest.TestCase):
    def test_protected_inputs(self):
        self.assertFalse((ROOT / "sces/publication.json").exists(), "publication gates not installed")
        manifest = parse((ROOT / "sces/adoption.json").read_bytes())
        instructions = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        caller = (ROOT / ".github/workflows/sces-ci.yml").read_bytes()
        self.assertEqual(sha256(caller).hexdigest(),
                         "4511a0b56cb82ced370bc86e303e04699db9d502ac5e6517df0e4201d51301b2")
        self.assertIn(caller.decode().split("policy-ref: ")[1].strip(), instructions)
        self.assertEqual(manifest["repository"], "software-commons/cognition-and-affect-index")
        self.assertEqual(manifest["policy_sha256"],
                         "14da3f31f697ab828d4a4560f060dbe511861020db54bea7bc531e20ea0855ce")
        self.assertIn(manifest["policy_sha256"], instructions)
        self.assertTrue(manifest["predicates"]["interpretation-support"]["targeted_review"])
        workflow = (ROOT / ".github/workflows/fixtures.yml").read_text(encoding="utf-8")
        for pin in ("2db0a594e7dbc50c62659c9e306e9c2e3c48a0da",
                    "a86b40ced8a6c064b47033a14bcfcbd16f16a35f"):
            self.assertIn("ref: " + pin, workflow)
            self.assertIn(pin, instructions)

    def test_ruleset_drift(self):
        expected = protect.desired("Domain")
        protect.verify(expected, expected)
        changed = deepcopy(expected)
        changed["rules"][-1]["parameters"]["required_status_checks"][0]["integration_id"] = 1
        with self.assertRaises(ValueError):
            protect.verify(changed, expected)
        with self.assertRaises(ValueError):
            protect.verify(dict(expected, bypass_actors=[{}]), expected)

    def test_no_overwrite(self):
        name = "software-commons/example-index"
        info = dict(id=42, full_name=name, default_branch="main")
        with patch.object(protect, "api", side_effect=[info, [dict(name="Other")]]) as call:
            with self.assertRaises(ValueError):
                protect.apply(name, 42, "Domain", create=True)
            self.assertTrue(all(len(c.args) == 1 for c in call.call_args_list))
