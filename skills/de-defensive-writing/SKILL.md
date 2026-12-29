---
name: de-defensive-writing
description: >-
  Unified academic polishing skill that eliminates over-defensive phrasing AND
  reduces AIGC detection signals in Chinese academic theses, journal papers,
  research reports, and English abstracts—while preserving 100% of substantive
  rigor, citations, statistics, academic register, and .docx formatting.
  Supports dual-mode routing (AIGC report ZIP/PDF driven vs. blind scan) and
  ships zero-dependency Python tools for lossless .docx editing and automated
  verification. Use when the user asks to remove defensive writing ("去防御",
  "自我辩白", "段尾找补", "车轱辘免责"), reduce AI/AIGC detection rate ("降AI",
  "降AIGC", "去AI味", "知网AIGC报告", "英文摘要降AI"), or polish AI-assisted
  academic drafts. Does NOT provide plagiarism rewriting or similarity tuning.
---

# De-Defensive & De-AIGC Academic Writing (学术去防御与降 AI 润色)

## Core Principle & Non-Negotiable Guardrails

**去防御 ≠ 夸大结论；降 AI ≠ 口语化或洗稿。** 本技能将焦虑的审稿补丁腔与机械的大模型生成腔，转化为沉稳、具体、克制的真人学术写作，同时严守三条硬红线：

1. **实质严谨红线**：统计数值、计算分母、样本量、日期、政策条文、核心论点、研究框架与文献引用编号 `[n]` **100% 保持不变**；严禁捏造文献、数据、案例或访谈记录。
2. **学术语体雅正红线（Anti-Colloquialism）**：严禁为“降 AI / 拉高困惑度”走向网文口语或俗语化表达（如“插手”“拍脑袋”“一股脑”“栽在”“挡箭牌”“包打天下”“排座次”“走过场”“硬杠杠”）。目标文风应平实、具体、有主次推进感，贴合高水平中文实务学术论文与期刊论文标准。
3. **范围边界**：本技能**不提供查重率分析、查重率提升或降重洗稿服务**；改写时严禁刻意通过生硬同义替换规避学术常规表述与法规固定口径。

---

## Dual-Mode Automatic Routing (双模式自动路由)

收到任务后，先判断用户提供了哪些输入材料：

- **Mode A — 报告驱动模式（提供了 AIGC 检测报告单 ZIP / PDF）**：
  1. 逐份解压并读取全部报告单（简洁版 + 全文版），提取：送检总字符数、全文 AI 特征值、前/中/后位置分布、各章节 AI 率与字符占比、显著（红）与疑似（棕）片段位置。
  2. 先向用户汇报**核心问题诊断 + 高风险章节分布与 P0/P1/P2 优先级表**（不直接动笔改写）。
  3. 收到用户确认后，按贡献度从高到低分批改写。
- **Mode B — 无报告盲扫模式（仅提供 `.docx` / `.md` / 纯文本）**：
  1. 使用 [docx_tools.py](./scripts/docx_tools.py) 提取全文并锁定实质红线清单。
  2. 按下方「6 大核心病灶矩阵」对全篇做摸底扫描，输出分章问题分布表。
  3. 收到用户确认后，按风险从高到低分批改写。

---

## 6-Dimension Diagnostic Matrix

详见两份渐进披露参考手册：
- 过度防御病灶与修复后正反示范：[pattern-catalog.md](./references/pattern-catalog.md)
- 5 类 AIGC 真实检测机制、反口语化清单与低消耗模型 SOP：[aigc-patterns.md](./references/aigc-patterns.md)

