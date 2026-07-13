# Enterprise Engineering Capability Assessment

## Purpose

This repository collects evidence from multiple Business Units, assesses engineering capabilities demonstrated across those Business Units, and identifies candidates that may warrant future Enterprise Engineering Framework (EEF) consideration.

## Scope

In scope:

- Collection of Business Unit evidence
- Assessment of engineering capabilities demonstrated across Business Units
- Identification of capability candidates for potential future EEF consideration
- Recording of assessment outcomes and related decisions

Out of scope:

- Defining enterprise standards
- Modifying Engineering Practices (EP)
- Modifying the Enterprise Engineering Framework (EEF)
- Executing engineering work
- AI orchestration, automation, or runtime components

## Authority Boundaries

| Role | Authority |
| --- | --- |
| Business Units | Provide evidence of capabilities demonstrated in their context |
| This repository | Performs assessment based on submitted evidence |
| EEF | Remains the authority for enterprise governance |

No capability becomes an enterprise recommendation without sufficient independent Business Unit evidence.

## Repository Principles

1. **Evidence before recommendation** — Assessment conclusions require independent evidence from Business Units.
2. **Assessment, not governance** — This repository evaluates and catalogues; it does not establish enterprise rules.
3. **Separation of concerns** — EP, EEF, and Business Unit delivery remain outside this repository’s remit.
4. **Traceability** — Capability candidates, assessments, and decisions are recorded so rationale can be reviewed later.
5. **Non-execution** — This repository does not run engineering work, automation, or AI agents.

## Relationship with Other Concerns

### Engineering Practices (EP)

EP is not modified by this repository. Assessment may reference practices observed in Business Unit evidence, but EP content and ownership remain elsewhere.

### Enterprise Engineering Framework (EEF)

EEF remains the authority for enterprise governance. This repository may identify candidates that warrant future EEF consideration; it does not adopt, define, or amend EEF content.

### Business Units

Business Units provide evidence. This repository performs assessment. Evidence is attributed to the contributing Business Unit and is not treated as an enterprise standard by virtue of being stored here.

## Repository Structure

```
business-units/          # Evidence organised by Business Unit
capability-candidates/   # Capabilities identified for potential EEF consideration
assessments/             # Assessment records
decisions/               # Outcomes: adopted / deferred / rejected
templates/               # Shared templates for evidence and assessment
```

## Current State

See [CURRENT_STATE.md](CURRENT_STATE.md).
