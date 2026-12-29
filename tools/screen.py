"""Reconcile ranked lists, screen for task cues and export identifier-only ledgers."""
from collections import defaultdict
import json
from pathlib import Path
import re
import sys
import unicodedata

from discover import plan, query

# Triage only. Positive matches require manual adjudication.
CUES = {
    "C1": r"interrupt|resum|suspend|multitask|task.switch|dual.task|screen.reader|incoming call",
    "C2": r"warn|hazard|short.?cut|accelerator key|key.?bind|hot.?key|pictogra|safety (sign|symbol)|alert message|error message",
    "C3": r"irrevers|reversib|refund|delet|confirm(ation)? (dialog|message|prompt|screen)|undo\b|magnifi|final action|voice (assistant|user|inter|command)",
    "C4": r"sort(ing|ed)?\b|categori[sz](ation|e|ing)|classif(ying|ication) (task|rule)|rule (learn|transfer)|switch.access",
    "C5": r"set.up|setup|on.?board|dictat|initial (use|configur)|device config|install(ation|ing)|start.up",
    "C6": r"interrupt|urgent|urgency|prompt|notification|reminder|push (message|alert)|voice (assistant|user|inter|command)"
}


def normalize(text):
    return re.sub(r"[^a-z0-9]+", " ", unicodedata.normalize("NFKD", text).lower()).strip()


def reconcile(cache):
    logs, records, seen = [], {}, defaultdict(set)
    for key in plan():
        area, topic, group, db = key
        name = "-".join(key).replace(" ", "_") + ".json"
        path = cache / name
        url = query(topic, group, db)
        if not path.exists():
            logs.append(dict(area=area, topic=topic, group=group, db=db, url=url, state="pending"))
            continue
        item = json.loads(path.read_bytes())
        log = item["log"]
        if log["url"] != url or len(log["ids"]) != min(20, log["total"]):
            raise ValueError(name)
        logs.append(dict(log, state="searched"))
        for rank, code in enumerate(log["ids"]):
            if db == "openalex":
                data = item["response"]["results"][rank]
                if data["id"].split("/")[-1] != code:
                    raise ValueError("rank mismatch")
            else:
                data = json.loads((cache / "metadata" / (code + ".json")).read_bytes())
            seen[area].add(code)
            records[code] = data

    by_title = defaultdict(set)
    for data in records.values():
        data["title"] = data.get("title") or ""
        data["doi"] = (data.get("doi") or "").lower().removeprefix("https://doi.org/")
        if data["doi"]:
            by_title[normalize(data["title"])].add(data["doi"])
    results = {}
    for area, codes in sorted(seen.items()):
        groups = defaultdict(list)
        for code in sorted(codes):
            data = records[code]
            title = normalize(data["title"])
            candidates = by_title[title]
            # Do not merge conflicting DOI editions on title alone.
            identity = data["doi"] or (next(iter(candidates)) if len(candidates) == 1 else title or code)
            groups[identity].append(code)
        for codes in groups.values():
            items = [records[k] for k in codes]
            title = items[0]["title"]
            content = " ".join(i["title"] + " " + i.get("abstract", "") for i in items)
            match = re.search(CUES[area], content, re.I)
            key = area + "-" + codes[0]
            entry = dict(ids=codes, area=area, doi=next((i["doi"] for i in items if i["doi"]), ""),
                         title=title, abstract=next((i["abstract"] for i in items if i.get("abstract")), ""))
            entry["cue"] = match.group(0) if match else ""
            results[key] = entry
    return logs, results


if __name__ == "__main__":
    cache = Path(sys.argv[1])
    if cache.resolve().is_relative_to(Path(__file__).resolve().parents[1]):
        raise ValueError("keep intermediate screening material private")
    logs, records = reconcile(cache)
    (cache / "triage.json").write_text(json.dumps(records), encoding="utf-8")
    (cache / "queries.json").write_text(json.dumps(logs), encoding="utf-8")
    for area in CUES:
        items = [r for r in records.values() if r["area"] == area]
        print(area, len(items), sum(bool(r["cue"]) for r in items))
