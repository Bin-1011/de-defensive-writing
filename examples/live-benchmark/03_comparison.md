# Live Benchmark Comparison（真实端到端对比实测）

> **真实性说明**：本目录记录了一次真实的 **Mode B（无报告盲扫模式）** 端到端实测——先正常生成一篇未刻意夸大畸形的中文学术研究短文（含英文 Abstract）作为基线初稿 [01_original.md](./01_original.md)，再严格按本仓库 `v2.0.0` 技能规程改写为 [02_optimized.md](./02_optimized.md)，最后直接运行 [verify_rewrite.py](../../skills/de-defensive-writing/scripts/verify_rewrite.py) 得到实测日志 [verification_log.txt](./verification_log.txt)。
>
> **不编造第三方检测数值**：本实验未向知网/维普等付费平台送检，因此**不包含任何虚构的 AI 率百分比**；所有量化数据均来自本仓库公开脚本的实际运行输出，任何人都可在本地一键复现。

---

## 1. 一键复现命令

```bash
python3 skills/de-defensive-writing/scripts/verify_rewrite.py \
  examples/live-benchmark/original.json \
  examples/live-benchmark/batch_01.json --strict
```

原始输出（[verification_log.txt](./verification_log.txt)，退出码 `0`）：

```text
=== Verifying batch_01.json ===
  Chars: old=4394, new=4388, ratio=0.999 (target 0.90..1.10)
  Defensive/AI patterns: old=20 -> new=0
  Colloquial hits: 0
  EN burstiness: std=9.21 words, sentences=11
  CN burstiness: std=23.91 chars, clauses=42, isometric_4_flag=False
```

---

## 2. 客观指标前后对比

| 指标 | 初稿 (`01_original.md`) | 优化稿 (`02_optimized.md`) | 变化说明 |
| :--- | :---: | :---: | :--- |
| 总字符数（正文 + 表格） | `4,394` | `4,388` | 比例 **`0.999`**（几乎 1:1 篇幅守恒） |
| 文献引文 `[1]`–`[6]` | 完整 | 完整 | **100% 一致**（零丢失、零篡改） |
| 防御 + 高危 AIGC 句架命中 | **`20`** | **`0`** | 全部 20 处触发模式清零 |
| 过度口语化词命中 | `0` | **`0`** | 保持正式学术语体 |
| 等长四连短句排比 (`isometric_4_flag`) | **`True`** | **`False`** | 已消除“标准要明确，权限要清晰，数据要可信，争议要能调” |
| 中文分句长度标准差（Burstiness） | `24.18`（51 句） | `23.91`（42 句） | 拆分超长并列句后保持自然波动 |
| 英文句长标准差（Burstiness） | `10.72`（10 句） | `9.21`（11 句） | 去除分词悬垂长句后保持合理节奏 |

> **初稿实际命中的 20 处模式明细**：`本文不预设智能信号优先系统必然优于`、`不是已证的普遍成效`、`不会使已经取得的路口监测记录失去意义`、`核心难点不在于缺乏路口监测设备，而在于`、`并非对全部路口实施无差别的绝对优先，而是`、`并非单纯的硬件堆叠，而是`、`唯有在……方能`、`精细化落地`、`双向关联并永久留痕`、`权责闭合`（3 处）、`动态平衡`（2 处）、`迈向精细化与可持续`、`综合来看，既有研究已在`、`综上所述`、`By decoupling`、`Grounded in`、`—data collection, conditional execution, and cro…—`。

---

## 3. 核心段落改写前后对照与诊断

### 对照 1：中文摘要收官句（`P[2]`）
- **病灶类型**：公文四字格 + “精细化落地 / 理论框架与实务参考”模板尾句
- **修改前**：基于上述机制分析，本文提出“先判明功能缺口、再选配技术组件”的实施路径，明确交管部门、公交企业与技术服务商在规则设定、效果核验、成本分账及审慎扩围中的协同要点，为城市公共交通信号优先系统的精细化落地提供理论框架与实务参考。
- **修改后**：结合上述发现，本文提出先诊断具体功能缺口、再决定是否新增技术组件的推进顺序，并分别梳理了交管部门、公交企业与技术服务商在规则设定、效果评估、成本分担和审慎扩面中的协作要点，为信号优先系统落地提供参考。

