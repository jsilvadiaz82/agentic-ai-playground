# Stage 03: Durable Execution & State Machines

> **Analogy:** Like a video game autosave before a boss fight — if the power cuts out, you respawn right at the door, not level 1.

## Why this matters
`while True` loops die in production. Enterprise agents must be durable, resumable and crash-proof.

## What to learn
- Temporal.io, LangGraph, state serialization, checkpointing, exponential backoff, crash recovery.

## Hands-on practice (this folder's `lab.py`)
Build a multi-day workflow that pauses for a human Slack approval, survives a complete server restart and resumes from the exact node.

### Run it
```bash
python3 stages/stage-03-durable-execution/lab.py
pytest stages/stage-03-durable-execution/test_lab.py
```

## Playground tweak to try
- Inspect the saved checkpoint JSON file created between run 1 (pause/crash) and run 2 (resume).

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 3 (Durable Execution & State Machines). Use the video game save-point analogy and walk me through how our lab survives a restart at `await_slack_approval`."
