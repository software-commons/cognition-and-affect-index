# Research register · CAI-01

The [frozen questions](../SCOPE.md) and cutoff precede extraction. This working register supersedes the initial zero counts. No result is a release. Discovery records are leads. Only the specific SCES revisions below carry research decisions.

## Search and screening

The program generated 210 requests from 35 topics, three variants and two databases. Each line in queries.jsonl records a request, timestamp, raw response digest, count, truncation flag, diagnostics and identifiers in relevance order, or an explicit pending request without results. PubMed records were fetched by PMID. An initial local parser incorrectly collected bibliography DOIs. The replacement fetch used only the article's identifier list, with a separate path for books.

Use tools/discover.py, tools/pubmed.py and tools/inventory.py in order with the same private cache directory as their argument. Keep full abstracts outside Git. Use a new directory for new rankings and retain previous ledgers. Review all changed matches before updating the inventory. The OpenAlex collector reserves shared free capacity.

Each candidates.jsonl line is a within-area identity. Numbers are PMIDs, W-prefixed codes are OpenAlex works. Count each ID once per row. Combine matching DOIs, use normalized titles for missing identifiers and keep distinct DOI editions separate. Grouping does not imply independent corroboration. Screening uses titles and available PubMed abstracts. A no-task-cue exclusion is automatic at that level. A different-task exclusion is a cue hit screened outside the named contrast. screened.txt freezes the initial cue list. decisions.json records exceptions and ambiguous cases. These are screening decisions, never proof of absence. No eligible synthesis or separate named manual was identified for extraction.

The [independent challenge](scope-review.md) applies to C1–C4. It tested additional terms and reopened leads. Half or more of these records had only titles. The reviewer identified cases now retained for follow-up.

| Area | Queries run / planned | Ranked positions | Unique within row | Assessment |
| --- | ---: | ---: | ---: | --- |
| C1 | 30 / 30 | 434 | 407 | Insufficient screening evidence for suspended form recovery. Three method checks open. |
| C2 | 42 / 42 | 789 | 747 | Supplemental warning report supported. Shortcut recall insufficient with three records open. |
| C3 | 36 / 36 | 641 | 603 | Insufficient within this screen. No scoped reversibility judgment found. |
| C4 | 30 / 30 | 481 | 468 | Insufficient for novel rule transfer. Two exact-edition checks open. |
| C5 | 27 / 30 | 408 | 387 | Unfinished. Workload searches pending. |
| C6 | 21 / 42 | 318 | 307 | Unfinished. Permission reaction is adjacent evidence only. |

All other ranked candidates are excluded at screening for the exact questions. No finding is adjudicated disputed or refuted. Eight unresolved leads are distinct from the 24 pending searches. No conclusions on unanswered questions.

- **C1.** [Storch, report pp. 3, 5 and 10](https://www.interruptions.net/literature/Storch-DE92011295.pdf) distinguishes mouse and keyboard data entry under telephone interference. No transfer to touch or screen reader. HTTPS retrieval 2026-12-29 02:54:44 UTC returned 544790 bytes, SHA-256 f9d2a2dae276657926ed3c8b7b96602dbf020a1d1e2f689af37bfca01f72b931. [Yeung and Li](https://commons.ln.edu.hk/sw_master/5127/) leaves the precise manual task unresolved.
- **C2.** Spoken passage comprehension, gesture elicitation and producing a trained keyboard shortcut after delay require different probes. Check the chapter and gesture methods in the unresolved list before inferring more.
- **C3.** [Information quality nudges](https://hcirxiv.org/2025.chi.479/), [observers identifying errors](https://arxiv.org/abs/2104.07153) and [designers discussing accessibility](https://compass.acm.org/accepted-short-papers/) do not establish user confidence under matched reversible and irreversible choices with comparable stakes, feedback and expertise.
- **C4.** Rodent categorization and tapping retention cannot resolve human conceptual transfer. Check the original puzzle edition and switch-access examples. The [later map study](https://arxiv.org/abs/2402.06741) cannot substitute for a different edition.
- **C5.** Device control workload cannot isolate setup duration or fatigue in touch and dictation workflows. Keep these questions open.
- **C6.** The [incremental clarification study](https://www.frontiersin.org/journals/dementia/articles/10.3389/frdem.2024.1343052/full) evaluates models. Background discussion of frustration cannot substitute for an elicited human response.

## Supplemental and adjacent evidence

The implementation brief requires a warning demonstration. A separate search targeted warning symbols, intended meaning, choice tests and distractors outside the ranked database screen. It does not alter the frozen questions or inflate the search yield. [Wolff and Wogalter, Table 2](https://www.safetyhumanfactors.org/wp-content/uploads/2020/07/152%29Wolff%2CWogalter%281998%29.pdf#page=9) motivated the distractor challenge. No corroboration or score conversion is asserted.

- [Lesch et al.](https://www.safetyhumanfactors.org/wp-content/uploads/2020/07/330%29Lesch%2CHorrey%2CWogalter%2CPowell%282011%29.pdf#page=6) · warning-label-pairs revision 1. Only acceptance of the intended label **and** rejection of its distractor counted as correct. Authors report 31.6% before and 73.6% after scenario training. No causal estimate or participant count is inferred. Do not substitute confidence, filler responses or latency. Eligibility limits generalization by vision, health, age and language.
- [Bente et al.](https://formative.jmir.org/2021/3/e27882) · prompt-sharing-reaction revision 1 from PMID 33724198. Some adults considered an extra permission choice unnecessary. Irritation is the authors' characterization. No count, personal state, actual adoption or urgent interruption is established. See the [source record](../sces/records/source/prompt-coronamelder--1.json) for attribution, CC BY 4.0 terms and unchanged archive edition.

Inspect sces/records for evidence and independent decisions. Both reports are provisional in the projection because there is no approved release selection. Recheck every six months for changed sources and earlier on correction, withdrawal, mapping, condition or reader change. Preserve original claims and receipts.
