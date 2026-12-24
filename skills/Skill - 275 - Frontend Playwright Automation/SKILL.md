---
id: skill-frontend-playwright-automation
name: Skill - 275 - Frontend Playwright Automation
description: Build and run maintainable Playwright browser automation with stable selectors and evidence capture.
---

# Skill - 275 - Frontend Playwright Automation

## Purpose
Create maintainable Playwright browser tests that execute real user flows and capture reproducible evidence.

## Scope
Owns Playwright project setup, fixtures, helpers, page objects, browser execution, screenshots, traces, and console/network assertions. It does not choose Playwright if a repository already standardizes Cypress/Selenium.

## Activation
Activate for Playwright implementation or browser automation when Playwright is installed or explicitly suitable.

Do not activate if browser automation is prohibited or a framework-native component test is sufficient.

## Required procedure
1. Inspect package manifests and existing test conventions; reuse the existing runner before adding dependencies.
2. Configure base URL, allowed roles, isolated fixtures, browsers, retries, traces, screenshots, and artifact cleanup.
3. Prefer role/label/test-id selectors and bounded, state-based locators.
4. Build reusable auth, navigation, viewport, network, and screenshot helpers.
5. Assert visible outcomes, URLs, focus, accessibility, console errors, and failed network requests.
6. Use web-first assertions and readiness signals instead of arbitrary sleeps.
7. Capture trace/video/screenshot only where useful and approved; redact secrets and PII.
8. Run the smallest suite first, isolate failures, and preserve exact command/outcome evidence.

## Inputs
Project manifest, target URL/environment, role fixtures, test data, supported browsers, and execution approval.

## Outputs
Versioned Playwright configuration/specs/helpers, fixtures, artifacts, command log, and pass/fail report.

## Testing methodology
Cover route discovery, navigation, interactions, dialogs, responsive viewports, screenshots, console errors, failed network requests, and data states.

## Required tools
Node.js, existing Playwright dependencies, browser binaries approved by the project, and filesystem evidence tools.

## Error handling and recovery
Treat missing executable, browser, service, credentials, and permission failures as environment blockers. Diagnose one root cause; do not repeatedly retry to manufacture a pass.

## Verification procedures
Run isolated tests, repeated relevant suites for flakiness, and cleanup verification. Review traces only for the failing scenario.

## Completion criteria
The suite is deterministic, isolated, documented, and executed; unrun browsers/platforms are explicit.

## Examples
Use `getByRole("button", { name: "Save" })`, wait for a success announcement or navigation, and assert no duplicate POST.
