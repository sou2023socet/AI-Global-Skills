---
id: skill-frontend-visual-regression-testing
name: Skill - 272 - Frontend Visual Regression Testing
description: Perform browser-based visual comparisons, screenshot baselines, and reviewable visual defect analysis.
---

# Skill - 272 - Frontend Visual Regression Testing

## Purpose
Detect unintended browser-rendered visual changes through deterministic screenshots and reviewable baseline comparisons.

## Scope
Owns baseline selection, deterministic capture, diff review, and visual defect classification. It does not auto-approve baselines or replace accessibility, layout-overflow, or functional testing.

## Activation
Activate for screenshot comparison, visual baseline review, design compliance, or layout regression checks.

Do not activate for a text-only requirement with no visual criterion or for unapproved baseline changes.

## Required procedure
1. Identify route, application state, viewport, theme, locale, and approved baseline.
2. Seed deterministic data and disable or normalize dynamic timestamps, randomized content, animations, and network-dependent presentation.
3. Wait for meaningful application readiness, set scroll position, and capture the full or scoped screenshot.
4. Compare against the approved baseline and inspect diff regions rather than treating every pixel difference as a defect.
5. Account for fonts, anti-aliasing, transformations, nested components, scroll containers, and intentional positioning.
6. Classify layout, content, overlap, clipping, navigation, overlay, and responsive findings.
7. Preserve before/diff/after evidence and require review before baseline approval.

## Inputs
Route/state inventory, baseline assets, viewport presets, deterministic fixtures, approved design reference, and review permissions.

## Outputs
Baseline metadata, screenshots, diff evidence, severity-ranked findings, approval status, and recheck result.

## Testing methodology
Test supported desktop/mobile viewports and discovered breakpoints. Check unintended overlap, clipping, text overflow, broken assets, alignment, spacing, fixed/sticky behavior, grids, dialogs, tooltips, z-index, and horizontal/vertical overflow.

## Required tools
Project screenshot tool or Playwright/Cypress with comparison support. Existing visual-diff tooling may be used; install no new package solely for comparison if unavailable.

## Error handling and recovery
Treat unstable rendering, missing fonts, loading screenshots, and network-dependent content as inconclusive capture failures, not visual defects. Rerun the smallest deterministic setup or document the blocker.

## Verification procedures
Reproduce diff regions in-browser and rerun after remediation. Confirm baseline updates have an intentional-change record and reviewer.

## Completion criteria
The checked route/state/viewport has baseline evidence and an accepted, rejected, or blocked visual result.

## Examples
A modal screenshot diff is inconclusive if the animation is captured mid-transition; wait for the settled state and recapture.
