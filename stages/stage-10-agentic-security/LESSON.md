# Stage 10: Agentic Security & Tool Poisoning

> **Analogy:** Like a security scanner at the airport checking every package coming *into* the building, not just trusting the delivery truck.

## Why this matters
Agents are only as secure as the tools they call. A poisoned database row can hijack the agent's entire reasoning chain.

## What to learn
- Indirect prompt injection, MCP sanitization, confused deputy attacks, rug pulls, shadowing.

## Hands-on practice (this folder's `lab.py`)
Deploy a sanitization proxy that strips malicious markdown and hidden instructions from tool outputs before they enter the agent's context window.

### Run it
```bash
python3 stages/stage-10-agentic-security/lab.py
pytest stages/stage-10-agentic-security/test_lab.py
```

## Playground tweak to try
- Add your own sneaky prompt-injection string to `test_lab.py` and verify the proxy strips it.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 10 (Agentic Security & Tool Poisoning). Explain indirect prompt injection with a simple story, then quiz me on how to spot poisoned tool outputs."
