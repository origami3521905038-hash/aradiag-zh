# AraDiag-Zh v0.1.0 — Seed-35

Released **2026-12-21**.

Seed-35 is the first public, frozen diagnostic release of AraDiag-Zh: 35 Arabic-learning tasks in seven families, with reference answers, task-specific rubrics, 909 historical responses, and 880 strict machine-derived item scores. Documentation is available in English, Simplified Chinese, and Arabic.

## Highlights

- 29 basic items at 1 raw point and 6 extended items at 2 raw points, for 41 raw points total.
- 9 model entries, 8 families, and 26 historical model–tier configurations.
- 260 delabeled prompt reruns and 649 formal responses for unaffected items.
- 29 unresolved strict scores retained as pending, never imputed as zero.
- Four explicit missing-judgment sensitivity fields.
- Original vector identity and reproducible vector figures.
- Machine-readable schemas, checksums, provenance, and separate disclosure audit.

## Evidence boundary

This is an exploratory diagnostic seed, not a live model leaderboard. Three-judge agreement of 97.93% concerns complete scoring units and is not accuracy. The 45-response human QWK moves from 0.580 initially to 0.748 after non-independent review. EXT-02 contains a documented legitimate-variant dispute, and EXT-04 contains a documented rubric-scope conflict.

## Integrity

Download the version-specific archive assets from this release and verify file hashes against `checksums/SHA256SUMS` inside the archive. The public audit record is `audit/public_release_audit.json`.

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

Read `KNOWN_ISSUES.md`, `docs/LIMITATIONS.md`, and `docs/ETHICS_AND_RIGHTS.md` before reuse.
