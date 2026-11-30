# 调研文档：PMO 手册对 RPC 框架（D6/D7）的复用价值

---

id: pmo-rpc-reuse-RESEARCH
type: design
version: 1.1
status: draft
date: 2026-11-12
depends: [SPEC-PROCESS, ADR-0010]
upstream: null

---

> **Feature**: pmo-rpc-reuse（外部 PMO 作业规程 ↔ 本机 RPC 框架的复用边界与增量）
> **创建日期**: 2026-11-12
> **修订**: v1.1（2026-11-12，P-165 补 §8：**RPC 集群 × 多 agent CLI 编排机制对照**——CAP（v1 draft）/ acpx（ACP headless）/ A2A / arXiv 2505.14569 为 T1 外部锚点，RPC 侧 `DESIGN §7.3` 与 `BLINDSCAN-v2` 为 E1 直读；结论 = **RPC 编排原则同构不落后，差距在协调词汇（卡无 `depends_on` / `assigned_to` / 预算 / 取消）与适配层（无 manifest / ACP / A2A）**；新增 **6A+2B+2C+1H**，C-6 / C-7 均未实施）
> **修订**: v1.0（2026-11-12，P-165：把 P-164 的转换批注（[PMO_TASK_ASSIGNMENT_HANDBOOK.md](../../docs/PMO_TASK_ASSIGNMENT_HANDBOOK.md) 附录 A）推进为**面向 RPC 现状**的深入分析——E1 直读 `D:\RPC` 关键文件取证现状，对照 PMO 手册机制逐项判增量；结论 = 增量集中在**编排层的最小可视化与停止规则**，不在「补 DAG / 健康监控 / 崩溃恢复」；**零代码、`D:\RPC` 零写入、不新增依赖**）
> **状态**: draft（只出分析与建议，不改本仓流程正文、不改 RPC 任何文件）
> **Spec 步骤**: Step 1-2
> **任务来源**: 用户指令「暂时不推送 先落档分析报告 再结合当前RPC框架现状进行深入分析 有什么复用价值」

---

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 20 | 本仓 / `D:\RPC` / 转换稿的机械取证（E1；另 2 条既有跨仓调研转引标 E2，见附录 A）；A-15~A-20 为 §8 编排机制（CAP / acpx / A2A / arXiv blueprint / RPC DESIGN §7.3 / BLINDSCAN-v2） |
| B 推断类 | 5 | 由 A 类推出的判定（见附录 B）；B4 同构判定 / B5 差距分层 |
| C 类（决策） | 7 | 不参与 R7 机械对账（DR-2；复用建议 C-1~C-7，均未实施） |
| 假设区 | 3 | 未实测项（见附录 C）；H3 = CAP / acpx 单源直读 |

> **取证口径**：`D:\RPC` 侧事实一律为**本次直读**（E1，给出文件 + 行号）；**仅「缺口三项」（DAG / 健康监控 / 崩溃恢复）**转引本仓 [distributed-agent RESEARCH v1.4 §4.4](../distributed-agent/DISTRIBUTED_AGENT_RESEARCH.md)（其原始取证为跨仓会话记忆摘要，标 E2，未经本次逐条源码复核——见 H1）；`DESIGN §7.3`（已否决）与 `BLINDSCAN-v2` 为 v1.1 直读（E1）。PMO 手册事实一律引转换稿（E1，源 PDF sha256 已登记）。

---

## 1. 调研目标

1. **增量**：PMO 手册（12 角色 / 看板七状态 / 派活七要素 / 两关卡 / 停止规则）对 **RPC 当前 D6/D7 现状**，哪些是真增量？
2. **反向**：RPC 现状里哪些机制**已经强于** PMO 手册，因此 PMO 无可复用？
3. **边界**：复用是否会把编排框架、第二真值源或外部依赖带进来（守 ADR-0010 三问与 RPC 侧「不追框架」裁决）？

## 2. 方法

