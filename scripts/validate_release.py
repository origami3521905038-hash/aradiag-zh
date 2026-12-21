#!/usr/bin/env python3
"""Validate the public AraDiag-Zh Seed-35 snapshot without third-party packages."""

from __future__ import annotations

import hashlib
import json
import re
import sys
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
RELEASE = ROOT / "releases" / "v0.1.0-seed35"
DATA = RELEASE / "data"


def fail(message: str) -> None:
    raise AssertionError(message)


def load_jsonl(path: Path) -> list[dict]:
    rows = []
    with path.open(encoding="utf-8") as handle:
        for line_no, line in enumerate(handle, 1):
            if not line.strip():
                fail(f"{path.relative_to(ROOT)}:{line_no}: blank line in JSONL")
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError as exc:
                fail(f"{path.relative_to(ROOT)}:{line_no}: {exc}")
    return rows


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_data() -> dict[str, list[dict]]:
    questions = load_jsonl(DATA / "questions.jsonl")
    references = load_jsonl(DATA / "reference_answers.jsonl")
    rubrics = load_jsonl(DATA / "rubrics.jsonl")
    responses = load_jsonl(DATA / "responses.jsonl")
    scores = load_jsonl(DATA / "scores.jsonl")
    configs_doc = json.loads((DATA / "model_configs.json").read_text(encoding="utf-8"))
    configs = configs_doc["items"]
    summary = json.loads((DATA / "summary.json").read_text(encoding="utf-8"))
    manifest = json.loads((RELEASE / "manifest.json").read_text(encoding="utf-8"))

    if len(questions) != 35:
        fail(f"expected 35 questions, got {len(questions)}")
    if [row["order"] for row in questions] != list(range(1, 36)):
        fail("question order is not 1..35")
    question_ids = {row["item_id"] for row in questions}
    if len(question_ids) != 35:
        fail("question IDs are not unique")
    if sum(row["raw_max_score"] for row in questions) != 41:
        fail("raw score total is not 41")
    expected_categories = {"GR": 8, "CO": 9, "LX": 3, "TS": 3, "DI": 2, "XREF": 4, "EXT": 6}
    if Counter(row["category_code"] for row in questions) != Counter(expected_categories):
        fail("category counts do not match the frozen design")
    if any(not row["question"].strip() for row in questions):
        fail("empty question text")
    print("OK 35 questions")

    if len(references) != 35 or {row["item_id"] for row in references} != question_ids:
        fail("reference answers do not align one-to-one with questions")
    if any(not row["reference_answer"].strip() for row in references):
        fail("empty reference answer")
    print("OK 35 reference answers")

    if len(rubrics) != 35 or {row["item_id"] for row in rubrics} != question_ids:
        fail("rubrics do not align one-to-one with questions")
    basic_criteria = sum(
        len(row["criteria"]) for row in rubrics if not row["item_id"].startswith("EXT-")
    )
    if basic_criteria != 131:
        fail(f"expected 131 retained basic criteria, got {basic_criteria}")
    expected_ext_counts = {
        "EXT-01": 2,
        "EXT-02": 2,
        "EXT-03": 4,
        "EXT-04": 11,
        "EXT-05": 4,
        "EXT-06": 2,
    }
    for row in rubrics:
        if row["item_id"] in expected_ext_counts:
            if len(row["criteria"]) != expected_ext_counts[row["item_id"]]:
                fail(f"unexpected criterion count for {row['item_id']}")
    print("OK 35 rubrics")

    if len(configs) != 26:
        fail(f"expected 26 model-tier configurations, got {len(configs)}")
    config_ids = {row["config_id"] for row in configs}
    if len(config_ids) != 26:
        fail("configuration IDs are not unique")
    if len({row["model_id"] for row in configs}) != 9:
        fail("model-entry count is not 9")
    if len({row["family_id"] for row in configs}) != 8:
        fail("model-family count is not 8")
    print("OK 26 configurations")

    if len(responses) != 909:
        fail(f"expected 909 responses, got {len(responses)}")
    response_ids = [row["response_id"] for row in responses]
    if len(set(response_ids)) != 909:
        fail("response IDs are not unique")
    response_set = set(response_ids)
    if not {row["item_id"] for row in responses}.issubset(question_ids):
        fail("response contains an unknown item ID")
    runs = Counter(row["prompt_run"] for row in responses)
    if runs != Counter(
        {"v3_formal_20261107": 649, "v3_formal_20261108_nolabel": 260}
    ):
        fail(f"unexpected prompt-run counts: {runs}")
    for row in responses:
        config_id = f"{row['model_id']}_{row['tier_id']}"
        if config_id not in config_ids:
            fail(f"{row['response_id']}: unknown configuration {config_id}")
        if not row["response_text"]:
            fail(f"{row['response_id']}: empty response")
        actual = hashlib.sha256(row["response_text"].encode("utf-8")).hexdigest()
        if actual != row["response_sha256"]:
            fail(f"{row['response_id']}: response SHA-256 mismatch")
        if row["delabeled_rerun"] != (row["prompt_run"] == "v3_formal_20261108_nolabel"):
            fail(f"{row['response_id']}: delabeled flag mismatch")
    print("OK 909 responses")
    print("OK response SHA-256 values")

    if len(scores) != 909:
        fail(f"expected 909 scores, got {len(scores)}")
    score_ids = {row["response_id"] for row in scores}
    if score_ids != response_set:
        fail("score/response ID sets differ")
    strict = [row for row in scores if row["strict_scored"]]
    pending = [row for row in scores if not row["strict_scored"]]
    if len(strict) != 880 or len(pending) != 29:
        fail(f"strict/pending counts are {len(strict)}/{len(pending)}, expected 880/29")
    for row in strict:
        value = row["strict_unified_0_2"]
        item_value = row["strict_item_score"]
        if value is None or not (0 <= value <= 2):
            fail(f"{row['response_id']}: strict unified score outside 0..2")
        if item_value is None or item_value < 0:
            fail(f"{row['response_id']}: missing/negative strict item score")
        if row["item_id"].startswith("EXT-"):
            expected_unified = item_value
        else:
            expected_unified = item_value * 2
        if abs(value - expected_unified) > 1e-9:
            fail(f"{row['response_id']}: unified score mapping mismatch")
    for row in pending:
        if row["strict_item_score"] is not None or row["strict_unified_0_2"] is not None:
            fail(f"{row['response_id']}: pending strict score must be null")
    required_sensitivity = {
        "A_worst_case",
        "B_best_case",
        "C_available_votes_only",
        "D_grok_merged_relaxed",
    }
    for row in scores:
        if set(row["sensitivity"]) != required_sensitivity:
            fail(f"{row['response_id']}: incomplete sensitivity block")
    print("OK 880 strict scores")
    print("OK 29 pending judgments")

    if summary["counts"]["complete_responses"] != 909:
        fail("summary response count is inconsistent")
    if summary["counts"]["strict_scored_responses"] != 880:
        fail("summary strict count is inconsistent")
    if manifest["counts"]["responses"] != 909 or manifest["counts"]["strict_scores"] != 880:
        fail("manifest count is inconsistent")
    print("OK summary and manifest counts")
    return {"questions": questions, "responses": responses, "scores": scores}


