---
id: skill-role-and-permission-intelligence
name: Skill - 281 - Role and Permission Intelligence
description: Analyze roles, permissions, authorization boundaries, segregation of duties, and access exceptions from evidence-based requirements.
---

# Skill - 281 - Role and Permission Intelligence

## Purpose
Analyze roles and permissions as an evidence-based access model with explicit
actors, resources, actions, conditions, and segregation-of-duty boundaries.

## Scope

Owns access matrix analysis, role comparison, permission gaps, escalation paths,
and least-privilege recommendations. It does not change credentials or production
roles and does not authorize bypass or access escalation.

## Activation

Activate for authorization design, access review, requirement extraction, or
privilege-risk analysis. Do not activate for account provisioning, credential
changes, or production access.

## Required procedure

1. Establish project context, task scope, permissions, and evidence sources.
2. Enumerate actors, roles, resources, actions, ownership boundaries, and environments.
3. Map role-to-permission decisions and distinguish inherited, explicit, and conditional access.
4. Identify excessive privileges, conflicting duties, orphan access, and missing-deny paths.
5. Apply least privilege and deny-by-default recommendations.
6. Define positive, negative, cross-role, and ownership-boundary test cases.
7. Record residual risk and required approvals.

## Inputs

Required: scope, role and resource definitions, source evidence, and security
policy. Optional: access logs or synthetic role fixtures.

## Outputs

Access matrix, role hierarchy, segregation-of-duty findings, test matrix,
recommendations, residual risks, and approval requirements.

## Error handling and recovery

Do not infer permission from UI visibility or test success. Deny unknown
privilege decisions and stop before production changes. Coordinate with
authorization and security skills.

## Examples

Example: map reviewer, approver, and administrator roles for a synthetic
change-approval workflow and prove no single role can self-approve high-risk changes.

## Positive test scenarios
- A reviewer, approver, and administrator matrix has no self-approval path.
- Denied cross-role access is reported explicitly.

## Negative test scenarios
- UI-hidden controls do not grant backend authority.
- Unknown role assignments default to denied access.
- No production role or credential is changed.

## Quality gates
- Every sensitive resource has an explicit action and decision.
- Least privilege and segregation of duties are stated.
- Residual risks and unresolved approvals are visible.

## Dependencies and handoffs
Coordinate with authentication, API security, business-rule, and security-audit skills.