| 来源 | 方式 | 取证等级 |
|---|---|---|
| `D:\RPC\spec\d6-agent-standard\test-cards\cpphub-001.md` | 直读 front-matter 与任务描述 | **E1** |
| `D:\RPC\spec\d6-agent-standard\ARCHITECTURE.md` | 直读章节结构（边界 / 数据流 / 并发 / 退出码） | **E1** |
| `D:\RPC\spec\d6-agent-standard\OPEN-ISSUES.md` | 直读末段读数（数据行 / ✅ / 仍开 / 门禁三色） | **E1** |
| `D:\RPC\docs\2026-09-23_Spec_Workflow能否作为D6-D7工作流基准_调研.md` | 直读判定矩阵 K-1~K-5 与三条实施纪律 | **E1**（其内部引用的社区数字为 E3） |
| 本仓 [PMO_TASK_ASSIGNMENT_HANDBOOK.md](../../docs/PMO_TASK_ASSIGNMENT_HANDBOOK.md) | 直读转换稿 §3 / §5 / §9 | **E1** |
| RPC 缺口与已否决清单 | 转引 [DISTRIBUTED_AGENT_RESEARCH.md](../distributed-agent/DISTRIBUTED_AGENT_RESEARCH.md) §4.4 | **E2** |

> **边界**：不读 `D:\RPC` 的 1 MB `OPEN-ISSUES.md` 全文、不读 `DEVELOPMENT-LOG.md`（335 KB）；只取结构性读数，避免以局部读数冒充全量。

## 3. RPC 现状取证

### 3.1 派发契约（E1）

【A】A-1 任务卡 front-matter 的实际键为 **`proj` / `task` / `model` / `cli` / `sensitivity` / `readonly` / `timeout_s` / `accept-golden` / `status` / `note`**，**无 `depends_on` / `join` / 文件范围字段**。来源：`D:\RPC\spec\d6-agent-standard\test-cards\cpphub-001.md:1-13`。

【A】A-2 「文件范围」以**散文**表达而非机读字段：「除修改这两个既有源文件外，**不得新增任何文件，不得修改其他文件**」。来源：同文件 `:17-19`。

【A】A-3 完成标准由**主控站独立断言**，并明示「**非模型自写测试**」：「通过主控站 golden 判据（由 wrapper 在任务结束后以独立断言验证，非模型自写测试）」。来源：同文件 `:17`。

【A】A-4 架构层已有**系统边界 / 模块划分 / 数据流 / 并发模型（G11 双层锁）/ 控制流与退出码 / 密钥契约 / 部署形态 / 演进接缝**八个章节。来源：`D:\RPC\spec\d6-agent-standard\ARCHITECTURE.md` §1~§9。

【A】A-5 问题账本读数为 **数据行 160 · ✅ 156 · 仍开 4**；门禁（全量）**绿灯 46 · 黄灯 3 · 红灯 0**。来源：`D:\RPC\spec\d6-agent-standard\OPEN-ISSUES.md` 末段读数。

### 3.2 既有跨仓判定（E1 直读，其内部外部数字为 E3）

【A】A-6 该调研把「基准」拆为 K-1 流程 / K-2 协议 / K-3 词表 / K-4 门禁形态 / K-5 权威源，判定为 **K-3 ✅、K-4 ✅、K-1 ◐、K-2 ◐、K-5 ◐（可委托但不得继承）**。来源：`D:\RPC\docs\2026-09-23_Spec_Workflow能否作为D6-D7工作流基准_调研.md` §1~§2。

【A】A-7 同文给出 SLSA 两句作为判据：**消费方可自行判定并可委托**、**分级不传递（not transitive）**；并据此要求「共享词表（集中）+ 本地判定（分布）+ 机械 drift check」。来源：同文件 §5.1 / §6。

### 3.3 RPC 自述缺口（E2，转引）

【A】A-8 缺口（E2 转引）= **依赖 DAG / 健康监控 / 崩溃恢复「普遍空缺」**；**`review--peer` 未实现**；**coordinator 模式未投产**。**但「扇出未做」已被 E1 推翻**：`O-26 Split-Dispatcher` 已闭环（卡内 `decompose` 拆子卡 + **跨站各 1** 派发 + 结果 merge；实机 A/B 双站并行 **465.1 s ≪ 串行 720.8 s**，ratio **0.645**），`O-25` 可观测性（`.progress` 打点 / 分相预算估算 / 单文件看板）亦已闭环。来源：`D:\RPC\spec\d6-agent-standard\OPEN-ISSUES.md:1501-1537`（**E1**）+ [DISTRIBUTED_AGENT_RESEARCH.md](../distributed-agent/DISTRIBUTED_AGENT_RESEARCH.md) §4.4（E2，仅剩三项未复核）。

