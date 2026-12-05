# EU Mobile Robot Regulations

A local retrieval-augmented generation (RAG) prototype for English questions about selected EU provisions relevant to warehouse automated guided vehicles (AGVs) and autonomous mobile robots (AMRs). The Streamlit interface displays source excerpts or rule-based comparisons alongside citations. The source panel shows the archived provision, its version, and a link to the official publication.

## Semester project submission

- [PDF report](report/semester-project-report.pdf)
- [Word report](report/semester-project-report.docx)
- [Markdown report](report/semester-project-report.md)

The report contains the design, evaluation, and appendices. To run the prototype separately, follow the instructions below. The repository includes the prepared corpus, source snapshots, question sets, and evidence archive.

The prototype supports regulatory research and demonstration. Its corpus and applicability checks cover selected scenarios. Review the cited provision and the product facts before using a result to make a compliance decision.

## Quick start on Windows

Use PowerShell, Git, Python 3.13, and [Ollama](https://ollama.com/). The verified environment uses Python 3.13.14 and the versions in [requirements-lock.txt](requirements-lock.txt).

```powershell
git clone --branch submission --config core.autocrlf=false https://github.com/karaktao/rag.git
Set-Location rag

py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt

ollama pull qwen3:4b
.\.venv\Scripts\python.exe -m streamlit run app.py --server.headless true
```

Open [the local app](http://127.0.0.1:8501). The repository configuration binds Streamlit to the loopback interface. Ollama must be running at `127.0.0.1:11434`. If it is not already running, start `ollama serve` in a separate terminal before pulling the model or launching the app.

Run commands from the repository root so the application can load its corpus, configuration, and stylesheet. The clone option preserves the source snapshots byte for byte on Windows so their pinned SHA-256 checks also pass when rebuilding the corpus. If dependencies and the model have already been downloaded, local retrieval, inference, and reading archived text can run offline. Opening the official source links requires a connection. To disable Ollama cloud features, set `OLLAMA_NO_CLOUD=1` in the environment that starts the Ollama service.

### Try a question

1. Select **Extended** and ask: *Under Directive 2006/42/EC Annex VII A, for how long must the technical file be available?*
2. Open the citation to highlight the excerpt in the **Source text** panel. The panel shows the provision identifier and consolidated version.
3. Ask *What does Regulation (EU) 2023/1230 say?* to see how the app explains that requested legislation falls outside the selected index.

The command-line interface can retrieve provisions without Ollama. Some `ask` queries use rules and others use the model.

```powershell
.\.venv\Scripts\python.exe -X utf8 -m rag_app.cli retrieve --profile machinery "2006/42/EC Annex I 3.3.3"
.\.venv\Scripts\python.exe -X utf8 -m rag_app.cli ask --profile extended "Under Annex I General Principles, how does the risk assessment address intended use and foreseeable misuse?"
```

## Corpus and configuration

| Corpus | Indexed provisions | Coverage |
|---|---:|---|
| `machinery` | 61 | Selected provisions from Machinery Directive 2006/42/EC. |
| `extended` | 75 | The same machinery provisions plus 14 provisions from the EMC Directive 2014/30/EU and the Low Voltage Directive 2014/35/EU. |

The three indexed snapshots use the 30 May 2026 English consolidations. The snapshot of Regulation (EU) 2023/1230 is archived for reference outside both retrieval configurations. See the [corpus documentation](corpus/README.md) for the selection, official source links, and version information.

| Environment variable | Default | Purpose |
|---|---|---|
| `CORPUS_PROFILE` | `extended` | Initial corpus selection. The web interface also lets the user switch profiles. |
| `LLM_BACKEND` | `ollama` | Select `ollama` or `api`. |
| `LLM_MODEL` | `qwen3:4b` in Ollama mode | Model identifier. Set an explicit model in API mode. |
| `TOP_K` | `5` | Base ranking cut-off. Linked provisions can extend the candidate list. Accepts integers from 1 through 8. |

Set variables in the shell that launches the app. [.env.example](.env.example) lists the available settings.

### Optional cloud API backend

Set `LLM_BACKEND=api`, `LLM_MODEL`, `API_BASE_URL` (including `/v1` if required), and `API_KEY` in the launch environment. The endpoint must support OpenAI-compatible chat completions with structured responses. `API_JSON_MODE` defaults to `schema`. Use `object` for providers that support JSON objects only. In this mode, the application sends the question and selected evidence to the configured endpoint. The evaluation reported below used local Ollama.

## How it works

The same answer service supports the web app, CLI, and evaluation runner. Retrieval normalises regulation and provision references, ranks provisions with exact lookup and BM25, and can retain linked provisions. After checking corpus coverage and retrieved evidence, the service either returns a rule-based result for a supported applicability question or selects source passages using targeted rules or the local model. The answer service validates model-selected passage identifiers against the supplied evidence. The interface renders the corresponding archived text.

| Location | Role |
|---|---|
| [app.py](app.py), [ui.css](ui.css) | Streamlit search, result display, and source panel. |
| [rag_app/](rag_app/) | Retrieval, scope checks, answer construction, provider adapters, and CLI. |
| [corpus/](corpus/) | Pinned EUR-Lex snapshots, prepared indexes, and rebuild scripts. |
| [eval/](eval/), [tests/](tests/) | Reference questions, evaluation runners, and automated checks. |
| [report/](report/) | Final report, figures, and the archived evidence used in the report. |

## Verify and reproduce

Run the software tests and the local model integration smoke test:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m eval.smoke_ui
```

The smoke test checks an Ollama-backed answer, citation selection, and the missing-legislation response with the Python process restricted to loopback networking.

To reproduce the English evaluation, create fresh output paths:

```powershell
New-Item -ItemType Directory -Path runs -Force | Out-Null
$runStamp = Get-Date -Format 'yyyyMMdd-HHmmss'

.\.venv\Scripts\python.exe -m eval.run --profile extended --retrieve-only --output "runs/retrieval-$runStamp.jsonl"
.\.venv\Scripts\python.exe -m eval.run --profile extended --backend ollama --model qwen3:4b --output "runs/baseline-$runStamp.jsonl"
.\.venv\Scripts\python.exe -m eval.corpus_qa_30 --english-only --output "runs/exploratory-english-$runStamp.jsonl"
```

Use `--question Q05` with `eval.run` or `--question T05` with `eval.corpus_qa_30` to run a single case. The retrieval-only run measures expected provision coverage. Use the reference requirements and archived passages to review answer completeness and citation support. A matching response state or source reference does not by itself establish answer completeness.

The prepared indexes are included in Git. For a reproducibility check, rebuild them from the archived snapshots:

```powershell
.\.venv\Scripts\python.exe -B corpus/build_machinery_corpus.py
.\.venv\Scripts\python.exe -B corpus/build_electrical_emc_corpus.py
```

If a rebuild reports a snapshot hash mismatch on Windows, check the checkout's line endings with `git ls-files --eol -- corpus/sources`. Use a fresh clone with `--config core.autocrlf=false` if Git changed the archived XHTML to CRLF.

## Evaluation evidence and limitations

The 5 December 2026 retest recorded **10/10** English baseline responses meeting their reference requirements, **9/9** applicable questions retaining all required provisions, and **27/27** displayed excerpts matching the archived source text. The development snapshot also passed **62** automated tests. The English submission branch passed **57** automated tests. Its test suite omits the five language-specific cases exercised in the development snapshot. The archived runs preserve the historical results. The [submission checks](report/evidence/submission-verification.md) record the fresh build, local UI smoke test, and baseline runner results for this branch. These measures describe the tested cases. The excerpts count measures source traceability, while the case-level assessment covers the expected answer points.

English boundary tests identified limits in assigning product facts to the correct device, interpreting rating ranges and dates, and covering compound questions. A rule-based applicability response can return before the system answers a second part of a question. The corpus is limited to the selected document versions, and the evaluation concerns English inputs.

- [5 December retest report](report/prototype-test-report-2026-12-05.md)
- [Archived English evaluation evidence and snapshot provenance](report/evidence/README.md)
- [Verification history](eval/verification.md), including earlier development runs. The evidence archive identifies the retained records used by the report.

New runs are written under the Git-ignored `runs/` directory. The report's selected evidence is stored separately under `report/evidence/`.