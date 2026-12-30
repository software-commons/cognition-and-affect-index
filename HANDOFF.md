# Cognition and Affect · development handoff · 2026-12-29

The sibling assignments in the checksum-bound SCOPE.md describe this snapshot only. Consult the [Software Commons knowledge architecture](https://github.com/software-commons/.github/blob/main/docs/KNOWLEDGE_ARCHITECTURE.md) for current ownership.

**Independent work complete — awaiting Measurement Index.**

All six frozen areas passed [independent development review](research/closure-review.md). No independently actionable development gap remains within the authorized scope. The [eight access limitations](research/access-needed.csv) retain their scientific uncertainty, retrieval history and reconsideration triggers. They do not support conclusions about the missing evidence. The [reviewed baseline](https://github.com/software-commons/cognition-and-affect-index/tree/b1345c3ba7874297797ee1db9f4d8d5f06992e6e) preserves the original research and operations. Development closure changes neither projection nor any source, claim, ranking, disposition or control.

All [M1–M9](MEASUREMENT.md) remain deferred. No polling or automatic restart. In a separately authorized Measurement phase, first run `python -B -m unittest test_index.Draft.test_measurement_boundary`. Verify independent qualification and withdrawal status, pin the immutable release and digest, then recheck mappings and the nine probes before acceptance. No scoring, qualification, tagging or publication here.

Protected [adoption PR 1](https://github.com/software-commons/cognition-and-affect-index/pull/1) integrated at c2e8eb7e0ab8f8b5c528c093975abbd842eac060. The tree matched the independently reviewed b65ce547c11526bb3ee411e45a415e8e0c371d52. GitHub Actions push runs 52434441572 and 52434441155 passed. Ruleset 30757578 requires PRs, resolved threads and both checks against the current base, with no bypass. Shared protection of the original evidence tag under 30757536 resolved the adoption issue. See GOVERNANCE.md.

Snapshot SHA-256 of SHA256SUMS is `5245f22e07fa3c2ce127d8b36c8bf1107326ee40cbbe581b99927fc71ef64503`. It covers implementation, registry, projections, logs and decisions excluding this handoff and the manifest itself. Preserve LF and exact binary bytes. The original pre-adoption handoff remains at the adoption commit.

| Artifact | SHA-256 |
| --- | --- |
| research/knowledge.json | `a2075270c56a6a4bb406ed79af49275a9339b156613ed1ffa7fbce8eed92b824` |
| fixtures/knowledge.json | `634d8649979c4009d1039c181d90b6c7de789d78064aae9eb4f855804ce7a6d8` |

Two reports have two separate executions each with direct source receipts and targeted challenges. They support only the paired response description and the qualitative prompt report in [the register](research/README.md). Three research operations and corresponding synthetic cases run offline. See [historical operation review](research/operation-review.md) for exact coverage. No active selection, approved receipt, scoring or publication.

## Follow-up checkpoint

The [9c6ede5 archive](https://github.com/software-commons/cognition-and-affect-index/tree/9c6ede586fecc4ae3499d78ed67b70b54cf32a7e) retains the first projection, original review, ledgers and handoff. The [frozen oracle](research/oracle.md), [source inspection](research/source-check.md) and [technical replay](research/replay.md) apply to 0.2.0-research. The 42 single-field failures now return field-specific unresolved reasons. An additional whitespace failure in the first revision led to a second revision and fresh replay. Read all reasons and the unqualified status. No claim revision changed.

All 210 planned requests completed, up from 186. Positions increased from 3,071 to 3,551 and candidates from 2,919 to 3,368. Screening exclusions increased from 2,911 to 3,360. Four original leads remain open and four new ones require evidence. See [review and retrieval limits](research/README.md). C3 and C5 are inconclusive within the screen. The remainder have outstanding method checks. No scientific absence claim follows.

Follow-up activity on 29 December 2026 started by 20:01 UTC. The resumed collector succeeded on its first run with normal 1.5-second pacing. No capacity wait or scheduled retry. The previous handoff records the original quota failure. No automatic restart.

## Conditional evidence review

From the repository, with the pinned Python and original private work/cache, run the following read-only comparison before seeking new methods.

```powershell
python -B tools/inventory.py PRIVATE_CACHE --check
```

Only when the relevant trigger occurs in a future authorized review, revisit affected items in [decisions.json](research/decisions.json) using lawful exact-edition access. Recheck the three abstract-only exclusions if new procedures become available. Reconcile changed inputs separately and independently review affected scope and provenance. Preserve restricted text outside Git. Keep M1–M9 deferred even if the dependency finishes. No qualification, integration with Measurement, publication or tagging.

## Reproduction

Use the [offline guide](README.md) and CPython 3.12.16 with attrs 26.1.0, jsonschema 4.10.3, pyrsistent 0.20.0 and Commons Engine 1.1.1 from a86b40ced8a6c064b47033a14bcfcbd16f16a35f. The wheel uses setuptools 80.9.0, wheel 0.45.1 and SOURCE_DATE_EPOCH=1704067200. The archive includes domain test dependencies for x64 Windows and the engine source. Separate sibling Git exports for shared verification are sces at ab26f278422772f2d9e5d4dd016407d14372a710 and standard at 2db0a594e7dbc50c62659c9e306e9c2e3c48a0da from software-commons/.github.

```powershell
python -I -B ../sces/tools/sces/validate.py --policy-only
python -I -B ../sces/tools/sces/validate.py --repo "$PWD" --repository software-commons/cognition-and-affect-index --base b1345c3ba7874297797ee1db9f4d8d5f06992e6e
python -I -B -m unittest discover -s . -v
python -I -B ../standard/tools/qualification/knowledge.py fixtures fixtures/cases.json --fixture
```

Local checks passed with a valid registry, no active publication, 29 domain tests and 18 shared conformance cases. Both projections rebuilt identically. Both discovery calls and all eleven README operation requests ran through the pinned reader. Shared checks on unchanged dependency revisions passed 32 SCES, 10 qualification, five knowledge and 18 engine tests with unittest discovery, plus the four-case reference example.
