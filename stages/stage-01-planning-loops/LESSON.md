# Stage 01: Autonomous Planning & Reasoning Loops

> **Analogy:** Like a GPS that recalculates immediately when a road is closed instead of driving straight into the detour sign.

## Why this matters
Linear ReAct loops fail on complex tasks. True autonomy requires the ability to abandon a failing strategy and replan mid-flight.

## What to learn
- Plan-and-Execute, Tree of Thoughts, recursive self-correction, reflection nodes, dynamic backtracking.

## Hands-on practice (this folder's `lab.py`)
Build an agent that drafts a 5-step plan, executes step 1, critiques the output, and dynamically rewrites steps 2-5 before proceeding.

### Run it
```bash
python3 stages/stage-01-planning-loops/lab.py
pytest stages/stage-01-planning-loops/test_lab.py
```

## Playground tweak to try
- Try changing the failure trigger inside `critique_output()` and watch steps 2-5 adapt.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 1 (Autonomous Planning & Reasoning Loops) like a friendly mentor. Start with the GPS analogy, walk me through our lab's 5-step replanning flow, then quiz me with 2 short questions."
