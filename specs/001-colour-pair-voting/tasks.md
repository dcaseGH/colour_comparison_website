# Tasks: Colour Pair Voting

**Input**: Design documents from `/specs/001-colour-pair-voting/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Test-first development is required by the constitution and acceptance scenarios.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create the Flask application structure in app/__init__.py, app.py, templates/, static/, and tests/
- [x] T002 Create requirements.txt with Flask, Flask-SQLAlchemy, pytest, and their pinned compatible versions
- [x] T003 [P] Create a Flask test configuration and SQLite test fixture in tests/conftest.py
- [x] T004 [P] Configure pytest and development commands in pyproject.toml

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**Warning**: No user story work can begin until this phase is complete.

- [x] T005 Define the ten configured Colour records, including id, unique name, and unique `#RRGGBB` hex_value, in app/models.py with constraints from data-model.md
- [x] T006 Define the Vote model with id, selected_colour_id, unselected_colour_id, unique submission_id, and created_at in app/models.py with constraints from data-model.md
- [x] T007 Implement SQLite database initialization and ten-colour seed validation in app/__init__.py and app/models.py
- [x] T008 Implement shared database error handling and an accessible non-sensitive error response in app/routes.py
- [x] T009 [P] Create base Jinja layout and shared status markup in templates/base.html
- [x] T010 [P] Add responsive focus and status styles in static/styles.css
- [x] T011 [P] Document the base run and test commands in specs/001-colour-pair-voting/quickstart.md

**Checkpoint**: Foundation ready; user story implementation can now begin.

---

## Phase 3: User Story 1 - Vote for a Preferred Colour (Priority: P1) MVP

**Goal**: Display a balanced-random pair and persist exactly one preference.

**Independent Test**: Open `/`, submit one vote, verify one persisted Vote, and confirm a new distinct pair appears.

### Tests for User Story 1

> Write these tests first and ensure they fail before implementation.

- [x] T012 [P] [US1] Test pair uniqueness and balanced appearance counts in tests/test_pairing.py
- [x] T013 [P] [US1] Test `GET /` contract, submission ID, and two distinct accessible colour controls in tests/test_votes.py
- [x] T014 [P] [US1] Test successful `POST /vote`, persisted Vote fields, and repeated submission conflict in tests/test_votes.py
- [x] T015 [P] [US1] Test database failure returns an error and creates no false success or Vote in tests/test_votes.py

### Implementation for User Story 1

- [x] T016 [P] [US1] Implement balanced-random pair selection and transient Pair Prompt fields in app/pairing.py
- [x] T017 [P] [US1] Implement single-use submission tokens and pair membership validation in app/pairing.py
- [x] T018 [US1] Implement `GET /` and `POST /vote` per contracts/http-api.md in app/routes.py
- [x] T019 [US1] Implement transactional Vote creation for Vote.selected_colour_id, Vote.unselected_colour_id, and unique Vote.submission_id in app/models.py using data-model.md field constraints
- [x] T020 [US1] Create accessible pair voting controls and success/error status markup in templates/vote.html
- [x] T021 [US1] Integrate US1 behavior and verify successful, duplicate, and database-failure paths with pytest

**Checkpoint**: User Story 1 is complete and independently testable as the MVP.

---

## Phase 4: User Story 2 - Review Voting Results (Priority: P2)

**Goal**: Display selection counts and both overall and pairwise percentages for all ten colours.

**Independent Test**: Seed known votes, open `/results`, and verify counts, overall shares, and pairwise percentages.

### Tests for User Story 2

- [x] T022 [P] [US2] Test Colour Result calculations and zero-value behavior in tests/test_results.py
- [x] T023 [P] [US2] Test `GET /results` renders all ten colours and persisted totals in tests/test_results.py
- [x] T024 [P] [US2] Test empty results and database-unavailable results behavior in tests/test_results.py

### Implementation for User Story 2

- [x] T025 [P] [US2] Implement computed Colour Result selection_count, overall_selection_share, appearances, and pairwise_win_percentage in app/results.py using data-model.md
- [x] T026 [US2] Implement `GET /results` and database-failure handling in app/routes.py
- [x] T027 [US2] Create the ten-row results page with empty state and rounded percentage labels in templates/results.html
- [x] T028 [US2] Integrate US2 with persisted Vote records and verify refreshed totals in tests/test_results.py