| 维度 | 病灶类型 | 核心识别信号 | 核心改写策略 |
| :--- | :--- | :--- | :--- |
| **1** | **过度防御性表达** | 稻草人辩白、段尾撤退/两头堵找补、跨章车轱辘免责、公关/法务补丁、贡献节自贬 | 删除稻草人否定与段尾找补；执行**首尾归位原则（Bookend Rule）**；**严禁改用高 AI 模板替代** |
| **2** | **槽位填充式平行综述** | `[学者]从……切入，系统比较了……；……进一步指出……；这意味着……` 均等权重分号三连拼 | 按问题争点重组，拉出“详略不对称”与因果递进 |
| **3** | **公文四字格对策排比** | 堆砌`权责闭合/动态平衡/精细化落地/双向关联并永久留痕`及镜像`一是/二是/三是` | 还原为具体部门、岗位与业务动作，打破镜像对称 |
| **4** | **等长短句排比与表格电报串** | 字数几乎相等的四连短句排比；长表格单元格内分号隔开的纯名词短语串 | 合并因果主次拉高句长方差；表格改为自然短说明句 |
| **5** | **多层矩阵元话语与跨节滑窗** | 绪论/导览密集铺排`3×3`路标；上节收尾 + 小节标题 + 下节总起拼成 270–300+ 字概括窗口 | 直接从具体业务矛盾切入，打断跨标题概括句叠加 |
| **6** | **英文摘要分词悬垂模板** | 连续`Combining...`/`By decoupling...`/`Grounded in...`开篇、无空格破折号插入语、三动词轮换 | 全部改为主谓直陈句，混用长短句 |

---

## Standardized 4-Step Execution Workflow

### Step 1: 全文摸底与红线锁定
1. 若为 `.docx`，先提取结构化 JSON 供精准定位：
   ```bash
   python3 ./scripts/docx_tools.py dump "<input.docx>" "<scratch/original.json>"
   ```
2. 列出不可松动的硬性红线（关键数据/分母、概念区分、章节编号、全部 `[n]` 引文集合）。
3. **如已有报告（Mode A）**，必须读完压缩包内全部报告后再输出优先级方案；**如无报告（Mode B）**，输出 6 维度分章摸底表。等待用户确认范围与交互节奏后再进入改写。

### Step 2: 微批次改写（兼容低消耗模型防崩坏 SOP）
- **单批容量上限**：长文稿必须拆分为 **1,500–3,200 字符/批**（约半章或 1 章），严禁单轮合并改写多章或偷懒缩写。
- **保留 0% 安全区**：报告中未被标红且行文自然的实务分析段落保持原样，不无故大改。
- **每批固定输出三要素**：
  1. **修改前原文**（标注 `P[idx]` 或章节定位）
  2. **修改后文本**（与原稿段落 `P[idx]` 一一对应）
  3. **简短改动说明**（说明拆除了哪类防御/AI 特征、核对引文与学术语体情况）
- 将审定批次保存为 JSON（`{"paras": {"123": "..."}, "tables": {"0": [[...]]}}`），详见 [aigc-patterns.md](./references/aigc-patterns.md) 的 SOP 章节。

### Step 3: 自动化多维度质检（必跑）
每完成一批或全部批次后，运行零依赖校验脚本：
```bash
python3 ./scripts/verify_rewrite.py "<scratch/original.json>" "<scratch/batch_01.json>"
```
核验以下 5 项硬指标（任一失败必须返工修正后再进入下一步）：
1. **引文角标零丢失/零篡改**（展开 `[1,2]`、`[3-5]` 集合严格相等）；
2. **篇幅守恒**（默认字符比处于 `[0.90, 1.10]`，可用 `--min-ratio`/`--max-ratio` 调整）；
3. **高危防御与 AI 句架黑名单命中显著清零**；
4. **学术口语化黑名单 `0` 命中**；
5. **句长突发性达标且无连续 4 个等长短分句排比**。

### Step 4: 无损回写新副本与结构校验
```bash
python3 ./scripts/docx_tools.py apply "<input.docx>" "<scratch/rewrites_dir>" "<output_new.docx>"
python3 ./scripts/docx_tools.py inspect "<output_new.docx>"
```
- 默认输出**全新副本**，绝不原地覆盖用户原稿；
- 自动保护 `<w:pPr>`、首个非上标 `<w:rPr>`、书签、嵌入图形（拒绝覆盖含 `<w:drawing>`/`<w:pict>` 的段落）、OOXML 命名空间（无 `ns0:` 污染）以及 `[n]` 上标格式；
- 若在 `toc_sync` 中指定了微调后的标题，自动原位同步目录文字并在 `word/settings.xml` 启用 `<w:updateFields w:val="true"/>`；
- 提醒用户在 Word / WPS 中右键目录执行“更新域 → 只更新页码”后送检复测。
