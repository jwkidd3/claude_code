# Sample App: Legacy Orders

## What it is
A small order-processing module for a made-up shop. It reserves stock, prices an order (discount and tax), stores it, and prints a revenue summary. Python 3.9+, standard library only, about 60 lines in five files.

It stands in for the code most teams actually inherit: it works well enough to run, nobody remembers writing it, it has **no tests and no documentation**, and it contains **bugs you must find yourself**.

## Why you are using it
Every lab in this course works on this same app, so you build up one realistic story instead of six toy exercises:

| Lab | What you do to the app |
|-----|------------------------|
| 1 | Install Claude Code, create a CLAUDE.md, and make a first small change |
| 2 | Measure how much context a task costs, then reduce it |
| 3 | Document the code, find and fix its bugs (test first), review and refactor |
| 4 | Package your test workflow as a Skill and a hook |
| 5 | Run a multi-step migration with checkpoints and recovery |
| 6 | Add input validation using planner, executor and reviewer sub-agents |

**Goal for the day:** by Lab 6 you should be able to take an unfamiliar, untested codebase and change it safely with Claude Code: understand it, test it, fix it, and keep the work recoverable.

## Layout
```
orders/
  pricing.py    price, discount and tax math
  inventory.py  stock reservation
  store.py      order storage and listing
  report.py     revenue summary
  main.py       place() and a small demo
  tests/        empty: you write the tests
```

## Run it
```bash
python -m orders.main        # prints a revenue summary
```
Run the tests (once you have written some):
```bash
python -m unittest discover -s orders/tests -t .
```

## Starting a lab
Each lab starts from a clean copy so earlier labs cannot break later ones:
```bash
cp -r sample-app ~/orders && cd ~/orders
git init && git add -A && git commit -m "baseline"
```
The `git init` step matters: Claude Code and several labs rely on git to undo and compare changes.

## Check your first run
`python -m orders.main` should print one line starting `orders=1`. If the revenue figure looks wrong to you, good. Finding out why is Lab 3.
