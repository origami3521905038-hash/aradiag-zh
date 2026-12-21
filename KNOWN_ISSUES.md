# Known issues and claim boundaries

Seed-35 preserves the original study’s frozen items and scores. The following issues are part of the release record; readers should not smooth them into an unqualified leaderboard or “gold data” claim.

## 1. High judge agreement is not correctness

The three model judges agreed exactly on **8,404 / 8,582 complete scoring units (97.93%)**. The denominator is scoring units, not tasks. The statistic is neither response accuracy nor agreement with humans.

Judges can agree because they share the same reference answer, rubric phrasing, or model prior. Agreement therefore cannot audit errors on units where all judges made the same choice.

## 2. Human QWK values are bounded by a small, purposive reference

- Initial human reference vs. machine score bands: **QWK 0.580**, 39/45 same band.
- Human post-review vs. unchanged machine score bands: **QWK 0.748**, 42/45 same band.

The second analysis uses the same 45 responses after the reviewer saw disagreements. It is not an independent replication and does not replace the initial value. The reviewer also helped develop the rubric. Both uncertainty intervals are wide, and neither value certifies all Arabic scoring.

## 3. EXT-02 contains a reference/variant dispute

EXT-02 asks for a large number in Arabic script with vocalization. The historical reference and highlighted-position rules treated the “800” component narrowly. Human review identified `ثَمَانِمِائَةٍ` as a valid form and retained one ordinary-position error in the reviewed response.

Consequences:

- the historical machine score and disagreement are retained;
- the low observed mean for EXT-02 is not evidence that models generally lack numeral knowledge;
- changing the reference would require a new scoring version and review of affected responses;
- the formal “three judges all wrong” narrative is not supported, because abstentions, later judgments, and reference validity must be separated.

## 4. EXT-04 exposes a rubric-scope conflict

The frozen execution guide states that examples not required by the prompt should not be additionally required. A later human review retained deductions partly tied to example coverage or expansion. The release does not claim that this contradiction is resolved.

Use EXT-04 as a case for studying rubric operationalization, not as an unquestioned difficulty estimate.

## 5. Pending judgments are not zeros

Of 909 complete responses, **880** have strict synthesized scores and **29** remain pending:

| Item | Pending |
|---|---:|
| EXT-02 | 11 |
| TS-06 | 8 |
| EXT-06 | 7 |
| EXT-04 | 2 |
| EXT-01 | 1 |

Filter `strict_scored == true` before computing averages. A/B/C/D values are explicit sensitivity scenarios, not replacements for the strict score.

## 6. Sensitivity does not settle reliability

The four global weighted scores range from **84.82% to 85.99%**. This is a 1.16-percentage-point A–B spread. The scenarios make different assumptions about missing votes and sometimes change denominators. They are not confidence intervals, repeated samples, or universal rank intervals.

Moreover, missing-vote sensitivity cannot detect a wrong reference or a shared error already present in the recorded votes.

## 7. Several basic items show ceiling effects

Under the final strict profile, nine basic items were at full observed mean across all scored configurations:

`CO-09`, `CO-19`, `DI-03`, `GR-01`, `GR-03`, `LX-01`, `TS-07`, `XREF-03`, and `XREF-07`.

This limits discrimination on those items. Saturation does not mean the item is useless: it may serve as a control, a future anchor, or a prompt-sensitivity candidate. It does mean that a high total should not be read as broad diagnostic coverage.

## 8. Prompt delabeling is an observed version change, not a clean causal estimate

Ten prompts had management prefixes removed and were re-run for all 26 configurations. The main corpus includes those 260 responses. Only a small paired subset also had two-version AI composite scores available, and the two runs occurred sequentially under mixed task types and execution settings.

No claim is made that removing the prefix had zero effect, improved scores, or caused a particular change. The 260 reruns are not automatically 260 fully re-judged paired comparisons.

## 9. EXT-06 combines language knowledge and literal task execution

Long-sentence vocalization is a strict form task. Some responses did not supply ordinary Arabic diacritics or changed the task into explanation or punctuation editing. A low score can therefore reflect non-completion or output fidelity, not only lack of grammatical knowledge.

No full-corpus human error-type prevalence was coded. Case observations must not be generalized into exact population rates.

## 10. Model results are a historical snapshot

The release covers 9 model entries, 8 families, and 26 configurations recorded in November 2026. Names, providers, prices, versions, and tier behavior can change. Family aggregates combine unequal numbers of tiers and are not matched-compute comparisons.

Do not use the plots as a present-day vendor ranking. Do not infer that a higher thinking tier has a causal effect from these unstructured repeated observations.

## 11. Model-family correlations and single generations limit inference

The 909 responses are not 909 independent draws from a population. Configurations within a family are related, some tiers have unequal score bounds because of missing responses, and each item–configuration cell has one historical response. Bootstrap intervals in the source study describe design-specific uncertainty, not repeated-generation variance alone.

## 12. EXT-01 uses a common proverb with a project-specific scoring choice

EXT-01 asks for a translation of a widely circulated Arabic proverb and a customary Chinese equivalent. The scoring rule requires `众口难调` for the idiomatic-equivalent point. The proverb is a short common linguistic expression; no textbook typesetting, exercise apparatus, or lesson commentary is included.

The rule is transparent but may be revisited in a future version if broader equivalent judgments are justified.

## 13. Not all original adjudication is exposed

Seed-35 exposes task-level responses, subject-rubric structure, final strict scores, and sensitivity outputs. It does not expose raw judge ballots, judge assignment maps, or internal request logs. This preserves some future reliability-research space and reduces disclosure risk, but it means users cannot recompute every original majority/median synthesis from this release alone.

## 14. Public release can create future contamination

The 35 prompts and reference answers are now public. Future models may be trained on them, and web retrieval may expose them during evaluation. Future versions should report prompt exposure, add fresh variants or holdouts, and avoid comparing a post-release run with the historical snapshot as if exposure conditions were identical.