### 对照 2：英文 Abstract 分词悬垂开篇（`P[4]`–`P[5]`）
- **病灶类型**：连续 `By decoupling...` / `Grounded in...` 分词起句、破折号套嵌、`First... Second... Third...` 机械罗列
- **修改前**：`By decoupling sensing hardware, optimization algorithms, and governance platforms into three distinct functions—data collection, conditional execution, and cross-agency coordination—this paper examines how TSP operates... First, ... Second, ... Third, ... Grounded in mechanism explanation, and incorporating institutional coordination requirements, this paper proposes...`
- **修改后**：`To unpack how TSP functions after rollout, the paper separates sensing hardware, optimization algorithms, and governance platforms into distinct roles covering data capture, rule execution, and interagency coordination. Three mechanisms stand out. Fixed-time green waves already provide baseline priority at some junctions... Drawing on these findings, the paper outlines a step-by-step path that diagnoses concrete operational gaps before procuring extra technical modules.`

### 对照 3：引言稻草人式自我辩白（`P[7]`）
- **病灶类型**：病灶 1（稻草人否定）+ `并非……而是……`
- **修改前**：本文不预设智能信号优先系统必然优于传统固定配时方案，而是着重考察其在既有交通治理框架中究竟改变了哪一控制环节。本文所称协同治理，并非对全部路口实施无差别的绝对优先，而是依据实时负荷与法定权限开展动态权衡。
- **修改后**：本文把智能信号优先放回既有交通管理制度里，考察它究竟改变了哪一道控制环节；文中所讨论的协同治理，指的是依据实时道路负荷和法定权限在公交与社会车辆之间进行动态权衡。

### 对照 4：文献综述槽位填充平行句（`P[8]`）
- **病灶类型**：分号三连拼等权槽位综述体
- **修改前**：Smith等从单点交叉口控制切入，系统比较了主动优先与被动优先在公交延误、社会车辆排队长度与周期稳定性之间的权衡[1]；Johnson等进一步强调，干线级信号协调须在公交准点率、横向支路通行权与行人过街安全之间寻求动态平衡[2]；Lee等则提出将车路协同通信与自适应信号控制相融合的平台构想，并将“数据实时输入”与“控制策略执行”明确区分为两类职责[3]。
- **修改后**：早年关于单点交叉口控制的讨论主要关注周期稳定性问题，Smith等比较了主动优先与被动优先两种策略，发现压低公交延误往往会伴随社会车辆排队拉长的代价[1]。往干线层面延伸后，Johnson等指出多路口协调不能只盯着公交准点率，横向支路通行权和行人过街安全同样制约配时空间[2]。到了车路协同阶段，Lee等尝试将实时通信与自适应信号控制结合起来，并特意把“外部数据实时输入”和“控制策略执行”划成两类职责[3]。

### 对照 5：等长短句排比 + 段尾找补 + 公关免责（`P[10]`–`P[11]`）
- **病灶类型**：等长四连排比（`标准要明确，权限要清晰，数据要可信，争议要能调`）+ 段尾两头堵找补 + 公关/法务免责
- **修改前**：标准要明确，权限要清晰，数据要可信，争议要能调。……数据缺失会缩小评估范围，但不会使已经取得的路口监测记录失去意义。上述界定基于公开技术规范，并不排除部分城市后台存在更细致的容灾与降级规则。……但也不能预设所有延迟都构成运维违约；本文讨论的切换时限属于机制层面的制度设计，具体实施须与现行交通法规及部门职责规定相衔接。
- **修改后**：具体而言，各部门需事先约定清晰的触发标准，并将参数修改权与现场接管权对应到具体岗位；上传至平台的数据要经过校验留痕，遇到争议也有明确的申诉和复核渠道。……一旦跨路口数据断档，评估范围就只能收缩到单个交叉口，难以为整条干线的准点率改善提供完整依据。……若故障分类不清或者复核超时，异常处理流程本身反而会演变为新的运行梗阻。

### 对照 6：镜像公文排比、电报词表格与结语升华腔（`P[12]`、`TBL[0]`、`P[13]`）
- **病灶类型**：镜像 `一是/二是/三是` + 段尾自贬 + 表格分号名词串 + `综上所述，总体而言……唯有……方能`
- **修改前**：建议采取以下措施：第一，……一是……二是……三是……。第二，……一是……二是……三是……。以上建议是按城市条件作的方案选择，不是已证的普遍成效。……综上所述，总体而言，城市公共交通信号优先系统的协同治理并非单纯的硬件堆叠……唯有……方能推动……迈向精细化与可持续。
- **修改后**：完整改写稿见 [02_optimized.md](./02_optimized.md) 第 4 节——拆除镜像排比与段尾自贬，表格单元格改为自然短句，结语收束为平实克制的条件陈述。

---

## 文件清单

- [01_original.md](./01_original.md)：正常生成的基线初稿
- [02_optimized.md](./02_optimized.md)：应用 `de-defensive-writing` v2.0.0 后的优化稿
- [original.json](./original.json) / [batch_01.json](./batch_01.json)：供脚本复现的输入 JSON
- [verification_log.txt](./verification_log.txt)：`verify_rewrite.py --strict` 实测原始输出
