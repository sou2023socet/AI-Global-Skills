---
id: skill-frontend-regression-quality-reporting
name: Skill - 278 - Frontend Regression Quality Reporting
description: Coordinate change impact, defect resolution verification, and evidence-based frontend QA reports.
---

# Skill - 278 - Frontend Regression Quality Reporting

## Purpose
Translate frontend changes and defects into targeted regression coverage, fix verification, and an evidence-based quality report.

## Scope
Owns change-impact mapping, defect lifecycle verification, baseline comparison of results, and final QA reporting. It does not silently change baselines or mark defects fixed without recheck evidence.

## Activation
Activate after frontend changes or defect findings require regression selection, fix verification, or release-quality reporting.

Do not activate for a first implementation where no change-impact or defect baseline exists.

## Required procedure
1. Analyze diff, changed routes/components/contracts, user journeys, existing tests, and baseline defects.
2. Rank regression cases by risk and affected downstream behavior.
3. Execute or coordinate the smallest relevant browser regression set.
4. Reproduce each defect with route/state/viewport/tool evidence and assign severity/owner.
5. For mobile overlap findings, include before/after screenshots and describe the obscured control or content.
6. Verify fixes against original reproduction plus adjacent workflows.
7. Recheck at 320px, 375px, and the original desktop viewport for every mobile overlap fix.
8. Recheck tab switching, action menus, dialogs, and floating/in-flow button behavior after the fix.
9. Preserve baseline history and require intentional review for visual or behavior changes.
10. Produce a report with scope, executed checks, pass/fail/blocker, residual risk, evidence locations, and next owner.

## Inputs
Change diff, route/component inventory, defect ledger, test inventory, environment, and review/approval state.

## Outputs
Regression plan/results, defect resolution matrix, baseline-change record, and final QA report.

## Testing methodology
Map public/data/API/UI changes to affected browser paths. Broaden coverage when impact tracing is incomplete.

## Required tools
Git diff, search/LSP, test runner, browser evidence tools, defect/report storage, and existing documentation conventions.

## Error handling and recovery
Keep environment failures and unresolved defects distinct. Do not close a defect if only a build passes or a retry succeeded once.

## Verification procedures
Re-run original reproduction and neighboring critical flows. Record result, evidence, date, and remaining limitations.

## Completion criteria
All blocking defects are resolved or explicitly accepted; regression scope and remaining risk are traceable.

## Examples
A mobile Add Member button covering a member card is fixed by moving it into the page header. Report both screenshots and confirm no horizontal overflow at 320px.
