# AraDiag-Zh v0.1.0 — Seed-35

This directory is the immutable machine-readable core of the first AraDiag-Zh release.

## Snapshot

| Property | Value |
|---|---|
| Release tag | `v0.1.0` |
| Semantic version | `0.1.0` |
| Release date | 2026-12-21 |
| Tasks | 35 |
| Task families | 7 |
| Model–tier configurations | 26 |
| Complete responses | 909 |
| Strict derived item scores | 880 |
| Pending judgments | 29 |

## Files

| Path | Purpose |
|---|---|
| `data/questions.jsonl` | Canonical delabeled prompts and trilingual titles |
| `data/reference_answers.jsonl` | Frozen reference answers |
| `data/rubrics.jsonl` | 35 structured rubric records |
| `data/responses.jsonl` | 909 responses with text SHA-256 |
| `data/scores.jsonl` | Strict score and A/B/C/D sensitivity fields |
| `data/model_configs.json` | 26 historical model–tier configurations |
| `data/questions_labeled_legacy.jsonl` | Original labeled prompt variant |
| `data/prefix_removals.json` | Exact ten-prompt delabeling ledger |
| `data/summary.json` | Counts and reported evidence boundary |
| `rubric/source/` | Frozen scoring guide, criteria, applicability review, position maps |
| `schemas/` | JSON Schemas for the main records |
| `checksums/SHA256SUMS` | Integrity hashes relative to this directory |
| `audit/public_release_audit.json` | Machine-readable disclosure scan |

## Minimal loading example

```python
import json
from pathlib import Path

release = Path("releases/v0.1.0-seed35")

def read_jsonl(relative):
    with (release / relative).open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream]

questions = read_jsonl("data/questions.jsonl")
responses = read_jsonl("data/responses.jsonl")
scores = read_jsonl("data/scores.jsonl")

assert len(questions) == 35
assert len(responses) == len(scores) == 909
assert sum(row["strict_scored"] for row in scores) == 880
```

## Interpretation warning

The exported strict scores are derived machine judgments from the originating study. They are not a human gold standard. Twenty-nine strict scores are `null` pending states. A/B/C/D fields are sensitivity scenarios, not confidence intervals or a live ranking.

Cite the versioned release and read `../../KNOWN_ISSUES.md` and `../../docs/LIMITATIONS.md` before analysis.

## Integrity

From the repository root:

```bash
python3 scripts/validate_release.py
python3 scripts/audit_public_release.py
```

The release archive attached to GitHub is a convenience mirror of this directory. If an archive and repository copy ever differ, treat the Git tag, checksum manifest, and public audit record as the review trail and report the discrepancy.
