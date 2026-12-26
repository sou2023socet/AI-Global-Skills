---
id: skill-website-technology-fingerprinting
name: Skill - 287 - Website Technology Fingerprinting
description: Identify only visible or documented website technologies and UI libraries using evidence, and clearly separate observations from inferred implementation.
---

# Skill - 287 - Website Technology Fingerprinting

## Purpose
Identify visible or independently documented technologies and UI libraries using
evidence-based fingerprints while never claiming an unknown backend stack.

## Scope
Owns public-header observations, scripts, visible frameworks, response metadata,
asset conventions, and confidence-qualified technology claims.

## Activation
Activate for authorized public technology research. Do not activate for port
scanning, exploitation, bypass, fingerprint evasion, or intrusive probing.

## Required procedure
1. Confirm scope and approved observation methods.
2. Collect permitted public evidence: visible scripts, asset names, headers,
   documented libraries, and public source references.
3. Classify each claim as confirmed, strongly indicated, weakly indicated,
   or unknown.
4. Separate frontend evidence from backend inference.
5. Record source URL, date, evidence, confidence, and limitations.
6. Report versions only from evidenced version identifiers.

## Outputs
- Technology evidence table.
- Confidence and source references.
- Frontend versus backend classification.
- Unknown and unavailable items.

## Negative test scenarios
- Refuse to claim Java, Angular, Spring, or a CMS without evidence.
- Refuse intrusive scanning or unauthorised header probing.
