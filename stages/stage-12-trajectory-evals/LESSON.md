# Stage 12: Trajectory Evals & Shadow Swarms

> **Analogy:** Like grading a math test for showing your work — getting the right final number by guessing wrong steps still fails.

## Why this matters
Final-answer evals hide where the agent went rogue. You must grade the exact sequence of actions to ensure safe autonomy.

## What to learn
- Step-level grading, golden DAGs, CI regression gates, shadow traffic routing, LLM-as-a-judge.

## Hands-on practice (this folder's `lab.py`)
Build a CI pipeline that shadow-routes 5% of production traffic to a new agent version, diffs the tool-call trajectories silently and blocks the merge on deviation.

### Run it
```bash
python3 stages/stage-12-trajectory-evals/lab.py
pytest stages/stage-12-trajectory-evals/test_lab.py
```

## Playground tweak to try
- Mutate one tool call inside `candidate_v2_trace` and watch the CI gate block the merge.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 12 (Trajectory Evals & Shadow Swarms). Why do final-answer evals miss dangerous behavior? Walk me through our 5% shadow-router lab and give me a graduation quiz."
