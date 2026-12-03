# Lab 1: Install, First Task, and Context Handling
**Duration:** 35 minutes | **Difficulty:** Introductory | **Module:** 1

## About the Course Project
All six labs use one small codebase, `sample-app/`: **Legacy Orders**, a Python order-processing module (about 60 lines). It reserves stock, prices orders, stores them and prints a revenue summary. It has no tests, no documentation, and bugs you will find yourself. Read `sample-app/README.md` for the full story and what each lab does with it.

**Today's goal:** learn to change an unfamiliar, untested codebase safely with Claude Code: understand it, test it, fix it, and keep the work recoverable.

**How Claude Code works, in one minute:** Claude Code runs on *your* machine. For each request it sends the model your prompt, your CLAUDE.md, the conversation so far and the list of tools it may use. The model replies with text or a request to use a tool, such as "read this file" or "run this command". Claude Code checks permissions, runs the tool locally, and sends the result back. That loop repeats until the task is done. Only what ends up in the conversation is sent to the model, which is why Module 2 is about managing it.

## Objectives
- Install and authenticate Claude Code
- Create a trimmed CLAUDE.md
- Delegate a first task with explore → plan → implement
- Inspect context usage

## Prerequisites
- Python 3.9+, Git (Node 22+ only if you install via npm). Windows: WSL or Git for Windows
- A Claude subscription or Console API key
- This course's `sample-app/` copied to your workspace: `cp -r sample-app ~/orders && cd ~/orders && git init && git add -A && git commit -m "baseline"`

## Exercise 1.1: Install and Authenticate
Pick the line for your OS:
```bash
# macOS / Linux / WSL
curl -fsSL https://claude.ai/install.sh | bash
# Windows PowerShell
irm https://claude.ai/install.ps1 | iex
# Windows (WinGet)
winget install Anthropic.ClaudeCode
# Any OS with Node 22+
npm install -g @anthropic-ai/claude-code
```
```bash
claude --version
cd ~/orders && claude
```
> **Windows:** the labs use bash-style commands (`cp -r`, `for` loops, `!rm`, pipes to `tail`). Use **WSL** or install **Git for Windows** (Git Bash). Without Git for Windows, Claude Code uses PowerShell instead, and those commands need translating.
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

## Troubleshooting Setup
| Problem | Try |
|---------|-----|
| `claude: command not found` | Open a **new** terminal (PATH updates need it). Re-run the installer. On macOS/Linux check `~/.local/bin` is on your PATH. |
| Login page never opens, or loops | Run `claude` again and copy the URL it prints into your browser. Behind a corporate proxy, ask your instructor about the API-key option. |
| `npm: command not found`, or Node too old | Skip npm and use the native installer line for your OS. npm needs Node 22+. |
| `npm install -g` permission error | Do not use `sudo`. Use the native installer instead. |
| Windows: `cp` or `git` not recognized | Use **WSL**, or install **Git for Windows** and open **Git Bash**. |
| `python` not found | Try `python3`. On Windows install Python from python.org and tick "Add to PATH". |
| `git commit` says "Please tell me who you are" | `git config --global user.name "Your Name"` and `git config --global user.email you@example.com` |
| Claude Code asks permission for everything | Expected. Approve what you recognize. |
| Anything else | Run `claude doctor` and show your instructor the output. |
