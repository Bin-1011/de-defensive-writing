# De-Defensive & De-AIGC Writing Skill（学术去防御与降 AI 润色技能）

[English](#english-overview) | [中文说明](#中文说明)

An Agent Skill & Antigravity Plugin (v2.0.0) that unifies **over-defensive writing cleanup** ("去过度防御性表达") and **AIGC signal reduction** ("降 AI 率 / 去 AI 味") for Chinese academic theses, journal papers, professional research reports, and English abstracts—**without loosening substantive rigor, fabricating citations/data, slipping into colloquial slang, or breaking `.docx` formatting**.

> **Scope note**: This skill focuses strictly on **eliminating over-defensive posture** and **reducing AIGC generation artifacts** (not plagiarism rewriting / 洗稿). It avoids forced synonym-swapping and keeps standard scholarly terminology and statutory expressions intact.

---

## 中文说明

### v2.0.0 升级了什么？

在 v1.0.0 的实务应用中，我们发现了三个关键痛点：
1. **部分“去防御模板”本身会诱发高 AIGC 率**：例如“形成四方面工作：其一……其四……”“总体而言……并非单纯的……唯有在……方能推动……迈向精细化与可持续”，这类工整句架恰恰是知网 AIGC 检测器的高危触发信号。v2.0.0 已将所有替换模板改写为平实自然、低 AI 特征的学术表达。
2. **仅去防御覆盖不了 5 类真实 AIGC 特征**：新增 [aigc-patterns.md](./skills/de-defensive-writing/references/aigc-patterns.md)，系统拆解槽位填充式平行综述、公文四字格对策排比、等长短句排比与去框表格电报词串、多层矩阵式元话语、英文摘要分词悬垂起句等触发依据，并内置**学术语体雅正护栏（Anti-Colloquialism Guardrail）**防止低消耗模型把论文改成口语网文。
3. **补齐零依赖 Python 工程脚本（`scripts/`）**：新增纯标准库 `docx_tools.py`（无损提取、保上标引文与图表/书签回写、可选目录同步、结构健康检查）与 `verify_rewrite.py`（引文零丢失、字数守恒、防御/AI 句架、口语词黑名单、句长突发性 5 项自动化校验）。

### 六大核心病灶诊断矩阵

| 维度 | 病灶类型 | 核心特征 | 改写方向 |
| :--- | :--- | :--- | :--- |
| **1** | **过度防御性表达** | 稻草人自我辩白、段尾撤退找补、跨章车轱辘免责、公关/法务补丁、贡献节自贬 | 删冗余辩白、执行首尾归位原则（Bookend Rule），保留实质条件 |
| **2** | **槽位填充式平行综述** | `[学者]从……切入，系统比较了……；……进一步指出……；这意味着……` 均等权重分号三连拼 | 按争点拆散并拉出详略层次，用因果推进替代均等槽位打包 |
| **3** | **公文四字格对策排比** | `权责闭合/动态平衡/精细化落地/双向关联并永久留痕` 扎堆与镜像 `一是/二是/三是` | 还原为具体部门、岗位与业务动作，打破镜像排比 |
| **4** | **等长短句排比与表格电报串** | 字数相近的四连短句排比；长表格右列分号隔开的电报名词串 | 合并主次拉高句长方差；表格内改为自然短说明句 |
| **5** | **多层矩阵元话语与跨节滑窗** | 绪论/小结密集铺排 `3×3` 自我说明书；上节收尾 + 标题 + 下节总起连成 300+ 字滑窗 | 直接从具体业务矛盾切入，压缩重复路标词 |
| **6** | **英文摘要分词悬垂模板** | 连续 `Combining...`/`By decoupling...`/`Grounded in...` 开篇、破折号插入语、`illustrates/highlights/demonstrates` 轮换 | 全部改为主谓直陈句，混用长短句 |

### 双模式自动路由

- **Mode A（报告驱动模式）**：当用户提供了知网 / 其他平台 AIGC 检测报告（ZIP 或 PDF）时，先逐份提取全文 AI 率、前/中/后分布、章节占比与红/棕片段，按对总 AI 率的贡献排定 `P0 / P1 / P2` 优先级，待用户确认后再开展改写。
- **Mode B（无报告盲扫模式）**：当用户仅提供 `.docx` / `.md` 文稿时，通读全文并锁定实质红线，按上述 6 大病灶维度输出分章摸底表，待用户确认后分批推进。

> **不提供查重服务**：本技能不执行查重分析、降重洗稿或刻意提升/压低查重率；改写时严禁刻意同义替换常规学术表述与法规固定口径。

### 仓库结构

```text
de-defensive-writing/
├── plugin.json                                         # Antigravity 插件清单 (v2.0.0)
├── assets/logo.svg                                     # 插件图标
├── README.md                                           # 双语说明文档
├── LICENSE                                             # MIT 许可证
├── examples/
│   └── live-benchmark/                                 # 真实端到端对比实测与复现日志
│       ├── 01_original.md                              # 基线初稿（含中英文摘要与表格）
│       ├── 02_optimized.md                             # 应用 v2.0.0 优化后的稿件
│       ├── 03_comparison.md                            # 实测指标对比与逐段诊断报告
│       ├── original.json / batch_01.json               # 可复现脚本输入数据
│       └── verification_log.txt                        # verify_rewrite.py --strict 原始输出
└── skills/
    └── de-defensive-writing/
        ├── SKILL.md                                    # 核心指令、双模式路由与四步工作流
        ├── references/
        │   ├── pattern-catalog.md                      # 过度防御 5 类病灶图谱（已清除高 AI 模板）
        │   └── aigc-patterns.md                        # 5 类 AIGC 检测特征、语体护栏与低消耗 SOP
        └── scripts/
            ├── docx_tools.py                           # 零依赖 docx 提取 / 无损回写 / 健康检查
            └── verify_rewrite.py                       # 零依赖 5 项自动化质检脚本
```

### 安装方式

#### 1. 通过 Agent Skills CLI（通用：Antigravity / Claude Code / Cursor / Codex）
```bash
npx skills add Bin-1011/de-defensive-writing
```

#### 2. Google Antigravity 全局插件安装
```bash
# macOS / Linux
git clone https://github.com/Bin-1011/de-defensive-writing.git ~/.gemini/config/plugins/de-defensive-writing

# Windows PowerShell
git clone https://github.com/Bin-1011/de-defensive-writing.git "$env:USERPROFILE\.gemini\config\plugins\de-defensive-writing"
```

#### 3. 项目级技能目录安装
将 `skills/de-defensive-writing/` 目录复制到对应路径：
- Antigravity / Codex: `.agents/skills/de-defensive-writing/`
- Claude Code: `.claude/skills/de-defensive-writing/`
- Cursor: `.cursor/skills/de-defensive-writing/`

---

## English Overview

### What Changed in v2.0.0

v2.0.0 consolidates **over-defensive prose cleanup** and **AIGC signal reduction** into one end-to-end skill with zero-dependency Python tooling:
1. **Self-inflicted AI templates removed**: Rewrote legacy replacement templates in `pattern-catalog.md` that inadvertently triggered academic AIGC detectors.
2. **5 new AIGC pattern families (`references/aigc-patterns.md`)**: Covers slot-filled literature-review chains, bureaucratic four-character parallels, isometric short-clause rhythms & semicolon table strings, layered meta-discourse matrices across section headings, and English abstract participial-opener templates—paired with an **Anti-Colloquialism Guardrail** and a **micro-batch SOP (1,500–3,200 chars/batch)** for smaller/cheaper models.
3. **Zero-dependency Python scripts (`scripts/`)**:
   - `docx_tools.py` (`dump`, `apply`, `inspect`): preserves `<w:pPr>`, `<w:rPr>`, superscript `[n]` citations, bookmarks, embedded drawings/images, XML namespaces (no `ns0:` pollution), and optional TOC title sync.
   - `verify_rewrite.py`: validates exact citation preservation, length conservation, defensive/AI pattern reduction, zero colloquial slang, and sentence-length burstiness.
4. **Dual-mode routing**: Automatically routes between **Report-Driven Mode** (AIGC report ZIP/PDF provided) and **Blind-Scan Mode** (manuscript only). Plagiarism analysis/rewriting is intentionally out of scope.

### Quick Verification Commands

```bash
python3 skills/de-defensive-writing/scripts/docx_tools.py dump input.docx orig.json
python3 skills/de-defensive-writing/scripts/verify_rewrite.py orig.json batch_01.json
python3 skills/de-defensive-writing/scripts/docx_tools.py apply input.docx batch_01.json output.docx
python3 skills/de-defensive-writing/scripts/docx_tools.py inspect output.docx
```

## License

MIT
