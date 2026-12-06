---
id: framework-deep-review-EXTERNAL-BENCHMARK-20261206
type: design
version: 1.0
status: in-review
date: 2026-12-06
depends: [framework-deep-review-DEEP-REVIEW-20261206, framework-deep-review-BLIND-REVIEW-RECONCILIATION, SPEC-PROCESS]
upstream: [P-175]
---

# 外部对照调研与 Orca 定位（2026-12-06）

> **用途**: 补齐 [DEEP_REVIEW_20261206.md](DEEP_REVIEW_20261206.md) §3 选型与 §5 未决表的两个缺口——① **外部对照调研缺失**（原未检索 spec-kit / Kiro / Cursor rules / Aider）；② **Orca 定位阻塞**（原「无可靠资料」）。
> **本文档只做调研与定位，不实施任何改造**；任何借鉴项立批时须重新判档。
> **证据分级（本文档自用，区别于仓内 A/B/C/H）**:
> - **S1** = 官方文档 / 官方仓库 README 直读（附 URL + 读取日期）
> - **S2** = 一手项目文档但为第三方镜像或转载
> - **S3** = 第三方评测 / 博客转述（仅作旁证，不作判据）
> - **UX** = 未取证（禁依赖）
>
> **检索日期**: 2026-12-06（全部来源为该日实读）。**禁网边界**: 本文档不核验各项目的源码实现，只核验其**公开声明**；「声明 ≠ 实现」的落差在 §8 显式登记。

---

## 1. 对照对象定位（先回答「它们各自是什么」）

| 对象 | 是什么 | **不是**什么 | 定位层级 |
|---|---|---|---|
| **GitHub Spec Kit** | 规格驱动开发（SDD）的**流程脚手架 + 模板 + 斜杠命令**，可插进 41 种 coding agent | 不是运行时、不是门禁引擎（核心流程**不自带机械门禁**） | 流程层（prompt/模板） |
| **Kiro（AWS）** | agentic IDE：specs（requirements/design/tasks）+ steering + hooks | 不是跨仓/跨 CI 的强制层；hooks 绑定 **IDE 生命周期事件** | 编辑器层（IDE 事件） |
| **Cursor Rules** | `.cursor/rules` 项目规则（markdown）+ Team Rules 强制位 | 「enforced」只表示**团队成员不可关闭**，不表示被验证 | 上下文注入层 |
| **Aider** | 终端 AI 结对编程，**per-edit** lint/test 循环 + git 自动提交 | 不是规格流程；无四文档、无档位、无批次门禁 | 单文件编辑层 |
| **Orca（stablyai/orca）** | 开源 **ADE / 多 agent 编排宿主**：30+ CLI agent 各在自己的 git worktree 并行，coordinator 分派 worker | 不是 workflow 状态机；**不提供确定性门禁语义** | 执行宿主层 |
| **ORCA（arXiv 2508.21304）** | **领域应用**（关系数据库因果分析的两个 agent：Data Wrangler + Causal Analyzer） | 不是通用 agent 框架（其自身论文把 LangGraph/AutoGen/CrewAI 列为「框架」） | 应用层（研究原型） |

> **Orca 名称歧义（本次定位的关键产出）**: 「Orca」至少有两个不相关对象。用户原话「langgraph orca 等 agent 框架」中，LangGraph 是**库/框架**，而 **stablyai/orca 是桌面应用（ADE）**、**ORCA 论文是领域原型**——**三者不在同一层**。「推广至 Orca」因此是一个**层级错配的提问**，§6 给出重述。

---

## 2. 事实卡（逐对象，均为 S1 直读）

### 2.1 GitHub Spec Kit

