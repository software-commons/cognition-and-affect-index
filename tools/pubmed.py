"""Fetch PubMed screening material into the private discovery cache only."""
from pathlib import Path
import json
import sys
import time
from urllib.request import urlopen
from urllib.error import HTTPError
from xml.etree import ElementTree

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id="


def fetch(ids):
    for attempt in range(4):
        try:
            with urlopen(BASE + ",".join(ids), timeout=45) as stream:
                root = ElementTree.fromstring(stream.read())
            break
        except HTTPError as exc:
            if exc.code not in (429, 502, 503, 504) or attempt == 3:
                raise
            time.sleep(max(int(exc.headers.get("Retry-After", "0")), 5 * 2**attempt))
    for article in root:
        def text(path):
            return " ".join("".join(item.itertext()) for item in article.findall(path))

        if article.tag == "PubmedBookArticle":
            yield text("./BookDocument/PMID"), dict(
                title=text("./BookDocument/ArticleTitle") or text(".//BookTitle"),
                abstract=text(".//Abstract/AbstractText"), doi=text("./PubmedBookData/ArticleIdList/ArticleId[@IdType='doi']"),
                language=text(".//Language"), year=text(".//PubDate/Year"), category="Book", pmc="")
            continue
        yield text("./MedlineCitation/PMID"), dict(
            title=text(".//Article/ArticleTitle"), abstract=text(".//Article/Abstract/AbstractText"),
            doi=text("./PubmedData/ArticleIdList/ArticleId[@IdType='doi']"), language=text(".//Article/Language"),
            year=text(".//JournalIssue/PubDate/Year"), category=text(".//PublicationType"),
            pmc=text("./PubmedData/ArticleIdList/ArticleId[@IdType='pmc']"))


def main(cache):
    if cache.resolve().is_relative_to(Path(__file__).resolve().parents[1]):
        raise ValueError("use a separate private directory")
    ids = {i for p in cache.glob("*-pubmed.json") for i in json.loads(p.read_bytes())["log"]["ids"]}
    folder = cache / "metadata"
    folder.mkdir(exist_ok=True)
    todo = sorted(i for i in ids if not (folder / (i + ".json")).exists())
    for start in range(0, len(todo), 75):
        batch = todo[start:start+75]
        print(start, len(todo), flush=True)
        for pmid, item in fetch(batch):
            if pmid not in batch or not pmid.isdigit():
                raise ValueError("unexpected article")
            (folder / (pmid + ".json")).write_text(json.dumps(item), encoding="utf-8")
        time.sleep(2)
    print("missing", sorted(i for i in ids if not (folder / (i + ".json")).exists()))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
