"""Build the reviewed report separately from the synthetic examples."""
from pathlib import Path
import sys

from commons_engine import Engine, VERSION, digest, encode, parse

from build import SCOPE, choose, equal

ROOT = Path(__file__).resolve().parent
EDITION = "0.2.1-research"
SCHEMA_EDITION = RULES_EDITION = "0.2.0-research"
CLAIM = "warning-label-pairs"
POLICY = ["scope-policy"]


def compare(key):
    """Emit independent reasons so unavailable descriptors cannot erase other differences."""
    def text(message):
        return {"const": " | " + message + ": " + key}

    result = choose(equal(key), {"const": ""}, text("mismatch"))
    # Check both operands. Keep the two reasons when the request and source lack information.
    markers = {
        "missing": ["missing"],
        "unavailable": ["unknown", "unavailable", "unspecified", "not reported", "n/a", "not available"],
        "unstratified": ["not-stratified", "prior-use-unstratified", "unstratified", "not stratified"],
    }
    reasons = []
    for side in ("input", "field"):
        value = {"lower": [{side: key}]}
        absent = {"any": []}
        for reason, words in markers.items():
            test = {"contains": [{"const": words}, value]}
            if reason == "missing":
                # These edition identifiers use ASCII letters or digits.
                identifier = {"any": [{"contains": [value, {"const": c}]}
                                      for c in "abcdefghijklmnopqrstuvwxyz0123456789"]}
                test = {"any": [test, {"not": [identifier]}]}
            elif reason == "unavailable":
                test = {"any": [test, *[{"contains": [value, {"const": word}]} for word in words]]}
            absent["any"].append(test)
            reasons.append(choose(test, text("unresolved " + side + " " + reason), {"const": ""}))
        result = choose(absent, {"const": ""}, result)
    return {"concat": [result, *reasons]}


def operations():
    target = {"eq": [{"input": "target"}, {"const": "sample"}]}
    same = {"all": [equal(key) for key in ("method", "response", "interpretation")]}
    reason = choose(target, choose(same, {"const": "reported sample result only"},
                                   {"const": "unsupported inference: method, response or interpretation differs"}),
                    {"const": "abstain: individual mental state unavailable"})
    assessment = {"concat": [reason, {"const": " | assessed: "}, {"field": "definition"},
                             {"const": " | assumption: "}, {"field": "assumption"},
                             {"const": " | alternatives: "}, {"field": "alternative"}]}
    transfer = {"concat": [{"const": "generalization unestablished"}, *[compare(k) for k in SCOPE]]}
    return {
        "retrieve": dict(kind="get", evidence=POLICY,
                         explanation="Read the sample definition, exact source and limitations together."),
        "assess": dict(kind="rule", evidence=POLICY, output="string",
                       inputs=dict.fromkeys(("target", "method", "response", "interpretation"), "string"),
                       explanation="Only a reported sample description matching the elicited response is eligible.",
                       expression=assessment),
        "transfer": dict(kind="rule", evidence=POLICY, output="string",
                         inputs=dict.fromkeys(SCOPE, "string"), expression=transfer,
                         explanation="Exact descriptor screen only. Expertise was not stratified. No equivalence.")
    }


def project(root=ROOT):
    # New dispositions and changes to any dependency require reassessment.
    pins = parse((root / "research/inputs.json").read_bytes())
    paths = {p.relative_to(root).as_posix(): p for p in (root / "sces").rglob("*") if p.is_file()}
    if set(paths) != set(pins) or any(digest(p.read_bytes()) != pins[k] for k, p in paths.items()):
        raise ValueError("registry changed, reassess the research projection")

    def load(kind, key):
        return parse(paths[f"sces/records/{kind}/{key}--1.json"].read_bytes())

    mappings = parse((root / "research/mappings.json").read_bytes())
    evidence = {"scope-policy": dict(status="policy", revision=RULES_EDITION, locator="research_build.py#operations")}
    fields = {}
    records = []
    for key, mapping in sorted(mappings.items()):
        claim = load("claim", key)
        edge = load("dependency", mapping["edge"])
        source = load("source", edge["basis"]["id"])
        event = load("disposition", mapping["event"])
        ref = dict(kind="claim", id=key, revision=1)
        if (event["target"] != ref or edge["claim"] != ref or claim["subject"] != mapping["id"] or
                (event["evidence"], event["verification"]) != ("supported", "independently-reviewed")):
            raise ValueError("review required")
        for phase in ("research", "review"):
            review = load("verification", event[phase]["id"])
            if (review["claim"] != ref or review["claim_sha256"] != digest(encode(claim))
                    or review["conclusion"] != "supported"):
                raise ValueError("unverified claim")
        values = dict(claim["scope"], statement=claim["statement"], indicator=claim["value"],
                      conditions=claim["conditions"], limitations=claim["limitations"],
                      source=source["locator"], release=source["release"], locator=edge["citation"]["locator"],
                      rights=source["reuse"], due=claim["revalidation"]["due"])
        if values.keys() & mapping["fields"].keys():
            raise ValueError("mapping cannot overwrite a governed field")
        values.update(mapping["fields"])
        fields.update({k: "strings" if isinstance(v, list) else "string" for k, v in values.items()})
        facts = {k: dict(value=v, evidence=[key]) for k, v in values.items()}
        policy = "mapping-" + mapping["alias"]
        evidence[policy] = dict(status="policy", revision=digest(encode(mapping)),
                                locator="research/mappings.json#/" + key)
        for name in mapping["fields"]:
            facts[name]["evidence"] = [policy, key]
        records.append(dict(id=claim["subject"], label=mapping["label"], aliases=[mapping["alias"]],
                            facts=facts, evidence=[key], links=[]))
        evidence[key] = dict(status="provisional", revision=str(claim["revision"]),
                             locator="sces:claim/" + key)
    return dict(contract="software-commons/1.0", dataset="cognition-and-affect-research",
                source=digest(encode(pins) + encode(mappings) + Path(__file__).read_bytes() + (ROOT / "build.py").read_bytes()),
                edition=EDITION, schema=dict(id="cognition/reported-task", edition=SCHEMA_EDITION, fields=fields),
                requires=["get", "rule"], rules=dict(edition=RULES_EDITION, operations=operations()),
                records=records, evidence=evidence,
                coverage=dict(scope="Adult warning-label task and mobile permission prompt reports, CAI-01",
                              limitations=["No active SCES selection, approval or measurement equivalence",
                                           "No causal effect, retention or individual interpretation"],
                              exclusions={"scoring": "No qualified measurement mapping",
                                          "ranking": "No comparative ordering",
                                          "prediction": "No personal inference"}))


def build():
    if VERSION != "1.1.1":
        raise RuntimeError("pinned reader required")
    doc = project()
    Engine(doc)
    return encode(doc)


if __name__ == "__main__":
    if len(sys.argv) != 1:
        sys.exit("research_build.py takes no arguments")
    (ROOT / "research/knowledge.json").write_bytes(build())
