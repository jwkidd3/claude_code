# Lab 3: Legacy Orders — Document, Fix, Test, Review, Refactor
**Duration:** 55 minutes | **Difficulty:** Intermediate | **Module:** 3

## Objectives
Apply Claude Code to a legacy codebase: documentation, bug fixing, test generation, review, refactoring.

## Setup
Fresh copy of `sample-app/` (no filler): `cp -r sample-app ~/orders3 && cd ~/orders3 && git init && git add -A && git commit -m baseline`

## Exercise 3.1: Document (8 min)
```
Read orders/ and write docs/ARCHITECTURE.md: purpose of each module, public
functions with units, and a "Suspected issues" list. Do not modify source.
```
Review the suspected issues. There are **six** seeded bugs. How many did Claude find?

## Exercise 3.2: Bug fix with failing test first (12 min)
Bug: `order_total([{"price":10,"qty":1}], discount=10)` returns a negative number.
```
1. Write a failing unittest in orders/tests/test_pricing.py with the expected value
   (10 * 0.90 * 1.0825 = 9.74 rounded).
2. Run it and show me it fails for the right reason.
3. Explain root cause, make the smallest fix, rerun.
```
Commit.

## Exercise 3.3: Remaining bugs (15 min; bug 5 is optional)
Repeat the loop (test → fail → fix → commit) for each:
1. `store.add_order` — mutable default `db=[]` shared state
2. `store.list_orders` — page 1 starts at index 9 instead of 0
3. `report.summary` — ZeroDivisionError on empty list
4. `inventory.reserve` — partial reservation: if the 2nd item is out of stock, the 1st stays decremented
5. `pricing.order_total` — float totals; round to 2 decimals consistently

Hint: ask Claude to *look for* the bug in each file before telling it the answer, then compare.

## Exercise 3.4: Review in a fresh session (10 min)
```bash
git diff <baseline-commit> | claude -p "Review for bugs, missing tests, and risks. Rank by severity with file:line."
```
Address any valid findings.

## Exercise 3.5: Refactor safely (10 min)
Ask Claude to extract an `OrderStore` class replacing the module-level database. Rule: no behavior change; all tests stay green. Commit separately from bug fixes.

## Verification
- [ ] `python -m unittest discover -s orders/tests -t .` passes
- [ ] At least one test per bug, each written to fail before the fix
- [ ] Bug fixes and the refactor are in separate commits
- [ ] docs/ARCHITECTURE.md exists

## Discussion
Did any generated test pass before the fix? What does that tell you about it?
