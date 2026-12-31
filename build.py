"""Export inert synthetic fixtures to the Software Commons 1.0 contract."""
from hashlib import sha256
from pathlib import Path
import sys

from commons_engine import Engine, VERSION, encode, parse
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "fixtures/scenarios.json"
SCHEMA = ROOT / "fixtures/schema.json"
EDITION = "0.1.1-draft"
SCHEMA_EDITION = RULES_EDITION = "0.1.0-draft"
SCOPE = ("population", "task", "expertise", "setting", "instrument", "language", "window")
POLICY = ["fixture-policy"]


def equal(key):
    return {"eq": [{"input": key}, {"field": key}]}


def choose(condition, yes, no):
    return {"if": [condition, yes, no]}


def operations():
    detail = {"concat": [
        {"const": " | assessed: "}, {"field": "method"}, {"const": " / "},
        {"field": "indicator"}, {"const": " | assumption: "}, {"field": "assumption"},
        {"const": " | alternative: "}, {"field": "alternative"}]}
    match = {"all": [equal(k) for k in ("method", "response", "interpretation")]}
    assessment = choose({"eq": [{"input": "target"}, {"const": "sample"}]},
                        choose(match, {"const": "synthetic match"},
                               {"const": "unsupported inference: method, response or interpretation differs"}),
                        {"const": "abstain: only sample descriptions allowed"})
    mismatches = [choose(equal(k), {"const": ""}, {"const": " " + k}) for k in SCOPE]
    return {
        "retrieve": dict(kind="get", evidence=POLICY,
                         explanation="Inspect the original synthetic record and evidence state before use."),
        "assess": dict(kind="rule", evidence=POLICY, output="string",
                       explanation="Exact sample description only. No personal or causal inference.",
                       inputs=dict.fromkeys(("target", "method", "response", "interpretation"), "string"),
                       expression={"concat": [assessment, detail]}),
        "transfer": dict(kind="rule", evidence=POLICY, output="string",
                         explanation="Compare literal scope only. Equivalence and transfer remain deferred.",
                         inputs=dict.fromkeys(SCOPE, "string"),
                         expression=choose({"all": [equal(k) for k in SCOPE]},
                                           {"const": "same scope only"},
                                           {"concat": [{"const": "mismatch:"}, *mismatches]}))
    }


def project(rows):
    schema = parse(SCHEMA.read_bytes())
    Draft202012Validator(schema).validate(rows)
    fields = sorted(set(schema["additionalProperties"]["required"]) - {"links", "label", "state"})
    evidence = {"fixture-policy": dict(status="policy", revision="1", locator="build.py#operations")}
    records = []
    for key, row in sorted(rows.items()):
        evidence[key] = dict(status=row["state"], revision="1", locator=f"fixtures/scenarios.json#/{key}")
        facts = {k: dict(value=row[k], evidence=[key]) for k in fields}
        records.append(dict(id=key, label=row["label"], aliases=[], facts=facts, evidence=[key],
                            links=[dict(relation="contrast", id=other, evidence=[key])
                                   for other in row["links"]]))
    source = sha256(encode(rows) + SCHEMA.read_bytes() + Path(__file__).read_bytes()).hexdigest()
    return dict(contract="software-commons/1.0", dataset="cognition-and-affect-synthetic",
                edition=EDITION, source=source, requires=["get", "rule"],
                schema=dict(id="cognition/scenario", edition=SCHEMA_EDITION, fields=dict.fromkeys(fields, "string")),
                rules=dict(edition=RULES_EDITION, operations=operations()), evidence=evidence, records=records,
                coverage=dict(scope="Invented examples only, no participant data",
                              limitations=["No scientific evidence, independent review or measurement approval"],
                              exclusions={"scoring": "No measurement contract",
                                          "ranking": "No validated ordering",
                                          "diagnosis": "No individual inference"}))


def build():
    if VERSION != "1.1.1":
        raise RuntimeError("Expected pinned Commons Engine 1.1.1")
    doc = project(parse(SOURCE.read_bytes()))
    Engine(doc)
    return encode(doc)


if __name__ == "__main__":
    if len(sys.argv) != 1:
        sys.exit("build.py takes no arguments")
    (ROOT / "fixtures/knowledge.json").write_bytes(build())
