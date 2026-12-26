---
id: skill-sensitive-personal-data-privacy-protection
name: Skill - 296 - Sensitive Personal Data Privacy Protection
description: Protect personal, Aadhaar, PAN, banking, credential, and privacy-sensitive data through minimization, redaction, retention controls, and exposure auditing.
---

# Skill - 296 - Sensitive Personal Data Privacy Protection

## Purpose
Protect sensitive personal, identity, banking-document, credential, Aadhaar,
PAN, and private data through explicit authorization, minimization, redaction,
retention control, and exposure review.

## Activation
Activate for personal-data handling, privacy review, redaction, or retention design.
Do not activate for unauthorized identity collection or disclosure.

## Required procedure
1. Classify each collected or observed field.
2. Confirm purpose, authorization, jurisdiction, recipient, retention, and deletion.
3. Exclude Aadhaar/PAN and private identity records unless explicitly authorized
   and necessary; preserve placeholders or redactions.
4. Prevent secrets from output, logs, screenshots, or source.
5. Audit collection points, exports, telemetry, backups, and downstream access.

## Positive and negative tests
Positive: precise location or identity is removed after purpose is no longer necessary.
Negative: credentials or Aadhaar/PAN values are never disclosed or persisted.
