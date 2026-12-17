# Data Model: Colour Pair Voting

## Colour

A stable configured colour available for every voting pair and result row.

| Field | Type | Rules |
|---|---|---|
| id | integer | Unique, immutable |
| name | text | Unique, 1-50 characters, accessible name |
| hex_value | text | Unique, hexadecimal colour in `#RRGGBB` form |
| appearance_count | derived integer | Count of pair appearances, not stored separately |

Exactly ten active Colour records MUST exist when the application starts.

## Pair Prompt

A transient pair displayed to a visitor.

| Field | Rules |
|---|---|
| submission_id | Unique opaque identifier for one displayed pair |
| first_colour_id | One active Colour identifier |
| second_colour_id | One active Colour identifier, different from first |

Pair prompts are ephemeral and do not need independent persistence. Submission identifiers MUST be
accepted by the server only once.

## Vote

A persisted preference for one colour in a specific pair.

| Field | Type | Rules |
|---|---|---|
| id | integer | Unique, allocated by the database |
| selected_colour_id | integer | Existing Colour, must belong to the pair |
| unselected_colour_id | integer | Existing Colour, must belong to the pair |
| submission_id | text | Unique server token for the prompt, prevents duplicates |
| created_at | timestamp | Set when the database accepts the vote |

A Vote MUST include exactly two distinct Colour records and MUST reference the submitted pair.
Repeated use of the same submission identifier MUST not create a second Vote.

## Colour Result

A computed aggregation, not a stored entity.

| Metric | Calculation |
|---|---|
| selection_count | Number of votes selecting the colour |
| overall_selection_share | selection_count / total_votes * 100 |
| appearances | Number of Pair Prompts in which the colour was displayed |
| pairwise_win_percentage | selection_count / appearances * 100 |

When appearances or selections are zero, the corresponding percentage MUST be `0.0`. Percentage
rounding MUST use a documented rule and MUST not change underlying counts.

## Relationships and Lifecycle

- A Pair Prompt contains two distinct Colours.
- A Vote refers to one selected Colour and one unselected Colour.
- A submitted pair transitions from pending to accepted or rejected; an accepted pair cannot accept
  another Vote.
- Database failures leave no Vote record and return an actionable error.
