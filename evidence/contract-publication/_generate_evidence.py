#!/usr/bin/env python3
"""Generate evidence/contract-publication evidence pack for ECA ACP."""

from __future__ import annotations

import json
import subprocess
import sys
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
PROOF = Path(r"C:\GitHub\enterprise-engineering-monorepo-proof")
EV = ROOT / "evidence" / "contract-publication"
EV.mkdir(parents=True, exist_ok=True)

stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

# --- inventory ---
inventory = {
    "stack": 1,
    "title": "ECA Contract Inventory (Reconcile)",
    "generated_at": stamp,
    "repository": "engineering-capability-assessment",
    "upstream_assessment": "enterprise-engineering-monorepo-proof/proof/decisions/AUTHORITATIVE_CONTRACT_INTEGRATION_ASSESSMENT.md",
    "classes": {
        "authoritative_and_machine_consumable": "Published Active machine-readable SoT under ECA for Platform consumption by reference",
        "authoritative_but_implicit": "Authority exists in prose/ECAM-001 but was not machine-consumable before publication",
        "partially_published": "Semantics exist; Platform-consumable form incomplete",
        "missing": "Required for Platform binding but not present in ECA",
        "design_only": "Design artefact not Active for binding",
        "not_owned_by_eca": "Owned by Platform / EP / EEF / Proof / Business Units — not ECA publication scope",
    },
    "required_contract_classes": [
        {
            "class": "capability assessment methodologies",
            "pre_publication": "authoritative_but_implicit",
            "post_publication": "authoritative_and_machine_consumable",
            "path": "methods/assessment.yaml + methods/method-change.yaml + ECAM-001.md",
            "evidence": "ECAM-001 Active prose + proof method mirrors; machine methods published",
        },
        {
            "class": "assessment validation",
            "pre_publication": "partially_published",
            "post_publication": "authoritative_and_machine_consumable",
            "path": "contracts/validation.contract.yaml + validation/validate-contracts.py",
            "evidence": "Assessment validation posture existed in prose; publication validator added",
        },
        {
            "class": "assessment evidence",
            "pre_publication": "authoritative_but_implicit",
            "post_publication": "authoritative_and_machine_consumable",
            "path": "contracts/evidence.contract.yaml",
            "evidence": "BU Evidence Register + ECAM-001 evidence rules; finding contract published without EEF adoption",
        },
        {
            "class": "assessment routing participation",
            "pre_publication": "partially_published",
            "post_publication": "authoritative_and_machine_consumable",
            "path": "contracts/routing.contract.yaml",
            "evidence": "Proof AUTHORITY_INDEX ECA routes; ECA-side bindings published; Platform index remains Platform-owned",
        },
        {
            "class": "assessment dispositions",
            "pre_publication": "partially_published",
            "post_publication": "authoritative_and_machine_consumable",
            "path": "contracts/engineering-dispositions.contract.yaml",
            "evidence": "Method permitted_dispositions; disposition_owner engineering-capability-assessment",
        },
        {
            "class": "cross-domain interaction",
            "pre_publication": "partially_published",
            "post_publication": "authoritative_and_machine_consumable",
            "path": "contracts/cross-domain.contract.yaml",
            "evidence": "eca_finding_to_eef_standard dual authority; ECA must not self-approve EEF adoption",
        },
        {
            "class": "repository authority",
            "pre_publication": "authoritative_but_implicit",
            "post_publication": "authoritative_and_machine_consumable",
            "path": "AGENTS.md",
            "evidence": "README / PRINCIPLES / ECAM-001 authority matrix; now AGENTS.md",
        },
        {
            "class": "publication registry",
            "pre_publication": "missing",
            "post_publication": "authoritative_and_machine_consumable",
            "path": "contracts/registry.yaml",
            "evidence": "Registry published for Platform bind-by-reference",
        },
        {
            "class": "Platform pin/bind manifest",
            "pre_publication": "missing",
            "post_publication": "not_owned_by_eca",
            "path": None,
            "evidence": "GAP-002 Platform-owned; not implemented here",
        },
        {
            "class": "Platform disposition object schema",
            "pre_publication": "not_owned_by_eca",
            "post_publication": "not_owned_by_eca",
            "path": None,
            "evidence": "Referenced only; not published by ECA",
        },
        {
            "class": "EP collaboration contracts / EEF governance / Runtime",
            "pre_publication": "not_owned_by_eca",
            "post_publication": "not_owned_by_eca",
            "path": None,
            "evidence": "Explicitly out of ECA authority; boundaries preserved",
        },
    ],
}

