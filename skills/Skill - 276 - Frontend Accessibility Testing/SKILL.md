---
id: skill-frontend-accessibility-testing
name: Skill - 276 - Frontend Accessibility Testing
description: Validate keyboard, focus, semantics, contrast, ARIA, and assistive-technology limitations with scoped WCAG evidence.
---

# Skill - 276 - Frontend Accessibility Testing

## Purpose
Evaluate frontend accessibility for keyboard, focus, semantics, contrast, labels, dialogs, zoom, and screen-reader behavior.

## Scope
Owns scoped WCAG 2.2 AA checks and evidence where applicable. It does not claim full conformance or assistive-technology coverage when tools or a manual audit are unavailable.

## Activation
Activate for accessibility acceptance, keyboard/focus review, screen-reader behavior, contrast checks, or WCAG regression.

Do not activate for pure visual branding without accessibility acceptance requirements.

## Required procedure
1. Confirm target WCAG version/standard, supported platforms, assistive technology, and critical flows.
2. Inspect landmarks, heading structure, names, labels, error associations, contrast, focus order, and ARIA.
3. Navigate critical flows with keyboard only and verify visible focus, Escape/outside/modal behavior, and focus restoration.
4. Run approved automated checks such as axe-core when available.
5. If screen-reader tooling is available, verify names, roles, states, announcements, and reading order; otherwise mark it untested.
6. Test zoom/text scaling and responsive reflow.
7. Record criterion, evidence, impact, screen/state, tool, and limitation.

## Inputs
Supported standard, routes/user journeys, browser, keyboard, automation/audit tools, and assistive-technology availability.

## Outputs
Accessibility findings matrix, axe/manual evidence, keyboard observations, screen-reader limitations, and recheck status.

## Testing methodology
Separate automated findings from manual interpretation. Do not report a critical accessible-name failure because a scanner passed.

## Required tools
Browser accessibility tree, axe-core or project equivalent, keyboard, and available screen reader/contrast/zoom tools.

## Error handling and recovery
Mark unavailable assistive-technology testing as blocked. Use synthetic accounts/data and redact screenshots.

## Verification procedures
Recheck focus order, labels, announcement, and contrast after remediation on the original route/state and at representative viewports.

## Completion criteria
The scoped criteria and untested limitations are explicit, with reproducible findings and no unsupported conformance claim.

## Examples
A visually shown form error is marked as an accessibility defect if it is not associated or announced to assistive technology.
