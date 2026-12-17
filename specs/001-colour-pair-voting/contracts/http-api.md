# HTTP Contracts: Colour Pair Voting

## GET `/`

Returns the voting page with one balanced-random pair and a unique submission identifier.

**Success response**: HTTP 200, HTML, accessible controls for both colours.

**Empty or configuration error**: HTTP 500 for missing or invalid ten-colour configuration, with a
non-sensitive actionable page.

## POST `/vote`

Records a preference for one colour in the displayed pair.

**Request fields**:

| Field | Rules |
|---|---|
| submission_id | Required, opaque string |
| selected_colour_id | Required, integer identifier belonging to the pair |

**Responses**:
- 303 redirect to `/` after a successful vote.
- 400 for missing or malformed fields.
- 409 for an already-used submission identifier.
- 500 for a database persistence failure; no false success state.

A successful response MUST not contain a second copy of the Vote in the database.

## GET `/results`

Returns all ten Colour Result rows.

**Success response**: HTTP 200, HTML, one row per configured colour with selection count, overall
selection share, appearances, and pairwise win percentage.

**No votes**: HTTP 200 with zero counts and percentages plus an explanatory empty-state message.

**Database failure**: HTTP 503 with an actionable error and no stale totals presented as current.

## Health and validation behavior

- Invalid selected colours MUST be rejected.
- A selected Colour MUST belong to the submission pair.
- Submission identifiers MUST be accepted once.
- Accessibility status text MUST announce success or failure after a vote attempt.