【A】A-9 已否决（该仓不得重提）= **编排框架（LangGraph / CrewAI / Temporal）**；RPC 对 80G 模型为 **−17% decode 税** ⇒ 独立端点而非 RPC；跨机投机解码 / PD 分离不可行；CLI 选型已定。来源：同上 §4.4。

### 3.4 PMO 手册的对应机制（E1，转换稿）

【A】A-10 看板状态为 **待办 / 进行中 / 待审查 / 待测试 / 完成 / 阻塞 / 待用户确认** 七态，且看板字段含**依赖列**。来源：[转换稿](../../docs/PMO_TASK_ASSIGNMENT_HANDBOOK.md) §4 / §9.1。

【A】A-11 派活 prompt 七要素 = 项目 / 任务 / 依据 / **文件范围** / **完成标准** / 约束 / 回报。来源：转换稿 §5.1。

【A】A-12 两个**固定关卡**（A 需求定稿 / B 发布前）+ 三类条件停点（需求分歧 / 对外不可逆动作 / **同一任务连续失败 2 次**）。来源：转换稿 §3.2。

【A】A-13 结果核实 = **主控至少亲自跑一次**它声称通过的验证命令，再改看板状态。来源：转换稿 §5.3。

【A】A-14 授权以**表**留痕（日期 / 授权操作 / 范围）；红线含「不 commit / push，除非本项目明确授权」。来源：转换稿 §8 / §9.2。

## 4. 对照矩阵

| 维度 | RPC 现状（E1） | PMO 对应（E1） | 增量判断 |
|---|---|---|---|
| 完成标准 | `accept-golden` + 主控独立断言（A-3） | 「完成标准 = 可执行命令 + 期望结果」（A-11） | **无增量**：RPC 已机械化，且强于「主控亲自复跑」 |
| 授权 | `sensitivity` / `readonly` 机读字段（A-1） | 授权记录表 + 红线（A-14） | **无增量**：RPC 是机读授权，PMO 是人工表 |
| 报告归档 | `.agent-run.json` 契约归一 + 退出码 2-12（A-4） | `reports/<日期>-<任务ID>-<角色>.md`（A-10） | **无增量**：RPC 已有更硬的出站契约 |
| 依赖表达 | 卡无 `depends_on`（A-1）；已有一级 `decompose` 拆子卡 + merge（A-8）；跨卡 DAG 自述空缺（A-8） | 看板**依赖列**（A-10） | **有增量（形态级）**：布尔跨卡依赖 + 阻塞态的最小表达 |
| 状态可见性 | 1 MB 问题账本 + 派生视图设计（A-5） | 七态小看板（A-10） | **有增量（视图级）**：任务级派生视图，非第二真值源 |
| 失败处置 | 未在卡契约中定义（A-1） | **连续失败 2 次 → 阻塞并问人**（A-12） | **有增量**：一条可执行的停止规则 |
| 人工关卡 | accept/golden 固化（A-3） | 两个固定关卡（A-12） | **部分增量**：RPC 缺「卡冻结 / accept 冻结」两点的人确认记录 |
| 文件范围 | 散文约束（A-2） | 七要素之一（A-11） | **有增量**：机读化后可由派发器前置校验 |
| 角色分离 | 单卡单 cli + 主控判据（A-3） | 12 角色花名册（A-10 邻节） | **无增量**：RPC 无多角色负载 |
| 编排框架 | 已否决（A-9） | PMO 是 skill（主会话调度），非框架 | **可相容**：形态吸收不违否决 |

## 5. 判断（B 类）

**B1（增量边界）** PMO 手册对 RPC 的增量只在「编排层的最小可视化 + 停止规则」：依赖列、阻塞 / 待确认两态、失败 2 次即停、文件范围机读化；它**不提供** DAG 引擎、健康监控与崩溃恢复，无法补 RPC 自述的这三项空缺。依据：A-1 / A-8 / A-10 / A-11 / A-12。

