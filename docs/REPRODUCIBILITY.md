# Reproducibility guide

## Environment

The validator and disclosure scanner use the Python 3 standard library. The snapshot stores UTF-8 JSON, JSONL, Markdown, SVG, and PNG. No network access is required.

## Validate the release

From the repository root:

```bash
python3 scripts/validate_release.py
python3 scripts/audit_public_release.py
```

Expected headline output from the validator:

```text
OK 35 questions
OK 35 reference answers
OK 35 rubrics
OK 26 configurations
OK 909 responses
OK 880 strict scores
OK 29 pending judgments
OK checksum manifest
```

The scanner should report zero unapproved findings. Its exact generated summary is stored in the release audit JSON.

## Load a reproducible analysis frame

```python
import json
from pathlib import Path

base = Path("releases/v0.1.0-seed35/data")

def jl(name):
    with (base / name).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]

q = jl("questions.jsonl")
r = jl("responses.jsonl")
s = jl("scores.jsonl")

scored = [row for row in s if row["strict_scored"]]
assert len(q) == 35
assert len(r) == len(s) == 909
assert len(scored) == 880
```

To compute an item mean:

```python
rows = [row["strict_unified_0_2"] for row in s
        if row["item_id"] == "EXT-03" and row["strict_scored"]]
mean = sum(rows) / len(rows)
```

Never replace a `null` strict score with zero. If a question asks about a missing-score interval, compute the explicit A/B/C/D quantities from `row["sensitivity"]` and state which scenario is being used.

## What is and is not reproducible

| Task | Snapshot alone |
|---|---|
| Validate counts, keys, hashes, joins | Yes |
| Recompute item means from strict observed scores | Yes |
| Recompute descriptive A/B/C/D totals from exported scenarios | Yes |
| Recompute every original majority/median judge vote | No — raw ballots are not in Seed-35 |
| Regenerate the 909 model outputs | No — historical endpoints and generation conditions are external |
| Turn the data into a fresh model leaderboard | No — design does not support that inference |

## Extending without mutating Seed-35

1. Create a new branch.
2. Copy the immutable release directory to a new semantic version or add a separate experiment directory.
3. Record changed prompts, references, rubrics, response inclusion, or scoring rules in a new changelog entry.
4. Add schemas or migrations before modifying data shape.
5. Run validation and disclosure audit.
6. Submit a pull request describing scientific impact and backwards compatibility.

Corrections of fact may amend documentation. Scientific changes to the measurement data require a new release.
