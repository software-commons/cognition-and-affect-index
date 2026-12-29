# CAI-01 independent exclusion check · 29 December 2026

This is a development screening review by a separate Codex execution. It checks discovery material against SCOPE.md. It does not verify full methods, source rights or scientific claims. No rankings were changed. No additional searches were run against the databases.

## Replay and coverage

I reproduced [sample.json](sample.json) by running `python -B tools/sample.py PRIVATE_CACHE ORIGINAL_CANDIDATES` against the 9c6ede5 ledger. Parsed JSON matched. The original triage and query hashes are pinned in the script. SHA-256 of the sample was `4cb17edef9258de1dd78b96831425538edc62abaf6aea8c7cf87bbec0294a6a8` and of the privately supplied review.json was `b02a37c3695b15db8a6f263908c5cd78b59e40504cf76f8549c5fdde1d311233`.

I flattened the sample lists and joined by area and first ID. All 138 keys were distinct and present. For these keys the grouped IDs, titles, DOI fields and previously populated abstracts matched triage.json. I read the sampled titles, searched available text for the task and response terms below and inspected context for plausible matches. I compared the screen with the original ledger, which had 123 no-task-cue exclusions, 12 different-task exclusions and three individual reasons. I treated a missing abstract as a limit on assessment. Availability here means a nonempty indexed abstract field, which can include short descriptions.

Each cell gives **eligible exclusions in the sampling frame / drawn / abstract available at review**. T means originally title only and A means originally title with abstract. The final column labels within each group reflect title risk. A dash means no such stratum. To reproduce the third number count truthy `review[key]["abstract"]` values across each cell's sample. The 2,975 memberships in 89 strata overlap across search variants.

| Area and variant | T access | T ambiguous | T other | A access | A ambiguous | A other |
| --- | --- | --- | --- | --- | --- | --- |
| C1 access | 19/2/1 | 19/2/1 | 50/1/1 | 6/2/2 | 6/2/2 | 21/1/1 |
| C1 base | - | 48/2/1 | 46/1/0 | 4/2/2 | 21/2/2 | 75/1/1 |
| C1 contrary | - | 19/2/2 | 55/1/0 | - | 2/2/2 | 26/1/1 |
| C2 access | 76/2/2 | 29/2/2 | 26/1/1 | 18/2/2 | 20/2/2 | 83/1/1 |
| C2 base | - | 88/2/0 | 46/1/1 | 4/2/2 | 37/2/2 | 94/1/1 |
| C2 contrary | 2/2/2 | 51/2/2 | 78/1/1 | 1/1/1 | 16/2/2 | 87/1/1 |
| C3 access | 53/2/2 | 27/2/2 | 29/1/1 | 12/2/2 | 16/2/2 | 75/1/1 |
| C3 base | - | 71/2/2 | 45/1/0 | 2/2/2 | 33/2/2 | 74/1/1 |
| C3 contrary | - | 33/2/2 | 64/1/1 | 1/1/1 | 9/2/2 | 79/1/1 |
| C4 access | 42/2/2 | 11/2/1 | 26/1/1 | 14/2/2 | 15/2/2 | 44/1/1 |
| C4 base | 2/2/2 | 53/2/1 | 42/1/1 | - | 22/2/2 | 56/1/1 |
| C4 contrary | 1/1/1 | 24/2/1 | 53/1/1 | - | 15/2/2 | 50/1/1 |
| C5 access | 26/2/2 | 36/2/1 | 17/1/1 | 2/2/2 | 15/2/2 | 32/1/1 |
| C5 base | 1/1/0 | 49/2/1 | 27/1/1 | - | 37/2/2 | 63/1/1 |
| C5 contrary | - | 35/2/2 | 20/1/1 | 1/1/1 | 7/2/2 | 31/1/1 |
| C6 access | - | - | - | 12/2/2 | 27/2/2 | 62/1/1 |
| C6 base | - | - | 1/1/0 | - | 37/2/2 | 99/1/1 |
| C6 contrary | - | - | - | 1/1/1 | 11/2/2 | 60/1/1 |

Of 62 originally title-only exclusions, 47 gained text. All 76 originally populated entries retained text. At this screening level I found zero confirmed missed eligible studies in every cell. I challenge one automatic disposition pending a method check, C5 base T access (1/1). The other 137 showed no reason to reverse at this level. The sample does not estimate recall. Apply a fresh screen on changed inputs and rescreen the affected group if an eligible omission emerges.

