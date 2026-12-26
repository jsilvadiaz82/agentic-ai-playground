---
name: verify
description: Verify the Agentic AI Playground repo before declaring any change complete. Runs all 12 standalone labs and the pytest suite.
---
# Verify

Run both checks from the repository root and report the actual command output:

1. **Run all 12 standalone labs (no API keys required):**
   ```bash
   set -e
   for f in stages/stage-*/lab.py; do
     echo "=== $f ==="
     python3 "$f"
   done
   ```
2. **Run the full test suite:**
   ```bash
   pytest -v
   ```
3. **Check JSON/YAML config validity:**
   ```bash
   python3 -m json.tool .agents/environment.json > /dev/null
   ```
