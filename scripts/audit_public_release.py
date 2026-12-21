#!/usr/bin/env python3
"""Independent disclosure audit for the staged public AraDiag-Zh repository."""

from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "releases" / "v0.1.0-seed35" / "audit" / "public_release_audit.json"
CHECKSUM_FILE = ROOT / "releases" / "v0.1.0-seed35" / "checksums" / "SHA256SUMS"


def pattern(*parts: str, flags: int = 0) -> re.Pattern[str]:
    return re.compile("".join(parts), flags)


PATTERNS: dict[str, re.Pattern[str]] = {
    "github_token": pattern(r"\bgh", r"[oprsu]_[A-Za-z0-9]{30,}\b"),
    "openai_like_key": pattern(r"\bsk", r"-[A-Za-z0-9_-]{24,}\b"),
    "aws_access_key": pattern(r"\bAK", r"IA[0-9A-Z]{16}\b"),
    "slack_token": pattern(r"\bxox", r"[abprs]-[A-Za-z0-9-]{20,}\b"),
    "private_key_header": pattern(
        r"-----BEGIN ", r"(?:(?:RSA|EC|OPENSSH|DSA) )?", r"PRIVATE KEY-----"
    ),
    "bearer_header": pattern(
        r"(?i)authorization\s*:\s*bearer\s+", r"[A-Za-z0-9._~+/=-]{16,}"
    ),
    "email_address": pattern(
        r"(?i)(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@",
        r"[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?![A-Za-z0-9.-])",
    ),
    "china_mobile": pattern(
        r"(?<![0-9A-Za-z])(?:\+?86[- ]?)?", r"1[3-9]\d{9}(?![0-9A-Za-z])"
    ),
    "china_resident_id": pattern(
        r"(?<![0-9A-Za-z])[1-9]\d{5}", r"(?:19|20)\d{2}", r"(?:0[1-9]|1[0-2])",
        r"(?:0[1-9]|[12]\d|3[01])\d{3}[\dXx](?![0-9A-Za-z])",
    ),
    "e164_phone_like": pattern(r"(?<![A-Za-z0-9])\+[1-9]", r"\d{7,14}(?![A-Za-z0-9])"),
    "local_users_path": pattern(r"/", r"Users/[^/\s]+/"),
    "local_home_path": pattern(r"/", r"home/[^/\s]+/"),
    "workspace_path": pattern(r"/", r"workspace/"),
    "windows_user_path": pattern(r"[A-Za-z]:\\", r"Users\\[^\\\s]+\\"),
    "credential_assignment": pattern(
        r"(?i)[\"']?(?:api[_-]?key|access[_-]?token|client[_-]?secret|password|passwd)[\"']?",
        r"\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']",
    ),
    "request_identifier_key": pattern(
        r"(?i)[\"'](?:request[_-]?id|trace[_-]?id|x-request-id)[\"']\s*:\s*[\"'][^\"']+"
    ),
}

ALLOWED_IDENTITIES = [
    {"name": "Chengyu Song", "name_zh": "宋承豫", "github": "origami3521905038-hash", "purpose": "public author attribution"},
    {"name": "Shuyang Xu", "name_zh": "徐舒洋", "github": "dsb-xsy", "purpose": "public author attribution"},
]


def scan_text(path: Path) -> Counter[str]:
    text = path.read_text(encoding="utf-8")
    hits: Counter[str] = Counter()
    for name, regex in PATTERNS.items():
        count = len(regex.findall(text))
        if count:
            hits[name] += count
    return hits


def inspect_png_metadata(path: Path) -> dict:
    raw = path.read_bytes()
    result = {
        "path": path.relative_to(ROOT).as_posix(),
        "bytes": len(raw),
        "sha256": hashlib.sha256(raw).hexdigest(),
        "text_chunks_detected": False,
    }
    for marker in (b"tEXt", b"iTXt", b"zTXt", b"eXIf"):
        if marker in raw:
            result["text_chunks_detected"] = True
    return result


