# Lab 6 (Assignment 5): TDD, BDD & Refactoring

- **Student Name:** Joud Mouzad Kassem
- **Student ID:** 192300468
- **Course:** Agile Software Engineering (SET 312)

---

## 1. TDD Git Log (One Commit per Cycle)

```text
ce6e752 refactor: part C & task C2 - SOLID invoice policies and SiblingPolicy
bd72337 feat: part B & task B1 - BDD registration feature and behave steps
785c081 test: task A1 - cover dropping unregistered course (100% coverage)
5354288 test: rule 4 - drop removes course
59e3542 test: rule 3 - cannot register same course twice
6a88d9d test: rule 2 - cannot go over 18 hours
9f1318c test: rule 1 - register adds hours
```

---

## 2. Task A1: Coverage Report (100%) & One-Sentence Answer

Command run in `lab6/`:
```text
python -m pytest --cov=registration --cov-report=term-missing
```

Output:
```text
Name              Stmts   Miss  Cover   Missing
-----------------------------------------------
registration.py      19      0   100%
-----------------------------------------------
TOTAL                19      0   100%
5 passed in 0.06s
```

**Does 100% coverage prove the code is correct?**  
No—100% statement coverage only proves every line was executed at least once, not that all edge cases, boundary conditions, or business requirements were asserted correctly.

---

## 3. Task B1: BDD (`registration.feature` + `behave` Output)

`lab6/features/registration.feature` includes the 3 original scenarios, the 3-row `Scenario Outline`, and the new `Scenario: Drop a registered course` matched by `@when('the student drops "{code}"')` in `lab6/features/steps/registration_steps.py`.

Command run in `lab6/`:
```text
python -m behave
```

Output:
```text
1 feature passed, 0 failed, 0 skipped
7 scenarios passed, 0 failed, 0 skipped
28 steps passed, 0 failed, 0 skipped
```

---

## 4. Task C1: Code Smells Table (`legacy_invoice.py`)

| Smell | Where | Principle it breaks |
| :--- | :--- | :--- |
| Long `if/elif` chain on `kind` | Loop body + after loop in `make_invoice` | **OCP:** adding a new student type requires editing `make_invoice`. |
| Magic numbers (`1200`, `0.5`, `2000`, `5000`) | Inside `if/elif` branches | **Readability / Maintainability:** business rates are unnamed and scattered. |
| Mixed responsibilities (calculates, formats, writes disk, prints) | Entire `make_invoice` function | **SRP:** multiple reasons to change inside one function. |
| Direct disk I/O (`open(...)` without `with` or abstraction) | File-writing block in `make_invoice` | **DIP:** depends directly on the filesystem instead of an injected writer abstraction. |
| Per-course loop for a total-hours fee | `for code in student.courses:` loop | **Simplicity / DRY:** repeats rate multiplication per course when only `total_hours` is needed. |

---

## 5. Task C2: SOLID Refactoring & `SiblingPolicy` (Before vs. After)

| Measure | Before (`legacy_invoice.py`) | After (`invoice.py`) |
| :--- | :--- | :--- |
| Cyclomatic complexity of `make_invoice` (Ruff `C901`) | `6` | `1` (`ruff check --select C901 --config "lint.mccabe.max-complexity=1" invoice.py` passed) |
| Tests passing (`python -m pytest -q` in `lab6/`) | `7` (before `FakeWriter` & `SiblingPolicy`) | `10` (includes `FakeWriter` DIP test + `SiblingPolicy` 25% discount) |
| Add a `"sibling"` discount type | Edit two `if/elif` chains | Add `SiblingPolicy` class + 1 entry in `POLICIES` (no edit to `make_invoice`) |
| Test without writing files | Not possible | Yes, using `FakeWriter` |

---

## 6. Part D: Three Gherkin Scenarios for Team Story (Practice Quiz Bank — Idea #5)

Saved in [team-story-scenarios.feature](file:///C:/Users/Administrator/.gemini/antigravity/scratch/Agile-Project-review/docs/lab6/team-story-scenarios.feature):

- **Story:** As a student, I want to take a random 10-question practice quiz on published questions so that I can revise a topic and review my score and explanations.
- **Scenario 1 (Happy path):** Student takes a 10-question quiz on `SET312` week 6 when >= 10 published questions exist, receiving 10 unique questions, a whole-percent score, and explanations.
- **Scenario 2 (Refused / error):** Student is refused a quiz on `SET999` week 2 when fewer than 10 published questions exist (`"needs at least 10 published questions"`).
- **Scenario 3 (Edge / outline):** `Scenario Outline` verifying half-up whole-percent rounding on an 8-question quiz (`1 -> 13%`, `4 -> 50%`, `8 -> 100%`).