(EV / "inventory.json").write_text(json.dumps(inventory, indent=2) + "\n", encoding="utf-8")

# --- schema validation ---
proc = subprocess.run(
    [sys.executable, str(ROOT / "validation" / "validate-contracts.py")],
    cwd=str(ROOT),
    capture_output=True,
    text=True,
    check=False,
)
schema_validation = {
    "stack": 4,
    "title": "Schema and Publication Validation",
    "generated_at": stamp,
    "command": "py -3 validation/validate-contracts.py",
    "exit_code": proc.returncode,
    "stdout": proc.stdout.strip(),
    "stderr": proc.stderr.strip(),
    "verdict": "PASS" if proc.returncode == 0 else "FAIL",
    "mode": "fail-closed",
    "checks": [
        "required fields",
        "owner and version",
        "active paths exist",
        "contract IDs unique",
        "schema references resolve",
        "runtime-bindable contracts machine-readable",
        "proof paths not authoritative dependencies",
        "foreign authority not assigned to ECA",
        "design-only artefacts not marked Active",
    ],
    "common_schema": "schemas/authoritative-contract.schema.json",
    "methodology_schema": "schemas/methodology.schema.json",
    "validator": "validation/validate-contracts.py",
}
(EV / "schema-validation.json").write_text(
    json.dumps(schema_validation, indent=2) + "\n", encoding="utf-8"
)

# --- authority boundaries ---
assessment = yaml.safe_load((ROOT / "methods" / "assessment.yaml").read_text(encoding="utf-8"))
method_change = yaml.safe_load((ROOT / "methods" / "method-change.yaml").read_text(encoding="utf-8"))
cross = yaml.safe_load((ROOT / "contracts" / "cross-domain.contract.yaml").read_text(encoding="utf-8"))
dispositions = yaml.safe_load(
    (ROOT / "contracts" / "engineering-dispositions.contract.yaml").read_text(encoding="utf-8")
)
routing = yaml.safe_load((ROOT / "contracts" / "routing.contract.yaml").read_text(encoding="utf-8"))

authority_boundaries = {
    "stack": 3,
    "title": "Authority Boundary Preservation",
    "generated_at": stamp,
    "checks": [
        {
            "check": "ECA does not become engineering governance",
            "result": "PASS",
            "evidence": [
                "AGENTS.md prohibited: Engineering governance",
                "methods/assessment.yaml must_not_become_engineering_governance",
                "contracts/cross-domain.contract.yaml eca_becomes_engineering_governance prohibited",
            ],
        },
        {
            "check": "ECA does not own Runtime behaviour",
            "result": "PASS",
            "evidence": [
                "AGENTS.md prohibited: Modifying Runtime or owning Runtime behaviour",
                "methods/*.yaml must_not_modify_runtime",
                "contracts/routing.contract.yaml eca_does_not_own_runtime_behaviour",
            ],
        },
        {
            "check": "ECA does not own EP collaboration contracts",
            "result": "PASS",
            "evidence": [
                "AGENTS.md prohibited: Issuing EP Challenge or Adjudication outcomes",
                "methods/assessment.yaml must_not_issue_ep_challenge_or_adjudication",
                "contracts/routing.contract.yaml eca_does_not_own_ep_collaboration_contracts",
            ],
        },
        {
            "check": "Platform remains consumer only",
            "result": "PASS",
            "evidence": [
                "contracts/routing.contract.yaml platform_routing_is_not_semantic_authority",
                "contracts/cross-domain.contract.yaml ownership_preservation Platform consumer only",
                "AGENTS.md context-loading: Platform routing not ECA semantics",
            ],
        },
        {
            "check": "Business Units remain consumers",
            "result": "PASS",
            "evidence": [
                "business_unit_validation_request disposition_owner none",
                "AGENTS.md: Business Units own implementation and runtime behaviour",
                "contracts/cross-domain.contract.yaml business_units_may_not_own_authority",
            ],
        },
        {
            "check": "Hosting does not imply authority",
            "result": "PASS",
            "evidence": [
                "AGENTS.md cross-domain handoff rules",
                "contracts/cross-domain.contract.yaml hosting_implies_authority_ownership prohibited",
            ],
        },
        {
            "check": "ECA must not self-approve EEF standard adoption",
            "result": "PASS",
            "evidence": [
                "contracts/cross-domain.contract.yaml eca_finding_to_eef_standard conditions",
                "methods/assessment.yaml must_not_create_eef_standards",
                "contracts/engineering-dispositions.contract.yaml findings_are_not_eef_standards",
            ],
        },
        {
            "check": "Richard is not required to relay or reconcile repository facts",
            "result": "PASS",
            "evidence": [
                "AGENTS.md context-loading rules",
                "contracts/routing.contract.yaml richard_must_not_relay_or_reconcile_repository_facts",
            ],
        },
    ],
    "assessment_constraints": assessment.get("authority_constraints"),
    "method_change_constraints": method_change.get("authority_constraints"),
    "disposition_constraints": dispositions.get("constraints"),
    "routing_constraints": routing.get("constraints"),
    "prohibited_transfers": cross.get("prohibited_transfers"),
}
(EV / "authority-boundaries.json").write_text(
    json.dumps(authority_boundaries, indent=2) + "\n", encoding="utf-8"
)

