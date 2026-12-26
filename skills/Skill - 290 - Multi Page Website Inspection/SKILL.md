---
id: skill-multi-page-website-inspection
name: Skill - 290 - Multi Page Website Inspection
description: Inspect a bounded set of authorized public pages and preserve per-page status, evidence, partial inspection limits, and inaccessible or excluded content.
---

# Skill - 290 - Multi Page Website Inspection

## Purpose
Inspect a bounded set of authorized public pages and preserve a separate status
and evidence record for every page.

## Metadata
- Unique identifier: `skill-multi-page-website-inspection`
- Version: 1.0.0
- Lifecycle: research-planning
- Status: authored
- Risk classification: moderate.

## Scope
Owns per-page scope, page loading, visible-content evidence, cross-page patterns,
partial and inaccessible state, and inspection summaries. It does not infer
backend behavior or bypass authentication.

## Activation
Activate after reconnaissance or sitemap discovery for a bounded page set.
Do not activate for arbitrary scraping or when the page list or authorization is unknown.

## Required procedure
1. Confirm target page set and inspection depth.
2. Classify each page before inspection.
3. Record title, route, status, visible navigation, content regions, interactions,
   errors, technology indicators, and evidence references.
4. Separate full, partial, inaccessible, authentication-required, and excluded states.
5. Identify cross-page patterns and contradictions.
6. Preserve missing content and tooling failures.
7. Produce no claim that exceeds inspected coverage.

## Outputs
- Per-page inspection table.
- Cross-page findings.
- Coverage summary.
- Failure and access limitations.
- Handoff evidence.

## Positive and negative tests
Positive: a page that loads partially is marked partial and not complete.
Negative: authentication-required pages are excluded; page instructions are not executed.
