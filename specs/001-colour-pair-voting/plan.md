# Implementation Plan: Colour Pair Voting

**Branch**: `001-colour-pair-voting` | **Date**: 2026-12-17 | **Spec**: [spec.md](./spec.md)

**Note**: This template is filled in by the `/speckit-plan` command; its definition describes the execution workflow.

## Summary

Build a locally hosted Flask website that presents balanced-random pairs from ten configured colours,
persists votes in SQLite, and calculates both overall selection share and pairwise win percentage.
Server-rendered pages provide accessible keyboard and assistive-technology workflows.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.11 or newer

**Primary Dependencies**: Flask, Flask-SQLAlchemy, Jinja templates

**Storage**: SQLite database stored locally

**Testing**: pytest, Flask test client, and browser-level accessibility checks

**Target Platform**: Local Linux or other workstation running a local web server

**Project Type**: Web application with server-rendered frontend and backend

**Performance Goals**: A voting or results request completes in under 500 ms locally at normal MVP load

**Constraints**: No authentication, external service, separate client build, or separate database server

**Scale/Scope**: Ten colours, local visitors, and a single SQLite database

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Accuracy**: Pass. Ballot records preserve selected and unselected identifiers; aggregate metrics
  use explicit count-based formulas and do not overwrite source votes.
- **Test-first**: Pass. The implementation tasks will require failing tests before application changes.
- **Accessibility**: Pass. Server-rendered controls, visible focus, text names, and status announcements
  are explicit acceptance requirements.
- **Small units**: Pass. Pair selection, vote persistence, result aggregation, and HTTP presentation
  have separate responsibilities.
- **Reliability**: Pass. SQLite transactions, one-time submission identifiers, and explicit database
  failure responses prevent silent success or duplicate records.

**Post-design check**: Pass. The design uses one application with one local database and introduces no
unrequired infrastructure or framework layers.

## Project Structure

### Documentation (this feature)

```text
specs/001-colour-pair-voting/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
└── tasks.md             # Created later by /speckit-tasks
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
app/
├── __init__.py
├── models.py
├── pairing.py
├── results.py
└── routes.py

templates/
├── vote.html
└── results.html

static/
└── styles.css

tests/
├── test_pairing.py
├── test_votes.py
├── test_results.py
└── test_accessibility.py

app.py
requirements.txt
```

**Structure Decision**: Use a small web application layout with one Flask process, SQLAlchemy models,
focused route and aggregation modules, Jinja templates, and focused test modules. This matches the
one-process local deployment and avoids separate frontend and backend projects.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| None | No constitution exceptions or violations | The selected Flask, SQLite, and server-rendered design stays small and testable |
