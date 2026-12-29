"""Collect ranked identifiers only. Discovery is not a source inspection."""
import argparse
from datetime import datetime, timezone
from hashlib import sha256
import json
from pathlib import Path
import re
import time
from urllib.parse import urlencode
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
CUTOFF = "2026-12-28"
CONTEXT = ("interface", "software", "touchscreen", "voice")
CHALLENGES = {"base": (), "access": ("accessibility", "disability", "assistive"),
              "contrary": ("null", "replication", "contrary")}


def plan():
    scope = (ROOT / "SCOPE.md").read_text(encoding="utf-8")
    for area, topics in re.findall(r"^\| (C\d) ([^|]+) \|", scope, flags=re.M):
        for topic in topics.split(", "):
            for group in CHALLENGES:
                for db in ("pubmed", "openalex"):
                    yield area, topic, group, db


def query(topic, group, db):
    def clause(words):
        return "(" + " OR ".join(f'"{word}"{suffix}' for word in words) + ")"

    suffix = "[tiab]" if db == "pubmed" else ""
    text = f'"{topic}"{suffix} AND ' + clause(CONTEXT)
    if CHALLENGES[group]:
        text += " AND " + clause(CHALLENGES[group])
    if db == "pubmed":
        return "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?" + urlencode({
            "db": "pubmed", "retmode": "json", "retmax": 20, "sort": "relevance",
            "term": text + " AND (0001/01/01:" + CUTOFF.replace("-", "/") + "[dp])"})
    return "https://api.openalex.org/works?" + urlencode({
        "search.title_and_abstract": text, "filter": "to_publication_date:" + CUTOFF,
        "sort": "relevance_score:desc", "per_page": 20, "select": "id,doi,title,publication_date"})


def collect(key):
    area, topic, group, db = key
    url = query(topic, group, db)
    request = Request(url, headers={"User-Agent": "CognitionAffectIndex/0.1 (research discovery)"})
    diagnostics = {}
    for attempt in range(4):
        try:
            with urlopen(request, timeout=25) as response:
                raw = response.read(2_000_001)
                if db == "openalex":
                    remaining = int(response.headers.get("X-RateLimit-Remaining", "0"))
                    print("free credits left", remaining)
                    diagnostics["remaining"] = remaining
            break
        except HTTPError as error:
            if db != "pubmed" or error.code not in (429, 502, 503, 504) or attempt == 3:
                raise
            time.sleep(max(int(error.headers.get("Retry-After", "0")), 5 * 2**attempt))
    if len(raw) > 2_000_000:
        raise ValueError("unexpected body size")
    data = json.loads(raw)
    if db == "pubmed":
        result = data["esearchresult"]
        if "error" in result or "errorlist" in result:
            raise ValueError(str(result.get("errorlist", result.get("error")))[:250])
        ids = result["idlist"]
        total = int(result["count"])
        diagnostics = {k: result[k] for k in ("querytranslation", "warninglist") if k in result}
    else:
        ids = [item["id"].split("/")[-1] for item in data["results"]]
        total = data["meta"]["count"]
    if len(ids) != min(total, 20) or len(ids) != len(set(ids)):
        raise ValueError("incomplete or duplicate page")
    return dict(area=area, topic=topic, group=group, db=db, url=url, sha256=sha256(raw).hexdigest(),
                time=datetime.now(timezone.utc).isoformat(), total=total, truncated=total > len(ids),
                ids=ids, diagnostics=diagnostics), data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path, help="private working directory outside the repository")
    parser.add_argument("--limit", type=int)
    parser.add_argument("--db", choices=["openalex", "pubmed"])
    args = parser.parse_args()
    if args.cache.resolve().is_relative_to(ROOT):
        parser.error("keep raw responses outside the repository")
    args.cache.mkdir(parents=True, exist_ok=True)
    count = 0
    for key in plan():
        if args.db and key[-1] != args.db:
            continue
        dest = args.cache / ("-".join(key).replace(" ", "_") + ".json")
        if dest.exists():
            if json.loads(dest.read_bytes())["log"]["url"] != query(*key[1:]):
                raise ValueError("changed query, use a new directory")
            continue
        if args.limit is not None and count >= args.limit:
            break
        print(*key, flush=True)
        record, data = collect(key)
        with dest.open("x", encoding="utf-8") as output:
            json.dump(dict(log=record, response=data), output)
        count += 1
        if key[-1] == "openalex" and record["diagnostics"]["remaining"] <= 100:
            break
        time.sleep(1.5)


if __name__ == "__main__":
    main()
