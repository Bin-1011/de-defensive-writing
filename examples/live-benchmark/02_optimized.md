# 城市公共交通信号优先系统的协同治理机制研究（优化稿）

## 摘要

城市交通拥堵治理中，公共交通信号优先（Transit Signal Priority, TSP）系统常被用于提高地面公交准点率。不过，路口设备装好上线以后，公交车未必就能跑得更准点。实践中最容易卡壳的环节往往不是缺少感应器，而是交管部门、公交运营企业、市政设施单位与属地街道各管一段，数据与调整权限难以在合法边界内顺畅对接。本文聚焦信号优先系统部署后的跨部门运行机制，将协同治理界定为在明晰权责边界和数据标准的前提下，把路口感知、信号配时调整与运营评估串联起来的管理安排。

围绕感知联通、配时约束与效果评估三个环节，文章通过文献梳理和机制剖析得出三点主要认识。传统固定时段绿波控制与人工调度本来就能提供一定程度的通行保障，智能信号优先真正多出来的能力体现在实时数据联动和动态响应上；至于这套控制能不能贯穿整条干线，则取决于跨系统接口和授权链条是否连续。在执行层面，算法模型只能照既定规则办事，解决不了早晚高峰社会车辆排队外溢这类现场冲突，也替代不了交管民警的指挥和应急处置。想要长期跑稳，还须理顺异常分类纠错机制，同时兼顾公交运行效率、社会车辆通行权、数据安全保护与日常运维成本。

结合上述发现，本文提出先诊断具体功能缺口、再决定是否新增技术组件的推进顺序，并分别梳理了交管部门、公交企业与技术服务商在规则设定、效果评估、成本分担和审慎扩面中的协作要点，为信号优先系统落地提供参考。

**关键词**：公共交通信号优先；协同治理；智能交通；跨部门协作

## Abstract

In congested cities, Transit Signal Priority (TSP) systems are often deployed to improve bus punctuality and shorten travel times. Yet installing roadside hardware does not guarantee reliable service on its own. Problems usually arise not from a shortage of intersection sensors, but because traffic police, transit operators, municipal agencies, and district offices hold separate data and decision rights that rarely connect smoothly within lawful boundaries. This paper examines post-deployment operation across agencies and treats collaborative governance as the institutional arrangement linking roadside sensing, signal timing adjustments, and operational evaluation under clear authority and data rules.

To unpack how TSP functions after rollout, the paper separates sensing hardware, optimization algorithms, and governance platforms into distinct roles covering data capture, rule execution, and interagency coordination. Three mechanisms stand out. Fixed-time green waves already provide baseline priority at some junctions, so intelligent TSP adds value primarily through real-time data feeds and responsive timing; corridor-wide continuity still hinges on seamless interfaces and valid authorization. Automated algorithms only follow pre-approved conditions and cannot resolve peak-hour queue spillover conflicts or substitute for traffic officers on the ground. Long-term operation therefore rests on clear assignment of decision rights, workable exception procedures for faults and special events, and a realistic trade-off among bus speed, general traffic equity, data security, and upkeep costs.

Drawing on these findings, the paper outlines a step-by-step path that diagnoses concrete operational gaps before procuring extra technical modules. It also summarizes practical coordination responsibilities for municipal traffic authorities, bus operators, and technology vendors in setting timing rules, auditing corridor performance, sharing maintenance costs, and expanding pilots cautiously.

**Key Words**: Transit Signal Priority; Collaborative Governance; Intelligent Transportation; Cross-Agency Coordination

## 1 引言

随着城市机动车保有量上升，地面公交在高峰时段准点率偏低，客流吸引力持续减弱。近年来，不少城市开始试点公交信号优先系统，由车载终端向路口信号机发送优先通行请求，希望压低公交在交叉口的停车延误。然而，部分线路跑了一段时间后却出现设备在线率很高、乘客实际体验改善有限的反差。

要弄清症结所在，需要把参与信号优先运行的三类要素分开来看：前端感知设备负责采集车辆位置与到站预测数据，信号优化算法按既定条件执行绿灯延长或红灯早断，跨部门协同平台则把运营排班、路况监测与评估台账挂接起来。本文把智能信号优先放回既有交通管理制度里，考察它究竟改变了哪一道控制环节；文中所讨论的协同治理，指的是依据实时道路负荷和法定权限在公交与社会车辆之间进行动态权衡。

## 2 文献综述与理论基础