def validate_manifest() -> None:
    checksum_file = RELEASE / "checksums" / "SHA256SUMS"
    if not checksum_file.exists():
        fail("checksum manifest is missing")
    recorded = {}
    for line_no, line in enumerate(checksum_file.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        if not match:
            fail(f"checksum line {line_no} has invalid format")
        digest, relative = match.groups()
        if relative in recorded:
            fail(f"duplicate checksum entry: {relative}")
        recorded[relative] = digest
    actual_files = {
        path.relative_to(RELEASE).as_posix()
        for path in RELEASE.rglob("*")
        if path.is_file() and path != checksum_file
    }
    if set(recorded) != actual_files:
        missing = sorted(actual_files - set(recorded))
        extra = sorted(set(recorded) - actual_files)
        fail(f"checksum coverage mismatch; missing={missing}, extra={extra}")
    for relative, expected in recorded.items():
        actual = sha256_file(RELEASE / relative)
        if actual != expected:
            fail(f"checksum mismatch: {relative}")
    print("OK checksum manifest")


def validate_local_links() -> None:
    markdown_files = [
        path
        for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and ".venv" not in path.parts
    ]
    link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    html_re = re.compile(r'(?:src|href)="([^"]+)"')
    for path in markdown_files:
        text = path.read_text(encoding="utf-8")
        targets = link_re.findall(text) + html_re.findall(text)
        for target in targets:
            target = target.strip().strip("<>")
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if not target:
                continue
            candidate = (path.parent / target).resolve()
            try:
                candidate.relative_to(ROOT.resolve())
            except ValueError:
                fail(f"{path.relative_to(ROOT)}: link escapes repository: {target}")
            if not candidate.exists():
                fail(f"{path.relative_to(ROOT)}: broken local target: {target}")
    print(f"OK {len(markdown_files)} Markdown files have resolvable local links")


def main() -> None:
    validate_data()
    validate_manifest()
    validate_local_links()
    print("VALIDATION PASSED")


if __name__ == "__main__":
    try:
        main()
    except AssertionError as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
