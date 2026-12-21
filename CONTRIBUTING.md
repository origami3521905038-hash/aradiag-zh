# Contributing

Thank you for helping make Arabic-learning evaluation more inspectable, reproducible, and linguistically responsible.

## Good first contributions

- reproduce a reported count from the JSONL files;
- flag a broken internal link or translation inconsistency;
- propose a clearer schema description;
- identify a claim that exceeds the evidence;
- add a validator case that prevents silent regression;
- propose a new item or rubric variant in a separate experimental directory.

## Before opening an issue

1. Run `python3 scripts/validate_release.py`.
2. Search existing issues and known issues.
3. Name the release tag or file path.
4. For a data problem, include the smallest relevant ID and expected behavior.
5. Do not paste secrets, private contact details, or confidential student material.

Useful issue types:

- **Data integrity:** hash, count, join, schema, encoding;
- **Rubric/reference:** exact item, criterion, competing acceptable form, and source;
- **Limitation/claim:** evidence needed to narrow or support a statement;
- **Translation:** language, file, quoted passage, proposed correction;
- **New research proposal:** research question, design, rights, and release boundary.

## Pull requests

### Documentation or code

- Keep changes focused.
- Run both local scripts.
- Update tests or schemas with behavior changes.
- Do not reformat large data files only to change whitespace.

### Scientific content

Do not modify `releases/v0.1.0-seed35/` in place. Add a new version or an experimental folder with:

- provenance and license;
- changed prompt/reference/rubric rationale;
- schema and validation;
- disclosure audit;
- claim boundaries;
- changelog entry.

## Arabic linguistic review

Substantive Arabic proposals should distinguish:

- clearly ungrammatical form;
- obligatory standard norm;
- attested but marked usage;
- regional or pedagogical variation;
- disputed acceptability.

Provide a source or explicit expert reasoning when possible. “A model accepts it” is not sufficient evidence of grammatical acceptability.

## Data ethics

By contributing, you confirm that you have the right to share the material and that it contains no API keys, private request logs, personal data, or restricted classroom records. The project may request a narrower source record or an expert adjudication before merging.

## Suggesting a release asset

Large archives should be deterministic from repository inputs or documented by hash and source. GitHub Releases are preferred for immutable downloadable snapshots; repository directories remain easy to review and diff.

## Review tone

Critique claims, methods, sources, and code. Preserve useful disagreement. See `CODE_OF_CONDUCT.md`.