**Checkpoint**: User Stories 1 and 2 work independently and together.

---

## Phase 5: User Story 3 - Use the Site with a Keyboard or Small Screen (Priority: P3)

**Goal**: Make voting and results fully usable by keyboard and assistive technology on desktop and mobile viewports.

**Independent Test**: Complete one vote and open results using keyboard-only interaction at desktop and narrow viewports.

### Tests for User Story 3

- [x] T029 [P] [US3] Test accessible names, status announcements, and visible-focus CSS hooks in tests/test_accessibility.py
- [x] T030 [P] [US3] Test vote and results pages at desktop and narrow viewport sizes in tests/test_accessibility.py

### Implementation for User Story 3

- [x] T031 [P] [US3] Ensure vote and results use semantic landmarks, accessible names, and status regions in templates/base.html, templates/vote.html, and templates/results.html
- [x] T032 [US3] Add responsive, contrast-safe layouts and visible focus styles in static/styles.css
- [x] T033 [US3] Prevent colour-only meaning and include text labels or patterns for every result in templates/vote.html and templates/results.html
- [x] T034 [US3] Run keyboard and narrow-viewport accessibility validation and correct failures in tests/test_accessibility.py

**Checkpoint**: All user stories are independently functional and accessible.

---

## Phase N: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T035 [P] Add concise application setup and run documentation in README.md
- [x] T036 [P] Add unit coverage for configuration validation and exact ten-colour setup in tests/test_pairing.py
- [x] T037 Run the full pytest suite and resolve regressions in tests/
- [x] T038 Verify database persistence, duplicate protection, and result refresh using specs/001-colour-pair-voting/quickstart.md
- [x] T039 Run an accessibility smoke check for keyboard and narrow viewports across / and /results
- [x] T040 Confirm local startup and both routes complete under the MVP response target in app.py and app/routes.py

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies; can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion; blocks all user stories.
- **User Stories (Phase 3+)**: All depend on Foundational completion. They may proceed in priority order or parallel.
- **Polish (Final Phase)**: Depends on all selected user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational; no dependency on other stories.
- **User Story 2 (P2)**: Can start after Foundational; integrates with Vote data from US1 but remains testable with seed data.
- **User Story 3 (P3)**: Can start after Foundational; shares templates and styles with US1/US2.

### Within Each User Story

- Tests MUST be written and fail before implementation.
- Models before services.
- Services before endpoints.
- Core implementation before integration.
- Each story is complete before its checkpoint is declared.

---

## Parallel Execution Examples

### User Story 1

```text
Run T012, T013, T014, and T015 together because they are independent test files.
Run T016 and T017 together because they modify different service responsibilities in app/pairing.py.
Run T020 with T018 only after the Pair Prompt and Vote contracts are established.
```

### User Story 2

```text
Run T022 and T023 together for result calculation and route coverage.
Run T025 after T022 establishes the expected metric formulas.
Run T026 and T027 in parallel after the Contract and model boundaries are stable.
```

### User Story 3

```text
Run T029 and T030 together because they cover semantics and viewport behavior.
Run T031, T032, and T033 in parallel across templates and styles after test failures are recorded.
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup.
2. Complete Phase 2: Foundational.
3. Complete Phase 3: User Story 1.
4. STOP and validate that a visitor can complete one vote and that database persistence is correct.
5. Demonstrate or deploy the MVP before continuing.

### Incremental Delivery

1. Setup and foundational infrastructure.
2. Add User Story 1 and validate voting persistence.
3. Add User Story 2 and validate both result metrics.
4. Add User Story 3 and validate accessibility across viewports.
5. Run the Polish phase and quickstart validation.

### Parallel Team Strategy

1. Team completes Setup and Foundational together.
2. After Foundational:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories integrate only after shared models and routes are stable.

---

## Notes

- [P] tasks are in different files or have no dependency on incomplete tasks.
- [Story] labels map tasks to their independent user-story increments.
- Constrained fields are cited to data-model.md in implementing tasks.
- Test tasks precede implementation in each story and must fail before implementation.
