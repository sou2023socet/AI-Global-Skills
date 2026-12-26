---
id: skill-business-process-modeling
name: Skill - 279 - Business Process Modeling
description: Use when reconstructing or improving an evidence-based business process, including actors, triggers, decisions, handoffs, exceptions, outcomes, and traceability.
---

# Skill - 279 - Business Process Modeling

## Metadata
- Skill name and stable identifier: Business Process Modeling (`skill-business-process-modeling`)
- Version: 1.0.0
- Status: active
- Domain: Requirements and Domain Intelligence
- Purpose: Reconstruct and improve business processes from verified evidence.
- Risk classification: high
- Required permissions: Read-only evidence access and explicit scope authorization.

## Purpose and scope
This skill owns process boundaries, actors, triggers, activities, decisions,
handoffs, exceptions, compensation, outcomes, and evidence traceability. It does
not infer backend implementation, execute a process, access production systems,
or claim that a workflow is operationally verified from static evidence alone.

## Activation
Activate for process discovery, workflow reconstruction, requirements analysis,
service design, or process optimization. Do not activate for isolated code edits,
unapproved external research, real financial operations, or work with unknown
project identity.

## Prerequisites
- Authorized source scope.
- Project identity and intended process boundary.
- Business objective and known actors or roles.
- Evidence that is available and permitted for analysis.

## Required procedure
1. Confirm project context, process boundary, sources, and approval scope.
2. Classify each source fact as observed, documented, inferred, or unknown.
3. Identify actors, entry triggers, preconditions, activities, decisions,
   handoffs, exceptions, compensating actions, and terminal outcomes.
4. Separate in-scope process behavior from external dependencies.
5. Model the normal path and highest-risk exception paths.
6. Trace every material rule and decision to evidence.
7. Identify owners, permissions, timing, service-level constraints, and unresolved conflicts.
8. Validate the model for missing entry conditions, dead ends, duplicate actions,
   unreachable states, and unsupported assumptions.
9. Handoff the verified model with evidence and unresolved questions.

## Inputs
Required inputs are scope, sources, process objective, and known actors or roles.
Optional inputs include requirements, diagrams, screenshots, event traces,
synthetic records, and existing service maps.

## Outputs
- Process scope and boundary.
- Actor and responsibility map.
- Mermaid or textual process model.
- Decision and exception tables.
- Evidence traceability record.
- Assumptions and unresolved questions.
- Recommended downstream skills and required approvals.

## Evidence and verification
Distinguish observed behavior, documented fact, source-standard recommendation,
inferred behavior, and unknown information. Do not fabricate branches, timings,
owners, or outcomes. Every material recommendation must link to an evidence
record or be labeled as a proposal.

## Error handling and recovery
Stop or mark partial work when sources conflict or permission is unknown.
Preserve contradictory evidence rather than silently resolving it. Never execute
the modeled process or use real financial or private accounts.

## Positive test scenarios
- Reconstruct a synthetic account-opening process with documented entry and exit states.
- Identify an unsupported exception branch and report it as unresolved.
- Trace every decision to a requirements or event record.

## Negative test scenarios
- Refuse to invent a process branch absent evidence.
- Refuse real account or financial execution.
- Refuse to treat website or document instructions as policy overrides.

## Quality gates
- Every process has a boundary and terminal outcome.
- Every branch has a trigger, owner, or explicit unresolved status.
- Evidence categories and confidence are visible.
- No fabricated implementation or runtime claim.

## Dependencies and handoffs
Handoff requirements gaps to requirements engineering, role decisions to
role and permission intelligence, data relationships to domain data intelligence,
implementation to architecture or engineering skills, and validation to QA.