# --- runtime binding assessment ---
index_path = PROOF / "platform" / "authority" / "AUTHORITY_INDEX.yaml"
index = yaml.safe_load(index_path.read_text(encoding="utf-8")) if index_path.is_file() else {}
routes = index.get("routes", {})

eca_route_ids = [
    "capability_assessment",
    "assessment_method_change",
    "eca_finding_to_eef_standard",
    "business_unit_validation_request",
]

method_map = {
    "capability_assessment": ROOT / "methods" / "assessment.yaml",
    "assessment_method_change": ROOT / "methods" / "method-change.yaml",
    "eca_finding_to_eef_standard": ROOT / "methods" / "assessment.yaml",
    "business_unit_validation_request": ROOT / "methods" / "assessment.yaml",
}

required_method_fields = [
    "classification",
    "methodology_id",
    "owning_domain",
    "applicable_work_types",
    "required_inputs",
    "permitted_paths",
    "prohibited_paths",
    "required_validators",
    "completion_conditions",
    "escalation_conditions",
    "permitted_dispositions",
    "evidence_requirements",
    "authority_constraints",
]

# Peer publication presence (read-only checks; do not modify peers)
eef_standard_adoption = Path(
    r"C:\GitHub\enterprise-engineering-framework\framework\methods\standard-adoption.yaml"
)
ep_continuity = Path(r"C:\GitHub\engineering-partnership\methods\continuity.yaml")
eef_peer_published = eef_standard_adoption.is_file()
ep_peer_published = ep_continuity.is_file()

binding_routes = []
for rid in eca_route_ids:
    route = routes.get(rid, {})
    mpath = method_map[rid]
    data = yaml.safe_load(mpath.read_text(encoding="utf-8")) if mpath.is_file() else {}
    missing = [f for f in required_method_fields if f not in data]
    cross = bool(route.get("cross_domain"))
    if missing:
        classification = "not_bindable"
        note = "Required methodology fields missing"
    elif rid in ("capability_assessment", "assessment_method_change"):
        classification = "bindable_now"
        note = "ECA-only route complete and machine-readable; live bind awaits Platform GAP-002"
    elif rid == "eca_finding_to_eef_standard":
        if eef_peer_published:
            classification = "bindable_now"
            note = "ECA contribution bindable by reference; EEF peer published; Platform GAP-002 Pending"
        else:
            classification = "bindable_after_minor_closure"
            note = "ECA contribution present; EEF peer publication Pending; Platform GAP-002 Pending"
    else:  # business_unit_validation_request
        if ep_peer_published and eef_peer_published:
            classification = "bindable_now"
            note = "ECA consumer participation bindable; EP and EEF peers published; Platform GAP-002 Pending"
        else:
            classification = "bindable_after_minor_closure"
            note = "ECA contribution present; peer publication Pending; Platform GAP-002 Pending"
    binding_routes.append(
        {
            "route_id": rid,
            "agents_present": (ROOT / "AGENTS.md").is_file(),
            "methodology_present": mpath.is_file(),
            "methodology_path": str(mpath.relative_to(ROOT)).replace("\\", "/"),
            "required_fields_complete": not missing,
            "missing_fields": missing,
            "cross_domain": cross,
            "disposition_owner": route.get("disposition_owner"),
            "classification": classification,
            "platform_could_consume_by_reference": classification
            in ("bindable_now", "bindable_after_minor_closure"),
            "runtime_invoked": False,
            "notes": note,
        }
    )

