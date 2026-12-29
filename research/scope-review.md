# Independent scope challenge · CAI-01 · C1–C4

Codex reviewer `/root/scope_review` · 2026-12-29 UTC. Development review only. No warning adjudication, claim verification, approval or rights clearance.

## Inventory check

I compared the union of returned identifiers by row with the flattened candidate ID sets. All four symmetric differences were empty. I screened title and available abstract fields programmatically, then examined selected hits and sought fresh abstracts independently. I did not use the prior cue field to select candidates. This checks the supplied inventory, without rerunning ranking, validating every merge or establishing eligibility from full texts.

| Row | Queries | Truncated | Returned positions | Candidate records | Missing abstract |
| --- | ---: | ---: | ---: | ---: | ---: |
| C1 | 30 | 19 | 434 | 407 | 252 |
| C2 | 42 | 39 | 789 | 747 | 391 |
| C3 | 36 | 30 | 641 | 603 | 315 |
| C4 | 30 | 23 | 481 | 468 | 253 |

Local input SHA-256 at inspection

- triage.json `2df28e0e8ff5fa896dc484504d38240f32f10054cdf7c01470fa29609c1f4b89`
- queries.json `630a69e2ec6e0d3d335a76b5c6cb13dfc85196771d79a35023148522e9cc7e31`

## Judgments

