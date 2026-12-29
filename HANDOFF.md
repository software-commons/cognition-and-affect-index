# Cognition and Affect · development handoff · 2026-12-29

Protected [adoption PR 1](https://github.com/software-commons/cognition-and-affect-index/pull/1) integrated at c2e8eb7e0ab8f8b5c528c093975abbd842eac060. The tree matched the independently reviewed b65ce547c11526bb3ee411e45a415e8e0c371d52. GitHub Actions push runs 52434441572 and 52434441155 passed. Ruleset 30757578 requires PRs, resolved threads and both checks against the current base, with no bypass. Shared protection of the original evidence tag under 30757536 resolved the adoption issue. See GOVERNANCE.md.

Snapshot SHA-256 of SHA256SUMS is `b8eaf0fc3075e72efd3569b633ce6923cad43115fb8d1b4ee0eb04ea84e2512d`. It covers implementation, registry, projections, logs and decisions excluding this handoff and the manifest itself. Preserve LF and exact binary bytes. The original pre-adoption handoff remains at the adoption commit.

| Artifact | SHA-256 |
| --- | --- |
| research/knowledge.json | `425fec7861ba353620e718dd28194a43bb801fcaa20b8fe0358d78e9d8ebd77c` |
| fixtures/knowledge.json | `634d8649979c4009d1039c181d90b6c7de789d78064aae9eb4f855804ce7a6d8` |

Two reports have two separate executions each with direct source receipts and targeted challenges. They support only the paired response description and the qualitative prompt report in [the register](research/README.md). Three research operations and corresponding synthetic cases run offline. See [independent operation review](research/operation-review.md) for exact coverage. No active selection, approved receipt, scoring or publication.

The 186 completed searches yielded 3,071 ranked positions and 2,919 within-area identities. Of those, 2,911 were excluded for the exact frozen questions and eight remain uncertain. The supplemental warning study is outside those counts. PMID 33724198 is excluded for urgent interruption and retained for a distinct permission reaction.

## Outstanding work

1. Resume the 24 outstanding OpenAlex requests when free capacity returns. HTTP 429 blocked the first workload request. Use `python -B tools/discover.py PRIVATE_CACHE --db openalex` with the retained work/cache from the task workspace. Recheck new matches, run tools/pubmed.py and tools/inventory.py against that cache and independently review C5 and C6. Keep changed rankings separate.
2. Recheck the open procedures against the exact editions in research/decisions.json. Preserve remaining access failures and reassess affected conclusions. No conclusion is authorized from incomplete research.
3. Keep M1–M9 deferred. Follow [the dependency checklist](MEASUREMENT.md) only in a future authorized phase. Do not promote, integrate a measurement edition or tag the draft.

## Reproduction

Use the [offline guide](README.md) and CPython 3.12.16 with attrs 26.1.0, jsonschema 4.10.3, pyrsistent 0.20.0 and Commons Engine 1.1.1 from a86b40ced8a6c064b47033a14bcfcbd16f16a35f. The wheel uses setuptools 80.9.0, wheel 0.45.1 and SOURCE_DATE_EPOCH=1704067200. The archive includes domain test dependencies for x64 Windows and the engine source. Separate sibling Git exports for shared verification are sces at ab26f278422772f2d9e5d4dd016407d14372a710 and standard at 2db0a594e7dbc50c62659c9e306e9c2e3c48a0da from software-commons/.github.

```powershell
python -I -B ../sces/tools/sces/validate.py --policy-only
python -I -B ../sces/tools/sces/validate.py --repo "$PWD" --repository software-commons/cognition-and-affect-index --base c2e8eb7e0ab8f8b5c528c093975abbd842eac060
python -I -B -m unittest discover -s . -v
python -I -B ../standard/tools/qualification/knowledge.py fixtures fixtures/cases.json --fixture
```

Local checks passed with a valid registry, no active publication, 22 domain tests and 18 shared conformance cases. Both projections rebuilt identically. All eleven README requests ran through the pinned reader. Shared checks on unchanged dependency revisions passed 32 SCES, 10 qualification, five knowledge and 18 engine tests with unittest discovery, plus the four-case reference example.
