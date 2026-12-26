# Stage 08: Sandboxed Execution & MicroVMs

> **Analogy:** Like a chemistry glovebox — you can mix volatile liquids inside, safely sealed away from your face and the room.

## Why this matters
Letting an LLM run code on your host machine is a breach waiting to happen. Sandboxes are the physical cage for stochastic output.

## What to learn
- E2B, gVisor, WebContainers, Docker-in-Docker, network egress blocking, AST validation.

## Hands-on practice (this folder's `lab.py`)
Build an isolated execution environment where agent-generated code runs with zero internet access, strict CPU/time limits, and automated rollback on failure.

### Run it
```bash
python3 stages/stage-08-sandboxed-execution/lab.py
pytest stages/stage-08-sandboxed-execution/test_lab.py
```

## Playground tweak to try
- Try passing `import urllib.request` or an infinite loop to `SandboxRunner.run()` and watch it get blocked.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 8 (Sandboxed Execution & MicroVMs). Explain why prompt rules aren't security boundaries and how our lab's AST + timeout + rollback cage works."
