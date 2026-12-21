# Public-release disclosure audit

## Conclusion

The staged public repository passed the disclosure audit: **no unapproved credential, private key, personal contact datum, local absolute path, request identifier, or other disclosure marker was found in the files intended for publication**. No research response needed redaction for this pass.

This conclusion applies to this repository snapshot, not to the author’s entire computer or the broader research archive.

## Independence from construction

The Seed-35 JSONL and assets were generated from frozen research inputs first. A separate `scripts/audit_public_release.py` then scanned the staged repository. The scanner does not ingest the private source directory and does not participate in dataset generation. Its machine-readable output is:

`releases/v0.1.0-seed35/audit/public_release_audit.json`

The final report records the exact number of files scanned at the time the report itself was generated. Adding or changing a public file requires a fresh scan.

## Scope

The audit covers every public file outside `.git`, including:

- 35 prompts, reference answers, rubric records, and frozen rubric sources;
- 909 response texts and their hashes;
- 909 score records, sensitivity fields, and configuration metadata;
- Markdown documentation in English, Chinese, and Arabic;
- SVG source graphics, scripts, workflow definitions, schemas, and licenses;
- embedded text metadata in PNG files.

Model answers embedded in `responses.jsonl` were scanned as part of the public payload rather than trusted because an older package called them “desensitized.”

## Checks performed

| Category | Examples of checks | Result |
|---|---|---|
| Credentials | GitHub-like tokens, OpenAI-like `sk-` keys, AWS access-key shape, Slack token shape | 0 hits |
| Keys and authorization | PEM private-key headers, bearer authorization headers | 0 hits |
| Personal contact data | Email addresses, Chinese mobile-like and E.164-like numbers | 0 hits |
| Identity numbers | Chinese resident-ID-like 18-character strings | 0 hits |
| Local paths | User-home, workspace-root, macOS user-profile, and Windows profile paths | 0 hits |
| Configuration leaks | Credential-like assignments and request/trace identifier keys | 0 hits |
| Image metadata | Embedded textual metadata markers in PNG files | 0 hits |

Numeric-boundary rules were chosen so that random hexadecimal fragments inside a SHA-256 or opaque answer ID are not mistaken for telephone numbers. Shape matches are treated as a signal for context review, not as automatic proof that a value is sensitive.

## Intentional public disclosures

The following are deliberate attribution or research provenance:

- **Chengyu Song (宋承豫)** and **Shuyang Xu (徐舒洋)** as public authors;
- GitHub accounts `origami3521905038-hash` and `dsb-xsy`;
- Shanghai International Studies University as the affiliation recorded for the originating study;
- historical model, provider, family, and tier labels needed to interpret the experiment;
- the deterministic `response_id` join and opaque, random-looking `source_answer_id`;
- repository URLs and copyright/license attribution.

These are not accidental personal-data discoveries. The scanner still checks for separate email addresses, phone-like contact data, private tokens, and local paths.

## Deliberately excluded material

The staged repository is an allowlisted release, not a copy of the whole research workspace. It excludes:

- API credentials and authorization headers;
- system prompt payloads, request IDs, retry logs, and provider usage/cost ledgers;
- raw judge votes, judge assignments, and anonymous-to-identity mappings;
- human contact data, student/faculty records, and classroom recordings;
- forum forms, manuscript working files, internal audit folders, and unrelated desktop material;
- local absolute paths from historical run records.

The model-configuration file contains provider and tier labels because those are public experimental conditions. It does not contain account identifiers, billing data, keys, or request-level traces.

## Manual review

Automated pattern scanning was paired with manual review of:

- every category included in the public tree;
- the allowlist of author names and handles;
- the three figures and original brand assets;
- response-level context for any boundary-sensitive numeric pattern;
- all disclosure statements and links that mention credentials, logs, or internal data.

Potential indicators were resolved by inspecting context and refining overly broad boundaries. When the final patterns were applied, the report recorded zero finding groups.

## Limits

This is a good-faith technical and editorial disclosure review, not a cryptographic proof of anonymity or legal advice. Pattern scanning can miss an unusual identifier, and a seemingly harmless phrase can become identifying only when linked to external data. Third-party rights were reviewed at the source-category level; future additions require their own provenance and rights check.

To re-run:

```bash
python3 scripts/audit_public_release.py
```

The command exits non-zero if any configured pattern matches or if PNG textual metadata is detected.