- **流程**: `Specify → Plan → Tasks → Implement → Converge`；另有独立的 Bug Fixing 与 Idea Assessment 入口（「independent entry points, not mandatory phases」）。
- **质量门禁的真实地位**: 官方参考页原文——「The commands are designed to run in order, but **only `/speckit.specify` is strictly required before `/speckit.plan`**. The clarify, checklist, and analyze commands are **quality gates you add** for anything with meaningful ambiguity.」⇒ 门禁**可选、建议性**，非强制。
- **Constitution**: 「guiding principles that **every later phase is evaluated against**」——评价依据，但评价者仍是 agent 自身。
- **审查独立性**: `/speckit.checklist` 原文——「An agent may help evaluate them when explicitly asked, but **implementation must not silently self-approve them**」——这是四个项目中对「实施者不得自审」表述最接近本仓 P1-5 的一条，但**无机械保证**。
- **产物形态**: 每阶段产出一份 Markdown，喂给下一阶段（天然分片）。
- **机械门禁**: 核心流程不含；官方页面把 **Quality Gates**（「policy-driven checks at agent, Git, and CI boundaries」）与 Architecture Guard、DocGuard 列为**社区扩展**（186 个）。
- **规模（官方自述）**: 147K+ stars / 320+ contributors / 43 integrations。
- 来源: [Spec Kit 官方站](https://github.github.io/spec-kit/index.html) / [Agentic SDD 参考](https://github.github.io/spec-kit/reference/agentic-sdd.html)（2026-12-06 读取；官方页标注 last updated 2026-11-04）。

### 2.2 Kiro（AWS）

- **Specs**: 需求 → 设计 → 任务；分 Feature Specs 与 Bugfix Specs。
- **Steering**: markdown 文件，给 agent 长期项目知识（≈ 本仓 `AGENTS.md` 的同类物）。
- **Hooks**: 事件驱动，可跑 agent prompt 或 shell 命令；触发点覆盖 `PostFileSave` / `PostFileCreate` / `PostFileDelete` / `UserPromptSubmit` / `Stop` / `PreToolUse` / `PostToolUse`；存储为 `.kiro/hooks/*.json`，**版本化 JSON schema**（IDE 1.0 起由 `.kiro.hook` 迁移）。
- **关键限制**: 触发面是**IDE / agent 生命周期事件**，不是 git/CI 边界 ⇒ 绕过 IDE（纯 CLI、外仓脚本）即失效。
- 来源: [Kiro 官方文档（hooks 0.x→1.x 迁移）](https://kiro.dev/fr/docs/ide/0x-reference/) / [Kiro 自定义 agent 配置参考](https://kiro.dev/docs/cli/custom-agents/configuration-reference/) / [Kiro 核心概念](https://kirotutorial.com/core-concepts/)（2026-12-06 读取）。

### 2.3 Cursor Rules

- **形态**: `.cursor/rules` 下 markdown，随 git 版本化；按 glob 作用域、`alwaysApply`、手动调用、或按相关性注入。
- **「强制」的真实语义**: Team Rules 的 **Enforce** = 「required for all team members and **cannot be disabled**」——是**开关层强制**，不是**执行层验证**。
- **优先级**: Team Rules > Project Rules > User Rules；项目侧同时识别 `AGENTS.md` / `CLAUDE.md` / `.cursorrules`。
- 来源: [Cursor Rules 官方文档](https://cursor.com/docs/context/rules) / [帮助中心：规则存放与团队规则](https://cursor.com/help/customization/rules.md)（2026-12-06 读取）。

### 2.4 Aider

- **per-edit 验证循环**: `--auto-lint` + `--lint-cmd`、`--auto-test` + `--test-cmd`——**每次编辑后**跑，失败则读错误、改、重跑；`--test` = 跑测试→修→退出。
- **git 原生**: 每次变更自动提交（生成 commit message）。
- **无规格层**: 无四文档、无档位、无批次概念；验证粒度 = 单次编辑。
- 来源: [Aider 配置文档](https://aider.chat/docs/config/aider_conf.html)（2026-12-06 读取）+ 第三方使用指南（S3，仅旁证）。

### 2.5 Orca（stablyai/orca）

- **定位（README 原文）**: 「The AI Orchestrator for 100x builders」；「**Orchestrate Agents** — Hand a big task to one agent. It splits the work, starts worker agents in their own workspaces, and brings their results back to you.」
- **并行隔离**: 「**Parallel Worktrees** — quickly split tasks into isolated environments, so multiple agents can work side by side without interfering」。
- **CLI**: `orca worktree create`、start workers、drive browser/desktop、schedule automations。
- **Git 集成**: 从 diff 起草 commit/PR；「send **failing checks** or PR review comments back to an agent to fix」——**读**校验结果并回灌 agent，但**不定义**校验规则。
- **自动化**: Bot schedules & triggers（每个工作日 9 点 / PR 打开 / check 失败 / webhook）；Bot 记忆为纯 markdown（`SOUL.md` / `MEMORY.md`）。
- **托管关系**: 支持 Claude Code / Codex / Cursor / Copilot / **Kiro** / OpenCode / Pi 等 30+ CLI agent ⇒ **它是这些 agent 的宿主，不是它们的替代**。
- **许可**: MIT。
- **规模（S3）**: 第三方博客称约 94.8k stars / 6.1k forks、v1.4.229（2026-10-17）；另有第三方报道称 2026-10/11 进入 Orchestrator V3（nested workers、plugins、managed remote hosts）。**S3 仅作旁证，不作判据**。
- 来源: [stablyai/orca README](https://github.com/stablyai/orca)（S1，2026-12-06 读取）；交叉：[explainx 评测](https://www.explainx.ai/blog/orca-stablyai-open-source-agent-orchestrator-worktrees-mobile-guide-2026)、[openorchestrators 月报](https://openorchestrators.org/news/orca-oct-nov-2026-catch-up/)（S3）。

### 2.6 ORCA（Orchestrating Causal Agent，arXiv）

- **形态**: `Agent Router` 把用户查询分为数据查询 / 因果查询，路由到 `Data Wrangler`（Table Explorer / Table Recommender / Text2SQL Generator）与 `Causal Analyzer`（Config Selector / Model Implementer / Interpreter）。
- **编排三要素（与本仓最相关）**: **shared state** + **human-verified checkpoints** + **dependency-aware step-wise workflow**；论文自述动机 = 「**preventing early specification errors from propagating downstream**」。
- **性能主张**: 相对 GPT-4o-mini 的 ATE 估计「over 7× improvement」；REEF 半合成数据集；CHI 2026 EA。
- **与框架的关系**: 论文 Related Work 明确把 **LangGraph / AutoGen / CrewAI 列为多 agent 框架**，ORCA 是**建在其上的应用**。
- 来源: [arXiv:2508.21304v2](https://arxiv.org/html/2508.21304v2)（2025-09-01 版；S1 摘要/引言/§3 直读）、[ACM DOI 10.1145/3772363.3798444](https://dl.acm.org/doi/full/10.1145/3772363.3798444)（S1 摘要）。

---

## 3. 八维对照（判据来源：本仓自身契约 + 上表事实）

| 维度 | 本仓 | Spec Kit | Kiro | Cursor Rules | Aider | Orca (ADE) | ORCA (论文) |
|---|---|---|---|---|---|---|---|
| **规格产物** | 四文档 + 非四文档 spec 产物 | spec / plan / tasks（每阶段一份 md） | requirements / design / tasks | 无（规则 ≠ 规格） | 无 | 无（管的是任务，不是规格） | 无（领域流水线内置） |
| **门禁执行层** | git hook + CI（**跨入口**） | agent prompt（建议性） | **IDE 事件** | 上下文注入 | **每次编辑后** | 宿主层（读 check 结果回灌） | agent 内部流程 |
| **门禁机械性** | **有**（脚本 exit code 判定） | 核心无；社区扩展有 | 有 shell 动作，但触发面限 IDE | **无**（不可关闭 ≠ 被验证） | 有（lint/test exit） | 无（不定义规则） | 无（human 判定） |
| **档位 / 裁剪** | **T1/T2/T3 + 强制升级五条** | 无档位；可选门禁 ≈ 弱裁剪 | 无 | 无 | 无 | 无 | 无 |
| **证据 / 审计** | **事件流 + 断言分级 + 声明=重数** | Markdown 产物链 | 产物 + hooks 日志（IDE 内） | 无 | git 历史 | diff 批注 + 使用量 | shared state（会话内） |
| **状态载体** | **单文件巨表**（P1-6 已越界） | 每阶段独立文件 | 每 spec 独立文件 | 规则文件 | git | worktree + 会话 | 会话 state |
| **复核独立性** | 同基座轮 E（P1-5）+ **本批新增输入面隔离盲审** | 声明「实施不得自审」，无机械保证 | 无 | 无 | 无 | 多 agent 并行 ≠ 独立复核 | human checkpoint |
| **失败姿态** | fail-closed（P-134 后）；人工入口有 fail-open 残留（P1-3） | 不适用（无门禁） | hook 失败可配置 | 不适用 | 测试失败即回灌 | 不适用 | human 兜底 |

**读法**: 七个对象中**只有本仓与 Aider 有真正的机械门禁**；Aider 的粒度是「单次编辑」，本仓的粒度是「批次 + 提交 + CI」。**「规格 × 档位 × 机械门禁 × 证据链」四者同时具备的，只有本仓。** 这是 §4 的结论基础。

---

## 4. 结论一：本仓的稀缺性被外部对照确认

1. **规格层与门禁层分离且都机械**——Spec Kit 有规格无门禁（核心），Kiro 有 hooks 但绑 IDE 事件，Cursor 的「强制」是开关层。本仓把**规则编译为校验器**（DC1-DC5 / R1-R7 / 视图对账 / step 门禁），是四者中唯一「书面纪律 → 可执行检查」的完整闭环。
2. **档位裁剪是独有设计**——七个对象**全部没有**「按改动面自动决定流程重量」的机制。Spec Kit 的「可选门禁」是**用户自选**，本仓的 T1/T3 是**路径判定 + 强制升级**。
3. **证据纪律是独有设计**——「声明 = 重数」「A/B/C/H 断言分级」「修复型回流不计正证据」在七个对象中**无对应物**。Orca 的 diff 批注与 usage 跟踪是**协作便利**，不是**证据约束**。
4. **反面确认（外部同样存在的病）**:
   - Cursor 的 enforced rules 与本仓 P2-6「语义在散文、强制在正则」**同病**，但本仓至少落到正则；
   - Kiro hooks 绕过 IDE 即失效，与本仓「本地 hook 可 `--no-verify`」同构，但本仓有 CI 兜底（Kiro 无等价远端层）；
   - Spec Kit 的「实施不得自审」只有**文字**，印证本仓 P1-5 不是过度要求，而是**业界普遍未解决**。

---

## 5. 结论二：可借鉴的五项（含落点与批归属）

| # | 借鉴项 | 外部依据 | 本仓落点 | 批归属 |
|---|---|---|---|---|
| B-1 | **阶段产物分文件**（每阶段一份 Markdown），而非单文件巨表 | Spec Kit / Kiro 均为每 spec 一套文件 | P1-6 ② 归档分片的外部佐证；**不改变**本仓四文档命名契约 | 批2 |
| B-2 | **per-edit 即时验证**（而非只在提交时） | Aider `--auto-lint` / `--auto-test`：每次编辑后跑、失败即修 | 本仓校验器前移候选：Write 后跑轻量检查（`dc_validator` 单文件模式 / 锚点校验），**不替代** pre-commit | 批1 观察项（成本低、可后置） |
| B-3 | **hook 触发点清单化** | Kiro 的 7 个触发点（PreToolUse / PostToolUse / PostFileSave / …） | 直接对应 P2-13「hook 触发面缺口」：本仓六 hook 的 `files` 正则只覆盖 3 类路径，可对照补全 | 批1（P2-13） |
| B-4 | **实施者不得静默自审** 的显式声明 | Spec Kit `/speckit.checklist` 原文 | 印证 P1-5；本仓已用 rubric 落地为可验证属性，**可补一句来源引用**增强说服力 | 批0（T3，纯文本） |
| B-5 | **worktree 级并行隔离** | Orca `Parallel Worktrees` + `orca worktree create` | 本仓盲审已手工使用（`git worktree add ../blind-review-wt b72ecd3`）；可固化为盲审 SOP 的一条命令 | 已落地（本批），无需新批 |

**不借鉴的三项**（避免过度工程）:

- **不引入 IDE 事件 hooks**（Kiro 模式）——本仓是 CLI/CI 优先，绑 IDE 会重造 P2-13 的同类缺口；
- **不引入社区扩展生态**（Spec Kit 186 扩展）——本仓规则集是自洽闭环，扩展生态会引入「谁审扩展」的新层级；
- **不引入多 agent 并行调度**（Orca 模式）——本仓无并发需求（P1-4 已降 P2），引入即过度工程。

---

## 6. Orca 定位裁决（阻塞解除）

### 6.1 歧义消解

| 候选 | 证据 | 结论 |
|---|---|---|
| **Orca（stablyai/orca）** —— 开源 ADE / agent 编排器 | README S1：30+ CLI agent、worktree 隔离、coordinator 分派 worker、`orca worktree create`、MIT | **用户语境最可能指向此对象**（与 LangGraph 并列作为「agent 生态工具」） |
| **ORCA（arXiv 2508.21304）** —— 因果分析多 agent 原型 | 论文 S1：Data Wrangler + Causal Analyzer；自述把 LangGraph/AutoGen/CrewAI 列为「框架」 | **不是框架**，是应用；作为「迁移目标」无意义 |
| 其它同名（Orca Slicer / Plotly cask / Microsoft Orca 模型） | README 自身注明「bare `orca` is an unrelated Plotly cask」 | 与本文无关 |

### 6.2 裁决

> **原 §5「Orca 对齐：阻塞（缺可靠资料）」→ 解除阻塞。裁决 = ①「推广至 Orca」的提问需重述；② Orca (stablyai) 不作迁移目标，可作执行宿主；③ ORCA (论文) 仅作设计参照。**

**理由（三条）**:

1. **层级错配**：本仓是「治理层」（规格 + 档位 + 门禁 + 证据），Orca 是「执行宿主层」（worktree + 多 agent 进程 + 会话）。二者**不竞争**——Orca 甚至把 Kiro 这类 IDE 作为被托管 agent。
2. **能力缺口**：Orca 不提供确定性门禁、不定义规格产物、无档位、无证据分级。把本仓迁入 Orca，等于**丢掉本仓全部核心资产**；反之把 Orca 作为宿主，本仓的门禁仍须自己跑。
3. **可组合点明确**：Orca 的 `worktree create` 可替代本仓盲审手工建 worktree；Orca 的「check 失败回灌 agent」可消费本仓 CI 结果；本仓的事件流可作为 Orca 之上**跨 agent 的统一审计层**。但**这三项都是可选集成，不是迁移**。

### 6.3 若未来真要做集成（条件触发，非现在）

| 触发条件 | 集成形态 | 前置 |
|---|---|---|
| 需要**多 agent 并行**跑同一批次的独立子任务 | Orca 作宿主，每 worker 一个 worktree，本仓门禁在 worker 内 pre-commit 跑 | 先修 P1-3（fail-closed）与 P1-4（并发锁） |
| 需要**跨机器/跨日**长任务 | Orca 远程 worktree + 本仓事件流 | 先做 P1-6（状态可分段读取） |
| 需要**非 git 状态**的编排 | **不选 Orca**（它围绕 git worktree 设计）⇒ 回到 LangGraph / Temporal 评估 | — |

> **与 DEEP_REVIEW §3.3 的关系**: LangGraph 的「条件触发」定位**不变**；Orca 的定位从「阻塞」改为「**执行宿主，非编排引擎**」。两者**不同层**，不构成二选一。

---

## 7. 对 DEEP_REVIEW §3 的选型修正（增补，不改原结论）

| 原表述 | 修正 | 依据 |
|---|---|---|
| §3.3「Orca（认知边界）：未获得可靠资料，无法给出针对性映射」 | **替换**为「Orca (stablyai) = 执行宿主层；ORCA (arXiv) = 领域应用层；均非通用编排引擎 ⇒ 不作迁移目标」 | §2.5 / §2.6 / §6 |
| §3.4 Phase 2「SPEC_PROCESS 十步 → StateGraph」 | **增补**：若采用 Orca 作宿主，StateGraph 仍须独立于 Orca 存在（Orca 无状态机） | §3 对照表「门禁机械性」行 |
| §3.2 判据 6「并发与幂等」 | **增补外部锚点**：Orca 的 worktree 隔离是「进程级隔离」而非「状态级幂等」，不能替代 P1-4 的锁 | §2.5 |

**外部锚点净结论**: 本仓「规则编译为校验器 + 档位 + 证据纪律」在七个对照对象中**无等价物**；差距不在编排引擎，而在**状态载体体积**（P1-6）与**门禁完备性**（批1）。这与盲审 R-11「瓶颈不在编排，在证据形态假设」**独立收敛**——两条互不共享输入的路径指向同一结论。

---

## 8. 边界与未取证（诚实）

1. **只核验公开声明，未核验实现**——七个对象的源码/行为均未实测（禁网边界 + 时间盒）；「声明 ≠ 实现」的落差在外部项目同样存在（本仓自身 P2-6 即实例）。
2. **S3 数字不作判据**——Orca 的 star 数 / 版本号 / Orchestrator V3 均来自第三方博客，仅作旁证；本仓不据此做任何决策。
3. **Spec Kit 的「plan gate」表述有两源冲突**——官方参考页称 clarify/checklist/analyze 为「optional quality gates」，而第三方 deck（S3）称「checked automatically at the plan gate」。本文档**采官方原文**（S1 优先），第三方表述登记为待核。
4. **Kiro 的 hooks 触发面可能随版本变化**——本轮读取的官方页为 IDE 1.0 迁移说明与 CLI 2.x 参考；触发点清单以第三方整理为准（S2/S3），**未逐项对照官方 schema**。
5. **未评估商业条款**——Cursor 的 Team Rules 属付费团队功能；本仓为非商业自用，条款层面不作推荐。
6. **未检索 Aider 的 spec 生态扩展**——若存在社区 spec 插件，结论 §1「Aider 无规格层」需修正。
7. **本文档不产生任何实施授权**——B-1~B-5 的落点与批归属为**建议**，立批时须按路径重新判档（B-2 / B-3 触 `scripts/` 或 hook 配置 ⇒ T1；B-4 纯文本 ⇒ T3）。
