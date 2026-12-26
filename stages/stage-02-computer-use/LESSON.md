# Stage 02: Computer Use & GUI Automation

> **Analogy:** Like putting sticky-note numbers on every button of a cluttered control panel so a blindfolded helper knows exact coordinates to press.

## Why this matters
80% of enterprise software has no API. Agents that can 'see' and click like a human unlock massive automation surface area.

## What to learn
- DOM parsing, Set-of-Mark prompting, coordinate mapping, screenshot diffing, Playwright/Puppeteer integration.

## Hands-on practice (this folder's `lab.py`)
Build a vision-agent that navigates a legacy web portal with zero APIs by parsing the DOM, taking screenshots and mapping clicks to X/Y coordinates.

### Run it
```bash
python3 stages/stage-02-computer-use/lab.py
pytest stages/stage-02-computer-use/test_lab.py
```

## Playground tweak to try
- Add a new button to `MOCK_DOM` and verify `compute_click_center()` maps it to the right `(x, y)`.

## Copy-paste NotebookLM Tutor Prompt
> "Teach me Stage 2 (Computer Use & GUI Automation). Explain Set-of-Mark prompting simply, show how DOM -> X/Y click mapping works in our lab, and give me 1 mini-challenge."
