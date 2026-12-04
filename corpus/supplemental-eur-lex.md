# EUR-Lex 补充语料来源

核验日期为 2026-12-04。项目扩展配置同时加载[机械指令核心语料](machinery-directive.jsonl)及[电气安全与 EMC 补充语料](electrical-emc.jsonl)。补充文件包含 EMC 和 LVD 各 7 条英文记录。纯机械配置用于比较加入补充条款前后的检索结果。机械法规版本过渡资料用于人工核查。

| 法规 | 语料用途 | 英文官方公报原版 | 英文日期固定合并版 | 出版局 Cellar XHTML |
| --- | --- | --- | --- | --- |
| Directive 2014/30/EU，电磁兼容（EMC） | `emc` | [CELEX 32014L0030，OJ L 96，2014-03-29，pp. 79–106](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32014L0030) | [CELEX 02014L0030-20260530，2026-05-30](https://eur-lex.europa.eu/eli/dir/2014/30/2026-05-30/eng) | [英文 XHTML](https://publications.europa.eu/resource/cellar/671d8a5c-5389-11f1-b3e2-01aa75ed71a1.0006.02/DOC_1) |
| Directive 2014/35/EU，低电压（LVD） | `lvd` | [CELEX 32014L0035，OJ L 96，2014-03-29，pp. 357–374](https://eur-lex.europa.eu/eli/dir/2014/35/oj/eng/pdf) | [CELEX 02014L0035-20260530，2026-05-30](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A02014L0035-20260530) | [英文 XHTML](https://publications.europa.eu/resource/cellar/28a368e1-2d74-11f1-906d-01aa75ed71a1.0007.02/DOC_1) |
| Regulation (EU) 2023/1230，机械法规 | `transition_reference` | [CELEX 32023R1230，OJ L 165，2023-06-29，pp. 1–102](https://eur-lex.europa.eu/eli/reg/2023/1230/oj) | [CELEX 02023R1230-20260727，2026-07-27](https://eur-lex.europa.eu/eli/reg/2023/1230/2026-07-27/eng) | [英文 XHTML](https://publications.europa.eu/resource/cellar/4dffb5bc-9090-11f1-9262-01aa75ed71a1.0007.02/DOC_1) |

三个 HTTPS Cellar 直达链接均返回 HTTP 200 和 application/xhtml+xml。页面标题中的法规编号、语言和合并日期与上表一致。

## EMC 入库条款

| 条款 | 检索用途 | 英文原文定位 |
| --- | --- | --- |
| Article 2 | 核对设备范围、排除情形和更具体的欧盟立法对特定要求的影响。保留各款的条件。 | [Article 2](https://publications.europa.eu/resource/cellar/671d8a5c-5389-11f1-b3e2-01aa75ed71a1.0006.02/DOC_1#id-36416f90-c46c-48b7-9149-bfee4dae2efb) |
| Article 3(1), points (1)–(7) | 核对 equipment、apparatus、fixed installation、electromagnetic compatibility、disturbance、immunity 和 safety purposes 的定义。 | [Article 3，含选定定义](https://publications.europa.eu/resource/cellar/671d8a5c-5389-11f1-b3e2-01aa75ed71a1.0006.02/DOC_1#id-9732d47d-7b8b-4430-a1ac-a3a5cb00dbbf) |
| Article 3(2) | 核查在哪些条件下，拟由最终用户装入装置的部件或子组件，以及移动安装，会被视为 apparatus。 | [Article 3，见第 2 款](https://publications.europa.eu/resource/cellar/671d8a5c-5389-11f1-b3e2-01aa75ed71a1.0006.02/DOC_1#id-9732d47d-7b8b-4430-a1ac-a3a5cb00dbbf) |
| Article 6 + Annex I, points 1–2 | 将设备的基本合规义务与电磁干扰发射、预期使用环境中的抗扰度，以及固定安装的基本要求一并检索。 | [Article 6](https://publications.europa.eu/resource/cellar/671d8a5c-5389-11f1-b3e2-01aa75ed71a1.0006.02/DOC_1#id-4a011407-8cd6-4dd2-b6b6-502d1b649571) · [Annex I §1](https://publications.europa.eu/resource/cellar/671d8a5c-5389-11f1-b3e2-01aa75ed71a1.0006.02/DOC_1#id-2d6189a1-7a3e-4689-85ea-c11f5f269d4f) · [Annex I §2](https://publications.europa.eu/resource/cellar/671d8a5c-5389-11f1-b3e2-01aa75ed71a1.0006.02/DOC_1#id-368e8aa2-beb7-4120-99e5-f074e87fea79) |
| Article 19(1) | 与 Annex I §2 联查固定安装。该款包括用于特定固定安装且不另行在市场提供的装置例外及相应记录要求。 | [Article 19，见第 1 款](https://publications.europa.eu/resource/cellar/671d8a5c-5389-11f1-b3e2-01aa75ed71a1.0006.02/DOC_1#id-786a1bee-c187-4563-a553-dfdfcc347732) |

## LVD 入库条款

| 条款 | 检索用途 | 英文原文定位 |
| --- | --- | --- |
| Article 1 + Annex II | 查询电气设备的额定电压范围（交流 50–1,000 V，直流 75–1,500 V）及排除情形。范围问题应一并检索这两处。 | [Article 1](https://publications.europa.eu/resource/cellar/28a368e1-2d74-11f1-906d-01aa75ed71a1.0007.02/DOC_1#id-55cfc7da-caa3-4c1c-bcb1-dd7cdd9237cf) · [Annex II](https://publications.europa.eu/resource/cellar/28a368e1-2d74-11f1-906d-01aa75ed71a1.0007.02/DOC_1#id-e21ffb90-05a8-4d13-a4f7-0638f7cd4a73) |
| Article 3 + Annex I, points 1–3 | 查询上市安全条件及安全目标，包括安全装配与连接、电气设备自身引起的危险，以及外部影响造成的危险。 | [Article 3](https://publications.europa.eu/resource/cellar/28a368e1-2d74-11f1-906d-01aa75ed71a1.0007.02/DOC_1#id-7a29eabf-2ad4-4ad1-abc9-f1ebd7df445a) · [Annex I §1](https://publications.europa.eu/resource/cellar/28a368e1-2d74-11f1-906d-01aa75ed71a1.0007.02/DOC_1#id-a9635706-577d-42bf-9914-09936c4e727f) · [Annex I §2](https://publications.europa.eu/resource/cellar/28a368e1-2d74-11f1-906d-01aa75ed71a1.0007.02/DOC_1#id-b445e5ac-f9f0-499b-a3e1-9954e212f676) · [Annex I §3](https://publications.europa.eu/resource/cellar/28a368e1-2d74-11f1-906d-01aa75ed71a1.0007.02/DOC_1#id-05641770-5618-4a12-b325-ac358f6655dc) |
| Article 27 | 复核 2006/95/EC 的废止及旧引文对应规则。 | [Article 27](https://publications.europa.eu/resource/cellar/28a368e1-2d74-11f1-906d-01aa75ed71a1.0007.02/DOC_1#id-259bf4db-1e5b-42ea-94c2-f53ac3eafb23) |

遇到整机电气危险或符合性评定问题，先定位《机械指令》2006/42/EC Annex I §1.5.1。该条同时涉及低电压安全目标，以及机械指令对整机电气危险的符合性评定、投放市场和投入使用义务的规定。将整机问题与单独投放市场的电气设备范围问题分开检索。§1.5.1 原文直接引用 Directive 73/23/EEC 的安全目标。Directive 2006/95/EC Article 14 废止 73/23/EEC 并规定如何解释旧引文。Directive 2014/35/EU Article 27 自 2016-04-20 起废止 2006/95/EC，并规定对应的引文衔接。 索引里有机械指令 §1.5.1 和 2014/35/EU Article 27。2006/95/EC Article 14 用于人工核查。回答完整替代链时需要逐环证据，缺少中间环节时应说明检索证据不足。 [机械指令 PDF，第 21 页](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32006L0042#page=21) · [2006/95/EC Article 14](https://eur-lex.europa.eu/eli/dir/2006/95/oj/eng) · [2014/35/EU Article 27，第 18 页](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A02014L0035-20260530#page=18)

## 机械法规版本过渡

| 条款 | 检索用途 | 英文原文定位 |
| --- | --- | --- |
| Article 51(2) | 核对 Directive 2006/42/EC 废止日期 2027-01-20。 | [Article 51](https://publications.europa.eu/resource/cellar/4dffb5bc-9090-11f1-9262-01aa75ed71a1.0007.02/DOC_1#art_51) |
| Article 52(1)–(2) | 在 2027-01-20 前按照 2006/42/EC 合规投放市场的产品，此后可继续在市场上提供。自 2023-07-19 起，新法规第 VI 章经必要调整适用于这些产品，取代旧指令 Article 11，包括已按旧 Article 11 启动程序的产品。依据旧指令 Article 12 签发的 EC 型式检验证书及批准决定分别有效至各自到期。 | [Article 52](https://publications.europa.eu/resource/cellar/4dffb5bc-9090-11f1-9262-01aa75ed71a1.0007.02/DOC_1#art_52) |
| Article 54 | 区分生效日、2027-01-20 的一般适用日和条文列明的提前适用情形。 | [Article 54](https://publications.europa.eu/resource/cellar/4dffb5bc-9090-11f1-9262-01aa75ed71a1.0007.02/DOC_1#art_54) |
| 2023-07-04 Corrigendum，items 5–7、10–14 | 核对公报首刊与更正日期。首刊 Article 54 中的 2027-01-14 已更正为 2027-01-20。 | [官方公报更正，OJ L 169，pp. 35–36](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=CELEX%3A32023R1230R%2801%29) |

## 引用与复现

使用 `(celex, clause_id)` 作为记录身份。引用需要同时显示法规编号和条款编号。JSONL 另保存 `act_id`、`scope_tag`、`language`、`version_date`、`source_url`、`eur_lex_url` 和本地快照路径。Article 3(1)、Article 3(2) 和 Article 19(1) 的链接落到官方 XHTML 的对应条首，按记录中保留的编号定位条内段落。

`python -B corpus/build_electrical_emc_corpus.py` 从 `corpus/sources/` 的两份固定日期英文 XHTML 重建文件。脚本校验原始文件的 SHA-256。提取时整理空白和段落，移除 XHTML 的修订标记，保留条文措辞、编号和引用脚注。来源 © European Union, EUR-Lex。合并版适用 [EUR-Lex 再利用说明](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html?locale=en) 所列 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 许可。
