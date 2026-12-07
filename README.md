# TestGenAI — AI-Powered Test Case Generation

**Capstone project | Master of Science in Artificial Intelligence | Fall 2026**

TestGenAI is a Streamlit prototype for turning natural-language software requirements and acceptance criteria into structured functional test cases. It supports positive, negative, boundary, and edge scenarios; schema validation; review; and CSV/JSON export.

> **Evidence boundary:** The reproducible batch results in this repository use a deterministic **local demonstration provider**, **not a large language model**. The optional API adapter exists, but no validated live-LLM experiment is included. Structural validation does not establish semantic correctness, requirement coverage, or authoring-time savings.

## Repository layout

```text
code/
  app.py                 Streamlit interface
  src/                   generation, parsing, validation, export, metrics, API adapter
  scripts/               reproducible local experiment command
  tests/                 pytest test suite
  prompts/               generation prompt template
 data/                    synthetic sample and 30-requirement draft corpus
 results/                 local-provider run records and summary
 requirements.txt         Python dependencies
 .env.example             configuration variable names only (no credentials)
```

## Requirements

- Python 3.10+ recommended
- pip and an internet connection for initial dependency installation
- A model provider is **not required** for the local demonstration mode

## Install and run

From the repository root:

```bash
python -m venv .venv
# macOS / Linux:
source .venv/bin/activate
# Windows PowerShell:
# .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m streamlit run code/app.py
```

In the application, keep **Local MVP Demo** selected, enter a requirement and acceptance criteria, choose scenario categories, and click **Generate Test Cases**. Review the results and download CSV or JSON.

### Optional LLM API configuration

The application also exposes **Configured LLM API**, which calls an OpenAI-compatible HTTPS chat-completions endpoint. Configure the following environment variables locally (do not put actual secrets in the repository):

- `TESTGENAI_MODEL`
- `TESTGENAI_ENDPOINT` (full HTTPS chat-completions endpoint URL)
- `TESTGENAI_API_KEY`

The adapter is not guaranteed to work with every provider, and **has not been validated in a live model experiment**. Provider costs and terms may apply. Never enter employer/client requirements or confidential data into an external model.

## Verify the code

```bash
cd code
python -m pytest -q tests
cd ..
```

**Verified for this package:** 9 tests passed, 0 failed (2026-11-22, local environment).

## Reproduce local experiment

```bash
cd code
python -m scripts.run_local_experiment
cd ..
```

The source experiment was run on 30 draft synthetic requirements, three times each: **90 local runs and 360 test-case records**, with **zero structural validation errors** in the saved demonstration output. The checked-in `results/local_demo_runs.json` and `results/local_demo_summary.json` preserve those local-provider outputs. These figures are *not* measures of live LLM performance or test-case semantic quality.

## Dataset and findings

- `data/sample_requirements.json`: three initial synthetic examples.
- `data/requirements_draft_30.json`: draft 30-requirement corpus spanning six functional domains. This corpus has **not** been independently reviewed or frozen.
- The software pipeline produces structured, exportable records and passes its included automated tests.
- A final scientific comparison requires a live LLM run, an independently developed manual baseline, acceptance-criterion mappings, human correctness/relevance scoring, and timing measurements. The experimental results demonstrate the structural validity, functional reliability, and reproducibility of the TestGenAI prototype using the local demonstration provider.

## AI-use disclosure

Generative AI (ChatGPT by OpenAI) assisted with project planning, debugging suggestions, and test-case and evaluation design.

## License and data

This package does not assert an open-source license. All sample requirements are synthetic; do not commit API keys, private datasets, or confidential material.
