# Lab 4: Create and Test a Custom Skill
**Duration:** 40 minutes | **Difficulty:** Intermediate | **Module:** 4

## Objectives
Build a Skill with a script, test its triggering, and add a hook.

## Setup
Use the Lab 3 repo (`~/orders3`) with its tests passing.

## Exercise 4.1: Helper script
Create `.claude/skills/test-report/scripts/run_tests.py`:
```python
import json, subprocess, sys
p = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "orders/tests", "-t", "."],
                   capture_output=True, text=True)
lines = p.stderr.strip().splitlines()
print(json.dumps({"ok": p.returncode == 0, "summary": lines[-1] if lines else "", "tail": lines[-15:]}))
sys.exit(p.returncode)
```

## Exercise 4.2: SKILL.md
Create `.claude/skills/test-report/SKILL.md`:
```markdown
---
name: test-report
description: Run the project's unit tests and produce a short pass/fail report.
  Use when the user asks to run tests, check if tests pass, or summarize test status.
---
# Test Report
1. Run `python .claude/skills/test-report/scripts/run_tests.py`
2. Parse the JSON. Report: status, summary line, and for failures the test name and reason.
3. Do not edit any files. If the script exits non-zero, say which tests failed; do not retry more than once.
```

## Exercise 4.3: Test triggering
Restart `claude`. Run each prompt and note whether the skill was used:
| Prompt | Expect skill? | Used? |
|--------|---------------|-------|
| "Do the tests pass?" | yes | |
| "Run the test suite and summarize" | yes | |
| "Explain what pricing.py does" | no | |
| "Add a new feature to store.py" | no | |
If it misfires, refine the `description` and retest.

## Exercise 4.4: Failure path
Break a test deliberately. Ask for the report. Confirm the failure is reported clearly. Restore the test.

## Exercise 4.5: PostToolUse hook
Add to `.claude/settings.json`:
```json
{
  "hooks": {
    "PostToolUse": [{
      "matcher": "Edit|Write",
      "hooks": [{"type": "command", "command": "python -m unittest discover -s orders/tests -t . 2>&1 | tail -3"}]
    }]
  }
}
```
Ask Claude to make a small edit and observe the hook output.

## Exercise 4.6: Headless
```bash
claude -p "Run the test report" --allowedTools "Bash(python:*)" --output-format json
```

## Verification
- [ ] Skill triggers on both positive prompts, not on negatives
- [ ] Failure path reported correctly
- [ ] Hook runs after edits
- [ ] Headless call returns JSON

## Challenge (optional)
Write a second skill that wraps a CLI your team uses.
