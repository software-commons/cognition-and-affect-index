# Historical pre-adoption checkpoint Ã‚Â· 2026-12-28

See GOVERNANCE.md for superseding controls. This record and the original offline archive describe the pre-adoption snapshot only.

Base software-commons/cognition-and-affect-index main 167e70f31be8df458424874e9fb70676e237118c. Local draft snapshot SHA-256 of SHA256SUMS (all implementation files except this handoff and the manifest itself) is `e7fb15c0b6c65b5b791167be2b2e6c11d37d0434d8824440eeb25fc713035256`. Knowledge bytes SHA-256 `634d8649979c4009d1039c181d90b6c7de789d78064aae9eb4f855804ce7a6d8`. See SHA256SUMS for individual artifact pins.

## Status and decisions

- No prior implementation or adoption found. The first candidate uses the inherited SCIRS evidence baseline. The remote sces-v1.0 tag resolved to ab26f278422772f2d9e5d4dd016407d14372a710 in software-commons/.github. Its validator verified bundle 14da3f31f697ab828d4a4560f060dbe511861020db54bea7bc531e20ea0855ce. Only sces-v1.0.1 was covered by the visible tag ruleset. No domain-specific compatibility decision identified for switching. Confirm protected authorization of the baseline or obtain the applicable governance decision before adoption.
- The shared protected main revision 2db0a594e7dbc50c62659c9e306e9c2e3c48a0da supplies SCIRS 2.0, the common contract and knowledge validator. Its workflow pins software-commons/commons-engine a86b40ced8a6c064b47033a14bcfcbd16f16a35f (1.1.1), the sole tested reader. Preserve the reader with this snapshot. No earlier edition to migrate.
- GitHub reported index main unprotected with no required checks. No remote changes made. The manifest, instructions and workflows are proposals. Verify authorized policy pins, protected PR enforcement, successful required checks and independent review before research. Repeat the isolated verifier on any subsequent adoption candidate. The draft CI fixture job cannot replace the protected interpretation caller with a real selection report digest.
- 6/6 scope rows defined, 0/6 searched or independently reviewed. No claims, sources or research receipts. After adoption execute SCOPE.md under the exact pinned protocol, capture rights and evidence, seek counterexamples and obtain fresh independent review. Replace synthetic demonstrations with a separate source-backed projection and replay the changed-condition test. Keep open research separate from insufficient findings.
- 3/3 operations exercised on 11 synthetic scenarios, 0/3 independently approved. No active selection. Nine measurement tests deferred in MEASUREMENT.md with the first resumption command. No qualification, integration, tagging or publication.

## Reproduction

Use sibling directories sces and standard containing the two .github revisions above, plus engine at the reader pin. Local checks were repeated in an isolated CPython 3.12.16 environment with attrs 26.1.0, jsonschema 4.10.3 and pyrsistent 0.20.0. The engine wheel was built from the Git archive with setuptools 80.9.0, wheel 0.45.1 and SOURCE_DATE_EPOCH=1704067200. The archive supplies Windows x64 CPython 3.12 wheels and hash pins for offline domain tests. Follow README.md to set up the environment. For the shared checks use the same interpreter with the separate policy and standard revisions above. From the index checkout run

```powershell
python -I -B ../sces/tools/sces/validate.py --policy-only
python -I -B ../sces/tools/sces/validate.py --repo "$PWD" --repository software-commons/cognition-and-affect-index --base 167e70f31be8df458424874e9fb70676e237118c
python -I -B -m unittest discover -s . -v
python -I -B ../standard/tools/qualification/knowledge.py fixtures fixtures/cases.json --fixture
```

Local results were valid registry with no active publication, 10 passing domain tests including two rebuilds and changed evidence, 18 passing conformance cases with published false. Shared checks passed using `python -B -m unittest discover -s tests/sces` from sces (32), the same command for tests/qualification (10) and tests/knowledge (5) from standard, and `python -B -m unittest discover` from engine (18). The shared four-case synthetic measurement example also passed in fixture mode. Remote CI, source inspections and independent review remain unverified. See README.md for offline queries.
