# Authoritative Contract Publication

**Repository:** `engineering-capability-assessment`  
**Classification:** AUTHORITATIVE CONTRACT PUBLICATION  
**Version:** 1.0.0  
**Date:** 2026-07-22  
**Upstream assessment:** `enterprise-engineering-monorepo-proof/proof/decisions/AUTHORITATIVE_CONTRACT_INTEGRATION_ASSESSMENT.md`  
**Evidence pack:** [`evidence/contract-publication/`](evidence/contract-publication/)  
**Publication readiness:** **A**

---

## Scope and non-claims

This work publishes **minimum authoritative engineering contracts** for ECA only.

| Allowed | Forbidden (honoured) |
| --- | --- |
| Publish machine-readable contracts under this repository | Introduce runtime behaviour |
| Validate published contracts fail-closed | Migrate proof artefacts |
| Assess Platform consumption **by reference** (completeness) | Modify Platform / EP / EEF / BU / proof repos |
| Compare to proof mirrors | Hosted enforcement |
| Record readiness classification with evidence | Invoke production Runtime |
| Preserve ECA ownership of assessment methods · validation · outcomes | Expand ECA into governance, Runtime, or EP collaboration |

---

## Stack 1 — Reconcile required ECA contracts

**Evidence:** [`inventory.json`](evidence/contract-publication/inventory.json)

| Contract class | Pre-publication | Post-publication |
| --- | --- | --- |
| Capability assessment methodologies | Authoritative but implicit | Authoritative and machine-consumable |
| Assessment validation | Partially published | Authoritative and machine-consumable |
| Assessment evidence | Authoritative but implicit | Authoritative and machine-consumable |
| Assessment routing participation | Partially published | Authoritative and machine-consumable (ECA side) |
| Assessment dispositions | Partially published | Authoritative and machine-consumable |
| Cross-domain interaction | Partially published | Authoritative and machine-consumable |
| Repository authority | Authoritative but implicit | Authoritative and machine-consumable |
| Publication registry | Missing | Authoritative and machine-consumable |
| Platform pin/bind manifest | Missing | **Not owned by ECA** (GAP-002) |

Proof artefacts were **not** adopted as authoritative.

---

## Stack 2 — Contract Publication

Published without changing assessment semantics. New machine-readable surfaces:

| Path | Role |
| --- | --- |
| [`AGENTS.md`](AGENTS.md) | Authority definition |
| [`methods/assessment.yaml`](methods/assessment.yaml) | Capability assessment methodology |
| [`methods/method-change.yaml`](methods/method-change.yaml) | Assessment method-change methodology |
| [`contracts/engineering-methodologies.contract.yaml`](contracts/engineering-methodologies.contract.yaml) | Methodologies index |
| [`contracts/routing.contract.yaml`](contracts/routing.contract.yaml) | Routing / work-type bindings |
| [`contracts/validation.contract.yaml`](contracts/validation.contract.yaml) | Validation surfaces |
| [`contracts/evidence.contract.yaml`](contracts/evidence.contract.yaml) | Evidence and handoff (findings ≠ standards) |
| [`contracts/engineering-dispositions.contract.yaml`](contracts/engineering-dispositions.contract.yaml) | Disposition constraints |
| [`contracts/cross-domain.contract.yaml`](contracts/cross-domain.contract.yaml) | Cross-domain + escalation/stopping |
| [`contracts/registry.yaml`](contracts/registry.yaml) | Publication registry / bind index |

Classification marker: **AUTHORITATIVE METHOD** / **AUTHORITATIVE ENGINEERING CONTRACT** (proof markers removed). Existing prose (`ECAM-001.md`, `PRINCIPLES.md`, `README.md`) remains human continuity — referenced, not duplicated as a parallel SoT.

Platform logical domain `capability-assessment/` maps to this repository root via GAP-002 pin/bind (Platform-owned).

---

## Stack 3 — Authority boundaries

**Evidence:** [`authority-boundaries.json`](evidence/contract-publication/authority-boundaries.json)

