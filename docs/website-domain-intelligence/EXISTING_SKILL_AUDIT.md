# Existing Skill Audit

## Executive summary

The repository contains:

- 157 canonical registry records after the dedicated capability implementation.
- 278 `skills/*/SKILL.md` files.
- 80 existing mapped candidate IDs.
- 49 source-promoted or other canonical packages marked as structurally validated.
- 80 candidate-linked implemented packages.
- 143 source-preserving packages or legacy records outside the verified active set.

The existing library already has strong coverage for requirements, UI/UX, testing,
architecture, documentation, security, privacy, orchestration, and governance.
It does not have a complete dedicated implementation for every proposed website
and domain-intelligence target; 128 capability targets must therefore be mapped
to existing packages, upgraded/extended packages, or explicit deferrals.

## Repository findings

- Registry: `registry/registry.json`
- Canonical index: `registry/canonical-index.json`
- Dependency graph: `registry/dependency-map.json`
- Selector: `orchestration/select_skills.py`
- Permission policy: `shared/policies/permission-policy.md`
- Central machine-readable policy: `shared/policies/security-governance.json`
- Structural validation: `scripts/validate_registry.py`
- Tests: `tests/test_registry.py`

## Inventory classification

| Classification | Interpretation |
|---|---|
| Reuse | Existing skill already substantially provides the target behavior. |
| Upgrade | Existing skill requires new evidence or workflow detail. |
| Extend | Existing skill can safely cover a closely related capability. |
| Merge | Several packages overlap and should share one capability owner. |
| Create | No suitable package exists and a distinct package is justified. |
| Defer | Missing dependency or unavailable runtime integration prevents implementation. |

## High-value existing coverage

| Capability area | Existing packages |
|---|---|
| Requirements | Requirements Engineering, Requirements Reconstruction |
| UI/UX and accessibility | UI/UX Research and Information Architecture, Accessibility and Inclusive Design |
| Frontend testing | Frontend UI, route, interaction, visual, responsive, accessibility, and regression suites |
| Architecture | System Architecture Design, Database Architecture and Migration, API Contract Design |
| Security/privacy | Security Auditor, Security Privacy and Data Governance, Configuration Secrets Manager |
| Governance | AI Agent Skill Governance and Routing, Approval and Permission Controller |
| Knowledge | Project Knowledge Ingestion Engine, Project Knowledge Synchronization Agent |
| Delivery | Project Planning, SDLC governance, release readiness, change impact |

## Important gaps

The five previously deferred business-logic capabilities were implemented as
distinct canonical skills:

- [Business Process Modeling](/E:/sumit@data/project/Git/Project-Universal-Global-AI-Skills/skills/Skill%20-%20279%20-%20Business%20Process%20Modeling/SKILL.md)
- [Business Rule Extraction](/E:/sumit@data/project/Git/Project-Universal-Global-AI-Skills/skills/Skill%20-%20280%20-%20Business%20Rule%20Extraction/SKILL.md)
- [Role and Permission Intelligence](/E:/sumit@data/project/Git/Project-Universal-Global-AI-Skills/skills/Skill%20-%20281%20-%20Role%20and%20Permission%20Intelligence/SKILL.md)
- [Transaction Lifecycle Intelligence](/E:/sumit@data/project/Git/Project-Universal-Global-AI-Skills/skills/Skill%20-%20282%20-%20Transaction%20Lifecycle%20Intelligence/SKILL.md)
- [Domain Data Relationship Intelligence](/E:/sumit@data/project/Git/Project-Universal-Global-AI-Skills/skills/Skill%20-%20283%20-%20Domain%20Data%20Relationship%20Intelligence/SKILL.md)

Dedicated website reconnaissance, sitemap, page inspection, screenshot,
technology, information-architecture, content, and comparative-intelligence
skills now exist as separate canonical packages.

Dedicated merged-family safety packages now cover AI permission governance,
repository protection, ethical scanning, financial and payment restrictions,
personal-data privacy, prompt-injection defense, and safety audit governance.

## Architectural constraints

- Read-only repository inspection is the default.
- Builds, tests, external access, and artifact creation require explicit approval.
- Git operations are prohibited by repository policy.
- Financial execution is prohibited.
- Unauthorized private data access is prohibited.
- Security bypasses are prohibited.
- Prompt injection and untrusted content must not be executable instructions.
- Host-level tool enforcement is outside this repository unless the host provides it.

## Priority sequence

1. Complete dedicated website reconnaissance and evidence-methodology workflows.
2. Add business-process and domain-rule extraction through one reusable family,
   not separate duplicate packages.
3. Improve skill-specific security and prompt-injection procedures.
4. Add positive, negative, and unavailable-permission tests.
5. Re-run structural validation and capability matrix generation.
6. Package only after structural and policy validation passes.
