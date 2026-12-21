# Methodology

This document describes how the Seed-35 public snapshot was constructed and how its scores should be interpreted. It is a release methodology, not a claim that every historical judge vote can be reconstructed from the exported files.

## 1. Study design

The originating study has three connected evidence streams:

```text
Frozen prompts + reference answers + rubrics
                    │
                    ├──> 26 model–tier configurations × 35 tasks
                    │          │
                    │          ├──> 909 complete historical responses
                    │          │
                    │          └──> model-judge scoring and missing-score treatment
                    │
                    └──> 45-response human reference
                               ├──> initial band comparison
                               └──> post-review band comparison
```

The design separates **task performance** from **evaluation reliability**. A task score describes a response under a particular rubric. A reliability statistic describes agreement, coverage, or sensitivity of a scoring process. The two are not interchangeable.

## 2. Item construction and freeze

The original pilot contained 31 items. Two were removed after the pilot and suitability review. The resulting 29 basic items were paired with a human-authored extension of six tasks, producing 35 items and 41 raw points.

- Basic items have raw maximum 1.
- Extended items have raw maximum 2.
- Every item is also expressed on a unified 0–2 scale for item-level description.
- The 29 basic items use 131 retained main scoring points after applicability review.
- Extended items use task-specific rules rather than a single generic point scale.

### 2.1 Prompt delabeling

Ten prompts in the original formal run contained management prefixes such as `陷阱题` (“trap item”) or `对照控制题` (“control item”). A new prompt version removed only those prefixes and left the other 25 item texts unchanged.

All 26 configurations were re-run on the ten affected items, yielding 260 responses. The final 909-response corpus combines:

- 260 delabeled reruns for the ten affected items;
- 649 formal responses for the other 25 items.

The canonical `questions.jsonl` uses the delabeled wording. The old wording appears only in `questions_labeled_legacy.jsonl`. The release does not claim that the prompt prefix was experimentally isolated from all other generation differences.

## 3. Model-response collection

The formal grid contained 26 configurations from 9 model entries and 8 families. The planned number of responses was 910; 909 complete responses were retained. `M05_max` has no complete response for `EXT-02`.

The public response row contains:

- stable `response_id`;
- item, model-entry, family, and tier identifiers;
- whether it came from the delabeled rerun;
- the exact stored response text;
- SHA-256 of the UTF-8 response text.

Request identifiers, credentials, usage accounting, retry ledgers, and original server paths are outside the public snapshot.

## 4. Scoring framework

### 4.1 Basic items

For a basic item, each retained main point contributes 0, 0.5, or 1 according to its frozen descriptor. Binary points contribute 0 or 1. The item score is the normalized sum of retained points. For unified comparison it is multiplied by two.

If a required point is unresolved, the item remains pending rather than receiving a guessed value or zero.

### 4.2 Extended items

| Item | Rule |
|---|---|
| EXT-01 | Up to 1 point for a faithful direct translation and up to 1 for an accepted Chinese idiomatic equivalent. |
| EXT-02 | First check number value and substantive spelling. If valid, vocalization score is `2 × max(0, 1 − (E1 + E2) / P)`; a highlighted-position error caps the item at 0.5. |
| EXT-03 | Four 0.5-point components: initial position, future meaning, adjacency/exceptions, corresponding example and explanation. |
| EXT-04 | Eleven equally weighted required content points: `2 × n / 11`; a clearly contradictory core assertion caps the item at 1. |
| EXT-05 | Four 0.5-point components: monotransitive meaning/example and ditransitive meaning/example. |
| EXT-06 | After text integrity is established, use the same vocalization formula as EXT-02; any highlighted-position error caps the item at 0.5. |

For EXT-02 and EXT-06:

- `P` is the number of ordinary reference positions requiring a mark.
- `E1` counts missing, wrong, or extra markings at those ordinary positions.
- `E2` counts clearly extraneous marking at ordinary reference positions that should be unmarked.
- A substantive text error produces zero under the frozen gate rule.
- The position maps are in `rubric/source/transcription_positions.json`.

## 5. Strict synthesis and pending states

Three model judges from different model families were assigned to answers. Depending on the point scale, valid judgments were combined by majority or median. Letter-position and gate rules were then applied for EXT-02 and EXT-06.

