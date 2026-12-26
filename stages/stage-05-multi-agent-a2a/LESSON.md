# Stage 05: Multi-Agent Topologies & A2A Protocols

> **Analogy:** Like a kitchen brigade (prep chef, line cook, expediter) passing standardized order tickets instead of shouting across the room.

## Why this matters
Single agents hit context limits. Swarms divide and conquer, but raw text handoffs cause catastrophic context drift.

## What to learn
- Agent-to-Agent (A2A) handoffs, typed state passing, supervisor vs. mesh networks, consensus voting, CRDTs.

## Hands-on practice (this folder's `lab.py`)
Build a 3-agent swarm (Researcher, Coder, Reviewer) that passes strictly typed state objects and resolves conflicts via weighted voting.

### Run it
```bash
python3 stages/stage-05-multi-agent-a2a/lab.py
pytest stages/stage-05-multi-agent-a2a/test_lab.py
```

## Playground tweak to try
- Adjust the vote weights in `resolve_conflict()` and see which proposal wins.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 5 (Multi-Agent Topologies & A2A). Compare raw text handoffs vs typed state tickets using our Researcher/Coder/Reviewer lab."