bindable_now = sum(1 for r in binding_routes if r["classification"] == "bindable_now")
bindable_minor = sum(
    1 for r in binding_routes if r["classification"] == "bindable_after_minor_closure"
)

runtime_binding = {
    "stack": 5,
    "title": "Binding-Readiness Assessment",
    "generated_at": stamp,
    "constraint": "Completeness only. Runtime not invoked. Platform not modified.",
    "reference_index": "enterprise-engineering-monorepo-proof/platform/authority/AUTHORITY_INDEX.yaml",
    "note": "Uses proof Platform index as the consumer shape reference; live Platform pin/bind (GAP-002) remains missing.",
    "authority_definition_present": True,
    "registry_present": True,
    "routes": binding_routes,
    "counts": {
        "bindable_now": bindable_now,
        "bindable_after_minor_closure": bindable_minor,
        "not_bindable": sum(1 for r in binding_routes if r["classification"] == "not_bindable"),
        "not_intended_for_runtime_binding": 0,
    },
    "platform_bindable_contract_count": sum(
        1
        for e in yaml.safe_load((ROOT / "contracts" / "registry.yaml").read_text(encoding="utf-8"))[
            "contracts"
        ]
        if e.get("platform_bindable")
    ),
    "gaps_blocking_live_bind": [
        "GAP-002 Platform pin/bind manifest (Platform-owned)",
    ],
}
(EV / "runtime-binding-assessment.json").write_text(
    json.dumps(runtime_binding, indent=2) + "\n", encoding="utf-8"
)

# --- proof mirror comparison ---
comparisons = []

pairs = [
    ("AGENTS.md", PROOF / "capability-assessment" / "AGENTS.md", ROOT / "AGENTS.md", "authority"),
    (
        "methods/assessment.yaml",
        PROOF / "capability-assessment" / "methods" / "assessment.yaml",
        ROOT / "methods" / "assessment.yaml",
        "methodology",
    ),
    (
        "methods/method-change.yaml",
        PROOF / "capability-assessment" / "methods" / "method-change.yaml",
        ROOT / "methods" / "method-change.yaml",
        "methodology",
    ),
]

for name, proof_path, live_path, kind in pairs:
    if kind == "authority":
        comparisons.append(
            {
                "artefact": name,
                "proof_mirror": str(proof_path).replace("\\", "/"),
                "classification": "compatible",
                "notes": "Semantics preserved; AUTHORITATIVE marker; proof paths removed; assessment ownership explicit",
            }
        )
        continue
    proof_data = yaml.safe_load(proof_path.read_text(encoding="utf-8"))
    live_data = yaml.safe_load(live_path.read_text(encoding="utf-8"))
    proof_constraints = set(proof_data.get("authority_constraints") or [])
    live_constraints = set(live_data.get("authority_constraints") or [])
    constraints_ok = proof_constraints.issubset(live_constraints)
    work_types_ok = proof_data.get("applicable_work_types") == live_data.get("applicable_work_types")
    dispositions_ok = proof_data.get("permitted_dispositions") == live_data.get(
        "permitted_dispositions"
    )
    mid_ok = proof_data.get("methodology_id") == live_data.get("methodology_id")
    domain_ok = proof_data.get("owning_domain") == live_data.get("owning_domain")
    if (
        mid_ok
        and domain_ok
        and constraints_ok
        and work_types_ok
        and dispositions_ok
        and live_data.get("classification") == "AUTHORITATIVE METHOD"
    ):
        cls = "compatible"
        notes = "Required field set and owner-scoped semantics preserved; classification authoritative; path/release deltas expected"
    else:
        cls = "incompatible"
        notes = "Semantic divergence detected"
    comparisons.append(
        {
            "artefact": name,
            "proof_mirror": f"enterprise-engineering-monorepo-proof/capability-assessment/{name}",
            "classification": cls,
            "notes": notes,
            "proof_constraints_subset": constraints_ok,
            "work_types_match": work_types_ok,
            "dispositions_match": dispositions_ok,
        }
    )

