# Stage 11: Swarm FinOps & Cost Kill-Switches

> **Analogy:** Like a circuit breaker on your electrical panel — it trips before your toaster burns down the house.

## Why this matters
A runaway agent in a `while True` loop can drain a $10k API budget in an hour. FinOps guardrails are non-negotiable.

## What to learn
- Token budgeting per task, loop depth tracking, model cascading, semantic caching, spend caps.

## Hands-on practice (this folder's `lab.py`)
Wire a cost kill-switch that instantly halts any agent loop projected to exceed $0.50 and gracefully degrades the task to a cheaper, smaller model.

### Run it
```bash
python3 stages/stage-11-finops-killswitch/lab.py
pytest stages/stage-11-finops-killswitch/test_lab.py
```

## Playground tweak to try
- Change `max_budget_usd` from `0.50` to `0.10` and watch the loop cascade down to the cheaper model.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 11 (Swarm FinOps & Cost Kill-Switches). Explain model cascading + hard spend caps in plain English, and show me one formula to estimate loop cost."