**B2（反向强项）** RPC 在「完成标准的机械性」与「授权的机读化」上**已强于** PMO：accept-golden 由主控独立断言、`sensitivity` / `readonly` 是卡字段；因此 PMO 的「主控亲自复跑」与「授权记录表」对本仓无复用价值，**反向可作本仓的参照**。依据：A-1 / A-3 / A-13 / A-14。

**B3（互补对）** 唯一真正互补的一对是「PMO 的依赖列 + 阻塞态 + 失败两次即停」↔「RPC 的依赖 DAG / 健康监控 / 崩溃恢复普遍空缺」——这是**形态级补位**（让缺口可见、可停），不是**能力级补齐**（不产生调度器）。依据：A-8 / A-10 / A-12。

## 6. 复用建议（C 类，均未实施）

【C】C-1 **任务卡增布尔依赖字段**：`depends_on: [卡ID]` + 卡状态七态（含 `blocked` / `awaiting_user`）。**代价** = 卡 schema 变更（需 RPC 侧裁）；**不做** = 依赖继续靠人记；**边界** = 只做布尔依赖，不做拓扑序 / 关键路径（与 C-15 同：无可测基数不合成）。

【C】C-2 **看板改为派生视图**：从卡 front-matter + `.agent-run.json` + 问题账本派生，不新增真值源。**代价** = 一个生成器（其侧已有派生视图设计）；**不做** = 1 MB 手工账本继续兼任进度视图。

【C】C-3 **文件范围机读化**：`allowed_paths` / `forbidden_paths` 两键，派发前校验、回收后核对。**代价** = wrapper 解析与判据；**不做** = 「不得新增文件」仍是散文，越界只能事后人看。

【C】C-4 **失败 2 次即停**作为派发器策略（非门禁）：同一卡连续 2 次 accept FAIL ⇒ 置 `blocked` 并停止重派。**代价** = 计数位点（run 记录已可支撑）；**不做** = 无限重派。

【C】C-5 **两个冻结时点**：卡冻结（对应关卡 A）与 accept 冻结（对应关卡 B），只补「人确认」一行记录，不新增流程。**代价** = 一行记录；**不做** = PMO 的两关卡只有一半（RPC 已有 golden 固化，「人确认」无痕迹）。

## 7. 不借清单

- **12 角色花名册**：RPC 是单卡单 cli + 主控判据，无多角色负载；引入即 12 个不可核验的环境态依赖。
- **`docs/pmo/` 四件档案**：会与卡契约 / `.agent-run.json` / 问题账本形成第二真值源；本报告只借**看板形态**（C-2 派生）。
- **覆盖率 ≥ 80% 硬门槛**：RPC 侧是任务派发与 golden 判据，不适用统一覆盖率线。
- **飞书同步 / `meegle`**：外部依赖 + 对外动作，违零依赖与授权红线。

## 8. 补充调研——RPC 集群 × 多 agent CLI 的编排机制（v1.1）

> **任务来源**：用户指令「分析一下当前是否有什么最大化编排RPC集群 多个agent CLI实现复杂任务的机制或框架 之前RPC框架里面写了编排规则 是否距离社区案例还有差距」
> **增量口径**：只补 P-165 未覆盖的「跨卡 / 长程 / 适配」三层；单卡契约层结论（§3.1 / B2）不重研。

### 8.1 社区机制（T1，官站直读）

