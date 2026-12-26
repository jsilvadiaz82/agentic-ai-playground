# Stage 09: Self-Healing & Automated Debugging

> **Analogy:** Like a smart thermostat that notices a blown fuse, reads the fault code, switches to backup, and stops retrying if it keeps tripping.

## Why this matters
Agents will write broken code. The differentiator is an agent that can read the error and fix itself in a tight loop.

## What to learn
- Stack trace parsing, compiler error reflection, Sentry log ingestion, auto-rewriting, retry limits.

## Hands-on practice (this folder's `lab.py`)
Build an agent that reads its own Python stack traces, understands the variable state at failure, rewrites the code and retries without human intervention.

### Run it
```bash
python3 stages/stage-09-self-healing/lab.py
pytest stages/stage-09-self-healing/test_lab.py
```

## Playground tweak to try
- Test `self_heal()` with a `KeyError` or `ZeroDivisionError` snippet and inspect the parsed traceback.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 9 (Self-Healing & Automated Debugging). Show me the tight error -> reflect -> rewrite -> retry loop, and why retry limits matter."
