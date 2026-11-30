# Instructor Notes

## Before class
- Confirm every participant can authenticate Claude Code (subscription seat or API key); test org network/proxy rules for `claude.ai` and `api.anthropic.com`.
- Verify the commands and slash commands on slides against the current Claude Code version (`claude --version`, `/help`): the tool evolves quickly (especially `/rewind`, skills, hooks, agents).
- Distribute `sample-app/`. Each lab says how to copy it and `git init`.
- Run the labs yourself once; note token numbers for Lab 2 to share expected ranges.

## Timing and pacing
- Teaching blocks are 12–20 min; each ends with a lab callout slide. Teaching always precedes the lab.
- Lab 3 is the longest. The day has no float; skip steps marked optional if a module runs long.

## Per-module tips
1. **Fundamentals:** Live-demo `/init` on the sample app and show how long a bad CLAUDE.md is. Emphasize permissions.
2. **Context:** Make participants record real numbers. Expect big savings from scoping the prompt and `/clear`. Show MCP definitions' cost in `/context` if a server is installed.
3. **SDLC:** Seeded bugs: (1) apply_discount treats percent as fraction; (2) mutable default in `add_order`; (3) off-by-one pagination; (4) `summary` divides by zero on empty; (5) `reserve` partially decrements on failure; (6) float/rounding of totals. Let Claude find them before revealing. Stress failing-test-first.
4. **Skills:** Most failures are bad `description` fields. Have pairs swap skills and try to break triggering.
5. **Checkpoints:** Make the Bash limitation concrete (Exercise 5.3 step 5). Reinforce git + PROGRESS.md.
6. **Multi-agent:** Compare cost honestly; for the small task, a single session often wins. That is the lesson.

## Common issues
- Login loop behind proxy → use API key or Bedrock/Vertex per org policy.
- `/rewind` doesn't undo files changed *only* by shell commands (files Claude already edited are restored) → use git.
- Skill not triggering → restart `claude` after creating skills; tighten description; check path `.claude/skills/<name>/SKILL.md`.
- Sub-agents not listed → `/agents`; file must have valid frontmatter.
- Participants' numbers differ → model/version differences; compare relative change only.

## Outline coverage
Every outline bullet maps to a slide or lab; context window slides state 200K as in the outline, and note that larger windows exist on some models/plans.
