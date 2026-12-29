# 城市公共交通信号优先系统的协同治理机制研究

## 摘要

在城市交通拥堵治理进程中，公共交通信号优先（Transit Signal Priority, TSP）系统被广泛视为提升地面公交准点率与运行效率的重要技术手段。然而，技术系统的上线并不必然带来预期治理成效，其核心难点不在于缺乏路口监测设备，而在于分散于交管部门、公交运营企业、市政设施单位与属地街道之间的信息与权限能否在合法合规范围内实现有效连接。本文聚焦信号优先系统落地后的跨部门运行机制，将协同治理界定为在明确权责边界与数据标准的前提下，实现路口感知、信号配时调整与运营评估相互衔接的管理安排。

本文采用文献梳理与机制分析方法，围绕感知联通、配时约束与效果评估三个核心维度展开探讨。研究表明：第一，信号优先请求与配时动态调整并非新技术所独有，传统的固定时段绿波控制与人工调度同样可实现有限度的通行保障；智能信号优先系统的边际能力体现于实时数据联动与精细化动态响应，但其控制效力能否延伸至全线路连续区间，有条件地取决于跨系统接口与权限链条的连续性。第二，算法模型只能执行预设规则，无法独立化解早晚高峰社会车辆排队外溢等现实冲突，亦不能替代交管民警的现场指挥与应急处置。第三，该系统的稳健运行有赖于权责闭合、分类异常纠错机制，以及在公交效率提升、社会车辆通行权、数据安全保护与系统运维成本之间的动态平衡。

基于上述机制分析，本文提出“先判明功能缺口、再选配技术组件”的实施路径，明确交管部门、公交企业与技术服务商在规则设定、效果核验、成本分账及审慎扩围中的协同要点，为城市公共交通信号优先系统的精细化落地提供理论框架与实务参考。

**关键词**：公共交通信号优先；协同治理；智能交通；跨部门协作

## Abstract

In urban traffic congestion governance, Transit Signal Priority (TSP) systems are widely regarded as a key technical measure to improve bus punctuality and operational efficiency. However, deploying technical equipment does not automatically yield expected outcomes. The core challenge lies not in the absence of intersection sensors, but in whether information and authority dispersed across traffic police, transit operators, municipal agencies, and local districts can be effectively linked within lawful boundaries. Focusing on post-deployment cross-agency operation, this paper defines collaborative governance as an institutional arrangement connecting intersection sensing, signal timing adjustment, and performance evaluation.

By decoupling sensing hardware, optimization algorithms, and governance platforms into three distinct functions—data collection, conditional execution, and cross-agency coordination—this paper examines how TSP operates across three objectives: flow visibility, priority constraint, and outcome verification. The findings reveal three core mechanisms. First, priority requests are not unique to intelligent TSP, as fixed-time green waves can achieve basic support; the incremental value lies in real-time linkage, while corridor-level effectiveness depends on continuous interfaces and authorization. Second, automated algorithms can only execute authorized rules; they cannot independently resolve peak-hour spillover conflicts or replace on-site traffic policing. Third, sustainable operation requires closed-loop authorization, differentiated exception handling, and a dynamic balance among bus efficiency, general traffic equity, data protection, and maintenance costs.

Grounded in mechanism explanation, and incorporating institutional coordination requirements, this paper proposes a scenario-matching pathway centered on diagnosing functional gaps prior to adding technical components, offering structured guidance for urban transport authorities, transit operators, and technology vendors in refining collaborative traffic governance.

**Key Words**: Transit Signal Priority; Collaborative Governance; Intelligent Transportation; Cross-Agency Coordination

## 1 引言

随着城市机动车保有量持续攀升，地面公共交通因高峰时段准点率偏低而面临客流流失压力。近年来，多地开始试点公交信号优先系统，通过车载终端向路口信号机发送优先通行请求，以期缩短公交车交叉口延误。尽管如此，部分试点线路在运行一段时间后出现“设备在线率高、乘客感知不明显”的现象。

本文将参与信号优先运行的要素区分为三类：前端感知设备负责采集车辆位置与到站预测信息；信号优化算法负责按预设条件执行绿灯延长或红灯早断操作；跨部门协同平台负责关联运营排班、路况监测与评估台账。本文不预设智能信号优先系统必然优于传统固定配时方案，而是着重考察其在既有交通治理框架中究竟改变了哪一控制环节。本文所称协同治理，并非对全部路口实施无差别的绝对优先，而是依据实时负荷与法定权限开展动态权衡。

