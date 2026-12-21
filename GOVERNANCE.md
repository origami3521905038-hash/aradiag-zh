# Governance

## Maintainers

Seed-35 is maintained by its two authors:

- Chengyu Song (宋承豫), GitHub [@origami3521905038-hash](https://github.com/origami3521905038-hash)
- Shuyang Xu (徐舒洋), GitHub [@dsb-xsy](https://github.com/dsb-xsy)

Maintainer attribution records contribution and responsibility; it does not imply that one author reviewed every line of a later contribution.

## Decision principles

1. **Evidence before preference.** Data changes need a source, rationale, and reproducible check.
2. **Immutable releases.** Published scientific content is superseded, not rewritten.
3. **Visible uncertainty.** Pending, disputed, or missing judgments remain visible.
4. **No leaderboard drift.** Historical model labels are not promotional claims about current products.
5. **Rights and privacy first.** No contribution is merged before source and disclosure review.
6. **Small public surface.** Internal logs, identities, credentials, and unrelated research assets remain outside the repository.

## Normal changes

Documentation typo fixes, broken-link repairs, validator improvements, and new translations can be reviewed through pull requests. A translation that changes scope or numbers is treated as substantive.

Scientific changes to prompts, references, rubrics, response selection, or score policy require:

- an issue or design note;
- a new version directory or release branch;
- validation and disclosure checks;
- explicit changelog entry;
- maintainer approval.

Maintainers aim for consensus. If they disagree on a scientific claim, the repository should keep the disagreement explicit rather than force a false consensus. A disputed new release may be published as a prerelease with the open question named.

## Release roles

- Any maintainer may prepare a release candidate.
- At least one maintainer must run validation and the disclosure audit.
- For sensitive corrections, both maintainers should approve before changing a release asset.
- Generated data must be reproducible from identified inputs when redistribution permits.

## Conflicts of interest

A contributor who is also a model vendor, platform representative, classroom data owner, or paid evaluator should disclose that role when proposing a change that affects comparison or licensing. Affiliation is not disqualifying; undisclosed influence is.

## Security and conduct

Do not put personal data, credentials, or unpublished confidential material in a public issue. Use `SECURITY.md` for private disclosure. Conduct reports follow `CODE_OF_CONDUCT.md`.

## Changes to governance

Governance may evolve through a documented pull request. Removal or addition of a maintainer requires public attribution unless a safety or privacy reason prevents it.
