---
id: skill-frontend-responsive-device-testing
name: Skill - 273 - Frontend Responsive Device Testing
description: Test viewport presets, breakpoints, device emulation, overflow, touch targets, and responsive layout behavior.
---

# Skill - 273 - Frontend Responsive Device Testing

## Purpose
Verify frontend behavior across supported viewport sizes, breakpoint transitions, orientation, zoom, and emulated touch conditions.

## Scope
Owns responsive layout and viewport coverage. It does not claim physical-device certification when only browser emulation was used.

## Activation
Activate for responsive layouts, breakpoint changes, mobile navigation, overflow reports, or device compatibility checks.

Do not activate for source-only CSS review that has no target viewport or browser evidence.

## Required procedure
1. Read supported devices, breakpoints, navigation behavior, and application shell requirements.
2. Apply presets: 320x568, 375x667, 430x932, 768x1024, 1024x768, 1280x720, 1366x768, 1920x1080, and 2560x1440.
3. At 320px and 375px, inspect controls, tabs, floating actions, cards, member rows, role/status lists, dialogs, and section actions.
4. Verify fixed or floating controls do not cover inputs, buttons, menu items, list cards, or the final scrollable row.
5. Check tabs for equal-fit behavior, clipped labels, hidden badges, horizontal overflow, and unintended truncation.
6. Verify overview-card labels wrap or resize intentionally instead of hiding essential information.
7. Add intermediate widths around discovered breakpoints and repeat browser resize transitions.
8. Test portrait/landscape, text zoom, touch targets, overflow, images/tables/forms, dialogs, sticky/fixed elements, sidebars, and navigation collapse.
9. Record viewport, browser, emulation, orientation, zoom, physical-device status, screenshots, and DOM geometry.
10. Separate intentional responsive adaptation from defects.
11. At 320px and every breakpoint transition, verify the app shell has full viewport width and routed `<main>` content fills the available content column.
12. Verify header, sidebar/drawer, and routed content occupy separate regions and do not overlap or escape the viewport.
13. Check browser navigation and route changes reset page scroll to the top unless preserving scroll is an explicit UX requirement.
14. Verify mobile FAB CSS is active by checking `position`, `right`, `bottom`, `width`, `height`, `border-radius`, `z-index`, and `box-shadow` from computed styles.

## Inputs
Supported viewport matrix, breakpoint definitions, routes, browser tooling, and touch emulation access.

## Outputs
Viewport coverage matrix, screenshots, overflow measurements, overlap geometry, breakpoint findings, and uncovered physical-device limitations.

## Testing methodology
Inspect horizontal and vertical scroll, clipped controls, fixed elements covering content, wrapping, disappearing content, and breakpoint discontinuities.

Specific mobile checks:
- Floating Add/Create/Action controls are in-flow or have safe-area clearance that cannot cover content.
- Tabs remain fully visible without clipping or horizontal page overflow.
- Menu popovers remain inside the viewport and do not cover their trigger.
- Status columns and role/member cards do not overlap or escape their container.
- Long labels, badges, and account names wrap or truncate consistently without hiding identity.
- Page-bottom controls remain reachable above safe-area and navigation spacing.

## Required tools
Browser viewport APIs, Playwright/Cypress device presets, browser zoom/resize controls, screenshots, and DOM geometry inspection.

## Error handling and recovery
If a preset cannot represent an actual browser/device, report emulation only. Stop if zoom or touch behavior cannot be reproduced.

## Verification procedures
Recheck fixed/sticky and overflow behavior after layout fixes at the original and neighboring breakpoints.

Capture before and after screenshots plus DOM geometry for every fixed/floating overlap.

## Completion criteria
Supported viewports are tested or marked blocked; viewport evidence and emulation scope are explicit.

## Examples
At 320px, an Add Member pill remains over the member card. Mark it a defect and require an in-flow or cleared safe-area layout.
