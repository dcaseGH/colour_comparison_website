# Feature Specification: Colour Pair Voting

**Feature Branch**: `[001-colour-pair-voting]`

## Clarifications

### Session 2026-12-17

- Q: Should each result show overall selection share, pairwise win percentage, or both? → A: Both metrics
- Q: How should the site choose each new pair of colours? → A: Random pairs with balanced appearances

**Created**: 2026-12-17

**Status**: Draft

**Input**: User description: "Make a locally hosted website. Pairs of colours are drawn from a set of 10 and displayed. The user clicks a button to vote for their preferred one. A database records answers. A page exists to display results"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Vote for a Preferred Colour (Priority: P1)

A visitor opens the voting page and sees two different colours from a set of ten. The visitor selects
their preferred colour using a clear button, and the site confirms that the vote was recorded before
presenting another pair.

**Why this priority**: Recording a preference is the central value of the feature; no results or
other workflow is useful if visitors cannot vote.

**Independent Test**: Open the voting page, compare a pair, select one colour, and verify that the
vote is accepted and the next pair is shown.

**Acceptance Scenarios**:

1. **Given** the voting page is open and two colours are available, **When** the visitor selects
   one colour, **Then** the site records exactly one preference and confirms success.
2. **Given** a vote is recorded successfully, **When** the confirmation finishes, **Then** the next
   pair contains two different colours selected randomly from the set of ten while keeping colour
   appearances balanced.
3. **Given** the database is unavailable, **When** the visitor attempts to vote, **Then** the visitor
   sees an actionable error and the vote is not falsely reported as recorded.

---

### User Story 2 - Review Voting Results (Priority: P2)

A visitor opens a results page and sees the number of selections, overall selection share, and
pairwise win percentage for each of the ten colours. Results are understandable without submitting
a vote.

**Why this priority**: A visible results page completes the feedback loop and demonstrates that votes
have been collected.

**Independent Test**: Cast known votes and open the results page to verify that totals and percentage
values reflect the submitted preferences.

**Acceptance Scenarios**:

1. **Given** at least one vote has been recorded, **When** the visitor opens the results page,
   **Then** all ten colours appear with their recorded vote totals and relative preferences.
2. **Given** no votes have been recorded, **When** the visitor opens the results page, **Then** the
   page shows zeros and a clear message that there are no results yet.
3. **Given** new votes are submitted, **When** the visitor refreshes the results page, **Then** the
   totals reflect the latest recorded votes.

---

### User Story 3 - Use the Site with a Keyboard or Small Screen (Priority: P3)

A visitor uses the site on a mobile or desktop device and can identify, select, and confirm either
colour with a keyboard or assistive technology.

**Why this priority**: The core interaction must remain usable across common devices and input methods.

**Independent Test**: Complete one vote using only the keyboard at a desktop and a mobile viewport,
then open the results page without pointer input.

**Acceptance Scenarios**:

1. **Given** the voting page has keyboard focus, **When** the visitor tabs to a colour button,
   **Then** the button has a visible focus indicator and an accessible colour name.
2. **Given** the results page is open on a narrow viewport, **When** the page is displayed,
   **Then** all ten result entries remain readable without horizontal scrolling.
3. **Given** a vote or error occurs, **When** the page updates, **Then** assistive technology receives
   an understandable status announcement.

---

### Edge Cases

- A pair must never contain the same colour twice.
- Pair selection must keep the number of appearances across colours within one of each other.
- The set must always contain exactly ten distinct colours.
- Repeated visitor submissions must not increment the vote count more than once per selected button
  action.
- If a recording operation fails or times out, no success state is shown and the visitor can retry.
- The results page must handle partial or unavailable results without displaying stale totals as
  current.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST provide a locally hosted web experience for colour voting and results.
- **FR-002**: The system MUST maintain a configured set of exactly ten distinct colours.
- **FR-003**: The voting page MUST display exactly two colours from the set for each prompt.
- **FR-004**: The system MUST ensure that the two colours in a prompt are distinct and choose them
  randomly while keeping total appearances across the ten colours within one of each other.
- **FR-005**: The visitor MUST be able to submit exactly one preference for the displayed pair.
- **FR-006**: The system MUST persist each accepted vote and associate it with the selected colour and
  the paired, unselected colour.
- **FR-007**: The system MUST reject or report a duplicate submission caused by repeated activation
  of the same vote action.
- **FR-008**: The system MUST expose a results page that shows vote totals for all ten colours.
- **FR-009**: The results page MUST show each colour's selection count, percentage of all submitted
  selections, and wins divided by appearances in pairs, with zero values for colours that have no
  selections or appearances.
- **FR-010**: The system MUST provide a success confirmation after an accepted vote and an actionable
  error when a vote cannot be recorded.
- **FR-011**: The voting and results interfaces MUST support keyboard and assistive technology use.
- **FR-012**: The interface MUST identify colours with text or accessible names in addition to visual
  appearance.
- **FR-013**: The system MUST remain usable on desktop and mobile viewport sizes.
- **FR-014**: Results MUST refresh when the results page is opened or refreshed so displayed totals
  correspond to persisted votes.

### Key Entities *(include if feature involves data)*

- **Colour**: One of the ten configured colours; represented by a stable name and visual value.
- **Vote**: A recorded preference; identifies the selected colour, the paired unselected colour, and
  the time it was accepted.
- **Colour Result**: An aggregated view of a colour's vote count and preference share.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: A first-time visitor can start at the voting page and complete a vote in under 30
  seconds.
- **SC-002**: 95 out of 100 repeated voting actions produce exactly one persisted vote and do not
  create duplicates.
- **SC-003**: The results page always lists all ten configured colours and accurately reflects every
  accepted vote after refresh.
- **SC-004**: Overall selection shares sum to 100 percent within one percentage point when rounded;
  pairwise percentages are calculated only from appearances and any rounding is visibly labeled.
- **SC-005**: Keyboard-only and mobile viewport usability checks pass for the voting and results flows.
- **SC-006**: When database recording fails in testing, 100 percent of tested attempts show an error
  and do not display a false success state.

## Assumptions

- The MVP does not require accounts, identities, or access control.
- Visitors may submit multiple votes in separate actions.
- The ten colours are configured before launch; their exact visual values are an implementation
  detail but must remain distinct and accessible.
- Pair prompts are selected randomly while balancing colour appearances; all pairs contain two
  distinct colours.
- The locally hosted deployment is available on one local network or workstation at a time.
- No historical retention, moderation, deletion, or export behavior is required for the MVP.