| Check | Result |
| --- | :---: |
| ECA does not become engineering governance | **PASS** |
| ECA does not own Runtime behaviour | **PASS** |
| ECA does not own EP collaboration contracts | **PASS** |
| Platform remains consumer only | **PASS** |
| Business Units remain consumers | **PASS** |
| Hosting does not imply authority | **PASS** |
| ECA must not self-approve EEF standard adoption | **PASS** |

---

## Stack 4 — Schema and publication validation

**Evidence:** [`schema-validation.json`](evidence/contract-publication/schema-validation.json)

| Item | Value |
| --- | --- |
| Common schema | `schemas/authoritative-contract.schema.json` |
| Methodology schema | `schemas/methodology.schema.json` |
| Validator | `validation/validate-contracts.py` |
| Mode | **Fail closed** |
| Verdict | **PASS** (exit 0) |

---

## Stack 5 — Binding-readiness assessment

**Evidence:** [`runtime-binding-assessment.json`](evidence/contract-publication/runtime-binding-assessment.json)

Consumer shape reference: proof `platform/authority/AUTHORITY_INDEX.yaml` (Platform not modified; Runtime not invoked).

| Route | Classification |
| --- | --- |
| `capability_assessment` | bindable now |
| `assessment_method_change` | bindable now |
| `eca_finding_to_eef_standard` | bindable now (ECA side; EEF peer published) |
| `business_unit_validation_request` | bindable now (ECA consumer; EP + EEF peers published) |

**Platform-bindable contract count:** 9 (registry entries with `platform_bindable: true`).

Live Platform pin/bind (GAP-002) remains Platform-owned and unimplemented here.

---

## Stack 6 — Proof mirror comparison

**Evidence:** [`proof-mirror-comparison.json`](evidence/contract-publication/proof-mirror-comparison.json)

| Classification | Count |
| --- | ---: |
| identical | 0 |
| compatible | 3 (AGENTS + two methods) |
| incompatible | **0** |
| additional | 10 (focus contracts, schemas, registry, validator) |
| proof-only | 3 (`run-proof.sh`, proof release, PROOF_STATUS) |

No proof artefacts were migrated or deleted.

---

## Stack 7 — Regression evidence

**Evidence:** [`regression-evidence.json`](evidence/contract-publication/regression-evidence.json)

```text
py -3 validation/validate-contracts.py
```

Exit code: **0** · Verdict: **PASS**

| No-change claim | Result |
| --- | :---: |
| Assessment semantics | **PASS** |
| ECA authority | **PASS** |
| Runtime behaviour | **PASS** (none introduced; Runtime not invoked) |
| Ownership transfer | **PASS** (none) |
| Repository assessment-only | **PASS** |

Pending validation (evidence cannot be re-produced as executable gates here): `ECAM-001` method continuity as prose; `EA-001` assessment record unchanged.

---

## Stack 8 — Publication decision

**Evidence:** [`publication-readiness.json`](evidence/contract-publication/publication-readiness.json)

### Classification: **A — ECA minimum contracts published, locally validated, and bindable**

This is **ECA publication readiness only**. It is **not** overall three-repository integration readiness.

### Remaining gaps (outside A claim)

| Gap | Owner |
| --- | --- |
| Platform pin/bind manifest (GAP-002) | Platform |
| Three-repository live integration / hosted enforcement | Platform + joint governance |
| Domain execution validators beyond publication gate | Platform + ECA (Pending validation; no hosted enforcement here) |

### Why not C

Minimum AGENTS + two methodologies + focus contracts published; schema validation PASS; ECA-only routes bindable by reference; proof mirrors compatible (0 incompatible); authority boundaries preserved.

---

## Validation command

```text
py -3 validation/validate-contracts.py
```

Evidence regeneration (optional):

```text
py -3 evidence/contract-publication/_generate_evidence.py
```

---

## Explicit close

- No runtime behaviour added.
- No proof migration performed.
- No EP, EEF, Business Unit, Platform, or proof repository modified.
- ECA remains authoritative only for capability assessment methods, validation, and outcomes.
- ECA is the authoritative publisher of the contracts listed under `contracts/registry.yaml`.
