# Ethics, rights, and responsible release

## Human and personal data

Seed-35 contains fixed Arabic-learning prompts and model-generated responses. It contains no classroom recordings, private chats, student grades, biometric data, or contact directory.

The two authors’ names, affiliation, and public GitHub accounts are included intentionally for attribution. The human scoring context is described at aggregate level. The snapshot does not expose private contact information.

The public files were scanned for email addresses, phone-like strings, national-ID-like patterns, local paths, credentials, private-key markers, request identifiers, and other disclosure markers. The scan is documented in `PUBLIC_RELEASE_AUDIT.md` and `audit/public_release_audit.json`.

## Model outputs

Responses are retained as research observations. Their inclusion does not imply that their linguistic claims are correct or that a model or provider endorses the project. Some responses are low-scoring or factually wrong by design; that is essential to evaluation research.

No visible response is treated as proof of a model’s internal causal process. The release omits raw reasoning traces unless those traces were part of the stored final response text; it makes no claim to expose private model internals.

## Third-party content and attribution

The task set is the authors’ research instrument. EXT-01 reproduces a widely circulated short Arabic proverb and adds project-specific translation and scoring instructions. No third-party textbook scan, lesson apparatus, layout, or extended commentary is redistributed.

Reference answers and scoring prose were created for the research project or adapted in the project record. Any future addition of textbook passages, proprietary test items, benchmark items, or copyrighted translations requires a source-and-rights review before release.

## Licensing

- Data and documentation: **Creative Commons Attribution 4.0 International**.
- Code, scripts, and workflows: **Apache License 2.0**.

CC BY 4.0 permits sharing and adaptation with attribution. Apache 2.0 includes patent and notice terms suitable for software. Neither license implies endorsement by the authors or their institution.

## Research integrity

- Do not edit Seed-35 scores to make a report look cleaner.
- Do not call the machine-derived scores a human gold standard.
- Do not hide pending judgments or selectively compare denominators.
- Do not turn exploratory historical observations into current vendor rankings.
- Disclose any new reference answer, rubric, model, or missing-data policy as a new version.
- Preserve contradictory or low-quality examples when they matter to the diagnostic claim.

## Misuse and dual-use

The principal risk is epistemic overreach: treating a small benchmark as comprehensive certification or using a model judge’s agreement rate as truth. Secondary risks include benchmark contamination, leaked references in future model training, and overgeneralization from Chinese-context tasks to all Arabic learning.

Users should report limitations alongside results and cite the exact version.

## Incident reporting

If a public file unexpectedly contains personal, confidential, credential, or restricted third-party material, do not reproduce it in a public issue. Use the repository’s private GitHub security-advisory route described in `SECURITY.md`. Maintainers should preserve the released tag, publish a narrow erratum, and replace a release asset only when disclosure risk requires it; explain the exception in the changelog.
