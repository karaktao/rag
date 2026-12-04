# RAG 研究参考文献

本清单收录学期项目提案中的 5 篇方法文献，供相关工作、原型设计和初步验证使用。法规问答的检索索引与答案引用应使用选定的 EUR-Lex 法规条文。下文的“项目用途”是对论文方法的项目内应用建议。

## 1. Lewis et al. (2020) — RAG 架构

*Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks*. Advances in Neural Information Processing Systems 33, 9459–9474.

- 论文方法（§2）将预训练生成模型与外部文档索引结合。检索器针对输入返回排名最高的段落，生成器使用检索段落辅助生成。
- 项目用途是在可单独更新的法规段落索引中检索证据，再把证据传给预训练模型。保留检索返回的条文标识，供生成引用和人工复核。[NeurIPS 论文记录](https://proceedings.neurips.cc/paper/2020/hash/6b493230205f780e1bc26945df7481e5-Abstract.html) · [官方 PDF](https://proceedings.neurips.cc/paper_files/paper/2020/file/6b493230205f780e1bc26945df7481e5-Paper.pdf)

## 2. Gao et al. (2023) — 逐项核查答案引文

*Enabling Large Language Models to Generate Text with Citations*. EMNLP 2023, 6465–6488. DOI 10.18653/v1/2023.emnlp-main.398.

- 论文提出 ALCE。§3.3 区分引文召回率和引文精确率，分别关注实质陈述是否获得充分支持，以及所列引文是否为支持对应陈述提供相关证据。
- 项目用途是在 8–10 道测试题的人工记录中逐项核对每个关键陈述及其条文引用，分别记录漏引、证据支撑不足和多余引文。[ACL Anthology 论文记录](https://aclanthology.org/2023.emnlp-main.398/) · [官方 PDF](https://aclanthology.org/2023.emnlp-main.398.pdf)

## 3. Es et al. (2024) — 评估检索与生成

*RAGAs: Automated Evaluation of Retrieval Augmented Generation*. EACL 2024 System Demonstrations, 150–158. DOI 10.18653/v1/2024.eacl-demo.16.

- 论文（§3）提出无需参考答案的评估框架，分别衡量答案对检索上下文的忠实性、答案与问题的相关性，以及上下文的相关性。
- 项目用途是记录两个环节的失败位置。检查正确条文是否出现在检索结果中，再判定回答是否忠实使用已检索的证据。答案正确性仍按提案对照 EUR-Lex 原文和参考答案逐题人工核查。[ACL Anthology 论文记录](https://aclanthology.org/2024.eacl-demo.16/) · [官方 PDF](https://aclanthology.org/2024.eacl-demo.16.pdf)

## 4. Aushev et al. (2025) — 法规问答检索

*RAGulator: Effective RAG for Regulatory Question Answering*. RegNLP 2025, 114–120.

- 论文在 RIRAG 挑战的 ObliQA 法规问答场景中使用 BM25 初筛候选段落，再利用 Transformer 嵌入处理候选。
- 项目用途是在需要找回精确条文编号、法规术语或其自然语言改写时，将 BM25 初筛与向量排序作为可比较的检索设计，用本项目的问题检查其是否找到目标条文。[ACL Anthology 论文记录](https://aclanthology.org/2025.regnlp-1.18/) · [官方 PDF](https://aclanthology.org/2025.regnlp-1.18.pdf)

## 5. Sun et al. (2025) — 法规义务的结构表示

*A Compliance Checking Framework Based on Retrieval Augmented Generation*. COLING 2025, 2603–2615.

- 论文把事实知识、法规和业务流程信息，以及检索和推理分层，并使用事件知识图谱表示法规中的主体、行为、状态和义务等信息。
- 项目用途是在法规段落与评估答案中保留完整的义务语境，使主体、条件、要求及适用的例外可以与条文一并核对。图谱及自动合规判定属于这篇论文的研究背景。[ACL Anthology 论文记录](https://aclanthology.org/2025.coling-main.178/) · [官方 PDF](https://aclanthology.org/2025.coling-main.178.pdf)