# ECAM-001 — Engineering Capability Assessment Method

| Field | Value |
| --- | --- |
| **Identifier** | ECAM-001 |
| **Version** | 1.0.0 |
| **Status** | Active |
| **Effective** | 2026-07-13 |
| **Type** | Assessment method |
| **Not** | An assessment · a capability catalogue · EP · EEF · an adoption recommendation |

This document defines how cross-Business Unit engineering capability assessments are performed in this repository.

It does not perform an assessment.

It does not define capabilities.

It does not modify Engineering Practices (EP).

It does not modify the Enterprise Engineering Framework (EEF).

It does not recommend enterprise adoption.

---

## 1. Purpose

Engineering Capability Assessment evaluates evidence produced independently by Business Units.

Assessments classify observations.

Assessments do not create governance.

Engineering Capability Assessment determines assessment outcomes only. Governance decisions remain outside this repository.

Assessments:

- Examine Business Unit evidence references
- Classify observations against the assessment scope
- Record what is supported, repeated, varied, or unsupported

Assessments do not:

- Create governance
- Define enterprise standards
- Amend EP or EEF
- Direct Business Unit implementation or runtime behaviour
- Produce enterprise recommendations during the assessment itself

Assessment is distinct from governance. EEF remains the authority for enterprise engineering governance.

---

## 2. Inputs

Required inputs for an assessment:

| Input | Description |
| --- | --- |
| **Business Unit evidence references** | Pointers to authoritative Business Unit evidence (register entries and BU-owned locations). Evidence is referenced, not duplicated. |
| **Assessment scope** | What observations or behaviours are in scope for this assessment, and what is explicitly out of scope. |
| **Authority boundaries** | Who owns evidence, who performs assessment, and what the assessment is not authorised to change (including EP and EEF). |
| **Constraints** | Limits on comparison, recommendation, classification depth, and stop conditions. |

Optional inputs may include prior assessment identifiers, deferred questions, or explicit exclusions already recorded in this repository.

### Evidence handling

- Do not require duplicated evidence in this repository.
- Use the Business Unit Evidence Register and BU-owned sources as authoritative.
- If evidence is missing or insufficient, record that fact; do not invent content.

---

## 3. Assessment process

Standard sequence:

```text
Collect evidence
        ↓
Identify common observations
        ↓
Identify Business Unit differences
        ↓
Determine repeated behaviour
        ↓
Determine unsupported observations
        ↓
Record evidence only
        ↓
Stop
```

| Step | Action |
| --- | --- |
| **Collect evidence** | Gather referenced Business Unit evidence within the assessment scope and authority boundaries. |
| **Identify common observations** | Note observations that appear across more than one Business Unit's independent evidence. |
| **Identify Business Unit differences** | Note where Business Units diverge in behaviour, practice, or outcome. |
| **Determine repeated behaviour** | Distinguish one-off observations from behaviour repeated independently across Business Units. |
| **Determine unsupported observations** | Mark claims, inferences, or patterns that lack sufficient independent evidence. |
| **Record evidence only** | Write the standard assessment outputs (Section 4). Do not create recommendations during assessment. |
| **Stop** | End when outputs are recorded. Do not proceed into governance, catalogue growth, or adoption advice as part of this method. |

### Process constraints

- Do not create recommendations during assessment.
- Do not modify EP or EEF.
- Do not treat a single Business Unit's evidence as enterprise behaviour.
- Do not expand scope mid-assessment without recording a constrained scope change.

---

## 4. Output

Every assessment produces a structured record with these sections only:

### Observed Evidence

Facts drawn from Business Unit evidence references. Cite sources. Do not paraphrase into unsupported claims.

### Common Behaviour

Behaviours or observations supported by independent evidence from more than one Business Unit, within scope.

### Business Unit Variations

Material differences between Business Units. Record variation; do not resolve it into a preferred enterprise pattern during assessment.

### Unsupported Conclusions

Statements that were considered but are not supported by sufficient independent evidence. Include single-BU-only observations that must not be treated as enterprise behaviour.

### Questions Requiring More Evidence

Open questions that cannot be closed from the current evidence set.

### Explicit exclusions from assessment output

Assessment output must not include:

- Enterprise recommendations
- EEF change proposals
- EP amendments
- Capability adoption decisions
- Speculative architecture or framework growth

No enterprise recommendations.

Adoption, deferral, and rejection are separate decision activities outside this method's assessment record.

---

## 5. Decision rules

| Rule | Statement |
| --- | --- |
| **Single Business Unit** | One Business Unit cannot establish enterprise behaviour. |
| **Two or more Business Units** | Two or more independent Business Units permit comparative assessment. |
| **Comparison is not adoption** | Comparative assessment does not imply enterprise adoption. |
| **Enterprise recommendation** | Enterprise recommendation requires sufficient repeated independent evidence. Recommendation is not produced by this assessment method. |
| **Assessment vs governance** | Assessment is distinct from governance. Assessment determines assessment outcomes only; governance decisions remain outside this repository. EEF remains the authority for enterprise engineering governance. |

### Sufficiency (assessment posture)

- Prefer under-claiming over over-claiming.
- Prefer "unsupported" or "needs more evidence" over enterprise language.
- Repeated independent Business Unit evidence is a prerequisite for any later enterprise consideration - not a trigger to recommend inside the assessment.

---

## 6. Stop

ECAM-001 defines the method only.

This document does not:

- Perform the first (or any) assessment
- Classify capabilities into a catalogue
- Recommend EEF changes
- Recommend EP changes
- Authorise enterprise adoption

Assessment remains a future activity authorised separately against this method.
