# Security and disclosure policy

## Supported versions

Security and disclosure fixes are applied to the latest public release line. Because scientific snapshots may be immutable, a corrected risk-bearing asset can require a new patch release and an explicit erratum.

## Report a vulnerability or accidental disclosure

Use GitHub’s **private vulnerability reporting / Security Advisory** for this repository. Do not include credentials, personal data, or the full sensitive file in a public issue.

Report categories include:

- an accidentally published API key, token, private key, or credential;
- personal contact or identity information that was not intentionally public;
- a local absolute path or request identifier that creates a disclosure risk;
- confidential classroom, institutional, or third-party material;
- a workflow or script that could execute untrusted data unexpectedly;
- a release asset whose checksum does not match the manifest.

Please include the release tag, filename, row ID if relevant, and why the item is sensitive. Screenshots or exact secret values are unnecessary for an initial report.

## Handling

Maintainers should:

1. restrict discussion to the private advisory;
2. revoke or rotate any live credential outside this repository;
3. preserve evidence without copying it into public issues;
4. determine whether a narrow erratum or replacement asset is required;
5. document the disclosure impact without publishing the secret;
6. publish a new version and notify users when historical integrity changes.

## Research-integrity disclosures

Reference errors, rubric disputes, or missing-score policy changes are scientific issues, not security vulnerabilities, unless they also include private data. Open them through structured issues while keeping released history intact.
