# OSS Triage Copilot
An onboarding and triage assistant for open-source repositories. It answers questions about unfamiliar code and cites the exact files, lines, issues and PRs behind each answer.
## The problem
Contributors and maintainers lose hours working out how a feature span a codebase, whether a bug has already been reported, and how to reproduce it an fix it.

#### Principles 
- Grounded: Cited paths and line ranges are checked against the index before they are shown.
- Human in the loop: Nothing is posted to GitHub without explicit approval.
- Measured: retrieval and model changes are compared on accuracy, latency and cost.


## Run it
Needs Python 3.10+, Node 18+ and Git

``` bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
git clone https://github.com/repo/...
export GITHUB_TOKEN=...
python indexer.py ../../repo
export GEMINI_API_KEY=....
uvicorn main:app --reload
```

In a second terminal: cd ftontend && npm install && npm run dev, then open http://localhost:5173
Tests: cd backend && pytest

### How it works
question --> code search + issue search --> prompt with numbered lines --> Gemini --> Citation Check --> UI

### Limits
- One repo at a time, indexed from the command line
- Python and Markdown only; Markdown before the first heading is skipped.
- Issue comments and PR diffs are not indexed
- Progress stream step by step; the answer arrives in one piece
- Meant for local use: no authentication
- Free-tire Demini content may be used by Google, so use public repos

### RoadMap
- V2: Tool calling investigation loop, reproduction checklists, draft replies that need approval.
- V3: Benchmark from closed issues and their fix PRs; compare retrieval and models on accuracy, latency and cost.
