"""Export ordered, non-textual discovery evidence and reconcile all screened identities."""
import json
from pathlib import Path
import sys

from discover import ROOT
from screen import reconcile


def decisions(records, exceptions, screened):
    rows = []
    for key, item in sorted(records.items()):
        state, reason = "excluded", "no-task-cue"
        if item["cue"] and key not in screened:
            state, reason = "unresolved", "review-task-cue"
        elif item["cue"]:
            reason = "different-task"
        if key in exceptions:
            state, reason = exceptions[key]
        rows.append(dict(area=item["area"], ids=item["ids"], doi=item["doi"],
                         material="title-abstract" if item["abstract"] else "title",
                         decision=state, reason=reason))
    if set(exceptions) - set(records):
        raise ValueError("recheck manual decisions against the current search identities")
    return rows


def write(path, records):
    with path.open("w", encoding="utf-8", newline="\n") as stream:
        for row in records:
            stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    folder = ROOT / "research"
    logs, candidates = reconcile(Path(sys.argv[1]))
    exceptions = json.loads((folder / "decisions.json").read_bytes())
    write(folder / "queries.jsonl", logs)
    screened = set((folder / "screened.txt").read_text().splitlines())
    write(folder / "candidates.jsonl", decisions(candidates, exceptions, screened))
