<!--
Sync Impact Report:
- Version change: template (unversioned) -> 1.0.0
- Modified principles: none (initial constitution)
- Added sections: Core Principles; Accessibility and User Experience; Quality and Delivery
- Removed sections: none
- Follow-up TODOs: none
-->
# Colour Comparison Website Constitution

## Core Principles

### I. Accuracy Before Presentation
All colour calculations and comparisons MUST use explicit, documented colour-space rules and
preserve numeric precision until display. The UI MUST label the source format and state any
converted or approximate values. This prevents misleading comparisons caused by silent conversion
or rounding.

### II. Test-First Development (NON-NEGOTIABLE)
Implementation work MUST follow test-first sequencing: define the expected behavior, run the
focused test to confirm it fails, implement the change, and rerun the focused test. Regression,
conversion, and accessibility tests MUST accompany changes to affected behavior.

### III. Accessible by Default
Every user-facing feature MUST meet WCAG 2.2 AA where applicable, including keyboard operation,
visible focus, sufficient contrast, text alternatives, and understandable status feedback.
Responsive behavior MUST preserve the same capabilities across supported viewport sizes.

### IV. Small, Reviewable Units
Features MUST be decomposed into independently testable modules with clear responsibilities and
minimal dependencies. New abstractions require a demonstrated reduction in duplication or
complexity; speculative frameworks and infrastructure are prohibited.

### V. Observable and Reliable Behavior
User-visible errors MUST be actionable and not expose implementation secrets. Important conversion
or comparison operations SHOULD emit structured diagnostics in development and test environments.
Production behavior MUST remain deterministic for identical inputs and configuration.

## Accessibility and User Experience

The interface MUST support mouse, keyboard, and assistive technology inputs. Interactive controls
MUST expose an accessible name and state; changes to results MUST be announced when appropriate.
Colour comparisons MUST never rely on colour alone: labels, text, icons, or patterns MUST convey
meaning. Copy and layout MUST remain understandable on desktop and mobile viewports.

## Quality and Delivery

All changes MUST pass the relevant automated checks before merge: unit tests for calculation logic,
integration tests for user workflows, and accessibility checks for changed interfaces. Validation
commands and expected outcomes MUST be documented when a project-specific toolchain is introduced.
Dependencies MUST be justified, pinned or lockfile-managed, and reviewed for security and
maintenance impact. Performance-sensitive operations MUST have a measurable budget before they
are considered complete.

## Governance

This constitution supersedes informal project conventions. Amendments MUST document the rationale,
update this file, and include an impact and migration plan for existing specifications, plans, tasks,
and implementation. Semantic versioning applies: MAJOR for incompatible principle or governance
redefinitions, MINOR for new principles or materially expanded guidance, and PATCH for clarifications,
wording fixes, or non-semantic refinements.

Compliance MUST be reviewed during specification, implementation planning, code review, and before
release. Exceptions require a dated rationale in the relevant change record and a remediation owner.
Runtime implementation guidance belongs in project-specific plans and documentation, not in this
constitution, unless it changes the governing project rules.

**Version**: 1.0.0 | **Ratified**: 2026-12-17 | **Last Amended**: 2026-12-17