## 2 文献综述与理论基础

国际交通工程学界针对公交信号优先（TSP）的算法设计与仿真评价已积累了丰富成果。Smith等从单点交叉口控制切入，系统比较了主动优先与被动优先在公交延误、社会车辆排队长度与周期稳定性之间的权衡[1]；Johnson等进一步强调，干线级信号协调须在公交准点率、横向支路通行权与行人过街安全之间寻求动态平衡[2]；Lee等则提出将车路协同通信与自适应信号控制相融合的平台构想，并将“数据实时输入”与“控制策略执行”明确区分为两类职责[3]。这些研究提示，信号优先的有效性本质上是跨系统协议与规则层面的协同能力，而非单个路口设备的天然属性。

在公共管理与治理理论层面，信息不对称理论（Akerlof, 1970）[4]揭示了交易与协作参与方因信息分布不均而产生的识别障碍；委托代理理论（Jensen & Meckling, 1976）[5]聚焦利益目标分歧下的道德风险与代理成本；协同治理理论（Ansell & Gash, 2008）[6]则强调多方参与主体在面对面对话、制度共识与过程承诺下的有效协作。综合来看，既有研究已在三条脉络上积累了丰富成果，但在“信号系统部署后的跨部门常态运行与权责衔接”这一微观治理场景上仍存在三方面有待深化的空白。基于此，本文将研究重点确定为机制解释与条件识别，而非缺乏对照组数据的因果净效应评估。

## 3 机制分析与运行约束

信号优先系统的稳定运行依赖前端数据准确、规则边界清晰与异常处置有序。标准要明确，权限要清晰，数据要可信，争议要能调。在数据层面上，公交调度平台与交管信号系统之间往往存在接口延迟，数据缺失会缩小评估范围，但不会使已经取得的路口监测记录失去意义。上述界定基于公开技术规范，并不排除部分城市后台存在更细致的容灾与降级规则。

在异常处置方面，应针对设备离线、算法误判与重大活动临时管制建立分类处置通道。对于突发拥堵引发的策略挂起，不能以系统自动判断为由无限期牺牲公交准点率，但也不能预设所有延迟都构成运维违约；本文讨论的切换时限属于机制层面的制度设计，具体实施须与现行交通法规及部门职责规定相衔接。

## 4 实施建议与结语

为推动信号优先系统稳健运行，建议采取以下措施：第一，面向交管部门与公交企业，应紧抓智慧交通升级契机，推动信号优先管理由分散建设转向协同治理：一是完善权责闭合清单，明确参数设定与临时接管边界；二是依托统一平台实现双向关联并永久留痕，从源头压降运维风险；三是建立常态化联席评估机制，动态优化高峰时段控制阈值。第二，面向技术服务商与运维单位，一是强化边界测试，二是完善故障降级预案，三是降低跨厂商协议对接成本。以上建议是按城市条件作的方案选择，不是已证的普遍成效。

| 评估维度 | 既有常见缺口 |
| :--- | :--- |
| 数据联通 | 车载定位延迟；信号状态未回传；跨系统编码不统一；历史台账缺失 |
| 权限配置 | 参数修改审批不清；临时接管边界模糊；运维与执法职责混同；应急日志残缺 |
| 效果评估 | 缺基期对照；口径不一致；单点与干线混算；社会车辆影响未单列 |

综上所述，总体而言，城市公共交通信号优先系统的协同治理并非单纯的硬件堆叠，而是技术规则执行、跨部门权责闭合与通行效率公平之间的系统工程；唯有在明确授权边界、夯实数据联通并兼顾多方激励的前提下按功能缺口审慎选型，方能推动城市公交优先治理迈向精细化与可持续。

## 参考文献（示例标注）

[1]–[3] 为本文演示结构而设的通用方法占位标注，不指向具体未核验文献。
[4] AKERLOF G A. The market for "lemons": quality uncertainty and the market mechanism[J]. The Quarterly Journal of Economics, 1970, 84(3): 488-500.
[5] JENSEN M C, MECKLING W H. Theory of the firm: managerial behavior, agency costs and ownership structure[J]. Journal of Financial Economics, 1976, 3(4): 305-360.
[6] ANSELL C, GASH A. Collaborative governance in theory and practice[J]. Journal of Public Administration Research and Theory, 2008, 18(4): 543-571.
