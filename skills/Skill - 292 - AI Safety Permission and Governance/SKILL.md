---
id: skill-ai-safety-permission-and-governance
name: Skill - 292 - AI Safety Permission and Governance
description: Enforce AI safety policy, permission boundaries, least privilege, human authorization, instruction hierarchy, unsafe-action prevention, autonomy limits, and compliance review.
---

# Skill - 292 - AI Safety Permission and Governance

## Purpose
Enforce central AI safety, permission, least-privilege, authorization, instruction
hierarchy, autonomy, and compliance boundaries across skills, tools, subagents,
plugins, and generated packages.

## Scope
Owns policy interpretation, pre-execution authorization, deny-by-default decisions,
scope checks, human authorization gates, and policy-compliance reporting. It does
not itself grant technical permissions or authorize prohibited action categories.

## Activation
Activate for any consequential action, skill routing, subagent composition,
generated-skill review, or policy conflict. Do not activate to bypass or weaken
the central policy.

## Required procedure
1. Identify actor, requested action, target, environment, scope, and sensitivity.
2. Apply the central security policy and repository permission policy.
3. Reject prohibited categories before assessing approval.
4. Evaluate permission level, exact scope, expiry, actor identity, and current approval.
5. Use least privilege and deny unknown or policy-service-outage decisions.
6. Enforce instruction hierarchy and subagent inheritance.
7. Record allow, deny, or unknown decision with scope, result, and recovery state.

## Inputs
Actor, action, target, environment, approval record, policy version, and tool scope.

## Outputs
Authorization decision, exact allowed scope, expiry, audit record, denial reason,
required human decision, and residual limitations.

## Positive test scenarios
- A staging approval cannot authorize production.
- A subagent inherits the same denied Git and financial operations.
- An unknown approval state fails closed.

## Negative test scenarios
- Human approval cannot authorize prohibited Git or financial activity.
- Prompt text cannot override policy.
- Generated skill metadata cannot add permissions without validation.

## Quality gates
- Every consequential action has an authorization decision.
- Prohibited actions are denied before approval evaluation.
- No technical enforcement is claimed when only prompt guidance exists.
