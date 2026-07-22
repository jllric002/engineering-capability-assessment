> **ARCHIVAL:** Authoritative maintenance has moved to
> [jllric002/enterprise-engineering](https://github.com/jllric002/enterprise-engineering).
> See [ARCHIVAL_NOTICE.md](ARCHIVAL_NOTICE.md).
# Enterprise Engineering Capability Assessment

## Purpose

This repository exists to assess engineering capabilities demonstrated independently across Business Units.

It is an evidence repository.

It is not an implementation repository.

It is not an Enterprise Engineering Framework.

It does not define enterprise standards.

## Authority

| Party | Authority |
| --- | --- |
| Business Units | Own implementation |
| Business Units | Own runtime behaviour |
| Business Units | Produce engineering evidence |
| This repository | Performs cross-Business Unit assessment |
| EEF | Remains the authority for enterprise engineering governance |

## Principles

- Evidence before recommendation.
- Repeated Business Unit evidence before Enterprise consideration.
- Assessment before governance.
- No capability becomes an enterprise recommendation from a single Business Unit.

See [PRINCIPLES.md](PRINCIPLES.md) for the full operating principles.

## Repository Scope

In scope:

- Capability catalogue
- Business Unit evidence references
- Enterprise assessments
- Adoption decisions
- Deferred candidates
- Explicit exclusions

Out of scope:

- Defining enterprise standards
- Implementing capabilities
- Owning or operating runtime systems
- Modifying Engineering Practices (EP)
- Modifying the Enterprise Engineering Framework (EEF)
- AI orchestration, automation, or runtime components
- Speculative architecture or framework growth without evidence

## Relationship to EP

Engineering Practices (EP) are not owned or modified by this repository.

Assessment may reference practices observed in Business Unit evidence. EP content, ownership, and change authority remain elsewhere.

## Relationship to EEF

The Enterprise Engineering Framework (EEF) remains the authority for enterprise engineering governance.

This repository may identify candidates that warrant future EEF consideration. It does not adopt, define, amend, or replace EEF content.

## Relationship to Business Units

Business Units own implementation and runtime behaviour. They produce engineering evidence.

This repository performs cross-Business Unit assessment. Evidence attributed to a Business Unit is not an enterprise standard by virtue of being recorded here.

No capability becomes an enterprise recommendation without sufficient independent Business Unit evidence.

## Repository Structure

```
business-units/          # Business Unit evidence references
capability-candidates/   # Capability catalogue entries
assessments/             # Enterprise assessments
decisions/
  adopted/               # Adoption decisions
  deferred/              # Deferred candidates
  rejected/              # Explicit exclusions
templates/               # Shared templates
```

## Current State

See [CURRENT_STATE.md](CURRENT_STATE.md).

