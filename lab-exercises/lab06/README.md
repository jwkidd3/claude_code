# Lab 6: Design and Implement a Multi-Agent Workflow
**Duration:** 35 minutes | **Difficulty:** Advanced | **Module:** 6

## Objectives
Build a planner → executor → reviewer workflow with sub-agents and shared state files.

## Setup
Fresh copy of `sample-app/`: `cp -r sample-app ~/orders6 && cd ~/orders6 && git init && git add -A && git commit -m baseline`
Task for the workflow: *add input validation to `place()` (non-empty items, qty > 0, price >= 0) with tests.*

## Exercise 6.1: Define sub-agents
Create `.claude/agents/planner.md`:
```markdown
---
name: planner
description: Reads code and writes an implementation plan. Use before multi-file changes.
tools: Read, Grep, Glob, Write
---
Explore the code. Write plan.md: numbered steps, files to touch, test strategy, risks.
Do not edit source files.
```
Create `.claude/agents/executor.md` (tools: Read, Edit, Write, Bash, Grep, Glob): implements **one** plan step, runs tests, appends results to `findings.md`.
Create `.claude/agents/reviewer.md` (tools: Read, Grep, Glob, Bash): reviews `git diff` against `plan.md`, writes severity-ranked findings to `review.md`. Never edits source.
Verify they load (ask Claude to list its sub-agents, or run `/agents`).

## Exercise 6.2: Run the pipeline
In the main session (orchestrator):
```
Use the planner sub-agent for the validation task. Show me plan.md.
```
Review and edit the plan. Then:
```
For each step in plan.md, use the executor sub-agent one at a time. Commit after each green step.
Then use the reviewer sub-agent on the full diff.
```

## Exercise 6.3: Handle review findings
Read `review.md`. Fix valid issues (via executor or directly). Note any finding that was wrong.

## Exercise 6.4 (optional): Parallel fan-out
```
In parallel, use three sub-agents (Agent tool) to summarize
pricing.py, inventory.py, and store.py in 5 bullets each.
```
Observe: how much of the main context did they consume vs. reading the files directly?

## Exercise 6.5 (optional): Measure cost
Run the same validation task in one plain session (`git switch` to a new branch from baseline). Compare `/usage` for both runs.

| Approach | Tokens/Cost | Quality notes |
|----------|-------------|---------------|
| Multi-agent | | |
| Single session | | |

## Verification
- [ ] plan.md, findings.md, review.md exist and are meaningful
- [ ] Tests pass; validation covers the three rules
- [ ] Reviewer had read-only source access
- [ ] (Optional) Cost comparison filled in

## Discussion
For this task size, did sub-agents pay off? What task size would change your answer?
