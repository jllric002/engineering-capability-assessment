# AGENTS.md — Engineering Capability Assessment Authority Definition

**Authority owner:** engineering-capability-assessment  
**Path:** repository root (`engineering-capability-assessment`)  
**Classification:** AUTHORITATIVE ENGINEERING CONTRACT  
**Version:** 1.0.0  
**Compatibility:** Compatible with proof mirror `enterprise-engineering-monorepo-proof/capability-assessment/AGENTS.md` (semantics preserved; proof markers removed; paths map to ECA repository root)

Platform logical domain: `capability-assessment`. Pin/bind maps proof path prefix `capability-assessment/` → this repository root (GAP-002 remains Platform-owned).

## Owned work types

- assessment methods
- assessment evidence
- capability findings
- comparative assessment
- assessment method changes
- assessment validation (publication and assessment outcomes)
- assessment dispositions for ECA-owned routes

## Prohibited work types

- Creating or amending EEF standards
- Modifying Runtime or owning Runtime behaviour
- Issuing EP Challenge or Adjudication outcomes
- Engineering governance (EEF remains enterprise governance authority)
- Treating ECA findings as automatically adopted EEF standards
- Directing Business Unit implementation or runtime behaviour
- Shared tooling ownership framed as ECA authority
- Treating repository hosting or Platform routing as semantic authority ownership

## Permitted paths

- ECA repository assessment and evidence surfaces (this repository)
- Published contracts under `methods/`, `contracts/`, `schemas/`, `validation/`, `evidence/contract-publication/`
- Existing ECA prose sources: `ECAM-001.md`, `PRINCIPLES.md`, `README.md`, `assessments/**`, Business Unit Evidence Register under `business-units/`

## Prohibited paths (as ECA authority)

- Logical domain gates (Platform binding): `framework/**`, `partnership/**`, `shared/**` decision/policy artefacts, `business-units/**` as authority
- External repositories: `enterprise-engineering-framework`, `engineering-partnership` (do not modify as ECA authority)
- Proof sandbox paths (`proof/**`) — not authoritative ECA evidence dependencies
- Production Runtime invocation from contract-publication work

## Context-loading rules

- Load this file when the route target domain is `capability-assessment` / `engineering-capability-assessment` or a declared cross-domain route lists capability-assessment.
- Do **not** load EEF or EP repositories as default context for ECA-only work.
- Do **not** treat Platform routing schemas as ECA-owned domain semantics.
- Do **not** require Richard to relay or reconcile repository facts between authorities.

## Methodology index entries

| Work type | Methodology |
| --- | --- |
| `capability_assessment` | `methods/assessment.yaml` |
| `assessment_method_change` | `methods/method-change.yaml` |
| `eca_finding_to_eef_standard` (cross-domain) | `methods/assessment.yaml` (+ EEF standard-adoption) |
| `business_unit_validation_request` (cross-domain) | `methods/assessment.yaml` (consumer participation; disposition_owner none at Platform index) |

Platform resolves routes through its authority index by **reference** to these paths (GAP-002 pin/bind remains Platform-owned).

## Validators

- `validation/validate-contracts.py` — fail-closed schema validation of published contracts (publication gate)
- Domain execution validators remain declared for Platform binding; hosted enforcement is out of scope for this publication

## Evidence location

- `evidence/contract-publication/` — publication evidence for this work
- Assessment evidence and BU evidence register remain in this repository (`assessments/`, `business-units/`) — not migrated from proof
- Business Unit evidence remains BU-owned; this repository references, does not duplicate as authoritative

## Release owner

- engineering-capability-assessment

## Escalation conditions

- Attempt to create or amend EEF standards from ECA paths alone
- Attempt to modify Runtime
- Attempt to issue Challenge/Adjudication outcomes
- Cross-domain standard-adoption work declared as ECA-only
- Ambiguous work type not present in the authority index
- Foreign authority attempting to approve ECA assessment outcomes
- Sponsor required as relay/orchestration layer between repositories

## Cross-domain handoff rules

- ECA finding → EEF standard requires capability-assessment **and** framework
- ECA must not self-approve EEF standard adoption
- ECA must not issue EP Challenge or Adjudication outcomes
- Handoffs must produce a cross-domain evidence record
- One domain must not approve another domain's authority decision
- Repository hosting does not imply authority ownership
- Findings are not enterprise standards by virtue of being recorded here

## Normative ownership (assessment)

| Responsibility | Owner |
| --- | --- |
| Assessment method (ECAM-001 and published methods) | Engineering Capability Assessment |
| Assessment validation and assessment outcomes | Engineering Capability Assessment |
| Capability findings / comparative assessment records | Engineering Capability Assessment |
| Enterprise engineering governance | Enterprise Engineering Framework |
| Runtime behaviour | Business Units / EEF Runtime (not ECA) |
| Challenge / Adjudication | Engineering Partnership |
| Platform authority index pin/bind | Platform |

## Source refs (human continuity — not parallel SoT)

- `ECAM-001.md`
- `PRINCIPLES.md`
- `README.md`
- `assessments/EA-001.md`
- `business-units/README.md`
- `contracts/registry.yaml`