def main() -> None:
    files = sorted(
        path
        for path in ROOT.rglob("*")
        if path.is_file()
        and ".git" not in path.parts
        and "__pycache__" not in path.parts
        and path != CHECKSUM_FILE
    )
    text_files = [path for path in files if path.suffix.lower() not in {".png"}]
    png_files = [path for path in files if path.suffix.lower() == ".png"]
    hits_by_pattern: Counter[str] = Counter()
    hit_files: dict[str, list[str]] = {}
    for path in text_files:
        counts = scan_text(path)
        for name, count in counts.items():
            hits_by_pattern[name] += count
            hit_files.setdefault(name, []).append(path.relative_to(ROOT).as_posix())
    png_inspection = [inspect_png_metadata(path) for path in png_files]
    binary_text_chunks = [
        item["path"] for item in png_inspection if item["text_chunks_detected"]
    ]
    findings = []
    for name in sorted(hits_by_pattern):
        findings.append(
            {
                "pattern": name,
                "count": hits_by_pattern[name],
                "files": sorted(hit_files[name]),
                "severity": "block",
            }
        )
    for path in binary_text_chunks:
        findings.append(
            {
                "pattern": "png_embedded_text_metadata",
                "count": 1,
                "files": [path],
                "severity": "review",
            }
        )
    passed = len(findings) == 0
    report = {
        "audit_schema_version": "1.0",
        "audit_date": "2026-12-21",
        "auditor": "scripts/audit_public_release.py (independent post-staging scan)",
        "scope": {
            "root": "repository-root",
            "files_scanned": len(files),
            "utf8_text_files_scanned": len(text_files),
            "png_files_metadata_inspected": len(png_files),
            "excluded": [".git internals", "checksum manifest derived from already-scanned payload"],
        },
        "checks": [
            "GitHub/OpenAI-like/AWS/Slack credentials",
            "private-key headers and bearer authorization",
            "email addresses and phone-like numbers",
            "Chinese resident-ID-like strings",
            "local user-home, workspace-root, and Windows profile paths",
            "credential assignments",
            "request/trace identifier keys",
            "PNG embedded text metadata",
        ],
        "intentional_public_disclosures": ALLOWED_IDENTITIES
        + [
            {
                "purpose": "academic provenance",
                "value": "Shanghai International Studies University",
            },
            {
                "purpose": "historical experiment provenance",
                "value": "model, family, provider, and tier labels recorded in model_configs.json",
            },
            {
                "purpose": "stable public joins",
                "value": "opaque source_answer_id values and deterministic response_id values",
            },
            {
                "purpose": "project attribution",
                "value": "public GitHub handles of the two authors",
            },
        ],
        "excluded_internal_material": [
            "API credentials and authorization headers",
            "request, retry, and trace logs",
            "raw judge votes and judge assignment maps",
            "anonymous-to-identity mappings",
            "local server paths",
            "classroom recordings, forum files, and manuscript working folders",
        ],
        "limitations": [
            "Pattern scanning supports, but does not replace, human review of intentional disclosures.",
            "Opaque random identifiers and public model/provider names are expected research metadata, not personal data.",
            "Binary PNG files are inspected for embedded text metadata rather than OCRed.",
        ],
        "summary_by_pattern": {
            name: {"count": hits_by_pattern.get(name, 0)} for name in sorted(PATTERNS)
        },
        "findings": findings,
        "result": "pass" if passed else "fail",
    }
    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(
        json.dumps(
            {
                "result": report["result"],
                "files_scanned": len(files),
                "text_files": len(text_files),
                "png_files": len(png_files),
                "finding_groups": len(findings),
                "report": REPORT.relative_to(ROOT).as_posix(),
            },
            ensure_ascii=False,
        )
    )
    raise SystemExit(0 if passed else 1)


if __name__ == "__main__":
    main()
