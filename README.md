# Mobile robot regulatory Q&A

A local proof of concept for selected EU provisions relevant to warehouse AGVs
and AMRs. The repository uses the existing versioned EUR-Lex corpus. The UI
includes legal sources and excerpts from the local corpus.
The model selects exact source passages. The application assembles the displayed
text from the archived corpus and handles supported scope checks in code.

## Setup on Windows

Run the following PowerShell commands from the project directory.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m pip install -e ".[test]"
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m rag_app.cli retrieve --profile machinery "2006/42/EC Annex I 3.3.3"
```

## Model backends

### Local Ollama

Install Ollama, then download the model while connected. The application uses
the local model and the loopback address `127.0.0.1:11434`.

```powershell
ollama pull qwen3:4b
$env:LLM_BACKEND = 'ollama'
$env:LLM_MODEL = 'qwen3:4b'
.\.venv\Scripts\python.exe -m rag_app.cli ask "Under Directive 2006/42/EC Annex VII A, for how long must the technical file be available?"
.\.venv\Scripts\python.exe -m streamlit run app.py --server.headless true
```

Open [the local app](http://127.0.0.1:8501). For offline use, download the model
and dependencies first. Ollama can be started with `OLLAMA_NO_CLOUD=1` for
local-only mode. Set it in the shell that starts `ollama serve` before starting
the application. The official source buttons require connectivity. The locally
stored English excerpts are displayed in the offline UI.
Run `python -m eval.smoke_ui` from the virtual environment to verify two UI
paths while the Python process is restricted to loopback networking.

For a quick demonstration, ask how long the technical file must be available
under Directive 2006/42/EC Annex VII A. Select the result title to highlight
the corresponding passage in the Source text panel.
Then ask what Regulation (EU) 2023/1230 says. The coverage message should
identify the missing legislation.

### Cloud API

Provide an OpenAI-compatible chat-completions base URL, a model with structured
output support, and a key via the environment. The API receives the question and
retrieved excerpts. Example PowerShell configuration:

```powershell
$env:LLM_BACKEND = 'api'
$env:LLM_MODEL = '<provider-model-id>'
$env:API_BASE_URL = '<provider-base-URL-including-v1-if-required>'
$env:API_KEY = '<provider-key>'
.\.venv\Scripts\python.exe -m streamlit run app.py --server.headless true
```

`API_JSON_MODE=schema` is the default. Set it to `object` if the provider
supports JSON-object mode only. Local validation runs in both cases.
See `.env.example` for variable names. Set them in the shell launching the app.

## Evaluation

```powershell
.\.venv\Scripts\python.exe -m eval.run --profile machinery --retrieve-only --output runs/machinery.jsonl
.\.venv\Scripts\python.exe -m eval.run --profile extended --retrieve-only --output runs/extended.jsonl
.\.venv\Scripts\python.exe -m eval.run --profile extended --backend ollama --model qwen3:4b --replay runs/extended.jsonl --output runs/ollama-4b.jsonl
```

The runner writes to new output files and flushes each case. Use `--question Q05`
to run selected cases and `--replay` to reuse evidence candidates across models.
Review the selected passages and calculated scope results against
`reference_claims` and `reference_urls`. Retrieval coverage and answer status
are measurable in code. The passage selection and its completeness still
require review.

| Requirement | Verification |
| --- | --- |
| Correct provision identification | Q01–Q09, check required clause coverage and citation IDs |
| Conditions, exceptions, and source traceability | Q03, Q05, Q06, Q08, compare each claim with its source |
| Missing product facts and corpus coverage | Q09 and Q10, review status and stated gaps |
| Local operation | Run the Ollama backend and open the local source panel |

## Design

`corpus` loads pinned JSONL; `retrieval` performs exact lookup and in-memory
BM25. `coverage` checks supported references and the machinery-law changeover,
and compares explicit LVD voltage ratings with bounds read from Article 1.
`service` builds the evidence pack and resolves model-selected passage IDs to
source text. Explicit unsupported acts or provisions and ambiguous references
return evidence-gap messages. The CLI, UI, and evaluation runner all use the
same service. `machinery` includes 61 machinery provisions and `extended`
includes 14 additional EMC and low-voltage provisions. The 2023/1230 snapshot is
available for reference in the corpus but is outside both retrieval configurations.

See [prototype verification](eval/verification.md) for the recorded runs and limitations.

The question set is written for English queries, matching the underlying
English source text. The application addresses selected source-grounded questions
for a research demonstration.
