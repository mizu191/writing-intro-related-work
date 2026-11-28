#!/usr/bin/env python3
"""Read-only structural audit for source-grounded writing artifacts.

Examples:
  python3 audit_draft.py --output-dir /app/output
  python3 audit_draft.py --output-dir /app/output --references refs.txt
  python3 audit_draft.py --output-dir /app/output --case-json /input/case.json

Errors return 1. With --strict, warnings also return 1. This program checks
artifact structure and selected citation patterns; it cannot judge scientific
correctness, paraphrase fidelity, novelty, or the quality of prose.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

BASE_FIELDS = ("case_id", "status", "main_result", "sources",
               "uncertainty", "change_log", "missing", "notes")
CONTRACT_METADATA = {"description", "title", "$schema", "schema_version"}


def read_text(path: Path) -> str:
    return path.read_bytes().decode("utf-8-sig")


def read_json(path: Path) -> Any:
    return json.loads(read_text(path))


def strip_fences(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def numeric_citations(text: str) -> set[int]:
    """Extract [1], [1, 3], [2-4], while ignoring Markdown link labels."""
    found: set[int] = set()
    pattern = r"\[(\d+(?:\s*(?:,|;|[-–])\s*\d+)*)\](?!\()"
    for match in re.finditer(pattern, strip_fences(text)):
        for part in re.split(r"\s*[,;]\s*", match.group(1)):
            bounds = re.split(r"\s*[-–]\s*", part)
            if len(bounds) == 1:
                found.add(int(bounds[0]))
            elif len(bounds) == 2:
                start, end = map(int, bounds)
                if start <= end and end - start <= 500:
                    found.update(range(start, end + 1))
    return found


def reference_numbers(path: Path) -> set[int]:
    """Read numeric keys from a real supplied reference list, never invent them."""
    if path.suffix.lower() == ".json":
        data = read_json(path)
        if isinstance(data, dict) and isinstance(data.get("references"), list):
            data = data["references"]
        items = data if isinstance(data, list) else []
        numbers: set[int] = set()
        for item in items:
            if isinstance(item, int):
                numbers.add(item)
            elif isinstance(item, str) and item.strip().isdigit():
                numbers.add(int(item.strip()))
            elif isinstance(item, dict):
                value = next((item[k] for k in ("number", "id", "key")
                              if k in item), None)
                match = re.search(r"\d+", str(value)) if value is not None else None
                if match:
                    numbers.add(int(match.group()))
        return numbers
    text = read_text(path)
    return {int(a or b) for a, b in re.findall(
        r"(?m)^\s*(?:\[(\d+)\]|(\d+)[.)])\s+", text)}


def contract_fields(case: dict[str, Any]) -> set[str]:
    contract = case.get("output_contract")
    if isinstance(contract, list):
        fields = set()
        for item in contract:
            if isinstance(item, str):
                fields.add(item)
            elif isinstance(item, dict):
                name = item.get("name", item.get("field"))
                if isinstance(name, str):
                    fields.add(name)
        return fields
    if not isinstance(contract, dict):
        return set()
    if isinstance(contract.get("required"), list):
        return {str(x) for x in contract["required"]}
    for key in ("fields", "properties"):
        value = contract.get(key)
        if isinstance(value, dict):
            return set(value)
        if isinstance(value, list):
            return {str(x.get("name", x.get("field"))) if isinstance(x, dict)
                    else str(x) for x in value}
    return set(contract) - CONTRACT_METADATA


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", required=True, type=Path)
    parser.add_argument("--references", type=Path,
                        help="actual supplied reference list (TXT or JSON)")
    parser.add_argument("--case-json", type=Path,
                        help="actual case JSON containing output_contract")
    parser.add_argument("--strict", action="store_true")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []
    notes: list[str] = []
    out = args.output_dir
    result_path = out / "result.json"
    result: dict[str, Any] = {}

    if not result_path.is_file():
        errors.append("missing result.json")
    else:
        try:
            loaded = read_json(result_path)
            if not isinstance(loaded, dict):
                errors.append("result.json must contain a JSON object")
            else:
                result = loaded
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"cannot parse result.json: {exc}")

    status = result.get("status")
    if status not in {"complete", "partial", "failed"}:
        errors.append("result.status must be complete, partial, or failed")
    if not result.get("case_id"):
        errors.append("result.case_id is missing or empty")

    required = list(BASE_FIELDS)
    if args.case_json:
        try:
            case = read_json(args.case_json)
            if not isinstance(case, dict):
                errors.append("case JSON must contain an object")
            else:
                original = contract_fields(case)
                required = sorted((original or set(BASE_FIELDS)) | {"case_id", "status"})
                if case.get("case_id") and result.get("case_id") != case["case_id"]:
                    errors.append("result.case_id differs from the input case_id")
        except (OSError, UnicodeError, json.JSONDecodeError) as exc:
            errors.append(f"cannot parse case JSON: {exc}")

    for field in required:
        if field not in result:
            errors.append(f"result.json missing contract field: {field}")

    draft_path = out / "draft.md"
    evidence_path = out / "evidence.md"
    if status != "failed":
        for path in (draft_path, evidence_path):
            if not path.is_file():
                errors.append(f"missing {path.name}")
            elif not read_text(path).strip():
                errors.append(f"empty {path.name}")

    for field in ("main_result", "sources"):
        value = result.get(field)
        if isinstance(value, str) and value:
            target = Path(value)
            if not target.is_absolute():
                target = out / target
            if not target.is_file():
                errors.append(f"{field} points to a missing file: {value}")

    if status == "complete":
        for field in ("missing", "uncertainty"):
            if result.get(field):
                warnings.append(
                    f"status is complete but {field} is non-empty; confirm these are not unresolved"
                )

    if draft_path.is_file():
        draft = read_text(draft_path)
        if re.search(r"\b(?:TODO|TBD|FIXME|PLACEHOLDER)\b", draft, re.IGNORECASE):
            errors.append("draft.md contains an unresolved placeholder")
        cited = numeric_citations(draft)
        if cited:
            notes.append("numeric citations: " + ", ".join(map(str, sorted(cited))))
        if args.references:
            try:
                available = reference_numbers(args.references)
                if not available:
                    errors.append("no numeric reference keys parsed from --references")
                unknown = sorted(cited - available)
                if unknown:
                    errors.append("citations absent from supplied references: "
                                  + ", ".join(map(str, unknown)))
                elif cited:
                    notes.append(f"all {len(cited)} numeric citation keys resolve")
                unused = sorted(available - cited)
                if unused:
                    notes.append(f"{len(unused)} supplied references unused; this is not itself an error")
            except (OSError, UnicodeError, json.JSONDecodeError) as exc:
                errors.append(f"cannot parse --references: {exc}")
        elif cited:
            warnings.append("pass --references to validate numeric citation identity")

    for line in notes:
        print(f"NOTE: {line}")
    for line in warnings:
        print(f"WARNING: {line}")
    for line in errors:
        print(f"ERROR: {line}")
    if errors or (args.strict and warnings):
        print("RESULT: FAIL (structural audit only)")
        return 1
    print("RESULT: PASS (structural audit only; scientific review still required)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