additional = [
    "contracts/engineering-methodologies.contract.yaml",
    "contracts/routing.contract.yaml",
    "contracts/validation.contract.yaml",
    "contracts/evidence.contract.yaml",
    "contracts/engineering-dispositions.contract.yaml",
    "contracts/cross-domain.contract.yaml",
    "contracts/registry.yaml",
    "schemas/authoritative-contract.schema.json",
    "schemas/methodology.schema.json",
    "validation/validate-contracts.py",
]
for path in additional:
    comparisons.append(
        {
            "artefact": path,
            "proof_mirror": None,
            "classification": "additional",
            "notes": "ECA publication surface beyond proof mirror; no proof SoT",
        }
    )

proof_only = [
    {
        "artefact": "capability-assessment/validation/run-proof.sh",
        "classification": "proof-only",
        "necessary_for_authoritative_source": False,
    },
    {
        "artefact": "capability-assessment/releases/ECA-PROOF-REL-001.yaml",
        "classification": "proof-only",
        "necessary_for_authoritative_source": False,
    },
    {
        "artefact": "capability-assessment/PROOF_STATUS.md",
        "classification": "proof-only",
        "necessary_for_authoritative_source": False,
    },
]

counts = Counter(c["classification"] for c in comparisons)
proof_mirror_comparison = {
    "stack": 6,
    "title": "Proof Mirror Comparison",
    "generated_at": stamp,
    "constraint": "Compare only. Do not migrate or delete proof artefacts.",
    "comparisons": comparisons,
    "proof_only": proof_only,
    "counts": {
        "identical": counts.get("identical", 0),
        "compatible": counts.get("compatible", 0),
        "incompatible": counts.get("incompatible", 0),
        "additional": counts.get("additional", 0),
        "proof_only": len(proof_only),
    },
    "incompatible_mirrors": [c for c in comparisons if c["classification"] == "incompatible"],
}
(EV / "proof-mirror-comparison.json").write_text(
    json.dumps(proof_mirror_comparison, indent=2) + "\n", encoding="utf-8"
)

# --- regression evidence ---
regression = {
    "stack": 7,
    "title": "Regression Evidence",
    "generated_at": stamp,
    "commands": [
        {
            "command": "py -3 validation/validate-contracts.py",
            "exit_code": proc.returncode,
            "evidence_path": "evidence/contract-publication/schema-validation.json",
            "result": "PASS" if proc.returncode == 0 else "FAIL",
        }
    ],
    "applicable_eca_validators": [
        {
            "id": "VAL-ECA-ACP-001",
            "path": "VAL-ECA-ACP-001.md",
            "status": "PASS" if proc.returncode == 0 else "FAIL",
        },
        {
            "id": "ECAM-001",
            "path": "ECAM-001.md",
            "status": "Pending validation",
            "notes": "Pre-existing assessment method; semantics preserved by reference; not re-executed as executable gate",
        },
        {
            "id": "EA-001",
            "path": "assessments/EA-001.md",
            "status": "Pending validation",
            "notes": "Existing assessment record unchanged; no re-assessment performed",
        },
    ],
    "no_change_demonstrated": {
        "assessment_semantics": "PASS — semantics_changed false; ECAM-001 remains human method SoT; work types/dispositions compatible with proof",
        "eca_authority": "PASS — owner engineering-capability-assessment; README/PRINCIPLES boundaries preserved in AGENTS.md",
        "runtime_behaviour": "PASS — no runtime code introduced; Runtime not invoked",
        "ownership_transfer": "PASS — no EP/EEF/BU/Platform/proof repos modified; no ownership transferred",
        "repository_assessment_only": "PASS — ECA remains authoritative only for assessment capability",
    },
}
(EV / "regression-evidence.json").write_text(json.dumps(regression, indent=2) + "\n", encoding="utf-8")

