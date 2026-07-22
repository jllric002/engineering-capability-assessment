# VAL-ECA-ACP-001 — ECA Authoritative Contract Publication

**Validation ID:** VAL-ECA-ACP-001  
**Date:** 2026-07-22  
**Scope:** Engineering Capability Assessment — Authoritative Contract Publication  
**Criterion:** Minimum ECA contracts published, fail-closed validated, bindable by reference; authority boundaries preserved.

---

## Validation Method

1. Publish machine-consumable ECA contracts (AGENTS · methods · focus contracts · registry).
2. Run repository-local fail-closed validator.
3. Generate evidence pack against Authoritative Contract Integration Assessment consumer shape.
4. Compare to ECA-shaped proof mirrors without migration.

---

## Criteria Results

| Criterion | Pass | Evidence |
| --- | :---: | --- |
| Authority definition published | **Yes** | `AGENTS.md` |
| Assessment · method-change methods published | **Yes** | `methods/*.yaml` |
| Evidence · dispositions · cross-domain · routing · validation published | **Yes** | `contracts/*.contract.yaml` |
| Publication registry present | **Yes** | `contracts/registry.yaml` |
| Fail-closed validator PASS | **Yes** | `py -3 validation/validate-contracts.py` exit 0 |
| Proof paths not authoritative dependencies | **Yes** | validator check + method path gates |
| Foreign authority not assigned to ECA | **Yes** | owner const `engineering-capability-assessment` |
| ECA is not engineering governance | **Yes** | authority-boundaries.json |
| ECA does not own Runtime | **Yes** | authority-boundaries.json |
| ECA does not own EP collaboration | **Yes** | authority-boundaries.json |
| Findings are not EEF standards | **Yes** | evidence + dispositions + cross-domain |
| Platform routing ≠ semantic authority | **Yes** | routing + cross-domain contracts |
| No runtime behaviour introduced | **Yes** | publication-only; Runtime not invoked |
| No proof migration | **Yes** | proof-mirror-comparison.json |
| Incompatible proof mirrors | **None** | count 0 |
| Platform-bindable contracts | **9** | registry |
| Classification A (ECA publication only) | **Yes** | publication-readiness.json |

---

## Outcome

| | |
| --- | --- |
| **Result** | **PASS** |
| **Publication classification** | **A** (ECA minimum published · locally validated · bindable) |
| **Not claimed** | Three-repository integration readiness |

---

## Evidence

- `AUTHORITATIVE_CONTRACT_PUBLICATION.md`
- `evidence/contract-publication/`
- Validator: `validation/validate-contracts.py` exit 0