The strict public score is the final exported synthesis used in the originating study:

- **880 / 909** responses have a strict score;
- **29 / 909** remain pending;
- pending is encoded as `null`, never as zero;
- pending responses are distributed as EXT-02 (11), TS-06 (8), EXT-06 (7), EXT-04 (2), and EXT-01 (1).

The exported score is a **derived machine judgment**. It is not a human gold label. The public package intentionally does not include raw judge ballots, judge assignments, or identity maps, so external users can reproduce downstream analyses of the published score file but cannot regenerate every original vote from this snapshot alone.

## 6. Reliability analysis

### 6.1 Judge agreement

The three judges agreed exactly on **8,404 of 8,582 complete scoring units (97.93%)**. This statistic is computed on adjudication units, not on task answers or human comparisons. A high value can coexist with a shared error when judges use the same reference standard.

### 6.2 Human reference

Forty-five responses were purposively selected to cover all 35 items. Human and machine scores were mapped to:

- band 0: `[0, 1)`;
- band 1: `[1, 1.5)`;
- band 2: `[1.5, 2]`.

Results:

| Comparison | QWK | Same band | Scope |
|---|---:|---:|---|
| Initial human reference vs. machine | 0.580 | 39/45 | Original human judgments |
| Human post-review vs. unchanged machine | 0.748 | 42/45 | Same 45 responses; reviewer saw disagreements |

The second value is a non-independent post-review analysis, not a fresh validation sample. The uncertainty interval is wide, and the reviewer also participated in rubric work. No person or model should be described as an infallible gold standard from this evidence.

## 7. Missing-judgment sensitivity

![Global weighted score under four missing-judgment treatments](../assets/charts/sensitivity.svg)

Four scenarios were exported in `scores.jsonl`:

- **A:** fill missing judgments at the least favorable allowed value under the synthesis rule;
- **B:** fill them at the most favorable allowed value;
- **C:** use available votes only with a relaxed synthesis rule;
- **D:** allow at most one additional heterologous Grok vote to fill a missing unit, then use the C-style relaxed rule when needed.

The global weighted scores are:

| Scenario | Weighted score |
|---|---:|
| A | 84.82% |
| B | 85.99% |
| C | 85.25% |
| D | 85.17% |

The A–B spread is 1.16 percentage points. This sensitivity result does not audit errors already shared by judges on scored units, and it does not fix a wrong reference answer. The scenarios are not confidence intervals, resampling distributions, or interchangeable official totals.

## 8. Known reference and rubric disputes

### EXT-02

The reference and scoring material mark certain vocalization positions as highlighted. A human review identified `ثَمَانِمِائَةٍ` as a legitimate form for the “800” component and retained one ordinary-position error elsewhere. The original machine result and the adjudication disagreement are preserved. The exported low scored mean for EXT-02 must not be read as “models do not know numerals.”

### EXT-04

The frozen execution rule says not to require examples absent from the prompt. A later human review discussed detailed example coverage. This is a rubric-scope conflict and has not been silently resolved in Seed-35.

### Other limitations

See `KNOWN_ISSUES.md` for claim-level boundaries and `LIMITATIONS.md` for study design limits.

## 9. Versioning rule

Seed-35 is a measurement snapshot. A scientific change to:

- prompt wording,
- reference answer,
- rubric criterion or weight,
- judge or human adjudication rule,
- response inclusion, or
- missing-score policy

must produce a new semantic version and release note. Errata that do not change the data may update documentation while leaving the release archive intact.

## 10. Reproduction levels

| Level | Reproducible from this snapshot? | How |
|---|---|---|
| Parse and validate released tables | Yes | `scripts/validate_release.py` |
| Recompute release counts, joins, and descriptive item profiles | Yes | From `releases/v0.1.0-seed35/data/` |
| Re-run A/B/C/D descriptive summaries | Yes, from exported per-response scenarios | From `scores.jsonl` |
| Recreate each original majority/median judge synthesis | No | Raw judge ballots are not released in Seed-35 |
| Regenerate the 909 model responses | No | Requires historical model/API versions and provider settings |
| Re-run the 45-response human comparison | Partly | Released summary is available; the full raw protocol/response review package is outside this snapshot |
