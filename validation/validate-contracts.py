#!/usr/bin/env python3
"""Fail-closed validation of ECA published authoritative contracts.

Validates methodology YAMLs and focus contracts against schemas/.
Does not invoke Runtime. Does not modify Platform. Exit 0 only when all pass.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
SCHEMAS = ROOT / "schemas"
METHODS = ROOT / "methods"
CONTRACTS = ROOT / "contracts"
AGENTS = ROOT / "AGENTS.md"

COMMON_REQUIRED = (
    "contract_id",
    "version",
    "owner",
    "classification",
    "contract_kind",
    "compatibility",
)

METHOD_FILES = (
    "assessment.yaml",
    "method-change.yaml",
)

FOCUS_FILES = (
    "engineering-methodologies.contract.yaml",
    "routing.contract.yaml",
    "validation.contract.yaml",
    "evidence.contract.yaml",
    "engineering-dispositions.contract.yaml",
    "cross-domain.contract.yaml",
)

FOREIGN_OWNERS = (
    "enterprise-engineering-framework",
    "engineering-partnership",
    "platform",
)

PROOF_PATH_MARKERS = (
    "proof/results/",
    "proof/fixtures/",
    "proof/scenarios/",
)


def load_yaml(path: Path) -> object:
    with path.open(encoding="utf-8") as fh:
        return yaml.safe_load(fh)


def load_json(path: Path) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def fail(errors: list[str]) -> int:
    print("FAIL: authoritative contract validation failed (fail-closed)")
    for err in errors:
        print(f"  - {err}")
    return 1


def main() -> int:
    errors: list[str] = []

    if not AGENTS.is_file():
        errors.append(f"missing authority definition: {AGENTS.relative_to(ROOT)}")
    else:
        text = AGENTS.read_text(encoding="utf-8")
        for marker in (
            "AUTHORITATIVE ENGINEERING CONTRACT",
            "engineering-capability-assessment",
            "methods/assessment.yaml",
            "methods/method-change.yaml",
            "must not self-approve",
        ):
            if marker not in text and marker.lower() not in text.lower():
                errors.append(f"AGENTS.md missing required marker: {marker}")
        for required_phrase in (
            "assessment methods",
            "must not",
            "Runtime",
            "Platform routing",
            "hosting does not imply",
            "findings",
        ):
            if required_phrase.lower() not in text.lower():
                errors.append(f"AGENTS.md missing authority boundary phrase: {required_phrase}")

    method_schema_path = SCHEMAS / "methodology.schema.json"
    common_schema_path = SCHEMAS / "authoritative-contract.schema.json"
    if not method_schema_path.is_file():
        errors.append(f"missing schema: {method_schema_path.relative_to(ROOT)}")
    if not common_schema_path.is_file():
        errors.append(f"missing schema: {common_schema_path.relative_to(ROOT)}")
    if errors and (not method_schema_path.is_file() or not common_schema_path.is_file()):
        return fail(errors)

    method_schema = load_json(method_schema_path)
    common_schema = load_json(common_schema_path)
    method_validator = Draft202012Validator(method_schema)
    common_validator = Draft202012Validator(common_schema)

    seen_ids: set[str] = set()

    for name in METHOD_FILES:
        path = METHODS / name
        if not path.is_file():
            errors.append(f"missing methodology: {path.relative_to(ROOT)}")
            continue
        try:
            data = load_yaml(path)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{path.relative_to(ROOT)}: YAML parse error: {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{path.relative_to(ROOT)}: expected mapping")
            continue
        for err in sorted(method_validator.iter_errors(data), key=lambda e: list(e.path)):
            errors.append(f"{path.relative_to(ROOT)}: {err.message}")
        if data.get("owner") != "engineering-capability-assessment":
            errors.append(
                f"{path.relative_to(ROOT)}: owner must be engineering-capability-assessment"
            )
        if data.get("classification") != "AUTHORITATIVE METHOD":
            errors.append(f"{path.relative_to(ROOT)}: classification must be AUTHORITATIVE METHOD")
        dumped = json.dumps(data)
        if "NON-AUTHORITATIVE" in dumped:
            errors.append(
                f"{path.relative_to(ROOT)}: must not retain proof NON-AUTHORITATIVE markers"
            )
        for marker in PROOF_PATH_MARKERS:
            if marker in dumped:
                errors.append(
                    f"{path.relative_to(ROOT)}: proof path '{marker}' must not be an authoritative dependency"
                )
        mid = data.get("methodology_id")
        if isinstance(mid, str):
            if mid in seen_ids:
                errors.append(f"duplicate methodology_id: {mid}")
            seen_ids.add(mid)

    for name in FOCUS_FILES:
        path = CONTRACTS / name
        if not path.is_file():
            errors.append(f"missing focus contract: {path.relative_to(ROOT)}")
            continue
        try:
            data = load_yaml(path)
        except Exception as exc:  # noqa: BLE001
            errors.append(f"{path.relative_to(ROOT)}: YAML parse error: {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{path.relative_to(ROOT)}: expected mapping")
            continue
        for field in COMMON_REQUIRED:
            if field not in data:
                errors.append(f"{path.relative_to(ROOT)}: missing required field '{field}'")
        for err in sorted(common_validator.iter_errors(data), key=lambda e: list(e.path)):
            errors.append(f"{path.relative_to(ROOT)}: {err.message}")
        if data.get("semantics_changed") is not False:
            errors.append(f"{path.relative_to(ROOT)}: semantics_changed must be false")
        if data.get("owner") != "engineering-capability-assessment":
            errors.append(
                f"{path.relative_to(ROOT)}: owner must be engineering-capability-assessment"
            )
        if data.get("status") == "active" and data.get("classification", "").startswith("DESIGN"):
            errors.append(f"{path.relative_to(ROOT)}: design-only artefacts must not be marked Active")
        compat = data.get("compatibility")
        if not isinstance(compat, dict) or "status" not in compat:
            errors.append(f"{path.relative_to(ROOT)}: compatibility.status required")
        version = data.get("version")
        if not isinstance(version, str) or version.count(".") != 2:
            errors.append(f"{path.relative_to(ROOT)}: version must be semver MAJOR.MINOR.PATCH")
        cid = data.get("contract_id")
        if isinstance(cid, str):
            if cid in seen_ids:
                errors.append(f"duplicate contract_id: {cid}")
            seen_ids.add(cid)
        if data.get("owner") in FOREIGN_OWNERS:
            errors.append(f"{path.relative_to(ROOT)}: foreign authority assigned to ECA contract")

    registry_path = CONTRACTS / "registry.yaml"
    if not registry_path.is_file():
        errors.append(f"missing registry: {registry_path.relative_to(ROOT)}")
    else:
        registry = load_yaml(registry_path)
        if not isinstance(registry, dict) or registry.get("fail_closed") is not True:
            errors.append("registry.yaml: fail_closed must be true")
        if registry.get("owner") != "engineering-capability-assessment":
            errors.append("registry.yaml: owner must be engineering-capability-assessment")
        entries = registry.get("contracts")
        if not isinstance(entries, list) or not entries:
            errors.append("registry.yaml: contracts list required")
        else:
            reg_ids: set[str] = set()
            for entry in entries:
                eid = entry.get("id")
                if not eid:
                    errors.append("registry.yaml: contract entry missing id")
                elif eid in reg_ids:
                    errors.append(f"registry.yaml: duplicate contract id {eid}")
                else:
                    reg_ids.add(eid)
                rel = entry.get("path")
                if not rel:
                    errors.append("registry.yaml: contract entry missing path")
                    continue
                if not (ROOT / rel).is_file():
                    errors.append(f"registry.yaml: missing bind target {rel}")
            for key in ("common_schema", "methodology_schema", "authority_definition", "validator"):
                rel = registry.get(key)
                if not rel:
                    errors.append(f"registry.yaml: missing {key}")
                elif not (ROOT / rel).is_file():
                    errors.append(f"registry.yaml: schema/path reference does not resolve: {key}={rel}")

    if errors:
        return fail(errors)

    print("PASS: all published authoritative contracts valid (fail-closed)")
    print(f"  methods: {len(METHOD_FILES)}")
    print(f"  focus contracts: {len(FOCUS_FILES)}")
    print(f"  authority: {AGENTS.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
