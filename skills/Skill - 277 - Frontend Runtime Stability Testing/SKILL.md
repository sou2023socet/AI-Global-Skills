---
id: skill-frontend-runtime-stability-testing
name: Skill - 277 - Frontend Runtime Stability Testing
description: Measure frontend runtime errors, loading states, performance, network failures, and memory stability.
---

# Skill - 277 - Frontend Runtime Stability Testing

## Purpose
Detect frontend runtime instability, failed loads, slow interactions, network errors, and memory growth with reproducible browser evidence.

## Scope
Owns browser runtime observations and baseline/performance budgets. It does not approve production load or invent performance thresholds.

## Activation
Activate for console/runtime monitoring, loading-state verification, slow networks, Core Web Vitals, large datasets, repeated navigation, or memory-growth checks.

Do not activate for production monitoring or load testing without separate approval.

## Required procedure
1. Record browser, environment, workload, dataset, network condition, baseline, and approved budgets.
2. Capture console errors, unhandled promise rejections, failed requests, 4xx/5xx responses, and application error boundaries.
3. Test initial, loading, empty, success, delayed, and failure states.
4. Measure navigation/interaction timing and Core Web Vitals where supported.
5. Run repeated navigation or long-session scenarios in a controlled environment and inspect heap growth if tooling permits.
6. Avoid arbitrary thresholds; label measured facts and configured budgets separately.
7. Preserve traces and environment metadata for reproduction.

## Inputs
Authorized environment, workload, test data, browser/performance tooling, baseline/budget, and permission for network emulation.

## Outputs
Runtime error ledger, loading-state evidence, performance measurements, resource trend, and blocker/limitation report.

## Testing methodology
Use representative viewport/data/network conditions. Repeat measurements enough to expose variance; classify unstable measurements as inconclusive.

## Required tools
Browser devtools, Playwright tracing, Performance APIs/Lighthouse when suitable, network emulation, and heap profiling tools only when approved.

## Error handling and recovery
Stop production or high-load testing without explicit approval. Separate network emulator limitations, environment latency, and application defects.

## Verification procedures
Recheck failed requests, runtime errors, loading transitions, and agreed budgets after remediation.

## Completion criteria
Measured results include environment and baseline; unverified memory/performance checks are explicit.

## Examples
A route reports a layout but navigation triggers a rejected promise; capture console, network, route, and heap evidence before repair.
