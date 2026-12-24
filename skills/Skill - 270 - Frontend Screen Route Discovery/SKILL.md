---
id: skill-frontend-screen-route-discovery
name: Skill - 270 - Frontend Screen Route Discovery
description: Discover frontend routes, screens, states, and unreachable UI coverage from source and browser evidence.
---

# Skill - 270 - Frontend Screen Route Discovery

## Purpose
Discover every relevant frontend route, screen, application state, role gate, and reachable workflow in a project.

## Scope
Owns route/source inventory and browser reachability mapping. It does not execute the complete test suite or prove each route behavior beyond discovery evidence.

## Activation
Activate for a frontend project with multiple pages, unknown route coverage, authentication redirects, or a request to build a complete UI test inventory.

Do not activate for backend-only route APIs or when the route inventory and approved state matrix already exist.

## Required procedure
1. Inspect framework routing configuration and lazy-load boundaries.
2. Enumerate static and parameterized routes, redirects, guards, menu targets, and direct-link entry points.
3. Launch the authorized application and verify browser navigation, refresh, history, and authentication behavior.
4. Record loading, empty, success, failure, permission, and modal-bound states for each relevant route.
5. Mark source-only routes as unobserved when browser execution or credentials are unavailable.
6. Produce a route/state inventory and pass it to test-case generation.

## Inputs
- Framework route definitions, application URL, approved accounts/roles, navigation menus, and expected redirects.
- Browser tooling and permissions for navigation.

## Outputs
- Route inventory with method of discovery and browser evidence status.
- State matrix, role/access matrix, redirect observations, and uncovered routes.

## Testing methodology
Test direct URL access, internal navigation, refresh, browser back/forward, parameterized routes, unknown routes, and auth redirects. Distinguish public, protected, role-gated, and inaccessible paths.

## Required tools
Code search, framework router inspection, browser navigation, and network/console logs. Playwright may automate discovery only in an approved local or authorized environment.

## Failure handling and recovery
Do not infer a route is absent solely from source inspection or one browser session. When authentication or route data prevents observation, mark it blocked and retain the exact prerequisite.

## Verification procedures
Compare source-derived routes against browser-observed routes and navigation links. Recheck redirects and direct access after configuration changes.

## Completion criteria
The inventory identifies observed, source-only, and blocked routes/states with evidence and unresolved ownership.

## Error handling and recovery

Describe missing prerequisites, contradictory evidence, permission failures,
partial work, rollback, and handoff behavior.

## Examples
An Angular app with `/projects/:id` and an auth guard records public login access, protected direct access, redirect return URL, and refresh behavior.
