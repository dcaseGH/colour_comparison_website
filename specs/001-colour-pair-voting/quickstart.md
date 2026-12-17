# Quickstart Validation Guide

## Prerequisites

- Python 3.11 or newer
- A virtual environment tool
- Port 5000 available on localhost

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install Flask Flask-SQLAlchemy pytest
flask --app app run --host 127.0.0.1 --port 5000
```

Open `http://127.0.0.1:5000/` to vote and `http://127.0.0.1:5000/results` to view totals.

## Validation Scenarios

### Vote once

1. Open `/`.
2. Confirm that two distinct named colours are shown.
3. Activate one colour button.
4. Confirm success status is announced.
5. Open `/results` and confirm both the overall selection count and pairwise values changed as
   expected.

### Balance appearances

1. Record a controlled sequence of votes.
2. Compare appearance counts for all ten colours.
3. Confirm no colour differs from another by more than one appearance.

### Reject duplicate submission

1. Submit the same submission identifier and selected colour twice.
2. Confirm the database contains one vote.
3. Confirm repeated activation is reported as a conflict or ignored as already submitted.

### Empty results

1. Start with an empty database.
2. Open `/results`.
3. Confirm all ten colours are listed with zero values and an empty-state message.

### Database failure

1. Make the SQLite database unavailable during a test.
2. Submit a vote.
3. Confirm an error is shown and no success state or vote record is reported.

### Keyboard and narrow viewport

1. Use Tab and Enter to reach and activate each voting button.
2. Confirm visible focus and accessible names.
3. Repeat on a narrow viewport and confirm all results remain readable without horizontal scrolling.

## Automated tests

```bash
pytest
```

Relevant tests must cover pair uniqueness, balanced appearances, duplicate submissions, vote
persistence, result calculations, database failure behavior, and critical accessibility behavior.