【A】A-15 **CAP（CLI Agent Protocol）** 已发布 **v1 draft（2026-05-18）**，定位 = **orchestrator ↔ CLI agent** 的专用层：以 **PTY 为通用底座** + 快路径（stream-json / gRPC / ACP / A2A）；**多智能体编排是其核心**——plan propagation、`_meta.cap.assigned_to` 指定接收者、**跨 agent 消息一律经 orchestrator 且人类可审**、**git worktree 隔离**、**预算聚合 + 硬取消**；每个 agent 一个 `cap-agent.toml` manifest。来源：[cap-protocol.org](https://cap-protocol.org/)（**单一来源未交叉验证**，见 H3）。

【A】A-16 **acpx** 是 ACP（Zed，editor↔agent）的 **headless CLI** 实现：多适配器（Pi / OpenClaw / Codex / Claude / `--agent`）、**持久 session 并行**、queue-aware prompt、**崩溃自动重载**、permission 策略（`--approve-all` / `--approve-reads` / `--deny-all`）、**flows**（acp / action / compute / decision / checkpoint + **replay**）、`acpx/runtime` 可嵌入。来源：[acpx.sh](https://acpx.sh/)（单一来源，见 H3）。

【A】A-17 **A2A v1.0** 由 Linux Foundation 批准（2026-03-12）并进入生产采用：150+ 组织支持、383 个社区实现、5 种官方 SDK；核心三原语 = Agent Card / Task（`submitted→working→input-required→completed/failed/canceled`）/ Artifact；JSON-RPC 2.0 over HTTPS。来源：[Linux Foundation 新闻稿](https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year) / [a2a-protocol.org](https://a2a-protocol.org/latest/)（同 distributed-agent A-1，此处为复用锚点）。

【A】A-18 arXiv **2505.14569「Agent Context Protocols」** 把 **persistent execution blueprint** 定义为 **依赖图 + 通信 schema** 的组合，作为多 agent 执行的上下文载体。来源：[arXiv 2505.14569](https://arxiv.org/abs/2505.14569)（摘要级）。

【A】A-19 RPC **`DESIGN §7.3` 已否决**「Anthropic coordinator 模式做编排层」进入 MVP，留作 **D7+ 候选**；非目标含 `review--peer`、trae 派发、站内 coordinator。来源：`D:\RPC\spec\d6-agent-standard\DESIGN.md` §7.3 + 非目标节（**E1**）。

【A】A-20 RPC **`BLINDSCAN-v2` 实证结论**：扇出**必须押编排层并发 HTTP**（跨站各 1）；**agent 内自扇出被否证**；**gate 必须留在编排层**。来源：`D:\RPC\spec\d6-agent-standard\BLINDSCAN-v2-orchestration.md`（**E1**）。

### 8.2 对照结论（B 类）

**B4（同构判定）** RPC 的编排原则**不落后**：其「gate 留在编排层 + agent 内不自扇出 + 产出方不得自评」与 CAP 的 **orchestrator-mediated** 模型**同构**，且 RPC 侧有实测否证支撑（A-20），强于多数只给框架不给判据的社区案例。落后的是**协调词汇**（卡上无 `depends_on` / `assigned_to` / 预算 / 取消）与**适配层**（无 manifest / ACP / A2A），不在原则。依据：A-15 / A-19 / A-20。

**B5（差距分层）** 三项缺口**成本差两个量级**：跨卡布尔依赖与停止规则是**卡字段级**（同 C-1 / C-4，低代价）；durability 可从**既有事件流**派生 replay 语义（RPC 已是 event sourcing，不必引 Temporal）；interop（manifest / ACP）是**新增适配层**，代价最高且当前无第二 CLI 需求 ⇒ **最后做**。依据：A-15 / A-16 / A-19。

### 8.3 建议（C 类，均未实施）

【C】C-6 **借形态不借运行时**：不引入 CAP / ACP / LangGraph / Temporal 任一运行时；只吸收三项形态——① 卡字段 `depends_on` / `assigned_to` / `budget` / `cancel_policy`（与 C-1 / C-4 合并落地）；② run 级 **checkpoint / replay 语义**（在既有事件流上定义，不新增存储）；③ 最小 `agent.toml` manifest（cli / model / permission / timeout），**仅在出现第二个 CLI 时**启用。**代价** = RPC 侧 schema 与 wrapper 改动（其侧裁）；**不做** = 多卡协调继续靠人；**边界** = 不触达物理约束。

【C】C-7 **物理约束不可编排化**：跨站各 1 并发与「模型流量不进 RPC」是**硬件事实**，任何编排机制都不能越过；因此不应把「最大化并发」作为目标函数，只应做「**最大化单卡确定性 + 最小化跨卡等待**」。**代价** = 无（约束声明）；**不做** = 会用框架能力冒充吞吐能力。

### 8.4 文献验证表（F4）与证据边界

| 引用 | ID | 验证方式 | 状态 | 命中或差异 |
|---|---|---|---|---|
| CAP 官站 | `https://cap-protocol.org/` | URL 解析 + 官站直读（2026-11-12） | **已解析（单源，未交叉验证）** | 命中：orchestrator↔CLI / PTY 底座 / plan propagation / `assigned_to` / worktree 隔离 / 预算 + 硬取消 |
| acpx 官站 | `https://acpx.sh/` | URL 解析 + 官站直读（2026-11-12） | **已解析（单源，未交叉验证）** | 命中：多适配器 / 持久 session / 崩溃重载 / permission 策略 / flows checkpoint + replay |
| A2A 协议站 | `https://a2a-protocol.org/latest/` | URL 解析 + 官站直读（2026-11-12） | 已解析 | 命中：Agent Card / Task / Artifact（与 distributed-agent A-1 一致） |
| Linux Foundation 新闻稿 | `https://www.linuxfoundation.org/press/a2a-protocol-surpasses-150-organizations-lands-in-major-cloud-platforms-and-sees-enterprise-production-use-in-first-year` | URL 解析 + 直读（2026-11-12） | 已解析 | 命中：150+ 组织 / 生产采用 |
| arXiv 2505.14569 | `arXiv:2505.14569` | ID 解析 + 摘要直读（2026-11-12） | 已解析（**摘要级**） | 命中：persistent execution blueprint = 依赖图 + 通信 schema |

- **外部单源**：CAP / acpx 为官站直读且未交叉验证，CAP 仍是 **v1 draft**（H3）；框架排名类材料为 T2/T3，未在本节引用为事实。
- **未做对照实验**：三项缺口的实际收益未测；本节只做「机制 ↔ 缺口」的形态对应。
- **不改 RPC**：A-19 / A-20 为只读取证；C-6 / C-7 均未实施。

## 9. 边界与诚实声明

- 本报告是**形态建议**，不是 RPC 侧实施；**`D:\RPC` 零写入**、本仓零代码、零新门禁、零新依赖。
- **未做对照实验**：无法证明 C-1~C-7 落地后降低失败率或返工；只证「缺口与形态存在对应」（H2）。
- **§8 外部机制为单源直读**：CAP / acpx 未经第二来源交叉验证且 CAP 为 v1 draft（H3）；不据此主张 RPC 应引入任何框架。
- **缺口三项为 E2 转引**：依赖 DAG / 健康监控 / 崩溃恢复的「普遍空缺」来自跨仓调研摘要，未逐条读 `D:\RPC` 源码复核（H1）。
- **不违 RPC 已否决**：C-1~C-5 均不引入编排框架、不改 RPC 内核、不做调度器；与「工具可以拒、思想可以留」一致（ADR-0010）。
- **与既有 K-1~K-5 判定的关系**：本报告不推翻其结论（A-6），只补「编排层形态」这一未被 K-1~K-5 单列的面。

---

## 附录 A. A 事实类断言清单（20 条）

| # | 断言 | 取证 |
|---|---|---|
| A-1 | 任务卡 front-matter 实键，无 `depends_on` / `join` / 文件范围字段 | E1 `D:\RPC\spec\d6-agent-standard\test-cards\cpphub-001.md:1-13` |
| A-2 | 文件范围为散文（不得新增文件 / 不得修改其他文件） | E1 同文件 `:17-19` |
| A-3 | accept-golden 由主控站独立断言，明示非模型自写测试 | E1 同文件 `:17` |
| A-4 | ARCHITECTURE 八章：边界 / 模块 / 数据流 / 并发 G11 双层锁 / 退出码 / 密钥 / 部署 / 演进 | E1 `ARCHITECTURE.md` §1~§9 |
| A-5 | 问题账本：数据行 160 / ✅156 / 仍开 4；门禁 46 绿 / 3 黄 / 0 红 | E1 `OPEN-ISSUES.md` 末段 |
| A-6 | 既有判定 K-3 ✅ / K-4 ✅ / K-1 ◐ / K-2 ◐ / K-5 ◐ | E1 `docs\2026-09-23_...基准_调研.md` §1~§2 |
| A-7 | SLSA：消费方可判定并可委托；分级不传递 ⇒ 共享词表 + 本地判定 + 机械 drift | E1 同文件 §5.1 / §6 |
| A-8 | 缺口 = 依赖 DAG / 健康监控 / 崩溃恢复空缺；review--peer 未实现；coordinator 未投产；**但 O-26 扇出与 O-25 可观测性已闭环（E1 推翻「扇出未做」）** | **E2** 转引 distributed-agent §4.4 + **E1** `OPEN-ISSUES.md:1501-1537` |
| A-9 | 已否决：编排框架 / RPC 对 80G 模型 −17% decode 税 / 跨机投机解码 | **E2** 同上 §4.4 |
| A-10 | 看板七态 + 依赖列 | E1 转换稿 §4 / §9.1 |
| A-11 | 派活七要素 | E1 转换稿 §5.1 |
| A-12 | 两固定关卡 + 三类停点（含失败 2 次） | E1 转换稿 §3.2 |
| A-13 | 主控亲自复跑验证命令 | E1 转换稿 §5.3 |
| A-14 | 授权记录表 + 不 commit/push 红线 | E1 转换稿 §8 / §9.2 |
| A-15 | CAP v1 draft：orchestrator↔CLI 层，PTY 底座 + 快路径；plan propagation / `assigned_to` / 消息经编排器 / worktree 隔离 / 预算聚合 + 硬取消 / `cap-agent.toml` | T1 [cap-protocol.org](https://cap-protocol.org/)（单源，H3） |
| A-16 | acpx：ACP headless CLI，多适配器 / 持久 session / 崩溃自动重载 / permission 策略 / flows checkpoint + replay / 可嵌入 runtime | T1 [acpx.sh](https://acpx.sh/)（单源，H3） |
| A-17 | A2A v1.0（2026-03-12 LF 批准）：150+ 组织 / 383 实现 / 5 SDK；Agent Card / Task / Artifact | T1 LF 新闻稿 + a2a-protocol.org |
| A-18 | arXiv 2505.14569：persistent execution blueprint = 依赖图 + 通信 schema | T1 [arXiv](https://arxiv.org/abs/2505.14569)（摘要级） |
| A-19 | RPC `DESIGN §7.3` 否决 coordinator 进 MVP，留 D7+ 候选；非目标含 `review--peer` / trae 派发 / 站内 coordinator | E1 `DESIGN.md` §7.3 + 非目标节 |
| A-20 | RPC `BLINDSCAN-v2`：扇出押编排层并发 HTTP（跨站各 1）；agent 内自扇出被否证；gate 留编排层 | E1 `BLINDSCAN-v2-orchestration.md` |

## 附录 B. B 推断类断言清单（5 条）

```
{"id": "B1", "type": "增量边界", "text": "增量只在编排层最小可视化 + 停止规则，不含 DAG/健康监控/崩溃恢复"}
{"id": "B2", "type": "反向强项", "text": "RPC 的完成标准机械性与授权机读化已强于 PMO，故该两项无复用价值"}
{"id": "B3", "type": "互补对", "text": "依赖列+阻塞态+失败两次即停 ↔ 依赖 DAG/健康监控/崩溃恢复空缺 = 形态补位非能力补齐"}
{"id": "B4", "type": "同构判定", "text": "RPC 的 gate 留编排层 + 不自扇出 + 产出方不自评与 CAP orchestrator-mediated 同构；差距在协调词汇与适配层而非原则"}
{"id": "B5", "type": "差距分层", "text": "卡字段级（依赖/停止规则）< 事件流派生 replay < 新增适配层（manifest/ACP）；按代价排序，interop 最后做"}
```

## 附录 C. 假设区（3 条）

| # | 假设 | 未验证原因 |
|---|---|---|
| H1 | [H1] `D:\RPC` 的**跨卡依赖 DAG / 健康监控 / 崩溃恢复**三项仍处于「普遍空缺」 | 转引自跨仓调研摘要（E2）；本次 E1 复核已确认 **O-25 / O-26 闭环**（扇出与可观测性已落地），故「扇出未做」不成立；剩余三项仍未经本次源码逐条复核 |
| H2 | [H2] C-1~C-7 落地后会减少「越界改动 / 无限重派 / 依赖遗忘」类事故 | 无对照样本；需在 RPC 侧试点并记录前后读数（同本仓 §6.7 预注册精神） |
| H3 | [H3] CAP / acpx 的能力描述代表其当前真实实现 | 官站单源直读，未做第二来源交叉验证；CAP 仍为 **v1 draft**，规范可能变更 |

**Review 签字**: _________ 日期: _________
