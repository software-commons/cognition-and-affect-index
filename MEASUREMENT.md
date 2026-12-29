# Measurement dependency register

Read the [governance file](https://github.com/software-commons/measurement-index/blob/79f05df1eb3cf8440e07d179dd9fdad98fdba62d/docs/governance.md) and README. No explicitly stable contract identified. All nine tests below are deferred. Source names refer to proposed local fixture definitions in fixtures/scenarios.json. Examples are invented. Preserve original values and conditions. No external entities, equivalences, aggregates or combined scores are authorized.

| Test | Local source and affected operation | Missing semantics | Future probe and expected behavior |
| --- | --- | --- | --- |
| M1 | warning.indicator, assess, intended selections / eligible answers | eligible count and proportion denominator | Contrast 8 of 10 eligible with 8 of 12 enrolled. Reject denominator substitution. |
| M2 | latency.indicator, transfer, display to activation | duration endpoints, unit and censoring | Compare 420 ms from display with 420 ms from speech end. Flag different origins. |
| M3 | frustration.response, assess, low < medium < high | ordered judgments and allowed transformations | Preserve order and reject equal gaps or averaging codes. |
| M4 | frustration.instrument, transfer, higher label means more reported frustration | polarity and allowable reversal | Reverse anchors without a mapping. Withhold aligned comparison. |
| M5 | warning.instrument and language, transfer, warning-v1 en | immutable revision and validated crosswalk | Swap to v2 or a translation without linkage. Require separate evidence of comparability. |
| M6 | resumption.indicator, assess, first step per interruption | observational unit and repeated dependence | Two calls for one person must not count as two independent participants. |
| M7 | shortcut.window and practice.window, transfer, elapsed time since training | interval anchor, retraining and tolerance | Insert rehearsal before day seven. Flag changed interval and reject immediate-to-delayed substitution. |
| M8 | warning.indicator, assess, observed count only | uncertainty type, method, sampling assumptions | Supply 8 of 10 without interval metadata. Keep precision unresolved. |
| M9 | warning.response, assess, unanswered prompt | missingness, exclusions and nonresponse | Add two omitted answers. Preserve omissions separately from incorrect answers. |

## Reported observations

The [warning report](sces/records/claim/warning-label-pairs--1.json) retains the authors' two reported percentages and conjunctive definition. M1 must distinguish paired-symbol scoring from single decisions or proportions of people. M2 excludes latency substitution. M5–M9 block instrument transfer, treating the same participants as independent, delayed-retention inference, reconstructed precision and imputing missing judgments. The [permission report](sces/records/claim/prompt-sharing-reaction--1.json) has no known numerator for the reaction. M1, M8 and M9 preclude a response rate from a subgroup size alone. M3–M5 prevent conversion of a qualitative characterization to a numeric rating or a calibrated comparison. The research projection preserves descriptions only.

For a future run first execute `python -B -m unittest test_index.Draft.test_measurement_boundary` with the pinned reader. Verify independent qualification, withdrawal status and authorization of the completed edition. Pin owner, immutable release, entity versions and digest. Recheck all provisional mappings against their definitions and run M1–M9 with matching, missing, incompatible and unqualified dependencies. Repeat domain review and validate the exact new output before considering acceptance. The current negative controls reject caller assertions of measurement status. Run `python -B -m unittest test_index.Draft.test_external_dependency` to exercise missing, incompatible and unapproved peer references against a synthetic peer. It cannot test a future contract.
