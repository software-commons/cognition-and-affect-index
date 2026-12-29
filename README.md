# Cognition and Affect Index

Evidence-backed, versioned index of human cognitive and affective processes, attention, memory, learning, reasoning, and emotional responses.

**Development checkpoint.** All 11 examples are invented. No human data, validated instrument, scientific finding or release approval is present. See [scope and operation reviews](SCOPE.md), [measurement dependencies](MEASUREMENT.md) and [handoff](HANDOFF.md).

## Offline use

Use Python 3.11+ and the pinned Commons Engine 1.1.1 source in a sibling directory named engine. The offline archive includes that reader. From the index directory in PowerShell run

```powershell
$env:PYTHONPATH = (Resolve-Path ../engine).Path
python -B -m commons_engine fixtures
'{"id":"warning"}' | python -B -m commons_engine fixtures retrieve --input -
'{"id":"warning","method":"prompted choice","response":"meaning selection","interpretation":"selected intended meaning","target":"sample"}' | python -B -m commons_engine fixtures assess --input -
'{"id":"latency","method":"activation log","response":"click time","interpretation":"selected intended meaning","target":"sample"}' | python -B -m commons_engine fixtures assess --input -
'{"id":"warning","method":"prompted choice","response":"meaning selection","interpretation":"felt anxious","target":"person"}' | python -B -m commons_engine fixtures assess --input -
'{"id":"practice","population":"adult volunteers","expertise":"novice","setting":"touchscreen lab","language":"en","task":"sort new icon","instrument":"sort-v1","window":"90 days"}' | python -B -m commons_engine fixtures transfer --input -
```

Discovery reports exact inputs and outputs. Inspect status, value, explanation, unknown fields and trace together. Follow the warning trace to `fixtures/scenarios.json#/warning`. The invented sample selected the intended meaning in 8 of 10 eligible responses. The first assessment matches that description only. The next two return unsupported inference and abstention. The transfer probe reports a window mismatch. Even identical scope never establishes equivalence. Missing required inputs are errors. Unknown or disputed facts may be retrieved raw but cannot support an affirmative inference. Use the trusted document digest in HANDOFF.md with --sha256 for replay.

## Construction and history

The initial edition is 0.1.0-draft. The scenario keys are permanent local identifiers. Assign a new descriptive key for a new construct or operationalization and never recycle one. Each contrast link identifies another example in the same edition. Instrument names include local versions. The schema defines illustrative inputs only. The exporter maps each field to a fact with the same name and a revisioned fixture locator. The common schema and rules travel in knowledge.json. The source digest binds canonical scenario data, schema and exporter bytes. Policy decisions live in build.py. Keep LF line endings.

For an offline rebuild on 64-bit Windows with CPython 3.12, use the archive’s sibling wheels directory. The lock file includes the exact locally built engine wheel. From the extracted index directory run

```powershell
py -3.12 -m venv ../verify
../verify/Scripts/python.exe -I -m pip install --no-index --find-links ../wheels --require-hashes -r requirements-win312.txt
../verify/Scripts/python.exe -I -B build.py
../verify/Scripts/python.exe -I -B -m unittest discover -s .
```

Other platforms need matching wheels for the dependencies in the handoff.

Keep the original edition for replay. Issue new editions with linked correction reasons and changed tests, withdraw affected authorizations, and reassess dependents before reuse. Preserve superseded bytes, reader and decisions. Never promote fixtures into SCES records. No index redistribution license has been granted here. Check rights per source before preserving or distributing any excerpts. Exclude restricted items and keys.