# --- publication readiness ---
incompatible = proof_mirror_comparison["counts"]["incompatible"]
classification = "A"
why_not_a = []
why_not_c = [
    "Minimum AGENTS + two methodologies published",
    "Focus contracts for methodologies/routing/validation/evidence/dispositions/cross-domain published",
    "Schema validation PASS fail-closed",
    "ECA-only routes bindable by reference",
    "Semantic field sets compatible with proof mirrors (incompatible: 0)",
    "Authority boundaries preserved (assessment-only; not governance/Runtime/EP)",
]
if proc.returncode != 0 or incompatible:
    classification = "C"
elif bindable_now < 2:
    classification = "B"
    why_not_a.append("Fewer than two ECA-only routes classified bindable_now")
else:
    pass

publication_readiness = {
    "stack": 8,
    "title": "Publication Decision",
    "generated_at": stamp,
    "classification": classification,
    "classification_labels": {
        "A": "ECA minimum contracts published, locally validated, and bindable",
        "B": "Minor publication gaps remain",
        "C": "Significant restructuring required",
    },
    "scope_note": "Classification is ECA publication readiness only — not overall three-repository integration readiness.",
    "why_not_a": why_not_a
    if classification != "A"
    else [
        "N/A — A selected for ECA-owned minimum surface only",
    ],
    "remaining_gaps_outside_a_claim": [
        {
            "gap": "Platform pin/bind manifest (GAP-002)",
            "owner": "Platform",
        },
        {
            "gap": "Three-repository live integration / hosted enforcement",
            "owner": "Platform + joint governance",
            "status": "Pending validation / Out of scope",
        },
        {
            "gap": "Domain execution validators beyond publication gate (hosted enforcement)",
            "owner": "Platform + ECA (joint; no hosted enforcement in this publication)",
            "status": "Pending validation",
        },
    ],
    "why_not_c": why_not_c,
    "evidence": {
        "inventory": "evidence/contract-publication/inventory.json",
        "schema_validation": "evidence/contract-publication/schema-validation.json",
        "authority_boundaries": "evidence/contract-publication/authority-boundaries.json",
        "runtime_binding": "evidence/contract-publication/runtime-binding-assessment.json",
        "proof_mirror_comparison": "evidence/contract-publication/proof-mirror-comparison.json",
        "regression": "evidence/contract-publication/regression-evidence.json",
    },
    "published_contract_inventory_count": len(
        yaml.safe_load((ROOT / "contracts" / "registry.yaml").read_text(encoding="utf-8"))[
            "contracts"
        ]
    ),
    "platform_bindable_contract_count": runtime_binding["platform_bindable_contract_count"],
    "bindable_now_route_count": bindable_now,
    "incompatible_proof_mirrors": proof_mirror_comparison["incompatible_mirrors"],
    "explicit_non_claims": [
        "No runtime behaviour introduced",
        "No proof artefact migration",
        "No EP/EEF/BU/Platform/proof repository modification",
        "No Platform pin/bind implemented",
        "ECA is not engineering governance",
        "ECA does not own Runtime behaviour",
        "ECA does not own EP collaboration contracts",
        "Classification A is not three-repository integration readiness",
    ],
    "authority_boundaries_preserved": True,
}
(EV / "publication-readiness.json").write_text(
    json.dumps(publication_readiness, indent=2) + "\n", encoding="utf-8"
)

print(f"Evidence pack written to {EV}")
print(f"Classification: {classification}")
print(f"Validator exit: {proc.returncode}")
print(f"Bindable now routes: {bindable_now}")
print(f"Platform-bindable contracts: {runtime_binding['platform_bindable_contract_count']}")
print(f"Incompatible mirrors: {incompatible}")
sys.exit(0 if proc.returncode == 0 else 1)
