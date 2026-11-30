# Lab 1: Install, First Task, and Context Handling
**Duration:** 35 minutes | **Difficulty:** Introductory | **Module:** 1

## Objectives
- Install and authenticate Claude Code
- Create a trimmed CLAUDE.md
- Delegate a first task with explore → plan → implement
- Inspect context usage

## Prerequisites
- Node 22+ (npm install) or the native installer, Python 3.9+, Git
- A Claude subscription or Console API key
- This course's `sample-app/` copied to your workspace: `cp -r sample-app ~/orders && cd ~/orders && git init && git add -A && git commit -m "baseline"`

## Exercise 1.1: Install and Authenticate
```bash
npm install -g @anthropic-ai/claude-code    # or: curl -fsSL https://claude.ai/install.sh | bash
claude --version
cd ~/orders && claude
```
Complete the login. Run `/status` and note the model and account.

## Exercise 1.2: Create CLAUDE.md
1. Run `/init`.
2. Open the generated `CLAUDE.md`. Delete anything generic or obvious; keep the run command, test command, and layout.
3. Add one line under **Gotchas**: `pricing.apply_discount takes percent as 0-100`.

## Exercise 1.3: First Task (Explore → Plan → Implement)
1. **Explore:** `Explain how place() in orders/main.py processes an order. Don't edit anything.`
2. Press `Shift+Tab` until you reach **plan mode**. Prompt: `Plan how to make report.summary safe for an empty order list.`
3. Review the plan, approve it, and let Claude implement.
4. Run `python -m orders.main` and `git diff`.

## Exercise 1.4: Inspect Context
1. Run `/context`. Record the totals for: system, tools, CLAUDE.md, messages.
2. Run `/usage` (`/cost` is an alias).
3. Run `/clear`, then `/context` again. What changed?

## Verification
- [ ] `claude --version` works
- [ ] CLAUDE.md exists and is under ~30 lines
- [ ] `report.summary([])` no longer raises ZeroDivisionError
- [ ] You can explain what each `/context` category means

## Discussion
What would you put in CLAUDE.md that Claude could not discover by itself?
