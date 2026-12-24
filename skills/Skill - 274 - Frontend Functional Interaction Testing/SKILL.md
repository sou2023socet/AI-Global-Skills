---
id: skill-frontend-functional-interaction-testing
name: Skill - 274 - Frontend Functional Interaction Testing
description: Test frontend buttons, forms, navigation, overlays, dialogs, menus, workflows, and data states.
---

# Skill - 274 - Frontend Functional Interaction Testing

## Purpose
Verify observable frontend interactions and user workflows against approved behavior.

## Scope
Owns browser-level functional behavior. It does not own backend API implementation or source-only unit testing.

## Activation
Activate for buttons, forms, menus, dialogs, routing, workflow, pagination, sorting, filtering, or data-state behavior.

Do not activate for backend contract verification unless UI/API integration evidence is required.

## Required procedure
1. Identify test identity, route/state, role, fixtures, and expected outcome.
2. Exercise normal, empty, invalid, boundary, loading, success, failure, and repeated-action paths.
3. Use role, label, accessible name, or stable test ID selectors rather than brittle implementation selectors.
4. Verify button actions, disabled/loading/repeated-click behavior, form errors, navigation, history, refresh, and direct URL access.
5. Verify every visible action is pointer-clickable, keyboard-operable, and not intercepted by nearby elements.
6. Verify modal/dropdown open, close, Escape, outside click, focus management, scroll lock, and layering.
7. Test mobile FAB-style or floating actions for overlap with cards, footers, list rows, menus, and dialogs.
8. Verify tab controls switch content and remain visible after labels, badges, icons, or action counts change.
9. Capture the visible result, browser error, network failure, console output, screenshot, and cleanup state.
10. For every bottom-right FAB, confirm the template has the applied CSS class and verify it opens the correct route/form/modal.
11. Hide or suppress the FAB while a create/edit form or modal owns the interaction, and verify no duplicate add button remains visible.
12. Check internal route navigation for scroll reset, stale drawer state, stale modal state, and stale bottom-padding from the previous route.

## Inputs
Authorized application, roles, fixtures, route inventory, acceptance behavior, and browser runner.

## Outputs
Reproducible interaction cases and results, screenshots/logs for failures, and data cleanup evidence.

## Testing methodology
Use state-based assertions after meaningful UI readiness; avoid fixed sleeps. Test duplicate submission prevention and server-side validation outcomes.

Pointer-interception checks:
- Compare the intended target with `elementFromPoint` or Playwright hit testing.
- Submit create/edit/add/status/comment dialogs by pointer and keyboard.
- Verify action menus open inside the viewport and do not cover their trigger or sibling actions.
- Check alerts/toasts do not cover submit, close, or back controls.
- Retest all visible fixed/in-flow actions after scrolling to the top and bottom.

## Required tools
Framework-native component tests when appropriate and browser automation for end-to-end observable behavior.

## Error handling and recovery
Stop and classify authentication, missing fixture, unavailable service, and application defect separately. Never bypass permissions.

## Verification procedures
Re-run failed scenarios with the same fixture and verify fix behavior plus adjacent critical interactions.

## Completion criteria
Each scoped interaction has pass/fail/blocker evidence and cleanup or residual state is documented.

## Examples
A submit button twice under the same request is verified to remain disabled or prevent duplicate calls, with network and UI evidence.
