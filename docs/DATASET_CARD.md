# Dataset Card — AraDiag-Zh Seed-35

## Identification

| Field | Value |
|---|---|
| Dataset | **AraDiag-Zh** |
| Release | **v0.1.0 — Seed-35** |
| Release date | **2026-12-21** |
| Version | **0.1.0** |
| Authors | Chengyu Song (宋承豫), Shuyang Xu (徐舒洋) |
| Affiliation of the originating study | Shanghai International Studies University |
| Repository | <https://github.com/origami3521905038-hash/aradiag-zh> |
| Data/document license | CC BY 4.0 |
| Code license | Apache 2.0 |
| Canonical machine-readable metadata | `releases/v0.1.0-seed35/data/metadata.json` |

## Summary

AraDiag-Zh Seed-35 is a small, frozen, diagnostic benchmark of **35 Arabic-learning tasks** answered in a Chinese-language instructional context. Each task is paired with a reference answer and a task-specific scoring framework. The release also preserves **909 complete historical responses** from **26 model–tier configurations** and the **880 item scores** that could be synthesized under a strict rule.

The dataset is designed to expose qualitative distinctions that aggregate leaderboards often hide:

- a correct headline judgment paired with a wrong explanation;
- over-correction of a grammatical sentence;
- agreement with a false grammatical premise;
- fluent content that fails a precise vocalization or transcription instruction;
- disagreement about a legitimate Arabic variant;
- high agreement among judges that does not establish correctness.

The release is exploratory. It is not a comprehensive Arabic proficiency test, a live model ranking, or a validated classroom intervention.

## Motivation

Arabic-learning assistants operate across grammar, orthography, morphology, vocalization, register, translation, and pedagogical explanation. These capabilities should not collapse into one undifferentiated “Arabic score.” Chinese-speaking learners bring additional first-language habits, such as adjective placement and preposition selection, that are useful for diagnostic tasks.

The dataset also treats automated judging as part of the object of study. A judge can be internally consistent yet systematically mis-score a legitimate variant because the reference answer, rubric, or shared model prior is limited. Seed-35 therefore preserves rubric structure, prompt variants, missing judgments, sensitivity scenarios, and known disputes rather than presenting one uncontested gold score.

## Construction

The original study began with a 31-item pilot. Two pilot items were removed, leaving 29 basic items; six human-designed extended tasks were then added, producing the frozen 35-item, 41-raw-point task set.

The 29 basic items were generated with AI assistance and then revised with Arabic-major expertise. The six extended tasks were human-designed to probe proverb translation, exact transcription and vocalization, multi-condition particle rules, conditional response syntax, verb valency, and long-sentence vocalization. The frozen scoring material records how candidate basic-item criteria were retained, revised, or excluded and how extended items are scored.

Ten original prompts carried internal management labels such as “trap item” or “control item.” Those labels were removed in a new prompt version and re-administered for all 26 configurations, producing 260 delabeled responses. Those 260 responses and 649 responses to the remaining non-prefixed items form the 909-response analysis corpus. The earlier labeled wording is retained only as a clearly marked legacy variant.

## Composition

| Task family | Code | Items | Raw points | Main diagnostic focus |
|---|---|---:|---:|---|
| Grammar explanation | GR | 8 | 8 | Case, agreement, particles, numeral polarity |
| Correction and counterfactual judgment | CO | 9 | 9 | Error repair, valid-sentence control, false premises |
| Lexical analysis | LX | 3 | 3 | Polysemy, semantic change, short vowels |
| Reading and vocalization | TS | 3 | 3 | Reading in context, homographs, limits of diacritics |
| Register conversion | DI | 2 | 2 | Colloquial versus formal Standard Arabic |
| Integrated tasks and instruction following | XREF | 4 | 4 | Cross-lingual explanation, idiom, editing constraint, dual agreement |
| Extended diagnostic tasks | EXT | 6 | 12 | Formula-governed translation, transcription, grammar conditions, vocalization |
| **Total** |  | **35** | **41** |  |

The canonical question file includes concise titles in English, Chinese, and Arabic. The frozen prompt text itself remains in its original mixed Chinese–Arabic form so that the measurement stimulus is not silently changed.

## Response corpus

| Field | Count |
|---|---:|
| Planned model calls | 910 |
| Complete responses retained | 909 |
| Missing complete response | 1 (`M05_max`, `EXT-02`) |
| Delabeled prompt reruns | 260 |
| Other formal responses | 649 |
| Model entries | 9 |
| Model families | 8 |
| Model–tier configurations | 26 |

The configurations are historical labels from November 2026. Provider labels and requested model identifiers are retained only for provenance. Model names, availability, behavior, and tier semantics can change; the release must not be used as a current product certification.

