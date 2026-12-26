# Stage 04: Dynamic Tool Forging & Discovery

> **Analogy:** Like a mechanic who reads a machine's manual, 3D-prints the exact wrench needed, tests it on a scrap bolt, and puts it in the toolbox.

## Why this matters
Hardcoding tools doesn't scale. The ultimate agent writes its own hands based on the environment it encounters.

## What to learn
- OpenAPI/Swagger parsing, AST generation, sandbox testing, MCP (Model Context Protocol) dynamic routing.

## Hands-on practice (this folder's `lab.py`)
Build an agent that reads raw, unstructured API documentation, writes its own Python tool wrapper, tests it in a sandbox and adds it to its registry.

### Run it
```bash
python3 stages/stage-04-dynamic-tool-forging/lab.py
pytest stages/stage-04-dynamic-tool-forging/test_lab.py
```

## Playground tweak to try
- Feed a different raw API doc string into `forge_tool_from_doc()` and watch the registry grow.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 4 (Dynamic Tool Forging & Discovery). Explain why hardcoding tools breaks down, how AST validation keeps forged code safe, and quiz me on MCP routing."
