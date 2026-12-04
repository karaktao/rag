# 工业移动机器人法规问答语料

| 检索配置 | JSONL 输入 | 记录数 |
| --- | --- | ---: |
| 扩展配置 | [机械指令核心语料](machinery-directive.jsonl)及[电气安全与 EMC 补充语料](electrical-emc.jsonl) | 75 |
| 纯机械对照配置 | [机械指令核心语料](machinery-directive.jsonl) | 61 |

扩展配置在仓库 AGV 和 AMR 的机械安全问答基础上，增加 2014/30/EU 的电磁兼容条款和 2014/35/EU 的低电压条款，共 14 条。索引和去重以 `(celex, clause_id)` 为唯一键。生成引用时保留法规编号、条款编号和对应的 `source_url`，避免把不同法规中的同名条款混用。

- [机械指令条款导航](machinery-directive.md)及[补充法规条款导航](supplemental-eur-lex.md)用于复核答案与引用。完整的[官方原文快照](sources/)可用于复现语料。机械指令电气条款中的历史引用链需要逐环核查，其中 2006/95/EC Article 14 供人工核对。
- [补充法规条款导航](supplemental-eur-lex.md)也提供 Regulation (EU) 2023/1230 的适用与过渡资料，供人工查证。该法规留在两种检索配置之外。
- [研究参考文献](research-references.md)收录供原型设计和评估使用的方法参考。

在项目根目录运行以下命令可根据已归档的英文 XHTML 重建两份 JSONL。

```powershell
python -B corpus/build_machinery_corpus.py
python -B corpus/build_electrical_emc_corpus.py
```