The 15 keys still lacking abstract text are listed by area.

- C1 · W168371702, W3204747384, W7229603302, W809159, W2045980142
- C2 · W3043224858, W2484791146
- C3 · W2913960762
- C4 · W4322708022, W3178640270, W2031209781
- C5 · W4308741336, W2490889180, W7133808607
- C6 · 38919796

## Challenges and bounded conclusions

I also searched across the private dictionary for combinations of the following concepts, independent of the original cue flags. For C5 and C6 I scanned every key using title and available abstract searches, reviewed title listings including those outside the term matches, and inspected plausible abstracts. Entries can include aliases. The inventory determines candidate counts. IDs below identify private screening records and do not establish independent cohorts.

- **C1** · I paired interruption and resumption with calls, telephones, forms, manual tasks, touchscreens and screen readers. W7229603302 concerns mixed reality manufacturing. W4246833083 discusses workspace switching. For the original three leads, W129133421 leaves the interrupted mobile form unspecified, W2117864120 leaves the web task and competing call combination uncertain, and W2347061548 pairs calls with manual tasks but prototype ratings alone cannot establish return to the prior form step. Check access method, interruption length and experience before drawing a conclusion.
- **C2** · I paired warning, shortcut and hotkey with recognition, recall, training and comprehension. W7131231467's sign classification does not demonstrate users explaining a warning. W2064583043 describes a proposed mental model and literature discussion. W2105421183 lacks an abstract here. W2901935952 concerns eliciting gestures, which cannot establish delayed unaided recall after teaching. None of the three leads resolves the prompt, retention interval and proficiency questions from these inputs. Keep the separate warning example outside this ranked yield.
- **C3** · I checked reversibility, undo, final action and confirmation alongside speech, magnification, dialog and confidence. W4409721514 concerns recognition system scores and correction. A system score cannot supply the operator's confidence under changed stakes. Search preferences and keyboard performance also leave the matched finality, feedback and expertise contrast unresolved.
- **C4** · I checked sorting rules, card sorting, novel items and transfer against touch, switching and gestures. W2137064765 concerns movement. W3197932964 lacks abstract text here, so its treatment of switch access and novel probes remains uncertain. W4310936910 describes a puzzle retention study plan with preliminary material. It cannot establish delayed application of a taught sorting rule to new items. Check the exact survey and puzzle editions before relying on them.
- **C5** · I searched touch, mobile, tablet, dictation, transcription, speech input, setup, configuration, onboarding, typing and access terms. Reopen **W2490889180** for an explicit check of the touchscreen task, duration and effort reporting for participants with motor disabilities. Its title gives a modality and burden construct but leaves setup and duration unclear. W1976658878 compares transcription performance. W4387801443 and W2083455456 raise important accessibility questions around device actuation and Braille entry. W39714896 includes in-vehicle workload. These screens cannot isolate brief versus sustained setup from task complexity, rest, fatigue or access demands. Composite workload and detection performance alone cannot answer the self-report question.
- **C6** · I checked interruption, notification, reminder, alarm, warning, urgency, alert, prompts, voice failures, verbal commands and signaling distress alongside voice, assistive and mobile contexts. **W4412509922** warrants direct review for urgent verbal guidance during simulated rescue. Distinguish an urgent situation from prompt urgency and check experience and access. For **W1487784238**, distinguish rating synthetic warnings from responding during use. Check W2256114156, W2545462093 and W214716431 for methods and shared lineage before combining any evidence. W7204262022 and 28276963 require separation of user and supporter accounts and attribution to a particular alert. W3123236706 bundles reminders with therapy support. Weekly motivation cannot isolate a reminder response. W2980797530, W3005317865 and W2795679027 raise voice failure and recovery questions. Check possible pilot overlap and whether any event interrupted ongoing activity. In 39081607 the interruption premise does not itself constitute a participant response. Keep 33724198 adjacent. Permission judgments and adoption intentions cannot establish urgency, individual emotion or subsequent use.

These are limits of the screened inputs. The eight original method checks and new challenges require reconciliation with any separately acquired exact editions. This review supplies no negative effect, no substitute for direct inspection, and no decision that pending retrievals are complete.
