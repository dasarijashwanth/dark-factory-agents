# Dark Factory

3 agents: Planner, Builder, Checker. Secret task ready.

A small Python pipeline that turns a goal into a checked result in three steps, with one agent responsible for each step.

## How it works

1. **Planner** (`Planner.plan`) takes a goal and returns three steps: `design:<goal>`, `build:<goal>`, and `test:<goal>`.
2. **Builder** (`Builder.build`) takes those steps and returns an artifact with the steps, a `built` status, and a feature count equal to the number of steps.
3. **Checker** (`Checker.check`) verifies the artifact: it passes only when the status is `built` and the feature count is greater than zero.

The `run(goal)` helper in `agents.py` wires the three together and returns a dictionary with the `goal`, `plan`, `artifact`, and whether it `passed` the check.

## Run

```bash
python app.py "my app"
```

Or call the pipeline directly from Python:

```python
from agents import run

print(run("my app"))
```

## Test

```bash
python -m pytest tests -q
```

## Project layout

- `agents.py` — the Planner, Builder, and Checker agents, plus the `run` helper
- `app.py` — command-line entry point that runs the pipeline with your arguments
- `tests/` — unit tests for the agents and the `run` helper

## Status

Under development. The current agents are intentionally minimal so the plan → build → check flow can be tested end to end before each stage grows real behavior.
