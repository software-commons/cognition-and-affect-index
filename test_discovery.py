from collections import Counter, defaultdict
from datetime import datetime
import json
from pathlib import Path
import unittest
from unittest.mock import patch

from tools import discover, pubmed

RESEARCH = Path(__file__).resolve().parent / "research"


def read(name):
    return [json.loads(line) for line in (RESEARCH / name).read_bytes().splitlines()]


class Discovery(unittest.TestCase):
    def test_plan(self):
        expected = list(discover.plan())
        self.assertEqual(len(expected), 210)
        logs = read("queries.jsonl")
        self.assertEqual([(r["area"], r["topic"], r["group"], r["db"]) for r in logs], expected)
        for row in logs:
            self.assertEqual(row["url"], discover.query(row["topic"], row["group"], row["db"]))
            if row["state"] == "pending":
                self.assertNotIn("ids", row)
                continue
            self.assertEqual(row["state"], "searched")
            self.assertRegex(row["sha256"], "^[0-9a-f]{64}$")
            self.assertIsNotNone(datetime.fromisoformat(row["time"]).tzinfo)
            self.assertEqual(len(row["ids"]), min(20, row["total"]))
            self.assertEqual(row["truncated"], row["total"] > len(row["ids"]))
            self.assertEqual(len(row["ids"]), len(set(row["ids"])))
            for identifier in row["ids"]:
                self.assertRegex(identifier, r"^W[0-9]+$" if row["db"] == "openalex" else r"^[0-9]+$")

    def test_dispositions(self):
        expected = set()
        for log in read("queries.jsonl"):
            expected.update((log["area"], code) for code in log.get("ids", []))
        found = Counter()
        editions = defaultdict(set)
        for row in read("candidates.jsonl"):
            self.assertIn(row["decision"], ("included", "excluded", "unresolved"))
            self.assertTrue(row["reason"])
            if row["doi"]:
                self.assertNotIn(row["doi"], editions[row["area"]])
                editions[row["area"]].add(row["doi"])
            found.update((row["area"], code) for code in row["ids"])
        self.assertEqual(found, Counter(expected))

    def test_bibliography_is_not_identity(self):
        sample = b"""<PubmedArticleSet><PubmedArticle>
          <MedlineCitation><PMID>7</PMID></MedlineCitation>
          <PubmedData><ArticleIdList><ArticleId IdType="doi">10.1/article</ArticleId></ArticleIdList>
          <ReferenceList><Reference><ArticleIdList><ArticleId IdType="doi">10.2/reference</ArticleId>
          </ArticleIdList></Reference></ReferenceList></PubmedData></PubmedArticle>
          <PubmedBookArticle><BookDocument><PMID>8</PMID><Book><BookTitle>Book</BookTitle>
          </Book></BookDocument></PubmedBookArticle></PubmedArticleSet>"""
        with patch.object(pubmed, "urlopen") as open_url:
            open_url.return_value.__enter__.return_value.read.return_value = sample
            rows = dict(pubmed.fetch(["7", "8"]))
            self.assertEqual(rows["7"]["doi"], "10.1/article")
            self.assertEqual(rows["8"]["category"], "Book")