**C1 · Insufficient in this screen, material retrieval still open.** I paired interruption, resumption, switching, distraction and dual-task terms with phone, touchscreen, assistive input, form, entry and interface terms. I also looked for placekeeping, screen readers and resumption lag. The strongest challenge is W2347061548. The [UWA abstract](https://research-repository.uwa.edu.au/en/publications/prototyping-the-machine-human-dialogues-in-a-smartphone-voice-cal/) describes competing calls during manual tasks. The indexed excerpt leaves the exact task and resumed step unclear. Obtain the procedure before excluding this lead. Check W2093707267, W2117864120 and W129133421 for form entry and call modality too. PMID 35710569, abstract task description, pairs visual search with slider control. Its simultaneous tasks cannot resolve return to a suspended form. PMID 40581989 concerns documentation disruption and merits a check for embedded studies if admitted. I could not establish step accuracy by experience, call duration, switch time or screen-reader use.

**C2 shortcuts · Insufficient in this screen.** I tested shortcut, hotkey, keyboard, accelerator, keystroke, mnemonic, command, gesture and memorability variants. PMID 22317245, abstract closing sentences, maps blind web users' usability problems to heuristics. PMID 31946132 concerns multiscript gaze typing. Neither abstract establishes post-training unaided command production. The [presentation description for W2901935952](https://www.youtube.com/watch?v=Ia9FkoeYYZY) concerns eliciting gestures. Check the paper for a separate delayed probe before closing it. Also check blind-user mental model leads W2064583043 and W2105421183 for trained commands. Distinguish generated gestures, prompted recognition and spoken free recall by delay, language proficiency and training modality. No inference about warning comprehension follows.

**C3 · Insufficient in this screen.** I checked confirmation, cancellation, undo, reversible and final actions, dialogue, magnification, voice errors, confidence and accessible choice. W4409746660, HCI anthology abstract, evaluates information quality nudges for older listeners. W3156929310, arXiv abstract validation task, uses observers judging silent reaction clips. PMID 39263152, abstract comparison and conclusion, tests blind users' typing with word prediction and recommends pitch cues. PMID 32667895 describes logged cancellations. These do not establish users' own stated confidence about consequences under matched reversible and final choices. Recheck W7169662140 for user data alongside designer perspectives. Magnification, expertise, alternatives, stakes, error feedback and framing remain unresolved.

**C4 · Insufficient in this screen.** I challenged with categorization, discrimination, sorting, rule learning, set shifting, novel stimuli, generalization, transfer, tablet and switch access. PMID 32383519, title and abstract, addresses rodent touchscreen categorization. W2975455921 warrants a task check before treating skill retention as purely motor. W4310936910 warrants separate inspection. The later related Retzzles report (arXiv 2402.06741, abstract) examines map recall and cannot stand in for the logged edition. Check W3197932964 for accessible task examples. I could not verify new-item sorting after instruction with practice and delay separated, including switch users and returning users.

These judgments concern inspectable screening evidence only. No directly eligible missed source was confirmed. Broad terms, ranking limits and sparse metadata could hide eligible tasks. Keep ambiguous records open for exact methods, participant characteristics, accommodations and conflicting results. Reassess if fuller texts, corrections, new access evidence or changed candidate sets alter these contrasts. No additional review was admitted for citation follow-up here.

## Acquisition record

Python urllib GET, host UTC at body read, HTTP status, response length and SHA-256 of raw bytes. Public metadata only. PubMed HTML returned cookie pages (203). I used EFetch PubmedArticle / MedlineCitation / Article / Abstract / AbstractText by PMID instead. The last two individual EFetch attempts returned 429 before a successful combined retrieval. Crossref message.abstract was absent for all five ACM records. ACM DOI pages returned 403. Direct UWA retrieval returned 403. The UWA and gesture description links above are search excerpts without raw receipts, retained solely for triage. arXiv and HCI anthology locators refer to the Abstract sections. No study text is redistributed.

Run `409148f6-5a91-4015-9ff0-a2185a0818c6`

- 2026-12-29T02:51:53.496797+00:00 HTTP 200 40629 bytes `8497ee93bdec47d2849268f3219599c1b6d4fdf1c660a2fd597bc1e71749dc97` <https://arxiv.org/abs/2104.07153>
- 2026-12-29T02:51:53.521798+00:00 HTTP 200 4945 bytes `21d52dcc059680ae490d7a1de17dca2dac364f234a99220bfcdd5684a2a7ec30` <https://api.crossref.org/works/10.1145/2851581.2892464>
- 2026-12-29T02:51:53.514619+00:00 HTTP 200 2404 bytes `df6cf48267bb046d71c4c3a92a418bc374dd1db00a388a448ae66fd9fd256426` <https://api.crossref.org/works/10.1145/1125021.1125034>
- 2026-12-29T02:51:53.581760+00:00 HTTP 200 8329 bytes `b03af45440b877e5969bf2d6fdafb7bdc35c2c39f3797c87bb0a243a8cb98001` <https://api.crossref.org/works/10.1145/3279778.3279793>
- 2026-12-29T02:51:53.639702+00:00 HTTP 200 34896 bytes `98a4b919abcfd3785094be2b07fc5344507b47534f3c24f774f33f97a3b6e18c` <https://api.crossref.org/works/10.1145/3706598.3713563>
- 2026-12-29T02:51:53.690338+00:00 HTTP 200 8254 bytes `3f3a8c75e7511f430354ffade176f887d3257a549ce7c4f069bbf46e440064e6` <https://api.crossref.org/works/10.1145/3532104.3571531>
- 2026-12-29T02:51:53.672823+00:00 HTTP 203 5590 bytes `6a38a78db3caef779772ab405f82f5c819a6f96114b5bbdcbe8b3473df1360c4` <https://pubmed.ncbi.nlm.nih.gov/22317245/>
- 2026-12-29T02:51:53.730048+00:00 HTTP 203 5590 bytes `81c7ac7e9753c3de8afcb6b06d0410d0d00aa41ac10524585d2a903c1aa00d36` <https://pubmed.ncbi.nlm.nih.gov/35710569/>
- 2026-12-29T02:51:54.658248+00:00 HTTP 203 5590 bytes `00d39d895c27aa0621f4cc1bd0f1cd7205f3a8fa59a404273812ded9858d56f5` <https://pubmed.ncbi.nlm.nih.gov/39263152/>
- 2026-12-29T02:51:53.757512+00:00 HTTP 203 5590 bytes `0de313cb22e04dd393ffe170bd8fd8d10573a09769512f27dbd991189762bef5` <https://pubmed.ncbi.nlm.nih.gov/32383519/>

Run `e0ecbca8-97de-49f3-887a-46e929a840dd`

- 2026-12-29T02:52:05.666596+00:00 HTTP 200 4478 bytes `cc9548afc7e2c9cad533aac5939f9d5de5cce78f2c5244494484c525e8772e3a` <https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=22317245>
- 2026-12-29T02:52:05.199574+00:00 HTTP 200 30622 bytes `47c4ba2b3e547d3fca5070b061a3f1b0894b075ac3394389d2b5a5bc6129d032` <https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=35710569>

Run `ce373664-2461-4a0b-a79c-0b172175c6fe`

- 2026-12-29T02:52:27.444801+00:00 HTTP 200 6119 bytes `360d019db414fee13e5102c9f1fcf3740c84b61b4125e6bf2da1ccc67c2214ba` <https://hcirxiv.org/2025.chi.479/>
- 2026-12-29T02:52:27.319931+00:00 HTTP 200 41007 bytes `1c92259d6f8764ed10798238656b96c6a2b2813451c9d0e4532e44f8a192d75c` <https://arxiv.org/abs/2402.06741>
- 2026-12-29T02:52:27.514151+00:00 HTTP 200 27563 bytes `6de9590ce3cd342395056b0ce2873c6bf5ef8abc4e4b940fbbcc59a63702b696` <https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id=39263152,32383519>
