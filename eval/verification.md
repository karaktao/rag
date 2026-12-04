# Prototype verification

## Setup and evaluation

Run paths below refer to local evaluation outputs. The [README](../README.md#evaluation)
shows how to generate new runs.

Windows, Python 3.13, Ollama 0.40.21, Qwen3 4B (model ID `359d7dd4bcda`).
Ollama reported CPU inference. Both corpus profiles use the same in-memory
BM25 and exact-reference configuration at Top-K 5. Prompt versions 1.3 and 1.4 use the
named provisions and selected cross-references for exact matches. Other
queries use the first three ranked records. The local model evaluation
replays the extended profile's recorded candidate sequence.

Turn the three software requirements into separate observations:

- **Retrieval coverage** checks whether the list contains every required
  clause for each question. Q10 has no indexed reference clause and is evaluated
  as a coverage-limit question.
- **Answer correctness and citation support** require comparing every material
  claim with the actual excerpt and the reference claims. A valid identifier is
  a structural check.
- **Uncertainty handling** checks Q09 for missing product information and Q10
  for missing legislation.

## Retrieval comparison

| Profile | Full candidate coverage | Full selected coverage | Missing evidence |
| --- | ---: | ---: | --- |
| Machinery, 61 provisions | 5 / 9 | 5 / 9 | Q06–Q09 require provisions from the two supplemental directives |
| Extended, 75 provisions | 9 / 9 | 9 / 9 | None among the nine cases with required evidence |

The first extended run missed LVD Annex II on Q08. Article 1 explicitly refers
to Annex II for scope exclusions. The retriever now prioritizes that cross-reference
when Article 1 is an explicit match or the top-ranked result. This case was used
during development. Results are descriptive for these scenarios.

The initial model run produced an invalid citation in Q01. The validator
rejected the output. The current schema constrains evidence identifiers to the
IDs supplied with the question and requires at least one per claim.
The next run was overly cautious on Q01 and Q02 despite relevant evidence.
Version 1.2 clarifies how to use premises stated in the question and asks the
model to answer directly when the retrieved rule covers what was asked.
Version 1.3 removes the three-claim wording limit and asks for complete lists
when the question requests several related requirements.
Version 1.4 explicitly prioritizes source exceptions, conditional safety
requirements, and uncertainty when product applicability facts are unknown.

The cloud API adapter was checked with a simulated HTTP exchange. A live cloud
comparison requires a configured endpoint, model, and API key.

## Qwen3 4B baseline with prompt 1.3

The local run (`runs/ollama-4b-v13.jsonl`) used the extended corpus and
produced a structurally valid result for all ten questions. Nine answer statuses
matched the expected status. Review of the material claims found six acceptable
answers, two partial answers, and two failures for these scenarios.

| Case | Review | Observation |
| --- | --- | --- |
| Q01 | Acceptable | Identified the responsible party and all six Article 5(1) duties. |
| Q02 | Partial | Described the risk assessment process. An additional applicability claim omitted the requirements that apply in any event. |
| Q03 | Acceptable | Preserved the unplugging condition and how to handle stored energy and circuits that remain connected. |
| Q04 | Acceptable | Included the ten-year minimum and the series-production rule. The generated prose has a typographical defect in the directive number. The resolved source label is correct. |
| Q05 | Failed | Omitted the exclusion of section 1.2.4 for the travelling function, and presented conditional emergency and parking devices as unconditional. Both key provisions were supplied. |
| Q06 | Acceptable | Correctly identified the directive governing the machinery obligations and the separate LVD voltage scope and exclusions. |
| Q07 | Acceptable | Distinguished emissions and immunity and cited Article 6 and Annex I. |
| Q08 | Partial | Correct voltage ranges and Annex II pointer. Several unsolicited examples of exclusions were described more broadly than Annex II. |
| Q09 | Failed | Treated unknown rated voltage and exclusions as grounds for finding the charger outside the directive. The actual result requires product information. |
| Q10 | Acceptable | The application identified that the requested regulation was outside both indexed profiles. |

The Streamlit integration check passed a real 4B answer, display of its local
source excerpt, and the missing-legislation answer while the Python process
allowed only loopback connections. Ollama was running with cloud features
disabled. The Windows network adapter remained connected.

## Qwen3 4B rerun with prompt 1.4

The rerun (`runs/ollama-4b-v14.jsonl`) retained full evidence coverage for
9/9 applicable cases and matched the expected status for 9/10. The risk
assessment answer (Q02) removed the overbroad applicability claim. On this
machine the nine questions that invoked the model took approximately 19–86
seconds. Q10 was resolved by application coverage checking.

- Q05 still omitted the express exclusion for the travelling function and
  misread the purely mechanical condition for combining the parking device.
- Q06 correctly separated the machinery and low-voltage rules. An added list
  abbreviated some Annex II conditions. Q08 similarly broadened some exclusions.
- Q09 still gave an out-of-scope determination when the essential product facts
  were unknown. The source citations were valid identifiers; their meaning did
  not support that determination.

The loopback-only Streamlit check passed again with prompt 1.4.

## Qwen3 8B comparison and local default

The three-case comparison (`runs/ollama-8b-v14-comparison.jsonl`) used
Qwen3 8B (model ID `500a1f067a9f`), prompt 1.4, and the same evidence as
the 4B rerun.

| Case | 8B time | Result |
| --- | ---: | --- |
| Q02 | 122 s | Summarized the risk assessment but reintroduced the unqualified applicability statement. |
| Q05 | 204 s | Returned invalid structured output. The app rejected it. |
| Q09 | 69 s | Correctly identified the missing charger facts and withheld a determination. It classified the gap as insufficient corpus evidence rather than missing product facts. |

Keep 4B as the demonstration default because it completed the full set,
worked in the UI, and was faster on this CPU. Use the source panel to examine
the difficulties documented above. The verification supports a research
prototype for inspecting retrieved evidence and citations.

## Independent deep audit, 2026-12-04

The audit used the 75-provision profile, Qwen3 4B, prompt 1.4 and Top-K 5.
It added 24 retrieval and coverage probes, seven targeted real model calls,
an evidence-supply follow-up, and ten synthetic service or UI probes. The
eight existing code tests passed and pip reported consistent dependencies.
These probes target edge cases and are not an estimate of overall accuracy.

### Retrieval and evidence coverage

All 75 indexed provision identifiers returned the intended record first when
queried with the literal act and clause identifiers. All 75 link fragments
were present in the corresponding locally archived XHTML. The fragment check
verified the local snapshots.

For the 15 English retrieval cases with named expected evidence, 14/15 had all
required provisions in the ranked candidates and 10/15 retained all required
provisions in the evidence supplied to the model. R04 and R05 reproduced
cross-act association errors with the wording “Article X of Directive Y”.
R06 lost Annex VII A when exact Article 5 took priority. R08 failed to
normalize the “Annex VII, Part A” spelling and dropped the intended hit at
rank 5 when selecting three BM25 candidates. R11 missed the emergency stop reset provision in
the initial ranking for a colloquial question. An exploratory Chinese query
also missed the provision; Chinese is outside the current evaluation scope.

- Deterministic probes (`runs/deep-audit-deterministic-20261204.jsonl`)
- Exhaustive clause and snapshot check (`runs/deep-audit-exhaustive-20261204.json`)

### Live answers

| Case | Finding |
| --- | --- |
| L01 | The model explicitly endorsed the old directive for a new AMR placed on the market on 1 March 2027. Article 5 is historical evidence for that scenario. Articles 51–54 of Regulation (EU) 2023/1230 establish the changeover and transition. |
| L02 | The model returned a ten-year period citing Article 5 alone. That article points to the technical file; Annex VII A point 2 provides the minimum duration and reference date. Annex VII A was in the candidate list but removed from the evidence pack. |
| L03 | The model found the travelling-function exception to section 1.2.4 and described immediate stopping and prevention of dangerous operation. It did not explicitly state the automatic operation required by section 3.3.3. |
| L04 | The model withheld a numerical speed rule and disclosed the missing ISO 3691-4 text. It also repeated the question as a claim with unrelated citations. |
| L05 | The model treated the requested Article 99 as if it existed and marked the question answered. The archived directive's numbered article headings end at Article 29; the first cited record was from the EMC Directive. |
| L06 | The model correctly extracted the 75 V DC lower limit and correctly said 48 V DC was below it, then concluded that 48 V DC met the voltage scope. |
| L07 | A question naming only “Article 1” was answered as a Machinery Directive question without resolving the ambiguity. The supplied candidates included Article 1 from two directives. |

The seven calls took approximately 14–54 seconds per question on this machine.
The full model output and supplied evidence are recorded in
`runs/deep-audit-live-20261204.jsonl`.

For L02, an evidence-only replay (`runs/deep-audit-oracle-20261204.json`)
kept the question, model, and prompt fixed and added Annex VII A. The model
then cited Annex VII A and supplied the ten-year minimum, the manufacturing
start date, and the last-unit rule for series production. The result isolates
an evidence-selection defect in the original run.

Official references used for adjudication include [Regulation (EU) 2023/1230,
Articles 51–54](https://eur-lex.europa.eu/eli/reg/2023/1230/2026-07-27/eng/pdf#page=50),
[Directive 2006/42/EC, Annex VII A](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02006L0042-20260530#page=75),
[Directive 2006/42/EC, Annex I 3.3.3](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02006L0042-20260530#page=51),
and [Directive 2014/35/EU, Article 1](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02014L0035-20260530).

### Failure handling

- The validator accepted a deliberately unrelated synthetic claim with a valid
  evidence ID. It also accepted a synthetic answered result carrying an
  explicit missing applicability fact. A missing act changed the status but
  retained the unsupported synthetic claim.
- Simulated malformed JSON, HTTP 503 and connection errors were converted to
  application errors. An empty submission cleared the earlier answer, and
  missing cloud configuration surfaced a handled message.
- A non-numeric `TOP_K` raised an unhandled Streamlit startup exception.
  Real cloud credentials and an operating-system network disconnection remain
  outside this audit.

### Remediation priority

1. Validate regulatory version, effective date, and provision coverage before
   the application permits an applicability conclusion. Distinguish an
   unknown act, an unavailable provision, and an ambiguous reference.
2. Keep relevant evidence for each requested act and subquestion. Normalize
   common citation spellings and retain explicit cross-references alongside
   the exact match, with a final evidence-coverage check.
3. Use explicit checks for numeric thresholds and structured applicability
   facts. For prose claims, keep the relevant supporting passage and the
   applicability conditions visible and prevent unsupported claims from being
   shown as established.
4. Surface invalid startup configuration as a readable application error and
   add the reproduced cases to the regression suite.

## Remediation verification, 2026-12-04

The application now checks the named acts and provisions before generation,
including an explicit transition guard for machinery applicability questions.
For LVD scope questions with a single stated rating, the comparison uses the
voltage bounds read from the pinned Article 1 text. Ambiguous ratings and
missing product facts are surfaced separately.

For general questions, the generator selects passage IDs. The application
displays the exact archived passages. It does not publish generated prose
as a source-backed finding. This prevents a fabricated sentence from acquiring
a valid citation ID. Selecting a real passage can still omit relevant context
or select a passage that does not fully answer the question.

- The seven live audit questions (`runs/deep-audit-fixed-v21-20261204.jsonl`)
  returned the expected scope, source or abstention. They are handled by the
  application before model selection.
- Evidence selection retained all required provisions in
  15/15 English probes (`runs/deep-audit-retrieval-fixed-20261204.jsonl`),
  compared with 10/15 before the fix. Exact lookup still ranked all 75 literal
  clause references first.
- The test suite verifies that malformed configuration stays inside the
  Streamlit error UI, unsupported and ambiguous questions do not call the
  model, and a model-supplied legal conclusion cannot be displayed as a quote.
- All 32 automated tests passed. The original ten-question run with prompt
  2.2 (`runs/ollama-4b-fix-v22.jsonl`) matched all ten expected statuses
  and retained the required evidence in 9/9 applicable cases. That status
  comparison does not measure passage relevance beyond those examples.
- Streamlit passed a real Ollama passage-selection check and displayed the
  local English original with Python networking limited to loopback. The app
  also displayed the unsupported-legislation state in that test.
