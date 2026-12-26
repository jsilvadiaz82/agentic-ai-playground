# NotebookLM Tutor Setup Guide

## 2-Click Import
1. Open [NotebookLM](https://notebooklm.google.com) and click **New Notebook**.
2. Click **Add source → Google Drive**, pick the folder **Agentic AI Engineering - NotebookLM Pack**, and select the stage Docs (all 12 or one at a time).

## Master Tutor Prompt (Paste First)
> "You are my ADHD-friendly Agentic AI Engineering tutor. Teach me ONE stage at a time from my uploaded sources. For each stage:
> 1. Start with a 1-sentence analogy.
> 2. Give me the single runnable command from my GitHub repo (`agentic-ai-playground`).
> 3. Walk me through 3 bullet points of how it works.
> 4. Give me 1 tiny code tweak to try and 2 quick quiz questions.
> Keep answers short, punchy, and practical — no walls of text."

## Audio Overview Prompt (Optional Podcast)
> "Turn this stage into a crisp 5-minute conversation explaining the real-world failure it prevents, the analogy, and what happens when I run `lab.py`."

## Per-Stage Tutor Prompts

### Stage 01: Autonomous Planning & Reasoning Loops
> Teach me Stage 1 (Autonomous Planning & Reasoning Loops) like a friendly mentor. Start with the GPS analogy, walk me through our lab's 5-step replanning flow, then quiz me with 2 short questions.

### Stage 02: Computer Use & GUI Automation
> Teach me Stage 2 (Computer Use & GUI Automation). Explain Set-of-Mark prompting simply, show how DOM -> X/Y click mapping works in our lab, and give me 1 mini-challenge.

### Stage 03: Durable Execution & State Machines
> Teach me Stage 3 (Durable Execution & State Machines). Use the video game save-point analogy and walk me through how our lab survives a restart at `await_slack_approval`.

### Stage 04: Dynamic Tool Forging & Discovery
> Teach me Stage 4 (Dynamic Tool Forging & Discovery). Explain why hardcoding tools breaks down, how AST validation keeps forged code safe, and quiz me on MCP routing.

### Stage 05: Multi-Agent Topologies & A2A Protocols
> Teach me Stage 5 (Multi-Agent Topologies & A2A). Compare raw text handoffs vs typed state tickets using our Researcher/Coder/Reviewer lab.

### Stage 06: Agentic Memory & Latent State
> Teach me Stage 6 (Agentic Memory & Latent State). Explain episodic compression vs infinite context, and ask me what should be evicted first in a noisy chat log.

### Stage 07: Human-in-the-Loop & Delegation
> Teach me Stage 7 (Human-in-the-Loop & Delegation). Walk me through confidence routing and the 50-action digest pattern, then give me a real-world business example.

### Stage 08: Sandboxed Execution & MicroVMs
> Teach me Stage 8 (Sandboxed Execution & MicroVMs). Explain why prompt rules aren't security boundaries and how our lab's AST + timeout + rollback cage works.

### Stage 09: Self-Healing & Automated Debugging
> Teach me Stage 9 (Self-Healing & Automated Debugging). Show me the tight error -> reflect -> rewrite -> retry loop, and why retry limits matter.

### Stage 10: Agentic Security & Tool Poisoning
> Teach me Stage 10 (Agentic Security & Tool Poisoning). Explain indirect prompt injection with a simple story, then quiz me on how to spot poisoned tool outputs.

### Stage 11: Swarm FinOps & Cost Kill-Switches
> Teach me Stage 11 (Swarm FinOps & Cost Kill-Switches). Explain model cascading + hard spend caps in plain English, and show me one formula to estimate loop cost.

### Stage 12: Trajectory Evals & Shadow Swarms
> Teach me Stage 12 (Trajectory Evals & Shadow Swarms). Why do final-answer evals miss dangerous behavior? Walk me through our 5% shadow-router lab and give me a graduation quiz.
