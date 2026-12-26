# Stage 06: Agentic Memory & Latent State

> **Analogy:** Like packing for a trip by folding a whole closet into a carry-on cheat sheet — keep what you need, leave the rest.

## Why this matters
Infinite context bankrupts you and confuses the model. Agents must actively summarize, forget and recall only what matters.

## What to learn
- Episodic compression, working scratchpads, semantic vector eviction, cross-session state restoration.

## Hands-on practice (this folder's `lab.py`)
Build a memory engine that compresses a huge active session into a compact state snapshot and restores it on a completely different worker.

### Run it
```bash
python3 stages/stage-06-agentic-memory/lab.py
pytest stages/stage-06-agentic-memory/test_lab.py
```

## Playground tweak to try
- Lower `max_tokens` in `compress_session()` to watch semantic eviction drop low-priority noise first.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 6 (Agentic Memory & Latent State). Explain episodic compression vs infinite context, and ask me what should be evicted first in a noisy chat log."
