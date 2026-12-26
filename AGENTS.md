# AGENTS.md

## Hybrid Workflow (GitHub + Google Drive)
- **GitHub (`jsilvadiaz82/agentic-ai-playground`)**: All code, Python labs, pytest suites, lesson markdown, and tutor prompts.
- **Google Drive (`Agentic AI Engineering - NotebookLM Pack`)**: NotebookLM-ready Google Docs and any large future media/audio overviews.
  - Folder ID: `1PYpKXpGTOb1sd2WXFgBdBj_61ekiKTQs`
  - URL: https://drive.google.com/drive/folders/1PYpKXpGTOb1sd2WXFgBdBj_61ekiKTQs
- **NotebookLM Notebook**: https://notebook.google.com/notebook/06142cba-3c9a-40c6-82b4-7a69c7d53213

## Verification
Before claiming any change is complete, follow `.agents/skills/verify/SKILL.md` (CI runs automatically on push via `.github/workflows/ci.yml`):
```bash
pytest -v
```
Every stage lab should also run standalone with Python 3.11+ stdlib (`python3 stages/stage-XX-.../lab.py`) without requiring paid API keys.

## Learning Style
Keep every `LESSON.md` and NotebookLM source ADHD-friendly: start simple, one idea at a time, analogy first, practical command before theory, tables/bullets over walls of text.
