"""Run on the 9c6ede5 private triage and query snapshots only, before enrichment."""
from collections import defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re
import sys

PINS = {"triage": "2df28e0e8ff5fa896dc484504d38240f32f10054cdf7c01470fa29609c1f4b89",
        "queries": "630a69e2ec6e0d3d335a76b5c6cb13dfc85196771d79a35023148522e9cc7e31"}
ACCESS = r"assistive|accessib|disab|blind|screen.reader|impair|deaf|dictat|switch.access|low vision"
AMBIG = r"interface|usability|interaction|mobile|touch|phone|voice|dialog|learn|training|user|experience"


def sample(cache, original):
    def load(name):
        raw = (cache / (name + ".json")).read_bytes()
        if sha256(raw).hexdigest() != PINS[name]:
            raise ValueError(name)
        return json.loads(raw)

    variants = defaultdict(set)
    for q in load("queries"):
        for code in q.get("ids", []):
            variants[q["area"], code].add(q["group"])
    strata = defaultdict(list)
    data = load("triage")
    for line in original.read_bytes().splitlines():
        row = json.loads(line)
        if row["decision"] != "excluded":
            continue
        a = row["area"]
        key = a + "-" + row["ids"][0]
        title = data[key]["title"]
        risk = ("access" if re.search(ACCESS, title, re.I) else
                "ambiguous" if not title.strip() or re.search(AMBIG, title, re.I) else "other")
        for group in set.union(*(variants[a, code] for code in row["ids"])):
            strata[a, group, row["material"], risk].append(key)
    result = {}
    for cell, keys in sorted(strata.items()):
        seed = "CAI-01/20261229/" + "/".join(cell)
        order = sorted(keys, key=lambda k: sha256((seed + "/" + k).encode()).digest())
        result["/".join(cell)] = dict(n=len(keys), sample=order[:1 if cell[-1] == "other" else 2])
    return result


if __name__ == "__main__":
    print(json.dumps(sample(*map(Path, sys.argv[1:])), indent=2))