## Scoring and derived labels

The 29 basic items use fine-grained point rubrics. Their raw item score is 1. The six extended tasks have raw item score 2. For comparability, every item also has a unified 0–2 scale.

The principal exported score is the strict synthesis recorded in the originating study:

- a complete set of required judgments is combined under the frozen majority/median or task formula;
- unresolved required judgments remain pending;
- pending units are not converted to zero;
- the 880 strict scores are machine-derived aggregation outputs, not human-adjudicated gold labels.

`scores.jsonl` also carries four missing-judgment scenarios:

| Scenario | Meaning |
|---|---|
| A | Missing votes take the worst allowed value |
| B | Missing votes take the best allowed value |
| C | Available votes only, with relaxed synthesis |
| D | One heterologous Grok vote may fill a missing unit, then C-style relaxation |

These scenarios answer different assumptions and sometimes use different denominators. They are not confidence intervals, repeated samples, or causal estimates.

## Judging reliability evidence

The study combined three different-family model judges with a 45-response human reference covering all 35 items. Human and machine item scores were compared in fixed score bands.

- Three-judge exact agreement on complete scoring units: **8,404 / 8,582 = 97.93%**.
- Initial human reference versus machine bands: **QWK = 0.580**, 39/45 same band.
- Human post-review versus unchanged machine bands: **QWK = 0.748**, 42/45 same band.
- The post-review set is the same 45 responses and followed inspection of disagreements; it is not an independent fresh validation sample.
- The EXT-02 numeral-variant dispute and an EXT-04 rubric-scope dispute materially affect interpretation.

Raw judge-level votes, judge assignments, and the identity crosswalk are not part of Seed-35. This release supports reuse and re-analysis of the exported corpus, but it is not sufficient by itself to recompute every original majority/median vote from adjudication units.

## Preprocessing and quality control

- Canonical prompts use the delabeled version for the ten affected items.
- The response index and each response SHA-256 were checked against the stored source file.
- Response IDs are deterministic joins of configuration and item ID.
- Scores are joined to responses through `response_id`.
- Pending scores remain JSON `null`.
- Schemas, file integrity hashes, and a separate public-release scan accompany the snapshot.
- No released wording, reference answer, rubric, or score was silently “fixed” from the source study.

## Intended uses

Appropriate uses include:

- exploratory analysis of Arabic-learning assistant errors;
- rubric critique and version proposal;
- reproducing the reported descriptive profiles and missing-judgment scenarios;
- selecting case studies for reference-sensitivity or valid-variant research;
- testing evaluation pipelines that explicitly preserve pending judgments;
- teaching students how to inspect LLM answers and evaluation evidence.

## Uses to avoid

Do not use Seed-35 as:

- the sole basis for high-stakes certification of a model or person;
- a current ranking of vendors or model tiers;
- proof that an Arabic-learning assistant improves classroom learning;
- proof that model judges are generally reliable or unreliable;
- a balanced corpus of all Arabic varieties and proficiency levels;
- a gold-standard label set whose disputed answers have been conclusively adjudicated.

## Limitations

- Small item count and purposive construction limit coverage and statistical power.
- Several basic items show ceiling effects.
- Model configurations are correlated and may not be independent observations.
- Generation repetition is limited; the responses are not repeated-sampling distributions.
- The human reference has 45 responses and one reviewer; the same reviewer formally reviewed disagreements again.
- Some response and judge units reflect reference-standard or rubric-scope disputes.
- Most response text is final-answer text; it is not evidence about a model’s internal causal process.
- Public exposure creates future contamination and benchmark-saturation risk.

See `KNOWN_ISSUES.md` and `LIMITATIONS.md` for item-specific and study-level detail.

## Privacy, ethics, and rights

The public files contain model-generated responses to fixed language questions, not private conversations or classroom records. The staged snapshot was scanned independently of construction for credentials, private keys, email addresses, phone-like identifiers, national-ID-like strings, local absolute paths, request identifiers, and other disclosure markers. The two authors’ public names and GitHub handles are intentional attribution.

CC BY 4.0 applies to the dataset and documentation; Apache 2.0 applies to code. Attribution does not imply endorsement. The short folk proverb in EXT-01 is retained as a common linguistic expression with a newly stated project-specific scoring rule; no textbook excerpt, typesetting, or lesson commentary is redistributed.

## Maintenance

Seed-35 is immutable. Corrections that change a prompt, reference answer, rubric, response inclusion rule, or scoring interpretation require a new semantic version and release note. Deposits for archival DOI minting may mirror the tag without changing its scientific content.

Contact and contribution routes are described in `CONTRIBUTING.md`, `GOVERNANCE.md`, and `SECURITY.md`.
