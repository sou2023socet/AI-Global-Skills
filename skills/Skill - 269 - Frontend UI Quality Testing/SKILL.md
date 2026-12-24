---
id: skill-frontend-ui-quality-testing
name: Skill - 269 - Frontend UI Quality Testing
description: A task-oriented frontend QA orchestrator that plans, executes, and reports browser-evidence-based UI testing.
---

# Skill - 269 - Frontend UI Quality Testing

## Purpose
Coordinate frontend quality testing from route discovery through browser execution, defect diagnosis, fix verification, and evidence-based reporting.

## Scope
Owns task selection, test planning, dependency ordering, browser-evidence collection, result aggregation, and completion reporting. It does not replace framework implementation skills or perform visual, accessibility, performance, or security work without the corresponding specialized skill.

## Activation
Activate for a frontend UI task that requires end-to-end quality evidence. Activate for regression selection, route coverage, browser verification, or a final QA report.

Do not activate for backend-only behavior, build-only verification, or a single narrow test owned by a specialized skill.

## Required procedure
1. Confirm project identity, target framework, supported browsers/devices, authentication, scope, and command approval.
2. Inventory existing tests, route sources, reusable fixtures, test runners, screenshots, and CI configuration.
3. Build a task-specific plan with route, interaction, responsive, visual, accessibility, performance, and runtime evidence needs.
4. Include screenshots of important screens and every reproduced defect; do not report visual findings without an image or DOM geometry evidence.
5. Test both normal and dense/empty states for floating actions, tabs, menus, cards, headers, and dialogs.
6. Select and execute specialized skills in dependency order; never run every skill unnecessarily.
7. Require observed browser behavior for UI acceptance. Record routes, states, viewports, commands, screenshots, logs, and defects.
8. Aggregate pass/fail/blocker status, route coverage, defects, rechecks, known limitations, and residual risks.
9. Verify fixes with the smallest relevant regression set and only then update the final report.
10. For mobile layout fixes, recheck at 320px and 375px and verify that no fixed action obscures content.
11. Inspect rendered DOM, active CSS rules, and template class names; do not report a visual fix as complete if the element exists without the expected CSS class.
12. Verify route navigation resets scroll position and does not carry viewport scroll or clipped shell state from the previous screen.
13. Check the workspace header, sidebar, main content, and FAB as independent regions rather than only as a full-page screenshot.

## Inputs
- Project URL or authorized local application; route/source inventory; test framework and browser availability.
- Target devices and viewports, authentication accounts, approved test data, acceptance criteria, and change scope.
- Dependencies: frontend screen discovery, test-case generation, Playwright automation, runtime testing, and reporting skills.

## Outputs
- Ordered test plan and skill-selection rationale.
- Route/state/viewport coverage ledger, browser execution evidence, defect ledger, and recheck results.
- Final QA report with pass/fail/blocker status and explicit untested areas.

## Testing methodology
Prefer risk-based coverage: critical user paths, auth redirects, forms, data states, overlays, responsive layouts, accessibility, and runtime stability. Separate unit/component checks from real browser checks. Apply the default responsive presets from 320x568 through 2560x1440, with intermediate widths around discovered breakpoints.

When a fixed or absolute control overlaps content, compare the screenshot with DOM geometry and repeat the interaction. Treat this as a functional and visual defect, not only a cosmetic issue.

## Required tools
Use repository-native inspection and test tools. Browser automation may use Playwright when available or an existing Cypress/Selenium implementation. Use screenshots, browser logs, accessibility tooling, and performance APIs only within approved scope.

## Failure handling and recovery
Stop when project identity, target, credentials, permissions, or meaningful browser access is unknown. If one capability fails, isolate its result; do not infer success for the full suite. Preserve partial evidence, classify environment failures separately from application defects, and rerun only the smallest affected checks.

## Error handling and recovery
Authentication failures, missing routes, unavailable dependencies, and permission failures are blockers, not test passes. Never bypass security controls or weaken assertions to obtain success. Capture exact errors and next required action.

## Verification procedures
- Compare route/state inventory with browser-observed pages.
- Verify each blocking defect with reproduction steps and evidence.
- Re-run affected browser checks after fixes.
- Check that reported coverage and limitations match actual execution.

## Completion criteria
The plan, executed scope, evidence, defects, rechecks, and residual risks are recorded. No UI success is claimed unless browser execution supports it.

## Examples
For a login-to-project workflow, select route discovery, functional interaction testing, responsive testing, runtime error monitoring, and Playwright automation. Report successful browser evidence for each checked route/state, while marking unavailable physical-device and assistive-technology checks explicitly.
