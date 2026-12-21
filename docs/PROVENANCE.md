# Provenance

Seed-35 was staged from the study’s frozen inputs and final analysis tables rather than transcribed from a manuscript PDF. The release keeps a narrow allowlist so the repository is useful without publishing the entire research workspace.

## Source hierarchy

1. **Prompt, reference, and rubric sources**
   - delabeled canonical prompts: `v3_20261108_nolabel`;
   - original labeled prompts: `v3_20261107`;
   - reference answers, 131 retained basic-item scoring points, point-applicability decisions, EXT-04 required points, and EXT-02/EXT-06 position maps from the frozen scoring package.
2. **Response source**
   - formal and delabeled response stores;
   - a 909-row index mapping each stored answer file to item, model entry, family, tier, source run, and SHA-256.
3. **Score source**
   - the final 909-row strict synthesis table with A/B/C/D sensitivity columns;
   - the final 35-item strict profile;
   - the human-review and missing-sensitivity reports used only to document aggregate evidence and caveats.
4. **Public-release transformation**
   - deterministic joins on item and response IDs;
   - SHA-256 check of every response text;
   - all files checked by a separate disclosure scanner after construction.

## What changed during public staging

The release adds stable public identifiers and trilingual metadata. It does not rewrite any prompt, reference answer, rubric criterion, response text, or score.

Transformation examples:

- `source_answer_id` is an opaque historical key retained for score joins.
- `response_id` is deterministic: `{model_id}_{tier_id}__{item_id}`.
- category labels and short item titles are added in English, Chinese, and Arabic.
- the canonical `questions.jsonl` uses the already-frozen delabeled prompt.
- the legacy labeled wording is separated into `questions_labeled_legacy.jsonl`.
- JSONL is serialized with UTF-8 and one compact JSON object per line.
- binary branding and vector charts are original project assets and are not research source records.

## Integrity model

`releases/v0.1.0-seed35/checksums/SHA256SUMS` lists every payload file in the release snapshot except the checksum file itself. Paths are relative to `releases/v0.1.0-seed35/`.

`scripts/validate_release.py` checks:

- row counts and unique keys;
- item/reference/rubric joins;
- 7 category definitions and 41 raw points;
- 26 configuration definitions;
- response SHA-256 values;
- 909 response-to-score joins;
- 880 strict scores and 29 pending states;
- score bounds;
- required files and checksum equality.

## Source fingerprint matters

A file name alone is not provenance. The source archive already used SHA-256 manifests during collection. Seed-35 exposes text-level response hashes and a complete snapshot manifest. Git tags then add an immutable review point, assuming repository controls are not bypassed.

## Removed or never staged

The public snapshot excludes:

- API keys or authorization headers;
- request/trace identifiers and internal host paths;
- model request and retry ledgers;
- raw judge votes and judge assignment ledgers;
- anonymous-to-identity maps;
- human contact data and unredacted scoring files;
- classroom recordings, forum forms, manuscript files, and internal audit reports;
- unrelated research folders from the author’s computer.

See `audit/public_release_audit.json` for the machine-readable result and `PUBLIC_RELEASE_AUDIT.md` for scope.
