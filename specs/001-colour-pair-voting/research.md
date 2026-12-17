# Phase 0 Research: Colour Pair Voting

## Decision: Python web application with Flask

**Rationale**: Flask is a small, established Python web framework that supports server-rendered pages,
locally hosted deployment, and focused test tooling. It matches the small reviewable-unit and
simplicity principles in the constitution.

**Alternatives considered**:
- Django: Rejected as more framework and configuration than the MVP requires.
- FastAPI plus a separate frontend: Rejected because the feature is content-driven and does not need
a separate API client architecture.
- Static frontend plus browser storage: Rejected because the requirement calls for database persistence.

## Decision: SQLite for persistence

**Rationale**: SQLite needs no separate database server and persists votes in a local file, making it
appropriate for a locally hosted MVP. Transactions prevent partial vote writes.

**Alternatives considered**:
- PostgreSQL: Rejected because it adds a server and deployment dependency inappropriate for local MVP use.
- JSON or flat-file storage: Rejected because concurrent writes and durable record integrity are weaker.

## Decision: Server-rendered HTML with Jinja templates

**Rationale**: Jinja pages provide accessible HTML, straightforward keyboard operation, and no required
build pipeline. A small JavaScript enhancement is unnecessary for the core workflow.

**Alternatives considered**:
- React or another SPA framework: Rejected because it would add build complexity without a
requirement for rich client behavior.
- Plain HTML: Rejected because dynamic pair selection and results rendering need server-side templates.

## Decision: Flask-SQLAlchemy or SQLAlchemy

**Rationale**: SQLAlchemy provides explicit models and transactions while keeping the database
implementation isolated. Flask-SQLAlchemy provides the smallest integration for a Flask application.

**Alternatives considered**:
- Raw SQLite library: Valid and simpler, but SQLAlchemy better demonstrates clear entity constraints
and is still small for this project.

## Decision: Balanced random pair selection

**Rationale**: Before choosing a pair, select from eligible colours whose recorded appearance count is
at the current minimum. Randomly select two eligible colours. This keeps appearances balanced within
one while adding unpredictability.

**Alternatives considered**:
- Fully random pairs: Rejected because one colour can appear substantially more often.
- Fixed round-robin: Rejected because it is predictable and can expose the same pair order repeatedly.
- Adaptive pairs: Rejected as unnecessary complexity for the MVP.

## Decision: Duplicate-action protection

**Rationale**: Disable and replace the pair controls after submission, and use a short-lived server-side
submission identifier for the displayed pair. The server accepts each submission identifier once,
preventing repeated activation from creating duplicate votes.

**Alternatives considered**:
- Client-only button disabling: Rejected because repeated or cross-tab submissions could still arrive.
- User accounts or device tracking: Rejected because accounts and persistent identity are outside the MVP.

## Decision: Testing stack

**Rationale**: Use pytest for unit and integration tests, Flask's test client for route behavior, and
an accessibility browser check for keyboard and accessibility semantics. Automated browser testing
should only cover critical workflows, preserving a small test surface.

**Alternatives considered**:
- unittest: Valid, but pytest has concise fixtures and broad ecosystem support.
- No integration tests: Rejected by the constitution.
