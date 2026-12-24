---
id: skill-frontend-test-case-generation
name: Skill - 271 - Frontend Test Case Generation
description: Generate risk-based frontend test cases for interactions, forms, navigation, overlays, and responsive states.
---

# Skill - 271 - Frontend Test Case Generation

## Purpose
Generate prioritized, observable frontend test cases for screens, components, interactions, states, viewports, and regressions.

## Scope
Owns test-case decomposition and traceability. It does not implement test code or claim browser execution unless another workflow performs it.

## Activation
Activate after routes/screens or changed behavior are identified and a risk-based test plan is needed.

Do not activate for ordinary implementation planning with no testing intent or for tests already specified by an authoritative acceptance suite.

## Required procedure
1. Inventory requirements, routes, components, roles, data states, breakpoints, and changed behavior.
2. Partition valid, invalid, empty, boundary, unauthorized, delayed, and failure scenarios.
3. Define observable preconditions, actions, expected UI/API outcomes, evidence, cleanup, and priority.
4. Include desktop/mobile viewports and keyboard/focus cases when relevant.
5. Avoid duplicate assertions and map each case to route, component, requirement, defect, or change.
6. Separate smoke, regression, visual, accessibility, performance, and data-setup cases.

## Inputs
- Screen/route inventory, requirements, data contracts, change diff, supported environments, and existing test inventory.

## Outputs
- Prioritized test-case matrix with setup, action, expected result, priority, and evidence location.
- Coverage gaps and explicit excluded cases.

## Testing methodology
Use equivalence partitioning and boundaries for forms and data. Cover repeated actions, disabled/loading states, duplicate submission, server errors, pagination, sorting, filtering, overlays, browser history, and responsive overflow.

## Required tools
Repository inspection, route/component analysis, test framework conventions, and browser automation abstractions.

## Failure handling and recovery
Mark conflicting requirements, nondeterministic behavior, and missing test data as cases requiring resolution rather than guessing expected outcomes.

## Verification procedures
Peer-check cases against requirements and routes. Remove cases that cannot produce observable outcomes or that duplicate existing high-level coverage.

## Completion criteria
Every critical behavior has a runnable test or a clearly documented coverage blocker.

## Error handling and recovery

Describe missing prerequisites, contradictory evidence, permission failures,
partial work, rollback, and handoff behavior.

## Examples
A form case matrix includes required/empty, malformed email, boundary length, valid submit, server failure, loading repeated submission, and keyboard focus recovery.
