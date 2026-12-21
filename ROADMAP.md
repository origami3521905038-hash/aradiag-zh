# Roadmap

AraDiag-Zh is version-driven rather than date-driven. A later track is not claimed as implemented until its data, audit, and release note exist.

## Track 1 — Seed-35

**Status:** released as `v0.1.0` on 2026-12-21.

Scope:

- 35 frozen diagnostic tasks in seven families;
- reference answers and task-specific rubrics;
- 909 historical responses across 26 configurations;
- 880 strict machine-derived item scores;
- explicit pending states and A/B/C/D sensitivity fields;
- trilingual documentation, original brand assets, and reproducible checks.

Seed-35 is immutable as a scientific snapshot.

## Track 2 — Judge Reliability

**Status:** exploratory future research; not included as raw adjudication data in Seed-35.

Questions:

- When do multiple judges agree on a wrong answer or a narrow legitimate-variant rule?
- Does changing the reference answer, allowing multiple valid variants, or rewriting the rubric change judge decisions?
- Which cases reflect linguistic uncertainty, task non-completion, rubric ambiguity, or shared model bias?
- How should abstention and “not judgeable” be represented without turning uncertainty into zero?

Candidate work:

- prospectively register a reference-sensitivity protocol;
- adjudicate EXT-02 and EXT-04 variants before new experiments;
- collect more judge families and repeated independent judgments;
- release adjudication units only after a separate rights and disclosure audit.

Exit criteria for a future release: pre-specified protocol, reproducible scoring code, complete de-identification, and a versioned data card. No result is promised in advance.

## Track 3 — Adaptive Diagnostics

**Status:** research concept; no dynamic benchmark is claimed in this repository.

Potential components:

- represent root, pattern, case, agreement, and diacritic structure;
- identify saturated items and informative error contrasts;
- generate candidate variants through explicit rules rather than an unconstrained prompt;
- validate morphology and syntax with deterministic and expert checks;
- preserve human adjudication and item provenance.

Irt or a complex adaptive model is not an immediate deliverable: the current 35-item, correlated 26-configuration design is too small for a high-stakes adaptive system.

## Track 4 — Extensions

Possible separate releases:

- fresh item families for unrepresented Arabic phenomena;
- a contemporary model wave without altering Seed-35;
- matched-compute tier studies;
- other learner-language contexts;
- external expert validation;
- archival DOI mirrors.

## Release gates

Every scientific release should pass:

1. version and schema review;
2. prompt/reference/rubric diff review;
3. data integrity validation;
4. independent disclosure audit;
5. claim-boundary review against the evidence;
6. changelog and citation update;
7. immutable Git tag and release asset.

## Not planned as silent changes

No released prompt, reference answer, rubric weight, score, or model response will be edited in place. Corrections create a new version and explain how historical analyses remain reproducible.