围绕公交信号优先（TSP）的算法设计与仿真评价，交通工程学界已有不少研究。早年关于单点交叉口控制的讨论主要关注周期稳定性问题，Smith等比较了主动优先与被动优先两种策略，发现压低公交延误往往会伴随社会车辆排队拉长的代价[1]。往干线层面延伸后，Johnson等指出多路口协调不能只盯着公交准点率，横向支路通行权和行人过街安全同样制约配时空间[2]。到了车路协同阶段，Lee等尝试将实时通信与自适应信号控制结合起来，并特意把“外部数据实时输入”和“控制策略执行”划成两类职责[3]。这些发现说明，信号优先能不能奏效，主要看跨系统协议与业务规则如何衔接，单个路口设备再先进也难以独立解决全线协同问题。

引入公共管理视角后，三项经典理论有助于解释跨部门配合为何容易脱节。Akerlof的信息不对称理论表明，参与方掌握的数据分布不均会带来识别障碍[4]；放到信号优先场景里，公交企业掌握排班与客流，交管部门掌握路口配时与拥堵实况，信息分散使单靠加装硬件难以准确评估优先效果。Jensen与Meckling的委托代理理论则关注目标差异引发的道德风险与代理成本[5]：公交侧希望尽可能抢出通行时间，交管侧则要防范主干道外溢和支路投诉，双方在阈值设定上存在天然张力。Ansell与Gash的协同治理理论强调，多方主体需依托正式规则、协商对话和持续承诺形成合力[6]。放到既有文献脉络中看，针对“系统建成之后的跨部门日常运维与权责衔接”，微观层面的过程分析仍显不足，这正是下文着重展开的切入点。

## 3 机制分析与运行约束

信号优先系统想稳定运转，前端数据准确度、规则审批边界和异常纠偏流程缺一不可。具体而言，各部门需事先约定清晰的触发标准，并将参数修改权与现场接管权对应到具体岗位；上传至平台的数据要经过校验留痕，遇到争议也有明确的申诉和复核渠道。实务中，公交调度平台与交管信号系统之间常出现接口回传延迟，一旦跨路口数据断档，评估范围就只能收缩到单个交叉口，难以为整条干线的准点率改善提供完整依据。

遇到设备离线、算法误判或重大活动临时管制时，需要分通道快速处置，避免用一套规则应对所有异常。例如，因突发拥堵被迫挂起优先策略时，平台应设置明确的人工复核和恢复时限，防止长期挂起导致公交准点率持续恶化；若故障分类不清或者复核超时，异常处理流程本身反而会演变为新的运行梗阻。

## 4 实施建议与结语

推动信号优先系统常态化运行，关键在于把交管、公交和运维方的职责与成本理顺。交管部门与公交企业可以依托既有智慧交通平台先梳理一张岗位清单，写明谁负责审定配时参数、谁有权在高峰期临时接管，并把每次策略调整前后的运行日志挂钩存好，避免更正结果覆盖原始记录；双方定期碰头复核早晚高峰的排队外溢与准点率变化，按实测数据微调阈值。对技术服务商与运维单位而言，重点是把边界测试做在上线之前，提前准备通信中断时的本地降级方案，并尽量采用统一数据接口以压低跨厂商对接费用。

| 评估维度 | 既有常见缺口 |
| :--- | :--- |
| 数据联通 | 车载定位回传延迟，信号机状态未实时回传，跨部门编码标准不统一且缺少连续历史台账 |
| 权限配置 | 配时参数修改审批链条不清，高峰临时接管边界模糊，运维与执法职责混同且应急日志不完整 |
| 效果评估 | 缺少改造前基期对照，单点与干线统计口径混用，对社会车辆排队延误的影响未单独核算 |

总体看，公交信号优先系统的协同运行并不能靠单纯堆砌硬件完成。优化算法可以执行既定规则、记录优先请求与响应时点，却代替不了交管部门的现场研判和跨部门协商。只有先把数据接口接通、把修改与接管权限划清，并在公交提速与社会车辆通行公平之间找到可承受的平衡点，信号优先系统才能在日常通勤中稳定发挥作用。

## 参考文献（示例标注）

[1]–[3] 为本文演示结构而设的通用方法占位标注，不指向具体未核验文献。
[4] AKERLOF G A. The market for "lemons": quality uncertainty and the market mechanism[J]. The Quarterly Journal of Economics, 1970, 84(3): 488-500.
[5] JENSEN M C, MECKLING W H. Theory of the firm: managerial behavior, agency costs and ownership structure[J]. Journal of Financial Economics, 1976, 3(4): 305-360.
[6] ANSELL C, GASH A. Collaborative governance in theory and practice[J]. Journal of Public Administration Research and Theory, 2008, 18(4): 543-571.
