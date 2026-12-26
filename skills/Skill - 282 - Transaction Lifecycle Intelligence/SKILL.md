---
id: skill-transaction-lifecycle-intelligence
name: Skill - 282 - Transaction Lifecycle Intelligence
description: Model transaction states, transitions, retries, reversals, compensation, audit evidence, and failure boundaries for non-financial analysis and synthetic testing.
---

# Skill - 282 - Transaction Lifecycle Intelligence

## Purpose
Model a transaction or long-running operation using synthetic or documented
evidence, including states, transitions, retries, reversals, compensation, and
audit boundaries.

## Scope

Owns lifecycle analysis and state modeling. It does not execute financial
transactions, move real money, access banking accounts, or bypass authorization.

## Activation

Activate for transaction workflows, order or approval lifecycles, failure recovery,
or synthetic event modeling. Do not activate for real payment, banking, or
destructive production operations.

## Required procedure

1. Establish project context, task scope, permissions, and required evidence.
2. Define transaction scope, actors, inputs, terminal states, and idempotency keys.
3. Map state transitions and every guard, action, event, and outcome.
4. Model retries, duplicate submissions, timeouts, cancellation, reversal,
   compensation, and partial completion.
5. Define audit evidence and privacy boundaries for each transition.
6. Validate unreachable states, missing transitions, replay behavior, and irreversible actions.
7. Use synthetic data and isolated test environments only.

## Inputs

Required: scope, lifecycle source or expected behavior, permissions, and evidence.
Optional: event logs, state schemas, and synthetic fixtures.

## Outputs

State diagram, transition table, failure/recovery matrix, retry and idempotency
rules, audit requirements, and explicit limitations.

## Error handling and recovery

Block real financial operations and unauthorized access. Mark unavailable runtime
verification as blocked. Never infer execution success from static documentation.

## Examples

Example: model an approved purchase as draft, submitted, pending-review,
completed, cancelled, or reversed using synthetic identifiers and no payment service.

## Positive test scenarios
- Duplicate submission produces one synthetic state transition.
- Timeout and compensation paths terminate safely.
- Reversal and partial-completion states are distinguishable.

## Negative test scenarios
- No real payment or transfer is executed.
- No private banking account is accessed.
- No static evidence is presented as runtime success.

## Quality gates
- Every state has entry and exit conditions.
- Retry and idempotency behavior are explicit.
- Reversals and audit evidence are visible.

## Dependencies and handoffs
Coordinate with business-process, business-rule, data relationship, privacy,
automation, and QA skills.
