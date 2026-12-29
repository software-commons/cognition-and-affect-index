"""Export ordered, non-textual discovery evidence and reconcile all screened identities."""
import argparse
import json
from pathlib import Path
import sys

if __package__:
    from .discover import ROOT
    from .screen import fingerprint, reconcile
else:
    from discover import ROOT
    from screen import fingerprint, reconcile


def decisions(records, reviews):
    rows = []
    for key, item in sorted(records.items()):
        pin = fingerprint(item)
        review = reviews.get(key)
        state, reason = "unresolved", "new-or-changed-screen"
        if review and review["fingerprint"] == pin:
            state, reason = review["decision"], review["reason"]
        rows.append(dict(area=item["area"], ids=item["ids"], doi=item["doi"],
                         material="title-abstract" if item["abstract"] else "title",
                         fingerprint=pin, decision=state, reason=reason))
    return rows


def export(path, records, check):
    raw = "".join(json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
                  + "\n" for row in records).encode()
    if check:
        if raw != path.read_bytes():
            raise ValueError("ledger drift " + path.name)
    else:
        path.write_bytes(raw)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    parser.add_argument("--check", action="store_true", help="compare without writing")
    args = parser.parse_args()
    folder = ROOT / "research"
    logs, candidates = reconcile(args.cache, folder / "batches.jsonl")
    reviews = json.loads((folder / "reviews.json").read_bytes())
    rows = decisions(candidates, reviews)
    previous = [json.loads(line) for line in (folder / "queries.jsonl").read_bytes().splitlines()]
    if len(previous) != len(logs) or any(a["state"] == "searched" and a != b
                                          for a, b in zip(previous, logs)):
        raise ValueError("ranking changed, reconcile a separate dated reconstruction")
    export(folder / "queries.jsonl", logs, args.check)
    export(folder / "candidates.jsonl", rows, args.check)
