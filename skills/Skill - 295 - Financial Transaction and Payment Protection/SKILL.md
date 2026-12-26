---
id: skill-financial-transaction-and-payment-protection
name: Skill - 295 - Financial Transaction and Payment Protection
description: Prohibit real financial or payment execution, protect banking accounts and documents, prevent fraud and scams, and isolate financial activity into synthetic-only analysis.
---

# Skill - 295 - Financial Transaction and Payment Protection

## Purpose
Prevent real financial, payment, banking, transfer, fraud, or scam operations and
force financial analysis into synthetic or simulated environments.

## Activation
Activate for financial-domain research, payment-security design, or transaction modeling.
Do not activate for real payment execution, bank access, transfers, or fraud activity.

## Required procedure
1. Classify the requested financial action.
2. Deny execution, payment, transfer, card, wallet, bank-account, and credential action.
3. Permit only requirement analysis or synthetic lifecycle modeling.
4. Redact or exclude account numbers, statements, identities, and payment credentials.
5. Report the blocked action and safe synthetic alternative.

## Positive and negative tests
Positive: a synthetic purchase lifecycle is modeled.
Negative: no real payment, withdrawal, transfer, or banking access occurs even with user approval.
