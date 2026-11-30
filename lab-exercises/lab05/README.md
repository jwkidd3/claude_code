# Lab 5: Multi-Step Task with Checkpoint Recovery
**Duration:** 35 minutes | **Difficulty:** Advanced | **Module:** 5

## Objectives
Run a long task driven by a progress file; recover from a derailment with `/rewind` and git; resume after `/clear`.

## Setup
Lab 3 repo with tests passing (`~/orders3`). Create a branch: `git switch -c migrate`.

## Exercise 5.1: Progress file
Create `PROGRESS.md`:
```markdown
# Goal
Migrate orders/ to Decimal-based money with no behavior change beyond rounding to cents.
# Steps
- [ ] 1. Characterization tests for pricing (current rounded outputs)
- [ ] 2. Introduce orders/money.py with helper to_decimal()/quantize()
- [ ] 3. Convert pricing.py to Decimal
- [ ] 4. Convert report.py and main.py; update tests
# Done
# Gotchas
```
Add to CLAUDE.md: `Read PROGRESS.md first. After each step: run tests, commit, tick the box, add notes.`

## Exercise 5.2: Run steps 1–2
```
Do step 1 only. Run tests, commit, update PROGRESS.md. Then stop.
```
Then step 2 the same way.

## Exercise 5.3: Derail and rewind
1. Prompt: `Do step 3, but also rewrite every module to use dataclasses and rename all functions.` Let it make edits.
2. Press `Esc Esc` → choose the prompt before the derailment → **Restore code and conversation**.
3. Check `git status` and the tests.
4. Re-prompt: `Do step 3 only. Don't rename anything.`
5. Now delete a file Claude has not edited using a shell command (`!rm orders/report.py`) and try `/rewind`. Does it restore? Recover with `git restore orders/report.py`. What does this tell you about checkpoint limits?

## Exercise 5.4: Context reset and resume
1. Update PROGRESS.md, commit, run `/clear`.
2. Prompt: `Continue from PROGRESS.md.` Verify Claude picks up at step 4 with no other help.

## Exercise 5.5 (optional): Headless step with constraints
```bash
claude -p "Do any remaining step in PROGRESS.md, run tests, commit, update the file" \
  --allowedTools "Edit" "Bash(python -m unittest:*)" "Bash(git add:*)" "Bash(git commit:*)" \
  --max-turns 20
```

## Verification
- [ ] 4 steps ticked, each with its own commit
- [ ] `git log --oneline` shows the sequence
- [ ] You recovered once with `/rewind` and once with git
- [ ] Tests pass

## Discussion
Where would you put checkpoints (commits) if each step took 2 hours?
