# Lab 2: Optimize a Large-Codebase Task and Measure Tokens
**Duration:** 30 minutes | **Difficulty:** Intermediate | **Module:** 2

## Objectives
Measure token usage before and after applying context-management techniques.

## Setup
Use the Lab 1 workspace (`~/orders`). To simulate a larger codebase, run:
```bash
for i in $(seq 1 40); do cp orders/pricing.py orders/legacy_copy_$i.py; done
git add -A && git commit -qm "bulk filler"
```
(These files are filler. Delete them with `git revert HEAD` at the end.)

## Exercise 2.1: Baseline (naive approach)
1. Start a fresh session: `claude`.
2. Prompt: `Look through the whole project and tell me where discounts are calculated and whether they are correct.`
3. Run `/context` and `/usage` (`/cost` is an alias). Record in the table below.

## Exercise 2.2: Optimized approach
1. `/clear`.
2. Add this orientation map to CLAUDE.md:
   ```
   ## Architecture
   - orders/pricing.py: price, discount, tax math (the only real logic; legacy_copy_* are filler, ignore)
   ```
3. Scoped prompt: `Read only orders/pricing.py. Is apply_discount correct for percent given as 0-100? Reply in 3 bullets.`
4. Run `/context` and `/usage`. Record.

## Exercise 2.3: Compact and Filter
1. Do 3 more small questions in the same session.
2. Run `/compact keep only conclusions about pricing.py`.
3. Run `/context`. Record.
4. Run: `!python -m orders.main 2>&1 | tail -5` and note that only 5 lines entered the context.

## Results Table
| Step | Context tokens | Cost | Notes |
|------|---------------|------|-------|
| Baseline | | | |
| Optimized | | | |
| After /compact | | | |

## Verification
- [ ] Optimized run used fewer tokens than baseline
- [ ] You can name the 3 techniques that mattered most

## Challenge (optional)
Rewrite a weak prompt of your own using goal / scope / constraints / verification, and compare the answers.
