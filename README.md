<div align="center">
  <img src="assets/brand/hero.svg" alt="AraDiag-Zh — Arabic learning, diagnosed beyond the leaderboard" width="100%">
</div>

# AraDiag-Zh

**A diagnostic, open-research benchmark for evaluating how large language models answer Arabic-learning questions in Chinese-language contexts.**

English · [简体中文](README.zh-CN.md) · [العربية](README.ar.md)

[![Release](https://img.shields.io/badge/release-v0.1.0%20%C2%B7%20Seed--35-0E7C7B)](https://github.com/origami3521905038-hash/aradiag-zh/releases/tag/v0.1.0)
[![Data license](https://img.shields.io/badge/data%20%26%20docs-CC%20BY%204.0-F2B544)](LICENSE)
[![Code license](https://img.shields.io/badge/code-Apache--2.0-17343D)](LICENSES/Apache-2.0.txt)
[![Release audit](docs/PUBLIC_RELEASE_AUDIT.md)](docs/PUBLIC_RELEASE_AUDIT.md)

> **Seed-35 is the first frozen release, not the ceiling of the project.** AraDiag-Zh is designed as a long-lived research program for diagnostic evaluation, judge reliability, valid-variant handling, and future adaptive tasks.

## Why this project exists

An Arabic-learning assistant can produce a polished paragraph while missing the requested vocalization, accepting a false grammatical premise, or marking a legitimate language variant as wrong. A single aggregate score hides those differences. Agreement among model judges can look excellent even when the judges share the same reference-standard blind spot.

AraDiag-Zh treats evaluation as a **diagnostic instrument and an object of study**:

- **Chinese-context Arabic learning.** Tasks reflect the questions Chinese-speaking learners ask about Arabic grammar, correction, lexical choice, vocalization, register, and instruction following.
- **Beyond a leaderboard.** The release keeps task-level responses, item-specific rubrics, observed scores, pending judgments, and known scoring disputes together.
- **Evaluation of the evaluator.** Human-reference results and missing-score sensitivity are reported with their limits; high judge agreement is not presented as proof of correctness.

## The first release at a glance

| Asset | Seed-35 |
|---|---:|
| Frozen diagnostic items | **35** |
| Task families | **7** |
| Model entries / families / model–tier configurations | **9 / 8 / 26** |
| Complete historical responses | **909** |
| Strictly synthesized machine-derived item scores | **880** |
| Judgments kept pending, never imputed as zero | **29** |
| Raw score structure | **41 points** (29 basic × 1 + 6 extended × 2) |
| Working languages for documentation | **English · 简体中文 · العربية** |

The 35 prompts remain in the original Chinese learning context, with Arabic examples where required. Their wording is frozen as measurement stimuli; the English and Arabic materials explain and expose the release rather than silently translating the instrument.

## What is inside

```text
releases/v0.1.0-seed35/
├── data/
│   ├── questions.jsonl                  # canonical, delabeled wording
│   ├── reference_answers.jsonl          # frozen reference answers
│   ├── rubrics.jsonl                    # 35 structured rubric records
│   ├── responses.jsonl                  # 909 responses + SHA-256
│   ├── scores.jsonl                     # strict scores + A/B/C/D sensitivity
│   ├── model_configs.json               # 26 historical configurations
│   ├── questions_labeled_legacy.jsonl   # legacy prompt variant
│   ├── prefix_removals.json             # exact prompt delabeling ledger
│   └── summary.json                     # machine-readable headline counts
├── rubric/source/                       # frozen scoring guide and lookup tables
├── schemas/                             # release data schemas
├── checksums/SHA256SUMS                 # file-level integrity manifest
└── audit/public_release_audit.json      # pre-publication scan result
```

The immutable snapshot is also attached to [Release v0.1.0](https://github.com/origami3521905038-hash/aradiag-zh/releases/tag/v0.1.0). Future releases live beside it; published tags are not rewritten.

## Load the data

```python
import json
from pathlib import Path

root = Path("releases/v0.1.0-seed35/data")

def read_jsonl(name):
    with (root / name).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f]

questions = read_jsonl("questions.jsonl")
responses = read_jsonl("responses.jsonl")
scores = read_jsonl("scores.jsonl")

print(questions[0]["title"]["en"])              # Iḍāfa and the genitive case
print(responses[0]["response_id"])              # M01_high__GR-01
print(scores[0]["strict_unified_0_2"])          # observed 0–2 scale
```

Join rules:

- `response_id` is the common key across `responses.jsonl` and `scores.jsonl`.
- `item_id` joins questions, reference answers, rubrics, responses, and scores.
- Filter `scores.jsonl` with `strict_scored == true` before averaging item performance.
- Treat `null` as **pending**, not as zero. Use the sensitivity block only for explicit scenario analysis.

Validate the staged release:

```bash
python3 scripts/validate_release.py
python3 scripts/audit_public_release.py
```

## Dataset composition

![Seven task families containing 35 items and 41 raw points](assets/charts/category-composition.svg)

| Code | Family | Items | Raw points |
|---|---|---:|---:|
| GR | Grammar explanation | 8 | 8 |
| CO | Correction and counterfactual judgment | 9 | 9 |
| LX | Lexical analysis | 3 | 3 |
| TS | Reading and vocalization | 3 | 3 |
| DI | Register conversion | 2 | 2 |
| XREF | Integrated tasks and instruction following | 4 | 4 |
| EXT | Extended diagnostic tasks | 6 | 12 |
| **Total** | **7 families** | **35** | **41** |

The 29 basic items use fine-grained multi-criterion rubrics. The six extended items cover a proverb and its Chinese idiomatic equivalent, large-number transcription and vocalization, the government conditions of `إذن`, obligatory `فاء` in conditional responses, `اتخذ` valency, and full vocalization of a long sentence. Extended items have their own deterministic formulas and caps; they are not treated as generic two-point essay questions.

## What the observed profile shows

![Mean strict score by item, with pending judgments visible](assets/charts/score-profile.svg)

*The dot is the mean unified score among strictly synthesized responses. The right column keeps judgment coverage visible. The figure is descriptive and does not turn these historical configurations into a current leaderboard.*

The observed profile has clear saturation in several basic items and much lower performance on complex conditions and exact-form tasks. Those observations concern **this frozen instrument, these historical model configurations, and these scoring rules**.

## Reliability evidence, with its boundary

| Evidence | Result | What it does **not** mean |
|---|---:|---|
| Three-judge exact agreement on complete units | **97.93%** (8,404 / 8,582) | It is not answer accuracy or human agreement. |
| Initial human reference vs. machine score bands | **QWK 0.580**; 39/45 same band | The human reference is small and purposive. |
| Same 45 responses after non-independent human review | **QWK 0.748**; 42/45 same band | The reviewer saw disagreements; this is not a fresh validation set. |
| Strict score coverage | **880 / 909 = 96.81%** | The remaining 29 are pending, not incorrect. |
| Four missing-judgment scenarios | **84.82%–85.99%** global weighted score | These are alternative assumptions, not a confidence interval or ranking. |

Read [KNOWN_ISSUES.md](KNOWN_ISSUES.md), [METHODOLOGY.md](docs/METHODOLOGY.md), and [LIMITATIONS.md](docs/LIMITATIONS.md) before using the scores as research evidence.

## Release-level rights and disclosure

- **Data and documentation:** Creative Commons Attribution 4.0 International (`CC BY 4.0`).
- **Scripts and workflows:** Apache License 2.0.
- **Attribution:** cite both authors and the versioned release.
- **Authors:** Chengyu Song (宋承豫, [@origami3521905038-hash](https://github.com/origami3521905038-hash)) and Shuyang Xu (徐舒洋, [@dsb-xsy](https://github.com/dsb-xsy)).
- **Affiliation recorded for the originating study:** Shanghai International Studies University.
- **Public-release audit:** the staged public files were scanned independently of dataset construction for credentials, private keys, personal contact data, local paths, request identifiers, and other disclosure markers. The machine-readable result is in [audit/public_release_audit.json](releases/v0.1.0-seed35/audit/public_release_audit.json); the human-readable method is in [PUBLIC_RELEASE_AUDIT.md](docs/PUBLIC_RELEASE_AUDIT.md).

The release does **not** contain API credentials, request logs, judge identity maps, internal server paths, classroom materials, or the unpublished full manuscript.

## Roadmap

| Track | Status | Scope |
|---|---|---|
| **Seed-35** | Released as `v0.1.0` | Frozen 35-item diagnostic seed, response corpus, derived scores, provenance |
| **Judge Reliability** | Exploratory, future work | Valid-variant adjudication, reference-sensitivity experiments, judge common errors |
| **Adaptive Diagnostics** | Research concept, not implemented | Rule-based item variants, saturation analysis, symbolic validation, expert adjudication |
| **Research Extensions** | Separate releases | New items, new model eras, new languages, or new scoring policies without rewriting Seed-35 |

See [ROADMAP.md](ROADMAP.md). Dates and numerical growth targets are intentionally not promised.

## Contributors

<table>
<tr>
<td align="center" width="50%">
<a href="https://github.com/origami3521905038-hash"><img src="https://github.com/origami3521905038-hash.png?size=180" width="120" alt="Chengyu Song"></a><br>
<b>Chengyu Song · 宋承豫</b><br>
<sub>Lead author · dataset · software · maintenance</sub>
</td>
<td align="center" width="50%">
<a href="https://github.com/dsb-xsy"><img src="https://github.com/dsb-xsy.png?size=180" width="120" alt="Shuyang Xu"></a><br>
<b>Shuyang Xu · 徐舒洋</b><br>
<sub>Co-author · contributor · maintainer · human-reference scoring and rubric review</sub>
</td>
</tr>
</table>

## Citation

```bibtex
@misc{song2026aradiagzh,
  author       = {Song, Chengyu and Xu, Shuyang},
  title        = {AraDiag-Zh: A Diagnostic Benchmark for Evaluating LLMs in Chinese-Context Arabic Learning},
  year         = {2026},
  version      = {v0.1.0},
  publisher    = {GitHub},
  howpublished = {\url{https://github.com/origami3521905038-hash/aradiag-zh}},
  note         = {Seed-35 dataset and evaluation release}
}
```

GitHub also reads [CITATION.cff](CITATION.cff). A DOI may be minted for a later archival snapshot; this repository does not claim a DOI yet.

## Contributing and discussion

Use GitHub Issues for reproducible defects, wording questions, rubric critiques, and provenance corrections. Use Discussions for research-design proposals. A proposed change must preserve released versions and create a new version for any prompt, reference-answer, or rubric change.

Read [CONTRIBUTING.md](CONTRIBUTING.md), [GOVERNANCE.md](GOVERNANCE.md), and [SECURITY.md](SECURITY.md). For conduct concerns, [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) explains the project expectations and reporting route.

## License

Unless a file states otherwise, data and documentation are licensed under [CC BY 4.0](LICENSES/CC-BY-4.0.txt); scripts and workflows are licensed under [Apache 2.0](LICENSES/Apache-2.0.txt). See [NOTICE](NOTICE) for scope and attribution.
