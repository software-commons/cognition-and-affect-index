# Cognition and Affect Index

Evidence-backed, versioned index of human cognitive and affective processes, attention, memory, learning, reasoning, and emotional responses.

**Independent work complete — awaiting Measurement Index.** All six frozen investigations have an [independent closure review](research/closure-review.md). Eight [access-limited records](research/access-needed.csv) remain scientifically unresolved. Two independently checked study reports are available in [research](research/README.md). The separate fixtures directory holds 11 invented examples. No release is qualified. See [scope](SCOPE.md), [governance](GOVERNANCE.md), [measurement dependencies](MEASUREMENT.md) and [handoff](HANDOFF.md).

## Offline use

Use Python 3.11+ and the pinned Commons Engine 1.1.1 source in a sibling directory named engine. The offline archive includes that reader. From the index directory in PowerShell run these queries on the research projection.

```powershell
$env:PYTHONPATH = (Resolve-Path ../engine).Path
python -B -m commons_engine research
'{"id":"warning"}' | python -B -m commons_engine research retrieve --input -
'{"id":"warning","method":"paired-target-acceptance-and-distractor-rejection","response":"paired yes/no judgments","interpretation":"selected intended meaning and rejected distractor","target":"sample"}' | python -B -m commons_engine research assess --input -
'{"id":"warning","method":"paired-target-acceptance-and-distractor-rejection","response":"click times alone","interpretation":"selected intended meaning and rejected distractor","target":"sample"}' | python -B -m commons_engine research assess --input -
'{"id":"warning","method":"paired-target-acceptance-and-distractor-rejection","response":"paired yes/no judgments","interpretation":"felt anxious","target":"person"}' | python -B -m commons_engine research assess --input -
'{"id":"permission"}' | python -B -m commons_engine research retrieve --input -
'{"id":"warning","population":"native-English-18-35-and-55-70","expertise":"not-stratified","setting":"computer","language":"en","task":"warning-label-judgment","instrument":"Lesch-2011-semantic-relatedness","window":"one year"}' | python -B -m commons_engine research transfer --input -
```

The paired judgments support a description of sample responses. Replacing them with timings returns unsupported inference. Asking about a person's anxiety returns abstention. The transfer check flags the changed window and identifies unstratified expertise. A blank descriptor, unavailable value or unstratified group leaves that field unresolved. Required inputs must be strings. Use this edition's descriptor vocabulary. The rule treats text without ASCII letters or digits as missing and reserves unavailable markers such as unknown even within longer strings. It does not compare free-form prose. Read all reasons together. Follow `sces:claim/warning-label-pairs` revision 1 to [the claim](sces/records/claim/warning-label-pairs--1.json), [citation](sces/records/dependency/warning-pairs-report--1.json) and [study](sces/records/source/lesch-et-al-2011--1.json). See [research mappings](research/mappings.json) for the policy labels. A policy label and a literal match cannot validate a mental state. No online dependency, measurement engine or application is needed.

## Synthetic exercises

With the same reader, use these controls separately.

```powershell
python -B -m commons_engine fixtures
'{"id":"warning"}' | python -B -m commons_engine fixtures retrieve --input -
'{"id":"warning","method":"prompted choice","response":"meaning selection","interpretation":"selected intended meaning","target":"sample"}' | python -B -m commons_engine fixtures assess --input -
'{"id":"latency","method":"activation log","response":"click time","interpretation":"selected intended meaning","target":"sample"}' | python -B -m commons_engine fixtures assess --input -
'{"id":"warning","method":"prompted choice","response":"meaning selection","interpretation":"felt anxious","target":"person"}' | python -B -m commons_engine fixtures assess --input -
'{"id":"practice","population":"adult volunteers","expertise":"novice","setting":"touchscreen lab","language":"en","task":"sort new icon","instrument":"sort-v1","window":"90 days"}' | python -B -m commons_engine fixtures transfer --input -
```

Discovery reports exact inputs and outputs. Inspect status, value, explanation, unknown fields and trace together. Follow the warning trace to `fixtures/scenarios.json#/warning`. The invented sample selected the intended meaning in 8 of 10 eligible responses. The first assessment matches that description only. The next two return unsupported inference and abstention. The transfer probe reports a window mismatch. Even identical scope never establishes equivalence. Missing required inputs are errors. Unknown or disputed facts may be retrieved raw but cannot support an affirmative inference. Use the trusted document digest in HANDOFF.md with --sha256 for replay.

## Construction and history

Run `build.py` and `research_build.py` without arguments. Each exporter replaces its own `knowledge.json`. Both now reject extra arguments before reading inputs or writing a file. The script changes produce new source digests and dataset editions `0.1.1-draft` and `0.2.1-research`. The schema, rules and records are unchanged. See [the handoff](HANDOFF.md) for current digests and the exact earlier checkpoint for replay.

The initial synthetic edition is 0.1.0-draft. The scenario keys are permanent local identifiers. Assign a descriptive key for a new construct or operationalization and never recycle one. Each contrast link identifies another example in the same edition. The synthetic exporter maps each field to a fact with the same name and a revisioned fixture locator. The common schema and rules travel in each knowledge.json. The synthetic source digest binds canonical scenario data, schema and exporter bytes. Keep LF line endings.

The distinct 0.2.0-research edition takes the statement, reported value, scope, conditions, limitations and source from the pinned SCES records. The mapping supplies local terminology and alternatives. Each mapped field links to its policy digest and source claim. The role field distinguishes the supplemental warning demonstration and the adjacent C6 judgment. See the [independent replay](research/replay.md). The research source digest binds the input manifest, mappings and both exporter files. Changes to the registry require reassessment. Retain the selection, receipt and rights distinctions in the original registry when reusing a projection. No reader approval is supplied.

For an offline rebuild on 64-bit Windows with CPython 3.12, use the archive’s sibling wheels directory. The lock file includes the exact locally built engine wheel. From the extracted index directory run

```powershell
py -3.12 -m venv ../verify
../verify/Scripts/python.exe -I -m pip install --no-index --find-links ../wheels --require-hashes -r requirements-win312.txt
../verify/Scripts/python.exe -I -B build.py
../verify/Scripts/python.exe -B research_build.py
../verify/Scripts/python.exe -I -B -m unittest discover -s .
```

Other platforms need matching wheels for the dependencies in the handoff.

Keep the original edition for replay. Issue new editions with linked correction reasons and changed tests, withdraw affected authorizations, and reassess dependents before reuse. Preserve superseded bytes, reader and decisions. Never promote fixtures into SCES records. No index redistribution license has been granted here. Check rights per source before preserving or distributing any excerpts. Exclude restricted items and keys.
