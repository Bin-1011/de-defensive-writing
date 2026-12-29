# De-Defensive Writing Skill（学术与专业写作去防御润色技能）

[English](#english-overview) | [中文说明](#中文说明)

An Agent Skill & Antigravity Plugin that systematically diagnoses and eliminates **over-defensive writing** ("过度防御性表达") in Chinese academic theses, journal papers, and professional research reports—**without loosening a single substantive evidence boundary, statistic, denominator, or citation**.

---

## 中文说明

### 为什么需要“去防御性表达”？

经过多轮审稿修改或 AI 辅助撰写的学位论文与研究报告，常常会出现**“过度防御综合征”**：
- 为了防杠精，开头先写一堆**稻草人式自我辩白**（“本文不预设方法 A 必然优于既有方案”“本研究不是随机对照实验”“复杂不代表永远不可优化”）；
- 每讲完一个正面论点，段尾必跟一句**自我拆台或两头堵找补**（“以上仅为方案选择，不是已证的普遍成效”“不会使已有记录失去意义”“不认定必然成立或必然缺失”）；
- 同一句数据局限在文献综述、研究设计、机制、案例、对策、结论**车轱辘式重复十几遍**；
- 甚至连**研究贡献节**末尾都在自贬（“上述四点只是框架整理，不是实证净效应”），连**致谢**都在感谢导师帮自己“把证据边界和结论限度写清楚”。

本 Skill 遵循**“去防御姿态，留实质严谨（Strip Defensive Posture, Preserve Substantive Rigor）”**原则：
- **100% 守住实质红线**：统计数值、分母口径、时间先后≠因果、概念区分与文献引文一处不改、绝不夸大外推；
- **系统清理五大防御病灶**：通过「全篇摸底 → 分章/分批交互对照审阅 → 保格式输出新副本 → 双重自动化核验」四步工作流，把焦虑的审稿补丁腔转化为沉稳、自信、克制的学术表达。

### 典型改写前后对比（通用题材示例）

| 病灶类型 | 防御性原文 | 去防御改写稿 |
| :--- | :--- | :--- |
| **稻草人辩白** | 本文不预设多级缓存必然优于传统数据库查询，而是考察不同读写比例下的延迟变化。 | 本文将多级缓存架构置于高并发读写场景中，重点考察其在不同读写比例下的延迟变化与一致性开销。 |
| **段尾找补** | 对节拍稳定的标准产线，可优先部署自动排产模块。以上是按条件作的方案选择，不是已证的普遍成效。 | 对节拍稳定的标准产线，可优先部署自动排产模块，通过固化工艺参数与物料齐套校验压降换线等待时间。 |
| **跨章重复免责** | 在第 2、3、4、5、6、7 章反复出现 12 次“缺乏同口径成本数据，无法测算净节约”。 | **首尾归位**：仅在研究设计与末章研究局限各正面交代一次，中间分析与对策章节彻底删除重复免责。 |
| **贡献节自贬** | 上述四点是分析框架上的整理，不是已得到实证估计的新增效果。 | 直接删去自贬尾巴，保持研究贡献节 100% 饱满正面。 |

### 安装方式

#### 1. 通过 Agent Skills CLI（通用：Antigravity / Claude Code / Cursor / Codex）
```bash
npx skills add Bin-1011/de-defensive-writing
```

#### 2. Google Antigravity 全局插件安装
将本仓库克隆或复制到全局插件目录即可自动加载：
```bash
# macOS / Linux
git clone https://github.com/Bin-1011/de-defensive-writing.git ~/.gemini/config/plugins/de-defensive-writing

# Windows PowerShell
git clone https://github.com/Bin-1011/de-defensive-writing.git "$env:USERPROFILE\.gemini\config\plugins\de-defensive-writing"
```

#### 3. Claude Code / Cursor / Codex 项目级安装
将 `skills/de-defensive-writing/` 目录复制到对应技能路径：
- Antigravity / Codex: `.agents/skills/de-defensive-writing/`
- Claude Code: `.claude/skills/de-defensive-writing/`
- Cursor: `.cursor/skills/de-defensive-writing/`

### 推荐使用提示词

- `检查这篇论文中的过度防御性表达，先做全篇摸底，再按章节逐批给出「原文 → 诊断 → 拟改写稿」对照。`
- `剔除这份研究报告中的稻草人辩白、段尾找补句和跨章重复免责，严格保留原有全部数据口径与文献引用。`

---

## English Overview

### What It Solves

Long-form academic theses and analytical reports—especially after multiple review cycles or AI-assisted drafting—frequently accumulate **over-defensive writing**:
1. **Pre-emptive Strawman Denials**: Denying extreme claims nobody made (*"this paper does not assume Method X is universally superior"*).
2. **Paragraph-End Retreating & Two-Way Hedging Tails**: Undercutting every analytical point at the end of the paragraph (*"this is only a design choice, not proven universal efficacy"*).
3. **Cross-Chapter Repetitive Disclaimers**: Repeating the same data/cost limitation 10+ times across every chapter instead of stating it once in Methodology and once in Limitations (**Bookend Rule**).
4. **Cascading Negations & Audit-Memo Boilerplate**: Stacking 3–5 negative clauses in one sentence or pasting PR/legal disclaimers into analytical prose.
5. **Adjacent & Cross-Section Apology Duplication**: Turning the *Contributions* section and even *Acknowledgments* into repetitive disclaimers.

### Workflow Built into `SKILL.md`

1. **Full-Text Audit & Guardrail Lock**: Extract the full document, inventory immutable factual/statistical/citation constraints, and quantify defensive hotspots per section.
2. **Interactive Batch Review**: For long manuscripts, walk through sections in 3–5 batches with `[Original → Diagnosis → Proposed Rewrite]` tables so the author stays in full control of tone.
3. **Format-Preserving Output**: Emit a clean new copy (preserving `.docx` styles, superscript citations, bookmarks, tables, and TOC sync when applicable).
4. **Dual Verification**: Verify zero residual targeted defensive phrases AND 100% preservation of all factual guardrails and citations.

## Repository Structure

```text
de-defensive-writing/
├── plugin.json                                     # Antigravity plugin manifest
├── assets/logo.svg                                 # Plugin icon (light/dark friendly)
├── README.md                                       # Bilingual documentation
├── LICENSE                                         # MIT License
└── skills/
    └── de-defensive-writing/
        ├── SKILL.md                                # Core skill instructions & 4-step workflow
        └── references/
            └── pattern-catalog.md                  # Generic cross-domain before/after catalog
```

## License

MIT
