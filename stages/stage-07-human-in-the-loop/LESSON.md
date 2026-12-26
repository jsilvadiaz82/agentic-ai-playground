# Stage 07: Human-in-the-Loop & Delegation

> **Analogy:** Like an executive assistant who handles routine mail, but puts all risky contracts in one morning folder instead of knocking 50 times.

## Why this matters
Enterprises won't adopt agents that spam humans or make unchecked high-stakes moves. Trust requires mathematical containment.

## What to learn
- Confidence routing, blast radius containment, async webhooks, audit trails, escalation logic.

## Hands-on practice (this folder's `lab.py`)
Build a middleware that groups 50 low-confidence agent actions into a single daily digest for human review instead of interrupting the workflow 50 times.

### Run it
```bash
python3 stages/stage-07-human-in-the-loop/lab.py
pytest stages/stage-07-human-in-the-loop/test_lab.py
```

## Playground tweak to try
- Change `confidence_threshold` from `0.85` to `0.95` and check how the daily digest grows.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 7 (Human-in-the-Loop & Delegation). Walk me through confidence routing and the 50-action digest pattern, then give me a real-world business example."
