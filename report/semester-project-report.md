# Designing a RAG-Based Knowledge System for EU Industrial Mobile Robot Compliance

**Semester Project Report**\
**Author:** Yi Huang\
**Supervisor:** Prof. Thibault Estier\
**Date:** 5 December 2026

---

## Contents

- [Abstract](#abstract)
- [1. Introduction](#1-introduction)
- [2. Related Work](#2-related-work)
  - [2.1 RAG for regulatory question answering](#21-rag-for-regulatory-question-answering)
  - [2.2 Evaluation of retrieval, answers, and citations](#22-evaluation-of-retrieval-answers-and-citations)
- [3. Research Method and Requirements](#3-research-method-and-requirements)
  - [3.1 Research approach](#31-research-approach)
  - [3.2 Functional requirements and traceability](#32-functional-requirements-and-traceability)
  - [3.3 Regulatory corpus construction and evaluation question design](#33-regulatory-corpus-construction-and-evaluation-question-design)
- [4. Prototype Design and Implementation](#4-prototype-design-and-implementation)
  - [4.1 System architecture and data flow](#41-system-architecture-and-data-flow)
  - [4.2 Provision retrieval, answer construction, and gap handling](#42-provision-retrieval-answer-construction-and-gap-handling)
  - [4.3 User interface and source traceability](#43-user-interface-and-source-traceability)
- [5. Demonstration and Preliminary Verification](#5-demonstration-and-preliminary-verification)
  - [5.1 Test setup and assessment criteria](#51-test-setup-and-assessment-criteria)
  - [5.2 Representative demonstration and baseline results](#52-representative-demonstration-and-baseline-results)
  - [5.3 Exploratory tests and observations](#53-exploratory-tests-and-observations)
  - [5.4 Verification following prototype revisions](#54-verification-following-prototype-revisions)
- [6. Discussion and Limitations](#6-discussion-and-limitations)
  - [6.1 Research questions and main findings](#61-research-questions-and-main-findings)
  - [6.2 Prototype limitations and design implications](#62-prototype-limitations-and-design-implications)
  - [6.3 Evaluation limitations and follow-up validation](#63-evaluation-limitations-and-follow-up-validation)
- [7. Conclusion](#7-conclusion)
- [References](#references)
  - [Academic sources](#academic-sources)
  - [EU legal sources](#eu-legal-sources)
- [Appendices](#appendices)
  - [A. Question set and verification records](#a-question-set-and-verification-records)
  - [B. Reproduction instructions](#b-reproduction-instructions)
  - [C. Selected implementation code](#c-selected-implementation-code)

## Abstract

This study developed and preliminarily evaluated a retrieval-augmented generation (RAG) prototype for questions about selected European Union (EU) regulatory provisions relevant to automated guided vehicles (AGVs) and autonomous mobile robots (AMRs) in warehouses. Using a simplified design science research approach, the prototype indexed 75 provisions from archived English versions of three EU directives. It combines exact provision matching and BM25 retrieval, uses a local language model to select source passages where applicable, and displays excerpts alongside citations that users can inspect. The evaluation compared responses to selected English questions with reference answers and archived regulatory text. In the front-end retest on 5 December 2026, all ten original baseline questions met the case-level reference requirements, and all 27 displayed excerpts matched the corresponding archived text. Boundary tests revealed errors in associating facts with the correct device and omissions in answers to compound questions. The prototype supported regulatory lookup on the tested baseline. The boundary cases show where its applicability checks and treatment of compound questions still need work.

## 1. Introduction

Warehouse automated guided vehicles (AGVs) and autonomous mobile robots (AMRs) move materials within warehouses and production facilities. When engineers investigate requirements for these machines, a question may concern a specific function, such as stopping during travel, or a responsibility, such as keeping technical documentation available. The relevant text may be distributed across the main articles of a directive and its annexes. Interpreting a provision also requires attention to the function, the conditions stated in the text, and any relevant exceptions (Directive 2006/42/EC, 2006). Retrieval-augmented generation (RAG) combines a language model with an external document collection (Lewis et al., 2020). For regulatory questions, retrieving relevant text and making its source visible allows users to inspect how a response relates to the provision. A reference alone does not establish that the answer covers all relevant conditions (Gao et al., 2023). When product information is missing or the requested legislation falls outside the corpus, the response also needs to make that gap clear.

The project developed a prototype that locates relevant provisions, shows the passages behind each response, and flags gaps in the available evidence.

**How can a small-scale RAG-based knowledge system be designed to support source-grounded question answering on selected EU regulations relevant to industrial mobile robots?**

1. **RQ1 — Requirements.** What are the key requirements for a RAG-based regulatory question-answering system?
2. **RQ2 — Design.** How can selected official EU regulatory documents be integrated into a RAG prototype to provide source-supported regulatory answers?
3. **RQ3 — Verification.** Can the prototype provide accurate answers supported by verifiable citations in selected EU regulatory scenarios?

The proof of concept focuses on warehouse AGVs and AMRs. The prototype supports two retrieval configurations. The Machinery configuration contains selected provisions of Machinery Directive 2006/42/EC (2006). The Extended configuration adds selected provisions of Directive 2014/30/EU (2014) on electromagnetic compatibility and Directive 2014/35/EU (2014) on low-voltage electrical equipment. Regulation (EU) 2023/1230 (2023) is archived for reference and falls outside both configurations. The main question-answering evaluation in Chapter 5 uses the Extended configuration, representative English questions, and archived English consolidations. It considers provision coverage, citation traceability, answer quality, and the handling of information gaps. Comprehensive technical standards coverage, full CE conformity assessment, EU–US regulatory comparison, and enterprise-scale deployment fall outside the project scope.

## 2. Related Work

### 2.1 RAG for regulatory question answering

Lewis et al. (2020) combine a pretrained sequence-to-sequence model with a searchable document index. The retriever selects passages in response to a query, and the model uses that material when generating an answer. For regulatory question answering, this architecture offers a way to connect a response to an identifiable provision and its version. Gokhan et al. (2025) evaluate two tasks separately: finding regulatory passages and using them to answer a question. Their RIRAG-2025 shared task uses ObliQA, a dataset drawn from Abu Dhabi Global Market regulations. It includes both questions answerable from one passage and questions that require evidence from several passages. This distinction also matters for warehouse robot questions. A query giving the number of a specific provision can be handled through direct lookup. A query about how two safety requirements interact may require evidence from several provisions, especially when one contains an exception to the other.

Aushev et al. (2025) describe a retrieval approach submitted to RIRAG-2025. They tested using BM25 to shortlist passages before searching that set with Transformer-based embeddings. For the selected EU corpus in this study, exact act and provision matching handles explicit references, while BM25 ranks evidence for questions phrased in natural language. The prototype presents selected passages from the archived text, giving readers access to the wording used in the response. Sun et al. (2025) represent regulatory obligations by linking subjects, actions, and states in an event-centric knowledge graph. Their work helps explain why an excerpt needs enough surrounding text to show who must act, what they must do, and when the obligation applies.

### 2.2 Evaluation of retrieval, answers, and citations

The presence of a citation and the support it provides are distinct properties. In the ALCE benchmark, Gao et al. (2023) assess answer correctness separately from citation quality. Their citation recall metric checks whether the cited material supports the response, and their citation precision metric identifies irrelevant citations. This distinction matters for a regulatory interface because an excerpt can be traced to the correct act and provision while still omitting a condition needed to answer the question. Es et al. (2024) provide a complementary perspective by distinguishing three dimensions in RAGAs. Context relevance concerns whether the retrieved material is pertinent to the question. Answer relevance concerns whether the response addresses the question. Faithfulness concerns whether the statements in the response are supported by the supplied context. These dimensions help identify where a problem occurred. The required provision may be missing from the evidence supplied to the answer stage, or the provision may be present while the displayed answer leaves out its relevant paragraph.

Chapter 5 applies these distinctions in three parts of the evaluation. Provision coverage tracks whether the required clauses appear in the candidates, are retained as evidence, and are cited in the displayed response. Citation traceability checks whether references and excerpts can be located in the archived official text. The qualitative case review considers whether the cited material supports the points made, whether the response covers all required points, and whether it identifies the relevant gap when information is missing. This makes it possible to distinguish a traceable excerpt from a complete answer that also conveys the applicable conditions and exceptions.

## 3. Research Method and Requirements

### 3.1 Research approach

This project follows a simplified design science research approach. Design science research connects the construction of an artefact with its demonstration and evaluation against a defined problem (Peffers et al., 2007). Here, the artefact is a runnable knowledge system for selected EU regulatory questions about warehouse AGVs and AMRs. The project translates the approach into three phases, each with a concrete output. Figure 1 shows how those outputs support the next stage of the study.

![Three research phases and their outputs](figures/research-workflow.svg)

**Figure 1.** Research workflow and outputs for the RAG prototype.

1. **Requirements and corpus preparation.** Identify the capabilities needed to find provisions, inspect their sources, and flag gaps. Select the official documents, prepare the searchable corpus, and define representative questions with reference evidence.
2. **Prototype design and development.** Implement the workflow from question input through evidence retrieval and selection to response display. Build the web interface so that users can inspect both the answer excerpts and the referenced provisions.
3. **Demonstration and preliminary verification.** Submit representative questions through the prototype and compare its evidence and answers with the expected provisions, reference points, and information-gap behaviour. Record cases that expose limitations. Sections 5.3 and 5.4 describe how these observations informed revisions to evidence selection and answer handling.

### 3.2 Functional requirements and traceability

The requirements derive from the three research questions and the distinction between finding relevant evidence and presenting an adequate answer discussed in Chapter 2. A user must be able to enter a question, receive a result tied to the selected corpus, inspect the governing provision, and see an explicit message when the answer requires missing product facts or a source outside the corpus. Table 1 links each requirement to an implementation component and to the cases used to check it. The observed performance of those checks is reported in Chapter 5.

**Table 1.** Requirements traceability matrix.

| ID | Functional requirement | Implementation mechanism | How it was checked |
|---|---|---|---|
| R1 | Retrieve relevant provisions for named references and natural-language questions. | Exact provision matching and BM25 ranking (Section 4.2). | Q01–Q09: compare retained provisions with the reference set (Table A.1). |
| R2 | Cover the relevant conditions, exceptions, and subquestions. | Evidence selection and source passage display (Section 4.2 and Appendix C). | Q03, Q05, and Q06 test conditions and exceptions. The compound case in Section 5.4 shows the unanswered second part. |
| R3 | Make the cited source identifiable and inspectable. | Versioned provision records and citation navigation in the source panel (Sections 3.3 and 4.3). | Q04 shows the cited provision and highlighted excerpt (Figure 3). Table 5 reports source matching. |
| R4 | Explain information gaps and associate product facts with the right equipment. | Corpus coverage and product scope checks (Section 4.2). | Q09 and Q10 test gap handling. D04 shows a product attribution error (Section 5.4). |
| R5 | Let users submit a question, view results, and read the cited text. | Streamlit search form, results pane, and source panel (Section 4.3). | Figures 3 and 4 illustrate the two result states. Table 5 reports interface errors across the baseline. |

### 3.3 Regulatory corpus construction and evaluation question design

The Machinery profile contains 61 selected provisions from Directive 2006/42/EC. The Extended profile includes those provisions plus seven each from Directive 2014/30/EU and Directive 2014/35/EU, for a total of 75. The English consolidations used were dated 30 May 2026 and had CELEX identifiers `02006L0042-20260530`, `02014L0030-20260530`, and `02014L0035-20260530`, respectively. The 27 July 2026 consolidation of Regulation (EU) 2023/1230, CELEX `02023R1230-20260727`, was archived for manual checks and lay outside both profiles. The official acts are listed under EU legal sources.

The corpus preparation scripts extracted provisions from fixed XHTML snapshots. Each index record stores the provision identifier, the English text, the version-specific CELEX identifier, and the original source link. Pairing the version and provision identifiers distinguishes provisions with the same number in different acts. The record boundaries retain the conditions and exceptions that give the excerpts their context.

The baseline question set comprises ten representative English questions, reproduced in Table A.1. It covers direct clause lookup, conditions and exceptions, comparison across provisions, missing product facts, and a request about legislation outside the corpus. Each case records the expected response status and reference answer points. Cases with an expected source in the corpus also specify the required provision identifiers. These fields allow the same case to be checked at retrieval, citation, and answer levels. The evaluation uses the 26 English cases in the exploratory set. They cover exact references, natural-language queries, applicability scenarios, and evidence gaps. The additional cases extend the range of scenarios and help diagnose failure modes. Follow-up English regression runs and the rephrasing checks are recorded separately. Some cases informed prototype revisions, which matters when interpreting the review as a preliminary assessment of the evaluated questions.

## 4. Prototype Design and Implementation

### 4.1 System architecture and data flow

The prototype consists of a Streamlit web interface, a provision index, and an answer service. After the user selects a corpus configuration and submits a regulatory question, the answer service checks coverage, then retrieves and verifies the retained evidence. Figure 2 shows the two response paths after those checks. If the voltage-scope rule produces a comparison or an information-gap response, the service returns it immediately. Otherwise, the service selects supporting passages through targeted rules or the local model. The interface displays the result, associated references, and any reported gaps.

Both retrieval profiles use the provision records described in Section 3.3. The retriever indexes those records, and the source panel uses the provision identifier together with the version-specific CELEX identifier to show the full text behind a citation.

![Data flow in the regulatory question-answering prototype](figures/prototype-answer-flow.svg)

**Figure 2.** Data flow in the regulatory question-answering prototype. After evidence checks, a voltage-scope rule can return a result before passage selection.

### 4.2 Provision retrieval, answer construction, and gap handling

**Provision retrieval and evidence selection.** The retriever normalises references to legislation and provisions and prioritises exact matches. For natural-language questions, LlamaIndex BM25 ranks candidates by matching query terms against provision identifiers, titles, context, and source text. When the question names one or more acts, the initial exact matching and BM25 candidate collection filter to those acts. Curated links between indexed provisions can then keep related material, including links added after the initial Top-K cut-off. For example, an Article 1 match for the Low Voltage Directive can bring in Annex II so the user can inspect the referenced exclusions. For questions that match the service's splitting patterns, retrieval keeps the full-query results and attempts to add a lead result for each part. It deduplicates candidates by the versioned provision key and assigns evidence identifiers for the response.

**Answer construction.** Before passage selection, the voltage-scope rule examines the full question and retained evidence for supported Low Voltage Directive patterns. A rule result terminates this path before the per-part response loop, which can leave a second question unanswered, as observed in the 5 December compound-query check. When the scope rule does not return a result, the answer service splits each provision into passages and links each passage to its source. It keeps list items with their introductory text where needed to preserve the conditions that govern the list. Predefined rules choose passages for recurring patterns, such as a direct question about technical-file retention.

Other questions can proceed to model-based selection. In the local configuration, Qwen3 4B runs through Ollama and receives the question and candidate passages. It returns a structured list of passage identifiers. The application checks the format and verifies that every returned identifier belongs to the supplied passages, then displays the corresponding archived text with provision citations. The passage-selection path combines answers for the recognised parts and can report parts for which it selected no supporting passage. The checks in Chapter 5 distinguish whether the evidence reached this stage from whether the resulting answer covered each reference point. [Appendix C](#c-selected-implementation-code) shows how the service validates the passage identifiers and maps them back to the retrieved text.

**Gap handling.** Before retrieval, the system checks whether explicitly requested legislation and provisions are in the selected index. If a matching record is unavailable, the interface explains the scope of the corpus or asks the user to check the reference. After retrieval, the answer service checks that the retained evidence still covers explicit references. The system reports an evidence gap when retrieval returns no candidates, the required provisions are absent from the retained evidence, or the model selects no supporting passage. Even when the relevant provisions are available, determining applicability may require additional product facts. For a separately marketed charger, for example, the prototype can locate the Low Voltage Directive's scope and exclusions. If details such as the rated voltage, the current type, or potential exclusions are missing, the system requests the relevant information and defers the applicability determination. Section 5 uses Q09 and Q10 to examine the handling of missing product facts and legislation outside the corpus, respectively.

### 4.3 User interface and source traceability

In Streamlit, the user selects a corpus configuration, enters a question, and submits it. The results area displays selected excerpts or rule-based comparisons alongside clickable citations. Selecting a citation opens the corresponding provision in the source panel, which shows the act identifier, provision identifier, and date of the consolidated English version. When the interface locates an excerpt in the complete provision, it highlights the passage so the user can read it alongside the surrounding conditions. The source panel also links to the official text. In the local configuration, the user can consult archived provisions and run model inference on the same machine. In Q04, which asks how long a technical file must remain available, the user can follow the citation from the excerpt to Annex VII A of the Machinery Directive. The source panel lets the user check both the minimum period and the date from which it runs in series manufacture, then open the official source. This interaction connects the displayed excerpt to the complete provision and its source, which supports the checks in Section 5.

## 5. Demonstration and Preliminary Verification

### 5.1 Test setup and assessment criteria

The evaluation examined whether the prototype could retrieve relevant EU provisions, display verifiable evidence, answer the question as posed, and identify gaps in the available information. It was limited to English questions about the selected corpus. The main runs used the extended corpus of 75 provisions, Top-K 5, and Qwen3 4B through local Ollama. The 5 December front-end retest used Windows, Python 3.13.14, and Streamlit 1.68.0. The evaluation runner recorded the earlier baseline, while the Streamlit tests exercised the application form or its sample-question buttons through AppTest. Table 2 identifies the purpose and scope of each run. Prompt labels identify the prompt revision. The application code also changed between rounds that used prompt 2.4. The 5 December retest used a working tree based on Git commit `6554da6` with local changes, and its report records a combined SHA-256 fingerprint for the 25 tested source, evaluation, test, and corpus files.

**Table 2.** Evaluation runs included in this chapter.

| Run | English cases | Prompt version | Entry point and scope |
|---|---:|---|---|
| Original baseline | 10 | 2.2 | Evaluation runner. End-to-end results against the baseline reference answers. |
| Exploratory evaluation | 26 | 2.2 | Streamlit AppTest. Targeted samples used to locate omissions and handling errors. |
| Paired regression and wording checks, 4 December 2026 | 26 repeated cases and 6 rephrasings | 2.4 | Streamlit AppTest. Same-case comparison and separate checks of wording variation. |
| Baseline retest, 5 December 2026 | 10 original cases | 2.4 | Streamlit AppTest for answers and links. Separate retrieval-only run for provision coverage. |

Provision coverage was checked against the predefined provision identifiers for each question. The review distinguished the initial ranked candidates, the provisions retained as answer evidence, and the sources actually used in the response. Cases without prescribed in-corpus provisions were evaluated against their expected gap behaviour. Source traceability was checked by locating the excerpt and its provision in the archived regulatory text. Citation support was examined qualitatively as part of the case review by comparing displayed material with the answer points it was expected to support. The case verdict also considers whether the response covered all required points, including applicable conditions, exceptions, and subquestions. The reported counts of traceable excerpts measure source matching. The case descriptions and verdicts report semantic support and completeness.

A response was rated **complete** when it met the reference points, including clearly identifying the relevant gap and withholding an unsupported conclusion where required. It was rated **partial** when it addressed material points but omitted a necessary one, and **failed** when it missed the central requirement or made a materially incorrect determination. The review compared archived outputs with the project reference answers and their source passages. The project records do not identify an independent expert assessor. The results are therefore descriptive of the selected cases and configurations.

### 5.2 Representative demonstration and baseline results

Q04 asked how long the technical file must remain available to competent authorities after manufacture under Annex VII A of Directive 2006/42/EC. The reference answer required both the minimum period and the basis for counting it in series manufacture. The original run displayed an excerpt stating a period of at least ten years from manufacture, or from the production of the last unit in series manufacture. The citation identified Annex VII A, and the excerpt covered both points. Q04 was therefore rated complete. Section 4.3 describes how the user opens the cited text and checks the passage in context.

Figure 3 shows Q04 in the released interface. Selecting **Technical file for machinery** opens Annex VII A in the source panel and highlights the passage that gives the ten-year minimum and the starting point for series production.

![Q04 results beside the highlighted Annex VII A provision](figures/q04-source-panel.png)

**Figure 3.** Q04 in the Extended profile. The highlighted source passage supports the answer shown in the results pane.

Figure 4 shows the response to Q10, which asks about Regulation (EU) 2023/1230. The interface identifies the regulation as outside the selected corpus, links to EUR-Lex for manual review, and shows that no provision was cited. Both figures were captured in a browser during a local run of the English prototype identified in Appendix B on 5 December 2026. They illustrate the interaction described here. The archived runs supply the evaluation counts.

![Q10 evidence-gap response with an official EUR-Lex link](figures/q10-out-of-corpus.png)

**Figure 4.** Q10 in the Extended profile. The notice identifies the missing legislation and provides the official source for follow-up.

In the original end-to-end baseline, the response status matched the expected status for all ten questions. All nine cases with predefined provisions retained the full set of expected provisions, and all 27 displayed baseline excerpts matched their associated archived source. The review rated eight responses complete and two partial. In Q05 and Q06, the retained evidence included the expected provisions, but the displayed answer omitted reference points. Table 3 gives the case-level results.

**Table 3.** Case-level assessment of the original ten-question baseline.

| Question | Reference requirement | Observed result | Verdict |
|---|---|---|---|
| Q01 | Responsible party and pre-market obligations | Showed the responsible party and all six duties. | Complete |
| Q02 | Intended use and foreseeable misuse | Covered the machinery limits, risk assessment, and risk reduction. | Complete |
| Q03 | Unplugging and stored energy | Covered the verification condition, energy dissipation, and the exception for circuits that remain connected. | Complete |
| Q04 | Technical-file retention | Gave the minimum period and the starting point for series production. | Complete |
| Q05 | Travelling function and emergency stopping | Gave the travelling-function exception but omitted the restart and backup-safeguarding points. | Partial |
| Q06 | Machinery electrical hazards and low-voltage scope | Distinguished the conformity rules and voltage scope but omitted the electrical hazard prevention requirement. | Partial |
| Q07 | EMC emissions and immunity | Covered both the emissions limit and immunity in intended use. | Complete |
| Q08 | Voltage ranges and exclusions | Gave the AC and DC ranges and identified Annex II. | Complete |
| Q09 | Missing charger facts | Requested rated voltage, current type, and information on exclusions. | Complete |
| Q10 | Legislation outside the corpus | Identified the requested regulation as outside the selected corpus. | Complete |

### 5.3 Exploratory tests and observations

The exploratory evaluation included 26 English questions selected to test different query types and diagnose failure modes. Of these, 22 were rated complete and four partial, with no case rated failed. The complete results include the two appropriate information-gap responses for out-of-corpus requests. For the 24 cases with predefined source provisions, all required provisions appeared among the ranked candidates in 24 cases, were retained in the answer evidence in 23, and were all cited in the displayed response in 22. These counts track provision coverage at successive stages. Table 4 shows how the response verdicts varied by query type.

**Table 4.** Response verdicts for the initial English exploratory cases.

| Query type | Cases | Complete | Partial | Failed |
|---|---:|---:|---:|---:|
| Explicit provision reference | 10 | 10 | 0 | 0 |
| Natural-language lookup | 12 | 9 | 3 | 0 |
| Product applicability | 2 | 1 | 1 | 0 |
| Out-of-corpus request | 2 | 2 | 0 | 0 |
| **Total** | **26** | **22** | **4** | **0** |

T05 and T20 illustrate two different points of failure. T05 asked for the order of inherent safety, safeguarding, and residual-risk communication. The required provision ranked fourth, but the answer stage received only the first three provisions for that question. T20 asked about fixed-installation practice and documentation retention. Both expected provisions entered the evidence set, but the displayed answer gave the retention requirement and omitted the component installation requirement. In the first case, the answer stage did not receive the necessary provision. In the second, the missing point could have been addressed with evidence already available. These observations informed changes to which provisions were retained and how the prototype selected passages for multi-part questions.

### 5.4 Verification following prototype revisions

The 4 December regression reran the same 26 English exploratory cases with prompt version 2.4. The number of complete responses rose from 22 to 26, and the retained evidence contained the required provisions in 24 of 24 applicable cases, compared with 23 of 24 in the earlier run. T05 displayed the full safety integration hierarchy, T08 covered both restart and the role of safeguarding, and T20 covered both installation practice and documentation retention. Six additional English rephrasings exercised previously tested scenarios, including safety priorities, emergency-stop release, and charger applicability. The three safety and installation rephrasings displayed relevant provisions. The three applicability rephrasings provided the available voltage comparisons and identified missing information. The paired run shows the changes observed on the reused tasks after the application and prompt revisions. The six cases document behaviour under selected rephrasings.

The 5 December retest exercised a separate front-end route by submitting the original ten questions via the prototype's sample-question buttons. It recorded exact question submission and the expected status for all ten, with no interface errors. All ten responses met their reference requirements on review. Q05 added the points that releasing the emergency stop only permits restart and that emergency stopping backs up other safeguards. Q06 added the electrical hazard prevention excerpt and displayed an actionable Annex II link alongside the Low Voltage Directive's scope text. Annex II was available through that link and was recorded separately from direct citations within the answer. Q09 still requested missing product facts, while Q10 identified the regulation as outside the corpus and offered an official source link.

**Table 5.** Summary of the revised English baseline and software checks on 5 December 2026.

| Check | Result | Unit of assessment |
|---|---|---|
| Front-end case assessment | 10/10 met the reference requirements | Original baseline questions |
| Expected response status | 10/10 matched, 0 interface errors | Front-end submissions |
| Required provisions in candidates and retained evidence | 9/9 at both stages | Baseline questions with predefined provisions, retrieval-only rerun |
| Displayed excerpts present verbatim in the associated source | 27/27 | Displayed excerpts, checked against archived text |
| Exact provision lookup and archived anchors | 75/75 ranked first and 75/75 anchors located | Literal references to indexed provisions and local XHTML anchors |
| Automated software checks | 62/62 passed | Software test suite |

The 10/10 front-end result is based on the case-level reference requirements. The 27/27 excerpt result measures verbatim matches to archived text. The 62/62 software test result applies to the development snapshot described in Appendix B.

**Boundary cases.** In D04, the input described a 230 V AC charger in an ordinary room and a separate device intended for use in an explosive atmosphere. The expected response was to compare the charger’s rating with Article 1 and keep the other device’s stated use separate. The prototype correctly identified the voltage as within range, then incorrectly stated that the Annex II exclusion for explosive atmospheres applied to the charger.

In the compound case, the question asked whether a 230 V AC charger was within the Article 1 voltage range and what external influences the equipment must withstand under Annex I point 3. The expected answer covered both parts. Although both provisions were retained, **Search results** displayed only the voltage comparison. The rule returned before passage selection and the service recorded `answered`. D01 and D02 also missed transition prompts for an ambiguous date and an alternative machine description, respectively. D03 interpreted the compact range `24–60 VAC` as a single 60 V value. Section 6.2 discusses the design implications.

## 6. Discussion and Limitations

### 6.1 Research questions and main findings

**RQ1 — Requirements.** For the regulatory scenarios studied here, the system needs to retrieve the relevant provisions, give users a way to verify each source, cover the conditions and exceptions relevant to the question, and explain what information is missing when a determination cannot be made. The last requirement involves two different situations. In Q09, the relevant provisions were available, but a decision required additional product information. In Q10, the requested regulation was outside the selected corpus, so obtaining more product information would not resolve the gap. These cases show why the response should identify the type of gap and indicate what the user needs to check next.

**RQ2 — Design.** The prototype integrates official documents at the provision level, with the text, act identifier, provision identifier, and version retained together. Exact matching serves questions that name a provision, while BM25 retrieves candidates for natural-language questions. Linking the selected passages to the same provision records lets users check the displayed excerpt against its surrounding text. The usefulness of this design still depends on which evidence reaches the answer stage and which passages are shown. T05 and Q05 illustrate the two points at which information can be lost. In T05, the required provision was initially dropped during evidence selection. In Q05, the required provisions were available, but the original response left out relevant paragraphs.

**RQ3 — Verification.** The prototype produced complete responses with verifiable sources in the selected English scenarios and gave appropriate information-gap responses in the baseline cases that required them. The original baseline yielded eight complete and two partial responses, while all ten met the reference requirements in the 5 December front-end retest. Both runs used the same ten questions, with the original captured by the evaluation runner and the later one through the revised front end. The two runs show how the responses changed across the application and prompt revisions. The boundary cases show that two capabilities still require separate evaluation: keeping product facts associated with the right equipment, and checking whether the response addresses every part of a compound question.

### 6.2 Prototype limitations and design implications

D04 illustrates a product attribution error (Section 5.4). The cited exclusion exists, but the rule applied it using a fact about a different device. For questions about several products, the system should associate each rating, use, and potential exclusion with the product it describes. If the association remains ambiguous, the response should identify the specific product fact that needs confirmation.

The compound case in Section 5.4 shows that checking whether evidence was retained does not establish that each subquestion was answered. The failure occurred on a rule-based path with no model call. The same completeness check should cover rule-based responses and model-selected excerpts. The prototype could keep the supported result for each part and identify any unanswered part in the interface.

### 6.3 Evaluation limitations and follow-up validation

The findings apply to selected provisions in the archived versions and to the English questions tested. Some cases informed development, so the results on the original baseline and the paired exploratory cases describe performance on familiar tasks. The six rephrasings give a small check of wording variation on related regulatory scenarios. The project records do not document independent expert review. The case-level assessments therefore reflect comparison with project reference answers and their underlying passages, with independent review of ambiguous applicability and interpretation still outstanding.

A follow-up evaluation should freeze the corpus, prototype, and model configuration before testing a separately selected set of English questions. It should include previously untested scenarios, especially questions involving multiple products, compound requests, and ambiguous ratings or dates. The review should record, for each required point, whether the provision entered the candidate set, whether it was retained, whether its supporting passage was shown, and whether the resulting response covered the point. An independent reviewer should assess the reference answers and ambiguous verdicts. This would test the specific limitations observed here under a fixed configuration and provide evidence about performance on questions that did not guide development.

## 7. Conclusion

This project investigated how a small-scale RAG knowledge system could support source-grounded questions about selected EU regulations relevant to warehouse AGVs and AMRs. It produced a locally runnable prototype that retrieves provisions from a versioned corpus and lets users inspect retrieved passages and their regulatory sources. The baseline gap cases called for different responses. When product facts were missing, the prototype identified what the user needed to supply. When a requested act fell outside the index, it reported the limit of the available sources.

The preliminary evaluation supports the use of this design for regulatory lookup in the tested English scenarios. The original baseline yielded eight complete and two partial responses, while all ten of the same questions met their reference requirements in the revised front-end retest. All 27 excerpts displayed in that retest matched their archived sources. These findings document the observed behaviour on a fixed set of questions across two tested versions and entry points. The boundary cases show that a traceable source can still support an incomplete response or be applied to the wrong product if the system misattributes a stated fact.

Further validation should use a fixed prototype, corpus, and model configuration with a separately selected set of English questions. In particular, it should test multi-product scenarios and compound requests, with independent review of the applicability judgments and the evidence supporting each answer point. This would establish how consistently the prototype handles these cases beyond the questions used during development.

## References

### Academic sources

Aushev, I., Kratkov, E., Nikolaev, E., Glinskii, A., Krikunov, V., Panchenko, A., Konovalov, V., & Belikova, J. (2025). RAGulator: Effective RAG for regulatory question answering. In T. Gokhan, K. Wang, I. Gurevych, & T. Briscoe (Eds.), *Proceedings of the 1st Regulatory NLP Workshop (RegNLP 2025)* (pp. 114–120). Association for Computational Linguistics. [ACL Anthology](https://aclanthology.org/2025.regnlp-1.18/)

Es, S., James, J., Espinosa Anke, L., & Schockaert, S. (2024). RAGAs: Automated evaluation of retrieval augmented generation. In N. Aletras & O. De Clercq (Eds.), *Proceedings of the 18th Conference of the European Chapter of the Association for Computational Linguistics: System Demonstrations* (pp. 150–158). Association for Computational Linguistics. [https://doi.org/10.18653/v1/2024.eacl-demo.16](https://doi.org/10.18653/v1/2024.eacl-demo.16)

Gao, T., Yen, H., Yu, J., & Chen, D. (2023). Enabling large language models to generate text with citations. In H. Bouamor, J. Pino, & K. Bali (Eds.), *Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing* (pp. 6465–6488). Association for Computational Linguistics. [https://doi.org/10.18653/v1/2023.emnlp-main.398](https://doi.org/10.18653/v1/2023.emnlp-main.398)

Gokhan, T., Wang, K., Gurevych, I., & Briscoe, T. (2025). Shared task RIRAG-2025: Regulatory information retrieval and answer generation. In T. Gokhan, K. Wang, I. Gurevych, & T. Briscoe (Eds.), *Proceedings of the 1st Regulatory NLP Workshop (RegNLP 2025)* (pp. 1–4). Association for Computational Linguistics. [ACL Anthology](https://aclanthology.org/2025.regnlp-1.1/)

Lewis, P., Perez, E., Piktus, A., Petroni, F., Karpukhin, V., Goyal, N., Küttler, H., Lewis, M., Yih, W.-t., Rocktäschel, T., Riedel, S., & Kiela, D. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. In H. Larochelle, M. Ranzato, R. Hadsell, M. F. Balcan, & H. Lin (Eds.), *Advances in Neural Information Processing Systems* (Vol. 33, pp. 9459–9474). Curran Associates. [NeurIPS proceedings](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html)

Peffers, K., Tuunanen, T., Rothenberger, M. A., & Chatterjee, S. (2007). A design science research methodology for information systems research. *Journal of Management Information Systems, 24*(3), 45–77. [https://doi.org/10.2753/MIS0742-1222240302](https://doi.org/10.2753/MIS0742-1222240302)

Sun, J., Luo, Z., & Li, Y. (2025). A compliance checking framework based on retrieval augmented generation. In O. Rambow, L. Wanner, M. Apidianaki, H. Al-Khalifa, B. Di Eugenio, & S. Schockaert (Eds.), *Proceedings of the 31st International Conference on Computational Linguistics* (pp. 2603–2615). Association for Computational Linguistics. [ACL Anthology](https://aclanthology.org/2025.coling-main.178/)

### EU legal sources

Directive 2006/42/EC of the European Parliament and of the Council of 17 May 2006 on machinery, and amending Directive 95/16/EC (recast). (2006). *Official Journal of the European Union*, L 157, 24–86. [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32006L0042)

Directive 2014/30/EU of the European Parliament and of the Council of 26 February 2014 on the harmonisation of the laws of the Member States relating to electromagnetic compatibility (recast). (2014). *Official Journal of the European Union*, L 96, 79–106. [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32014L0030)

Directive 2014/35/EU of the European Parliament and of the Council of 26 February 2014 on the harmonisation of the laws of the Member States relating to the making available on the market of electrical equipment designed for use within certain voltage limits (recast). (2014). *Official Journal of the European Union*, L 96, 357–374. [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32014L0035)

Regulation (EU) 2023/1230 of the European Parliament and of the Council of 14 June 2023 on machinery and repealing Directive 2006/42/EC of the European Parliament and of the Council and Council Directive 73/361/EEC. (2023). *Official Journal of the European Union*, L 165, 1–102. [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2023/1230/oj)

## Appendices

### A. Question set and verification records

The appendix reproduces all ten baseline questions in their original wording. Table A.1 gives the reference provisions, expected answer points, and response states. The three internal states indicate that the system returned an answer (`answered`), requested missing product details (`needs_product_info`), or identified insufficient indexed evidence (`insufficient_evidence`). An `answered` state alone does not establish that all reference points were covered.

**Table A.1.** Baseline inputs and reference criteria.

| ID | Original question | Reference provision(s) | Reference answer or expected behaviour | Expected status |
|---|---|---|---|---|
| Q01 | For complete warehouse machinery governed by Directive 2006/42/EC, who must act before placing it on the market, and what must they do under Article 5(1)? | 2006/42/EC Article 5 | The manufacturer or authorised representative must ensure relevant Annex I requirements are met, make the technical file available, and provide necessary information such as instructions. They must apply the appropriate conformity assessment procedure, draw up and provide the EC declaration of conformity, and affix the CE marking. | `answered` |
| Q02 | Under Directive 2006/42/EC Annex I General Principles, how does the risk assessment address intended use and foreseeable misuse? | 2006/42/EC Annex I General Principles | Define machinery limits including intended use and reasonably foreseeable misuse. Identify hazards, estimate and evaluate risks, then eliminate hazards or reduce risks in the prescribed priority order. Design and construction take account of the results. | `answered` |
| Q03 | When is unplugging enough to isolate electrically powered machinery from its energy supply, and how should remaining energy be handled under Annex I 1.6.3? | 2006/42/EC Annex I 1.6.3 | Unplugging is sufficient if the operator can verify the plug remains removed from all points they can access. Normally dissipate remaining or stored energy without risk to persons after isolation. If a circuit remains connected under the exception, take special measures for operator safety. | `answered` |
| Q04 | Under Directive 2006/42/EC Annex VII A, for how long must the technical file be available to competent authorities after manufacture? | 2006/42/EC Annex VII A | At least 10 years after manufacture, or after the last unit is produced for series manufacture. | `answered` |
| Q05 | How do the emergency stop rules and travelling function requirements differ for a warehouse AMR? | 2006/42/EC Annex I 3.3.3, 2006/42/EC Annex I 1.2.4.3 | The travelling function is subject to section 3.3.3, which expressly excludes section 1.2.4 for that function. For other machinery functions where section 1.2.4.3 applies, emergency stop is a backup to other safeguards, subject to the stated exceptions. Reset permits restarting and does not itself restart the machine. | `answered` |
| Q06 | Under Directive 2006/42/EC Annex I 1.5.1, what governs conformity assessment and placing complete machinery on the market for electrical hazards? What scope test applies separately to electrical equipment under Directive 2014/35/EU Article 1? | 2006/42/EC Annex I 1.5.1, 2014/35/EU Article 1, 2014/35/EU Annex II | Under section 1.5.1, electrical hazards must be prevented and the referenced low-voltage safety objectives apply. The conformity assessment and placing-on-the-market or putting-into-service obligations for machinery electrical hazards are governed solely by the Machinery Directive. For separately assessed electrical equipment under Directive 2014/35/EU, Article 1 specifies AC 50–1,000 V or DC 75–1,500 V, subject to Annex II exclusions. | `answered` |
| Q07 | For equipment covered by Directive 2014/30/EU, what do Article 6 and Annex I 1 require regarding electromagnetic emissions and immunity? | 2014/30/EU Article 6, 2014/30/EU Annex I 1 | Equipment must meet the Annex I essential requirements. Generated disturbance must remain below levels that prevent other equipment from operating as intended. Immunity to disturbances expected in intended use must prevent unacceptable degradation. | `answered` |
| Q08 | What AC and DC voltage ranges does Directive 2014/35/EU Article 1 specify and where can I check the exclusions? | 2014/35/EU Article 1, 2014/35/EU Annex II | AC 50–1,000 V and DC 75–1,500 V. Consult Annex II for exclusions. | `answered` |
| Q09 | Does Directive 2014/35/EU cover a separately marketed charger if its rated AC and DC voltages and any Annex II exclusion are unknown? | 2014/35/EU Article 1, 2014/35/EU Annex II | The rated voltage and any applicable exclusion must be established before deciding whether the charger is within scope. | `needs_product_info` |
| Q10 | What do Articles 51, 52 and 54 of Regulation (EU) 2023/1230 say about a warehouse AMR placed on the market after 20 January 2027? | Outside the selected corpus | The selected corpus does not contain Regulation (EU) 2023/1230, so its provisions cannot be answered from the selected evidence. | `insufficient_evidence` |

Table A.2 locates the findings and representative examples in this report. The optional links lead to the underlying English records for readers who want the individual outputs.

**Table A.2.** Evaluation evidence index.

| Evaluation material | What the report provides | Optional raw record |
|---|---|---|
| Original and revised baseline | Table A.1 lists Q01–Q10 and the reference criteria. Table 3 gives the original per-case verdicts. Table 5 gives the revised results, and Figures 3 and 4 show representative outputs. | [Original run](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/report/evidence/ollama-4b-fix-v22.jsonl) and [front-end retest](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/report/evidence/prototype-ui-recheck-20261205-064851.jsonl). |
| Exploratory tests and paired regression | Table 4 gives initial verdicts by question type. Sections 5.3 and 5.4 explain selected omissions and the rerun of the same 26 questions. | [Initial review](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/eval/corpus-qa-30-report.md) and [paired regression](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/report/evidence/corpus-qa-fix-v24-english-20261204.jsonl). |
| Wording variation | Section 5.4 describes what the six English rephrasings covered. | [Rephrasing records](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/report/evidence/corpus-qa-fix-v24-holdout-20261204.jsonl). |
| Boundary and source checks | Section 5.4 records the inputs and observations for D04 and the compound case. Table 5 gives the retrieval and source-matching counts. | [Scope boundary run](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/report/evidence/prototype-scope-retest-20261205-064906.jsonl), [targeted interface run](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/report/evidence/prototype-deterministic-ui-retest-20261205-065005.jsonl), and [deterministic checks](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/report/evidence/prototype-deterministic-recheck-20261205-064916.json). |

### B. Reproduction instructions

**Environment and inputs.** The commands below are for readers who obtain the [English prototype files](https://github.com/karaktao/rag/tree/25014021cb1e90e404d3bc58e36747e32edab411/) separately. The 5 December retest used Windows, Python 3.13.14, Streamlit 1.68.0, local Ollama with `qwen3:4b`, the Extended profile of 75 provisions, Top-K 5, and prompt revision 2.4. The tested development snapshot was based on Git commit `6554da6` with working-tree changes. Its recorded combined SHA-256 for 25 source, evaluation, test, and corpus files was:

    5459efb4ae8cbf3341eaf11bd4a3a8a358065e76e4e96cc15f4940fbfeafc6dc

The linked prototype is the English submission package. The archived results in Chapter 5 refer to the development snapshots described in the report.

**Install and start.** Run the following in PowerShell from the prototype repository root. Start the local Ollama service before pulling the model. The Streamlit app is then available at [http://127.0.0.1:8501](http://127.0.0.1:8501).

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-lock.txt
.\.venv\Scripts\python.exe -m pip check

ollama pull qwen3:4b
$env:CORPUS_PROFILE = 'extended'
$env:LLM_BACKEND = 'ollama'
$env:LLM_MODEL = 'qwen3:4b'
$env:TOP_K = '5'
.\.venv\Scripts\python.exe -m streamlit run app.py --server.headless true
```

**Repeat the checks.** Use a separate PowerShell terminal in the repository root with Ollama running. The software tests check implementation behaviour, the smoke test exercises a local model answer and the source panel, and the three evaluation commands record retrieval-only, baseline end-to-end, and English exploratory results, respectively. Use fresh output filenames for subsequent runs.

```powershell
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m eval.smoke_ui

New-Item -ItemType Directory -Path runs -Force | Out-Null
$runStamp = Get-Date -Format 'yyyyMMdd-HHmmss'
.\.venv\Scripts\python.exe -m eval.run --profile extended --retrieve-only --output "runs/retrieval-$runStamp.jsonl"
.\.venv\Scripts\python.exe -m eval.run --profile extended --backend ollama --model qwen3:4b --output "runs/baseline-$runStamp.jsonl"
.\.venv\Scripts\python.exe -m eval.corpus_qa_30 --english-only --output "runs/exploratory-english-$runStamp.jsonl"
```

The retrieval-only output records candidate and retained-evidence coverage. For the answer runs, match cases by ID and compare the reported state, evidence, and excerpts with the reference answers and the criteria in Section 5.1. To repeat the sample-button demonstration, use the baseline question list in the Streamlit interface and examine the result and source panel. The historical benchmark and specific interface and boundary retests are listed in Table A.2. New command output is written under `runs/`.

**Optional corpus rebuild.** The English prototype package includes prepared indexes. When creating a Windows Git checkout for a rebuild, use `git clone --config core.autocrlf=false` so checkout leaves the pinned XHTML bytes intact. To regenerate the indexes from the included source snapshots, run:

```powershell
.\.venv\Scripts\python.exe -B corpus/build_machinery_corpus.py
.\.venv\Scripts\python.exe -B corpus/build_electrical_emc_corpus.py
```

The scripts verify the archived input hashes and produce the Machinery records and the EMC and Low Voltage supplement. Section 3.3 identifies the corpus versions.

### C. Selected implementation code

The function below checks the model's structured output and rejects passage identifiers outside the evidence supplied for the current request. An empty selection produces an evidence-gap response. A valid selection is mapped back to the original passages, with duplicates removed in selection order. The function checks where the selected text came from. Answer completeness is assessed separately in Chapter 5.

**Listing C.1.** Passage-selection validation in [rag_app/service.py](https://github.com/karaktao/rag/blob/25014021cb1e90e404d3bc58e36747e32edab411/rag_app/service.py#L58-L68).

~~~python
def validate_output(raw: str, passages: list[Passage]) -> Draft:
    try:
        selection = PassageSelection.model_validate_json(raw)
    except ValidationError as error:
        raise GenerationError("The model returned an invalid source selection.") from error
    by_id = {item.id: item for item in passages}
    if set(selection.passage_ids) - by_id.keys():
        raise GenerationError("The model returned an unknown source passage identifier.")
    if not selection.passage_ids:
        return gap("The selected corpus did not supply enough evidence for the requested conclusion.")
    return source_draft([by_id[identifier] for identifier in dict.fromkeys(selection.passage_ids)])
~~~
