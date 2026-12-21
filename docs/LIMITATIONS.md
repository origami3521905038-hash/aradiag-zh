# Limitations and responsible interpretation

Seed-35 is an exploratory diagnostic seed. Its value lies in making specific failure modes visible and auditable, not in claiming comprehensive measurement.

## Construct coverage

- Thirty-five items cannot represent the full Arabic language, its registers, varieties, genres, or pedagogical contexts.
- The instrument is designed for Chinese-language instructional contexts and contains Chinese prompts. Results do not directly generalize to Arabic-only instructions or other learner-language groups.
- Basic items are unevenly distributed; grammar and correction contribute 17 items, while register conversion has two.
- Some basic items show ceiling effects, while extended tasks mix multiple competencies in one score.
- The scoring framework is designed by the project team. It has not undergone large-scale independent expert validation or cognitive interviews.

## Statistical design

- One response per item–configuration cell cannot estimate generation variance.
- Model families, tiers, and versions are correlated.
- Twenty-six configurations are not 26 independent systems and their aggregate is not a probability sample.
- Human reference size is 45 and comes from one scorer; post-review is not independent.
- Confidence intervals from the source analysis reflect clustered item resampling, not all sources of uncertainty.
- Sensitivity values are scenario analyses, not causal effects or population intervals.

## Construct and label validity

- A model can earn a point for a core rule while also giving a pedagogically risky explanation; the sum may hide that tension.
- Reference answers and rubrics encode choices about legitimate variants. EXT-02 and EXT-04 demonstrate unresolved scope issues.
- Judge agreement can reflect shared standards or shared errors.
- The 880 strict scores are derived machine judgments, not verified gold labels.
- Human ratings are a reference, not infallible ground truth.

## Causal limits

- The data are observational and historical.
- Prompt delabeling changed a version but did not isolate a randomized treatment.
- Comparisons of thinking tiers differ in providers, supported levels, missingness, and model behavior; they are not matched-compute experiments.
- Model-score differences do not demonstrate classroom learning gains, teacher replacement, or effects on students.
- Reading visible response text cannot establish an internal chain-of-thought cause.

## Data and disclosure limits

- Judge-level ballots and identity maps are not included in Seed-35.
- The release can reproduce joins and descriptive analyses of exported scores, but not the original complete judge synthesis.
- Public prompts and references create contamination and saturation risk.
- Model output may contain errors or misleading linguistic claims; publication is not endorsement.

## Recommended language

Prefer:

> “In this frozen 35-item set and these historical scoring conditions, the observed profile and reliability diagnostics show …”

Avoid:

> “The benchmark proves that model X is best,” “the judges are 97.93% accurate,” or “the tasks measure Arabic proficiency.”

The same rule applies to translations and summaries: preserve the distinction between task score, rubric coverage, judge agreement, human review, and missing-score sensitivity.
