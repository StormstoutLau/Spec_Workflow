# Spec_Workflow Code Wiki

> **Wiki 版本**: v1.264（2026-12-24 **P-190「ADR-0012 受理 · C-5 裁决」· Layer-0（T3）**（用户指令「外部仓库有相关问题已经在本仓库登记 请完成受理」+「分析社区案例 学术资料 寻找决策锚点 按照本仓规范」）：**① 裁定** = Q1 是（定义 A-E1 三要素：复算协议 + 固定环境 + 内容锚）／Q2 成立子形态、以三要素为界（缺内容锚不得标 E1）／Q3 是（url/quote 可 null = B 类依赖源位）；**② 落点** = AEF v1.4.2 → v1.5.0 §1.1 + SPEC_PROCESS v1.8.1 → v1.8.2 E1 行 + ADR-0006 v1.12 → v1.13 附录 A **RF-002**（W2 计入）+ ADR-0012 accepted（外部锚点 8 条直取）；**③ 边界** = 零代码零门禁；R1 转后续 Layer-1 待办（本批不实施）；回退 R-P190-1）
> **Wiki 版本**: v1.263（2026-12-08 **P-189「批10 登记刷新」· Layer-0（T3）**（用户指令「T3 登记刷新（推荐）」）：**① 停旧订正** = PROGRESS 优先级表 P1 行「等窗口 / 终裁 2026-11-15」→「已执行（P-156 §B12，2026-12-03）」；**② 闭环注** = ADR-0006 §B12 ⑤「P-173（pending）」→ 已完成（v1.11 → v1.12）；**③ 边界** = 零代码零门禁零真值源；回退 R-P189-1）
> **Wiki 版本**: v1.262（2026-12-08 **P-188「批9 DC6 判据加固」· Layer-1（T1）**（用户指令「按照建议执行」）：**① 判据收窄** = DC6-5 决策只认「决策: <词>」陈述行（模板「默认顺序」样板句 / 未填占位不再放行）；**② 作用域** = 按 PROGRESS 表头定位「验收标准」列 + ID 宽容 `P-\d{3,}` + 表头不可解析 ⇒ P3 诚实降级；**③ 机械** = selftest 56 → 63/63（F51~F57）；SPEC_PROCESS v1.8.0 → v1.8.1，PLAN v2.0 → v2.1；回退 R-P188-1）
> **Wiki 版本**: v1.261（2026-12-08 **P-187「批8 实施复用门禁」· Layer-1（T1）**（用户指令「Step 5 实施文档的附加强制门禁，从下一个升级批次开始执行」+「P-187（T1）连机械校验一起」）：**① 形态** = IMPLEMENTATION 新增 §11 外部复用证据——五节（外部方案扫描 / 源码级锚点 / 复用决策 Adopt→Adapter→Fork→Build / 集成与回退 / 验证锚点）或 `N/A + 理由`；**② 机械** = `dc_validator` 新增 **DC6**（`--check-reuse`，只前向 P≥187、只验形态）；**③ 规则** = SPEC_PROCESS v1.7.9 → v1.8.0（Step 5 条款 + Step 6 七条），PLAN.md v1.9.2 → v2.0（DC6）；四文档见 [spec/reuse-gate](./spec/reuse-gate/)；回退 R-P187-1；R9 异基座独立 pass（GLM-5.3-Flash 全新上下文子代理）复核有条件通过——1×P2 订正（注释内五节 fail-open 封堵，selftest 56/56）+ 3×P3 订正 + 2×P3 登记，M7 #57）
> **Wiki 版本**: v1.260（2026-12-08 **P-186「批7 RULE-5 复核机械化（弱判据）」· Layer-1（T1）**（用户裁决「批7 RULE-5 复核机械化」+「弱判据 + P2 阻断」）：**① 门禁** = `step_enforce` 新增弱判据——声明 T1 的批次须在 M7 §1 登记一条同时含本批 P 号与「输入面隔离」的样本（`R8_GATE_MIN_P=186` 只前向），否则 exit 1；**② 规则** = RULE-5 承载门禁 `无` → `step-enforce`，替代纪律收敛为「M7 样本登记（人工核对：真独立性仍人工判）」；SPEC_PROCESS v1.7.8 → v1.7.9；**③ 边界** = 只验登记存在性，不验真独立性；不新增 RULE / 不改 DC1-DC5 / 不改 session 契约；四文档见 [spec/r8-gate](./spec/r8-gate/)；R9 异基座独立 pass（GLM-5.3-Flash 全新上下文子代理，RULE-1+RULE-5 双满足）复核通过 + 4×P3 订正（M7 #55）；回退 R-P186-1）
> **Wiki 版本**: v1.259（2026-12-07 **P-185「批6 P2-6 选项 A · RULE 三字段机读化」· Layer-1（T1）**（用户指令「先做 C（T3，立即可做）把映射关系写清楚，再做 A（T1）把它机械化」）：**① 机读化** = DC4 `rules` 块 6 条各增 `判据` / `承载门禁` / `替代纪律`（与 P-184 表逐字一致）；**② 校验** = `m7_stats.check_rules` 缺键 / 空值 / 未知承载门禁（非「无」且非 `.pre-commit-config.yaml` hook id）= P2，selftest 53 → **56/56**；**③ 边界** = 不新增 RULE / 不改 DC1-DC5 / DC 与 AGENTS 条目仍留散文表；SPEC_PROCESS v1.7.7 → v1.7.8；四文档见 [spec/rule-registry](./spec/rule-registry/)；回退 R-P185-1）
> **Wiki 版本**: v1.258（2026-12-06 **P-184「批5 P2-6 选项 C 规则承载映射」· Layer-0（T3）**（用户指令「先做 C（T3）把映射关系写清楚」）：SPEC_PROCESS §规则登记新增「规则 → 门禁承载映射」24 条（机械 12 / 部分 6 / 人工 6），逐条写明可检查判据 / 承载门禁 / 无门禁替代纪律；AGENTS 权威源指针同步；本表不接门禁，机读化 = P-185（选项 A）；回退 R-P184-1）
> **Wiki 版本**: v1.257（2026-12-06 **P-183「批4 P1-6 登记闭环」· Layer-0（T3）**（用户指令「按照建议执行」）：**① 状态订正** = DEEP_REVIEW §5 P1-6 行「待立批（最高优先）」→「①② 已实施（P-178）；③ 留 Phase 2」；**② 注** = §4 增 P-183 注（保留 P-175 判断不改写）；**③ 序列** = §5.1 优先级序列同步；DEEP_REVIEW v1.7 → v1.8；纯文档零代码零门禁；回退 R-P183-1）
> **Wiki 版本**: v1.256（2026-12-06 **P-182「批3 · 门禁范围收窄与体积阈值机械化」· Layer-1（T1）**（用户指令「按照建议顺序执行」）：**① 机械化** = `repo_stats` 新增 `rs-size`（stats `size_policy`：`max_bytes` 256000 / `max_line_chars` 8000 / `carriers` 三活跃载体 / `baseline` 空）——超阈 P2、基线 P3、冷存储天然豁免，F25~F28（selftest 31/31）；**② 收窄** = P2-17 选项 A：`step_enforce.GATE_PATHS` 移除 `SPEC_PROCESS.md`（散文 = T3 / RULE 块 = T1）；**③ 实证** = P1-4 全量扫描 232 文件 / 1138 行 / 0 重复 seq / 0 坏 JSON，零实例不实施锁；SPEC_PROCESS v1.7.6 → v1.7.7；四文档见 [spec/gate-scope](./spec/gate-scope/)；回退 R-P182-1）
> **Wiki 版本**: v1.255（2026-12-06 **P-181「批1.6 登记」· Layer-0（T3）**（用户指令「执行 批1.6 登记（T3）」）：**① 入册** = DEEP_REVIEW §2 新增 **P2-17**「`GATE_PATHS` 含 `SPEC_PROCESS.md` 与 L561 判档层位冲突」（声明 T3 且改 SPEC_PROCESS 被 `_verify_tier` exit 1；修复 A 收窄 `GATE_PATHS` / B 明确一律 T1 **均 ≥T1**）+ §5 表「待裁决」；**② 回扫** = [RECONCILIATION](spec/framework-deep-review/BLIND_REVIEW_RECONCILIATION.md) B-1 / §4 两处「并入批1」→「未实施（P-180 订正）」（v1.1 → v1.2）；**③ 标注** = P1-4 §7.2 实证检验欠账显式入 §5 表；**④ 回写** = PROGRESS P-181（181 项）+ 本版（`progress_tasks` 181）+ CONSOLE + session `specwf-p181-20261206`；**⑤ 边界** = 登记不实施（修复待裁决）；回退 R-P181-1。）
> **Wiki 版本**: v1.254（2026-12-06 **P-180「批1.5 收尾」· Layer-0（T3）**（用户指令「执行批1.5收尾」）：**① 订正** = DEEP_REVIEW §5 P1-4「已并入批1」为**误称**（批1 范围 9 条不含并发锁；`spec_runner` 无锁实现）⇒ 改「未实施，待真实并发 / 长时任务触发」；**② 落地** = P1-8「只前向生效」摘要入 AGENTS.md（权威 = `step_enforce.GATE_PATHS` + P-179 DESIGN §4 D4 / §6）+ P2-10 锚点纪律入 AGENTS.md 禁止事项（`.md` 正文优先 `§N`，`#L` 仅代码 / 配置）；**③ 回写** = PROGRESS P-180（P 行 179 → 180）+ 本版（`progress_tasks` 180）+ CONSOLE + session `specwf-p180-20261206`；**④ 边界** = 纯文档零代码零门禁；P1-4 锁**未实施**（诚实标注）；**⑤ 回退** R-P180-1；**⑥ ADR-0010** = Layer-0 / 用户指令 / 可逆。）
> **Wiki 版本**: v1.253（2026-12-06 **P-179「批1 门禁完备性加固 9 条」· Layer-1（T1）**（用户指令「继续批 1（T1 门禁加固 9 条）」）：**① 判档** = T1——触碰 `scripts/**`（spec_map / step_enforce / m7_stats / hook_gate）+ `tools/spec_runner/spec_runner.py` + `.pre-commit-config.yaml`；**② 九条落地** = P1-2 digest 扩到 feature 目录全部 `*.md` + session-progress `digest_exempt_reason` / P1-3 `--base` 空 files ⇒ exit 2 / P1-7 本地 PROGRESS 读 WORKTREE / P0-1 T3 + 门禁路径 ⇒ exit 1（只前向）/ P2-9 gate 名格式 + head 新鲜度 + `gate-record` / P2-11 rules 结构 P2 + 0/6 空转 P3（诚实降级文本）/ P2-12 六 hook 走 `hook_gate.py`（失败入流 + 退出码透传）/ P2-13 blackbox 触发面扩 `scripts/.*\.py` / P2-14 账本中断双判据 P3；**③ 测试** = runner selftest **90/90**、m7_stats **52/52**、test_batch_binding **34**、test_hook_gate **4**（V1~V9）；**④ 回写** = PROGRESS P-179（P 行 178 → 179）+ 本版（`progress_tasks` 179 / `spec_feature_dirs` 50 / `scripts` 12）+ DEEP_REVIEW 九条标「已实施」+ CONSOLE + M7 样本 #51 + session `specwf-p179-20261206`；**⑤ 门禁** = 三校验器 / console / pre-commit / step-gate / verify-anchor / step_enforce 全 0（读数见 [CHECKLIST §3](./spec/gate-hardening/CHECKLIST.md)）；**⑥ 回退** R-P179-1；**⑦ 边界** = 不新增 RULE / 不改 DC1-DC5 / 不弱化既有门禁 / gate 无静态白名单（格式 + 会话内名 + head）；**⑧ ADR-0010** = Layer-1 / 用户指令 / 可逆（R-P179-1）。）
> **Wiki 版本**: v1.252（2026-12-06 **P-178「批2 · P1-6 渐进式 ①②」· Layer-1（T1）**（用户指令「立批 2（T1）：执行 P1-6 渐进式拆行与归档分片」）：**① 拆行** = PROGRESS 保留 11 行（P-157 + P-169 起 10 行至 P-178），其中 10 条第 6 列外移 `docs/progress-details/`（主行 ≤500 字符；P-178 为新增行、第 6 列内联）；**② 归档** = 167 done 行 → `docs/PROGRESS-ARCHIVE-2026Q3.md`（60 行）/ `-2026Q4.md`（107 行）；本文件 v1.084~v1.250 banner（142 条）→ `docs/wiki-history/CODE_WIKI-banners-v1.084-v1.250.md`，11 条 >3,000 字符正文行 → `CODE_WIKI-index-details.md`；**③ 计数适配** = `repo_stats` T4 合并扫描主文件 + `PROGRESS-ARCHIVE-*.md`（唯一代码改动；`progress_tasks` 178 = 178）；**④ 体量读数** = PROGRESS **63,051 B / 最长行 1,031**；CODE_WIKI **160,637 B / 最长行 2,773**（均 < 250 KB / 8,000 字符）；**⑤ 门禁** = dc / repo / m7 / console / step-gate / verify-anchor / step_enforce 全 0；**⑥ 回退** R-P178-1（分片并回 + 删附录/分片 + T4 恢复 + 视图回写）；**⑦ 边界** = 分片/详情为冷存储只读、不适用 250 KB 阈值（读取 = 机械扫描 + 定点检索）；不追溯历史 P 行与档位判定；③ 执行态派生留后续批；**⑧ ADR-0010** = Layer-1 / 用户指令 / 可逆（R-P178-1）。）
> **Wiki 版本**: v1.251（2026-12-06 **P-177「批0-E 四项文本订正」· Layer-0（T3）**（用户指令「立批0-E（实施四项文本订正）」）：**① 判档** = T3——改动路径 = `SPEC_PROCESS.md` / `spec/framework-deep-review/**` / `docs/PROGRESS.md` / `CODE_WIKI.md` / `docs/CONSOLE.md` / session；**D-1 例外与本批同批成文**（`tools/spec_runner/sessions/**` 已明确排除出 Layer-1 路径集）⇒ Layer-0 成立；强制升级五条逐条不命中（未改 RULE-1~6 与 DC4 `rules` 块 L534-L543、未改 DC1-DC5、未新增/弱化门禁〔判档规则自述非机械门禁〕、未变更真值源定义、无破坏性契约变更）；**例外不追溯**（P-175 / P-176 不重判）。**② 四项实施（SPEC_PROCESS v1.7.4 → v1.7.5）** = **P1-9（D-1）** L561 增 `tools/spec_runner/sessions/**` 证据工件例外（其余 `tools/**` 仍 Layer-1）；**P1-10（D-2）** 新增「全文行数 + 最大二级节长度」现场重数命令（L528 指针改指该命令；实测 `661 129` 未触发，文档不记录读数）；**P2-15（D-3）** 边界段新增「生效时点基线豁免」（基线读数仅指向 PROGRESS P-176 ⑧、规则层不硬编码；批2 前对基线载体暂停「必须立归档批」）；**P2-16（D-4）** 阈值降级「**经验常量（待校准）**」——删 token-窗口估算依据、撤不实 P-167 引用（session a 本体 append-only 不改，订正注记于文档 + P-177），数值不变。**③ 回写** = DEEP_REVIEW §2 四条标「已实施」+ §5.2 实施状态行；PROGRESS **P-177**（P 行 176 → 177）；本版（`progress_tasks` 176 → 177 + 树行/§9 行计数）；CONSOLE（hook 重生成）；session `specwf-p177-20261206`。**④ 边界（诚实）** = 未实施归档动作、未改 `repo_stats`/`console_gen`/`spec_map`/runner、零代码零新门禁；阈值数值不变；历史批次不追溯；D-1 例外的判据 = L556 已将 session 列为 T3 必需工件（文本澄清而非档位放宽）。**⑤ ADR-0010** = Layer-0 / 用户指令 / 纯文档可逆（R-P177-1）。）
> **历史 banner 归档（P-178）**: v1.084~v1.250（142 条）已迁至 [docs/wiki-history/CODE_WIKI-banners-v1.084-v1.250.md](./docs/wiki-history/CODE_WIKI-banners-v1.084-v1.250.md)（冷存储，只读；读取形态 = 定点检索，不作整文件读入）。
> **覆盖对象**: 本仓库全部文档与工具（宪法 SPEC_PROCESS v1.8.2、ADR-0004~0012 九份、Discovery 007 v1.3 + DIS-007~010、断言证据框架 v1.5.0（§1.1 A-E1 变体）+ 事实核查框架 v1.0 + 决策记录契约 v1.1、6 个模板（四件套 + ADR + 决策矩阵）、M7 证据账本（含 §5 hits 机读块）、discoveries 索引、PROGRESS、dev-log ×29、spec/ 三十八 feature 目录、`tools/spec_runner/`（P-019 归巢）、`tools/arc/`（P-035 ARC 决策图谱 + **P-048** `arc_drift_check.py` 快照漂移核查）、`scripts/dc_validator.py` + `scripts/m7_stats.py` + `scripts/repo_stats.py` + `scripts/pf_m7_eval.py` + `scripts/deepeval_m7_eval.py` + `scripts/step_enforce.py` + `scripts/console_gen.py`（P-043 项目控制台）+ `scripts/spec_map.py`（P-047 映射唯一实现）+ `scripts/downstream_compliance.py`（P-049 下游符合性 J-1~J-4 检查 + 判定表骨架）+ `scripts/rework_graph_check.py`（P-051 回写返工图对账器）+ `tests/`（P-111 外置黑盒回归）+ `.pre-commit-config.yaml` 六 hook + `.github/workflows/ci.yml`（P-070 L2 CI 门禁：远程复验六 hook 等价命令 + 内嵌自测 + P-111 外置黑盒））
> **仓库性质**: 方法论文档仓库为体、最小工具层为用 —— 可执行件 = DC 契约校验器 + M7 统计校验器 + 视图层枚举校验器（三校验器）+ promptfoo 评测运行器（均 Python 侧零第三方依赖；pf_m7_eval 调外部 promptfoo CLI）+ 项目控制台生成器（`scripts/console_gen.py`，纯派生视图，P-043）+ Spec_Runner 薄壳 runner（tools/spec_runner/，P-019 归巢）+ pre-commit 六 hook（+ step-enforce 流程强制，P-024；+ console-gen 提交即刷新，P-043；+ blackbox-tests 外置黑盒回归，P-111）；其余"运行方式" = 工作流的执行方式（见 §6）

---

## 1. 项目概览

### 1.1 项目定位

本仓库是一套 **Spec 驱动开发规范**（Spec-Driven Development）的完整方法论，服务于"单人开发者 + LLM Agent"的研究/工程工作流，核心目标是 **最大限度抑制 LLM 生成内容中的幻觉（hallucination）与形式化审查表演**——任何 agent 框架都无法消除幻觉，只能某种程度地抑制。

- **起源**: `math-finance-reasoning` 项目（金融数学推理框架）的流程规范，自 v1.2.1 起自包含化，可跨项目复制迁移
- **哲学基础**: "不信任系统" —— 不信任 LLM 断言（断言分级证据）、不信任自查（Review 独立性规则）、不信任测试通过（ADD Iron Law）、不信任审查勾选（取证矩阵）
- **核心原则链**: 调研先行 → 文档驱动 → 多轮 Review 抑制幻觉 → TDD 实现 → 审查验收

### 1.2 解决的问题

| 问题 | 本仓库的对策 | 落点 |
|------|------------|------|
| LLM 调研报告含虚构文献/版本/公式 | 断言 A/B/C 分级 + 生成端强制证据 | `docs/ASSERTION_EVIDENCE_FRAMEWORK.md` |
| Review checkbox 与正文同次写入（"并发自查"） | Review 时序独立规则 | `SPEC_PROCESS.md` 规则 1 |
| 从测试总数推算验收统计（虚报） | 统计溯源规则 | `SPEC_PROCESS.md` 规则 2 |
| 条件 skip 测试消失（skip-and-forget） | 隔离四要素 | `SPEC_PROCESS.md` 规则 3 |
| 单 agent 既写又审无对抗 | 单视角声明 + 异构第二会话 | `SPEC_PROCESS.md` 规则 4/5 |
| 审计"全绿表演"（无证据绑定的✅） | 取证矩阵 E1-E5 | `SPEC_PROCESS.md` 规则 6 + ADR-0005 |
| 测试通过 ≠ 设计落地 | ADD 四阶段审计 | `SPEC_PROCESS.md` Step 10 |
| 文档契约违规（front-matter 缺失/词表越界/断链/计数手填/版本引用过期/复用证据缺节）逃逸到提交后 | DC1-DC6 契约 + pre-commit 机械拦截（R7 计数重数；DC5 = P-106；DC6 = P-187） | `scripts/dc_validator.py` + `.pre-commit-config.yaml`（P-007） |
| M7 账本统计（样本数/分桶算术/跨表对账/P 汇总）手工登记漂移 | hits 机读块（声明 = 机械重数）+ 表算术/跨表不变式校验 + pre-commit 拦截 | `scripts/m7_stats.py` + M7 §5（P-011） |
| 聚合视图文档手写枚举计数漂移（无失效检测的缓存副本，[DIS-010](docs/discoveries/README.md)） | stats 机读声明块（声明 = 机械重数外推到视图层）+ 模式扫描对账 + 门面快照基准 + pre-commit 拦截 | `scripts/repo_stats.py` + CODE_WIKI §10（P-014） |

### 1.3 版本演进

| 版本 | 日期 | 变更 |
|------|------|------|
| v1.0-v1.0.x | 2026-08-01 前 | 初始 10 步流程 |
| v1.1 | 2026-08-01 | M6 元审计后增补 Review 独立性规则（时序独立/统计溯源/环境确定性） |
| v1.2 | 2026-08-01 | 外部对标后：规则 3 升级为隔离四要素、新增规则 5 异质性约束、Step 8 增派生需求项（依据 ADR-0004） |
| v1.2.1 | 2026-08-16 | **自包含化**：全部教训内联正文，移除对 ADR/元审计报告/本地 skill 路径的内容依赖，可跨项目迁移 |
| v1.3 | 2026-08-16 | 新增规则 6 审计证据绑定：Step 10 取证矩阵标准化（E1-E5 证据五分类、双向映射、诚实结果列、最高等级绑定、风险分级执行）（依据 ADR-0005） |
| v1.4 | 2026-08-17 | cpp-hub-absorption Tier2：Step 2 Review 升格**门禁语义**（R4 语义 (a)-(d)，满足前禁止进 Step 3）+ Step 8 增双向引用/断言延续两项 + Step 2/10 发现记录集成点（依据 ADR-0008/0009，第二次回流） |

---

## 2. 整体架构

### 2.1 物理目录结构

```
f:\Spec_Workflow/
├── SPEC_PROCESS.md              # ★ 流程宪法 v1.8.2：10 步 + 6 规则 + 门禁 + ADD + Step 工具与提示词契约 + 自包含口径与迁移最小集 + 批次档位与裁剪理由 + 契约取证字段形态（F1-F5，P-163）+ 状态载体体积与归档触发（P-176 / P-178 实施：拆行 + 分片 + 冷存储豁免）+ RULE 三字段机读化（P-185）+ RULE-5 弱判据（P-186）+ 外部复用五节与 Step 6 七条（P-187）+ DC6 判据加固（P-188：决策陈述行 / 表头定位）+ A-E1 本机可复算变体（P-190：E1 行 三要素）
├── CODE_WIKI.md                 # 本 Wiki
├── .pre-commit-config.yaml      # repo-local 六 hook（dc-validator + m7-stats + repo-stats + step-enforce + console-gen + blackbox-tests）
├── adr/                         # 架构决策记录（九份，全 accepted）
│   ├── ADR-0004-...quarantine.md     # 异质性约束 + 隔离四要素（→ v1.2）
│   ├── ADR-0005-...binding.md        # 审计证据绑定（→ v1.3）
│   ├── ADR-0006-...authority.md      # 断言框架双份权威源（回流通道；→ v1.13）
│   ├── ADR-0007-...contract.md       # 统一文档契约（→ v1.9，附录 A 命名空间登记权威）
│   ├── ADR-0008-...gate.md           # Step 2 门禁 + Step 8 双向链路（→ v1.4）
│   └── ADR-0009-...discoveries.md    # 发现日志机制（2026-08-19 首次重审 = 机制保留）
├── docs/                        # 方法论层
│   ├── 007_hallucination_audit_...md     # Discovery 007 v1.3（toolized；追记 DR-6）
│   ├── ASSERTION_EVIDENCE_FRAMEWORK.md   # 断言分级证据框架 v1.5.0（STEP_GAP 两态 + R7 + §10 下游分工 + §1.1 A-E1 变体）
│   ├── FACT_CHECK_FRAMEWORK.md           # 事实核查框架 v1.0（CHK-/FC- 编号，FWK-ASSERTION 下游补充，2026-08-21 吸收）
│   ├── DECISION_RECORD_CONTRACT.md       # 决策记录契约 v1.2（draft-candidate，FWK-DECISION-RECORD：schema 八字段 + §1.1 C-1 闭集三键 + §1.2 C-2 support 四态 + 三载体映射 + I-1~I-5，Semantica schema 吸收；P-016 建立 / P-171 升版）
│   ├── EXTERNAL_VALIDITY_PREREG.md       # 外部有效性预注册 v1.1（FWK-EXTERNAL-VALIDITY：多基线单案例 + 10 项指标〔M1-M5 判据 + M6-M10 辅助〕；G-11b 触发，registered/unexecuted）
│   ├── PMO_TASK_ASSIGNMENT_HANDBOOK.md   # 外部资料快照（P-164：PMO 任务分派流程与研发角色手册 35 页转换稿 + 附录 A 转换批注；非本仓权威，冲突以源 PDF 为准）
│   └── M7_EVIDENCE_LOG.md                # M7 证据账本（唯一活载体；样本 1-57 + §5 hits 机读块，形态 II 162 处）
│   ├── PROGRESS.md                       # 待办登记（P-001~P-190 在册 190 项；167 行已归档至 docs/PROGRESS-ARCHIVE-*.md；主表仅保留 P-157 + P-169~P-190 共 23 行；P-178 拆行）
│   ├── rework-graph.json                 # 返工图真值源（P-051：forks=[] + 1 条 non_rework 豁免；与 scripts/rework_graph_check.py 对账）
│   ├── adr/README.md                     # ADR 索引（命名空间权威 = ADR-0007 附录 A）
│   ├── discoveries/README.md             # 发现三态索引（DIS-007~010；DR-6 追记）
│   ├── dev-log/                          # DEV-LOG-001~029（事件叙事：001~008 当时实时记录 / 009~029 = 2026-10-01 回补批，覆盖 P-042 至 P-062）
│   └── CONSOLE.md                        # 项目控制台（纯派生视图：双主键分层 + 三级行动队列 + Mermaid 三视图；console_gen 生成，P-043）
├── scripts/
│   ├── dc_validator.py         # DC 契约校验器（DC1-DC6 + R7，零第三方依赖，P-007；DC5 版本引用 = M6，P-106；DC6 实施复用证据 = P-187）
│   ├── m7_stats.py             # M7 统计校验器（hits 机读块 + 表算术 + 跨表对账，R7 同构，P-011）
│   ├── repo_stats.py           # 视图层枚举校验器（stats 块 + 模式扫描 + 清单比对，对账器非再生成器，P-014）
│   ├── step_enforce.py         # step-gate 批次级强制 hook（变更文件→feature→P 编号映射，只读零副作用，P-024）
│   ├── pf_m7_eval.py           # promptfoo 评测运行器（run/record/selftest，双臂端点门控 + 机械解析，P-010；非 hook）
│   ├── deepeval_m7_eval.py     # DeepEval 臂评测助手（selftest/eval/record，评估横不接验证端门禁，P-038；非 hook）
│   ├── console_gen.py          # 项目控制台生成器（纯派生 docs/CONSOLE.md：派生状态机 + 双主键 + 三级行动队列 + Mermaid 三视图 + ast 依赖图；**P-044 增补 = 描述列（C-9）/ per-feature 折叠流程（C-10）/ 架构图「显式关系」口径（C-12）/ I-8 未声明脚本清单**；**P-046 增补 = hook 链列表块（C-13）/ 步骤级动态描述（C-14）/ I-9 承载安全**；**P-047 = 锚点双属性（C-15）/ 映射改调共享模块 spec_map + TS_wiki 真值源边（C-16/I-10）**；确定性/幂等，P-043 / P-044 / P-046 / P-047；console-gen hook）
│   ├── spec_map.py             # feature ↔ P 映射的**唯一实现**（P-047，C-16/I-10 语义同源：`wiki_pid_map`（CODE_WIKI §9 行标注，优先）/ `progress_pid_map`（PROGRESS 行内链接，兜底）/ `build_pid_map`；被 console_gen 与 step_enforce 共同复用，stdlib only）
│   ├── downstream_compliance.py # 下游符合性检查（P-049：ADR-0006 §D **J-1~J-4** 可复算检查器 + `--emit-table` 判定表三列骨架；只读消费仓、只写 stdout；三态 exit 0/1/2；**不接三校验器**——守 ADR-0006 §D「纪律 + 可复算命令」定位）
│   ├── rework_graph_check.py   # 回写返工图对账器（P-051：`docs/rework-graph.json` ↔ `sessions/*.jsonl` **三段式「声明→实测→对账」**；关键信号 = fork 复制行保留源 `session` 名 ⇒ 孤儿扫描可机械检出；判定表 **19 条** + selftest **30/30**；**对仓库只读 stdlib**、**不接三校验器/门禁**——同 downstream_compliance 先例）
│   ├── decision_record_lint.py # 决策记录 lint（P-171：C-1/C-2 **警告级**——显式声明作用域 / C1a~C1d + C2 / 恒 exit 0；不接三校验器与六 hook，契约 I-5）
│   └── hook_gate.py            # pre-commit hook 失败入流 wrapper（P-179 / P2-12：执行原命令并透传退出码；**仅失败**调 `spec_runner gate-record` 写 fail 事件；session = `SPECWF_SESSION` > 分支 `pNNN` 最新 > `hooklog-local`；记录失败不改退出码）
├── tests/                       # 外置黑盒回归（P-111；7 测试文件 + harness；stdlib unittest，CI + 第 6 道 pre-commit hook blackbox-tests）
│   └── test_*.py                # test_hook_blackbox 15 / test_batch_binding 34（含 P-179 V1~V5）/ test_hook_gate 4（P-179 V9）/ test_decision_record_lint 9 / test_runner_integration / test_runner_mutation
├── tools/
│   ├── spec_runner/            # Spec_Runner 薄壳 runner 归巢（P-019：spec_runner.py + README + sessions/ 事件流 + templates/×2——原独立仓库 F:\Spec_Runner 并入，8 文件 hash 核对一致；外仓冻结存档；spec_runner.py **v1.8.0**（P-069：新增只读子命令 `backflow-audit` + 受控回边受理 + selftest 63/63；**P-089：`fork` 注册扩展——可选三件 all-or-none 直写返工图 + selftest 63/63 → 71/71**）；现行 **v1.11.1**（P-170 编码加固；P-179：gate 名格式 + `gate.head` 新鲜度 + `gate-record` 子命令；selftest 90/90））
│   └── arc/                    # ARC 决策图谱薄壳（P-035 + **P-048**：arc_wrap.py 白名单封装（skill/init-agent 崩溃面拦截）/ arc_prelink.py 预链接（ADR 依赖簇→depends_on）/ **arc_drift_check.py 快照漂移核查**（ADR-0006 §D **J-3 本仓实例**，零 ARC 二进制依赖、**不接门禁**）/ arc.sha256.md 版本固化（0.8.0）/ data/.arc **8 ADR 图**（7 depends_on 边，**导入时点快照、不追平**——增量 `import` 只追加不更新）；**D6 不接门禁**）
└── spec/
    ├── framework-deep-review/  # 框架深度评审与前沿对标（P-128：RESEARCH v1.0，28A+20B+6C+9H；两个 P0 门禁缺口实测；升级序 P0 → P1 → P2；图升级后置；P-129 U-1 方案分析 → P-130 O3 Phase 1 门禁；P-131 U-2 边界 129 + 5 例注入；P-132 runner 显式声明，selftest 83/83；P-133 五报告落档（附录 D）；P-175 外部深度评审落档（`DEEP_REVIEW_20261206.md` v1.0 / in-review：11 条问题〔P0×2 / P1×3 / P2×3 / P3×3〕+ 推广选型〔LangGraph 首选 / Orca 盲区标阻塞〕）；P-175 续 **盲审 rubric**（`BLIND_REVIEW_RUBRIC.md` v1.1 / verified：输入面隔离协议 + D1~D8 八维度 + 严重度按证据类别机械映射〔机制分析上限 S3〕+ 对账四类 + 自身失效条件；**首次执行完成**——`BLIND_REVIEW_REPORT.md` v1.0 / verified〔12 条发现，全新上下文子代理评审〕+ `BLIND_REVIEW_RECONCILIATION.md` v1.1 / verified〔A 类 6 交叉验证 / B 类 2 分歧**已裁决** / C 类 5 新发现**已入册** / 1 例证伪；§4.1 三批组织〕；**裁定落档** = DEEP_REVIEW v1.3〔§2 P1-4 降 P2 + P1-5 补 48 样本计数 + P1-6 渐进式与三项硬约束 + C 类五条 P2-11~P2-14 / P3-12 + §5.1 裁定表 + §5 外部对照与 Orca 两行关闭〕；**外部对照** = `EXTERNAL_BENCHMARK_20261206.md` v1.0〔六对象 × 八维，S1 官方直读；净结论 = 规格/档位/机械门禁/证据链四者同具备仅本仓；Orca 定位 = ADE 执行宿主非编排引擎，阻塞解除不迁移〕；**P-180 批1.5 收尾**：P1-4「已并入批1」误称订正（未实施）/ P1-8 只前向生效摘要入 AGENTS.md / P2-10 锚点纪律））
    ├── progress-compaction/    # 状态载体渐进式压缩（P-178：受约束拆行〔第 6 列 > 500 字符外移 docs/progress-details/，列数恒 6 / 列序不变 / 依据列链接留行内〕+ 归档分片〔167 done 行 → PROGRESS-ARCHIVE-2026Q3/Q4〕+ repo_stats T4 合并扫描；分片/详情冷存储豁免；回退 R-P178-1）
    ├── gate-hardening/         # 批1 门禁完备性加固 9 条（P-179：P1-2 digest 扩域 + session-progress 豁免 / P1-3 `--base` fail-closed / P1-7 WORKTREE 同源 / P0-1 T3×门禁路径 / P2-9 gate 名与 head 新鲜度 / P2-11 rules 结构 / P2-12 hook 失败入流 / P2-13 blackbox 触发面 / P2-14 账本中断；四文档 + V1~V9；回退 R-P179-1）
    ├── gate-scope/             # 批3 门禁范围收窄与体积阈值机械化（P-182：`repo_stats` `rs-size` 体积 / 最长行阈值〔stats `size_policy`，超阈 P2 / 基线 P3 / 冷存储豁免，F25~F27 30/30〕+ P2-17 选项 A〔`GATE_PATHS` 移除 `SPEC_PROCESS.md`〕+ P1-4 实证〔232 文件 / 1138 行 / 0 重复 seq，不实施锁〕；四文档 + 8 道 Review；回退 R-P182-1）
    ├── rule-registry/          # 批6 RULE 三字段机读化（P-185：DC4 `rules` 块 6 条增 判据 / 承载门禁 / 替代纪律 + `m7_stats.check_rules` 结构校验〔缺键 / 空值 / 未知承载门禁 = P2，selftest 56/56〕；四文档 + 8 道 Review；回退 R-P185-1）
    ├── r8-gate/                # 批7 RULE-5 复核机械化（P-186：`step_enforce` 弱判据——T1 批须在 M7 §1 登记含本批 P 号与「输入面隔离」的样本，`R8_GATE_MIN_P=186` 只前向；5 用例 39/39；四文档 + 8 道 Review；回退 R-P186-1）
    ├── reuse-gate/             # 批8 实施复用门禁（P-187：IMPLEMENTATION §11 五节〔外部方案扫描 / 源码级锚点 / 复用决策 Adopt→Adapter→Fork→Build / 集成与回退 / 验证锚点〕+ `dc_validator` DC6 结构校验〔只前向 P≥187，五节 / N/A 理由 / Build 证据 / 锚点形态，selftest 56/56〕+ Step 6 七条；四文档 + 8 道 Review；R9 异基座独立 pass（GLM-5.3-Flash 全新上下文子代理）有条件通过——注释内五节 fail-open 封堵（F50）+ 3×P3 订正 + 2×P3 登记，M7 #57；回退 R-P187-1）
    ├── dc6-hardening/          # 批9 DC6 判据加固（P-188：DC6-5 决策只认「决策: <词>」陈述行〔删除任意位置词表兜底，模板样板句 / 未填占位不再放行〕+ 作用域按 PROGRESS 表头定位「验收标准」列 / ID 宽容 `P-\d{3,}` / 表头不可解析 ⇒ P3 诚实降级；selftest 56 → 63/63〔F51~F57〕；四文档 + 8 道 Review；回退 R-P188-1）
    ├── templates/              # 6 个标准模板（四件套 + ADR_TEMPLATE + DECISION_MATRIX_TEMPLATE，P-003 Step F + P-058）
    ├── stage-tooling-contract/ # 分阶段工具与提示词契约调研（P-107 立项 / P-115 核验 / P-161 外部锚点 / P-162 阶段映射补充 / P-163 取证字段形态化：RESEARCH **v1.5**——Step × 最小工具集 × 可核验硬约束 × 证据出口；四类重点 = 学术源分层 / TDD 双要素 / taste 可审查化 / 学术推理八条；v1.3 = §6.5 分阶段外部锚点与七维取证；v1.4 = §6.6 社区阶段映射对照（Spec Kit / OpenSpec / BMAD）；v1.5 = §6.7 契约取证字段形态化与前瞻预注册（P-163：6 样本核对 + C-13 F1-F5 + 预注册；A 23 / B 9 / C 13））
    ├── doc-contract/PLAN.md    # 文档规范改造方案 v2.1（verified，P-003 done + P-052 DC2 判别规则扩宽 + **P-042 v1.8 §1 新增 DC2.1 任务状态词表（+「来源」列）** + **P-106 v1.9 §1 新增 DC5 版本引用一致性** + **P-109 v1.9.1 §1 DC1 front-matter 位置约定注** + **P-187 v2.0 §1 新增 DC6 实施复用证据结构** + **P-188 v2.1 DC6-5 决策陈述行 / DC6-1 表头定位**）
    ├── cpp-hub-gap-analysis/   # 差距分析 RESEARCH + AUDIT（第二次回流依据）
    ├── cpp-hub-absorption/     # 吸收复用四件套（DESIGN v1.1 verified + IMPL + CHECKLIST，已验收）
    ├── adr0006-pointer/        # ADR-0006 决策 3 调研（P-001 依据，已执行）
    ├── langgraph-upgrade/      # LangGraph 框架化调研（P-006 done，RESEARCH v1.2）
    ├── deepseek-harness/       # DeepSeek Harness 调研与吸收裁决（P-012 done，RESEARCH v1.0）
    ├── skill-enhancement/      # 开源 skill 生态增强调研（P-013 done，RESEARCH v1.1）
    ├── precommit-dc-validator/ # DC 契约校验器四件套（P-007 done，P-008 独立 pass 后 verified/accepted；**P-090 M5 第四排除上下文「行内代码跨度」· DESIGN v1.3 / IMPL v1.4 / CHECKLIST v1.2**）
    ├── m7-hits-block/          # M7 hits 机读块四件套（P-011 done，独立 pass 待触发）
    ├── repo-stats/             # 视图层枚举校验器四件套（P-014：repo_stats.py + §10 stats 块 + repo-stats hook）
    ├── promptfoo-m7-eval/      # promptfoo 对比臂评测四件套 + config 模板（P-010：pf_m7_eval.py + 双臂矩阵 + 方案 Z 门控）
    ├── semantica-absorption/   # Semantica（semantica-agi）图原生决策溯源框架调研（P-015：RESEARCH 结论 = 暂不结合登记候选，先例检索补位为候选议程）
    ├── decision-schema/        # 决策记录 schema 吸收 B 方案契约批（P-016：DESIGN D1-D4 + CHECKLIST，产出 FWK-DECISION-RECORD）
    ├── spec-runner/            # Spec_Runner 薄壳 runner 四件套（P-009 done：RESEARCH + DESIGN D1-D7 + IMPL + CHECKLIST——独立仓库 F:\Spec_Runner commit 4ea703d）
    ├── community-ecosystem/    # 社区同类框架生态调研（P-018 done：26A+3B+13C+4H，v1.7 §3.5 裁定吸收 P-020 done；**v1.8 吸收同步——AGENTS.md P-021 已吸收 + 决策产物管线 P-020/A/C 出路 P-024/P-025 全落地**；v1.9 §2.6 可行性判定；**v1.10 hook 面独立评估（P-030 不实施）**；v1.11 审查修复；**v1.12 状态同步——drift-gate P-029 已实施 + ADR 三层 P-030 评估已执行**，ARC 升优先候选待裁决；v1.13~v1.17 ARC 调研/替代/选型/规避/实施五批闭环（P-031/P-032/P-033/P-034/P-035）；v1.18 假设区 H1/H2 闭合；v1.19 promptfoo 懒加载（P-036）；v1.20 阶段 agent 可行性（+A-27~30+B4+C14）；v1.21 全环节工具增强（+A-31~33）；**v1.22 工具吸收方法论（36A+4B+14C+4H——适配评估/边际贡献/去重叠/防缝合堆砌/对齐，+A-34~36：OSS 选型框架 + Agent Atlas 使用审计 + OPENTOOLS + ToolScope 合并）；**v1.23 编排重构（2026-09-10，用户指令「这份文档需要重构一下 顺序 编排 请分析」——保守收敛 + 压缩移附录：顶部 21 条 changelog mega-line 压缩为 §0.1 版本史表 + TOC + §3.0 候选状态总表（单一权威位点）+ §5.1 指针化 + 逐轮原文迁附录 D，编号框架全不动，计数不变 36/4/14/4）**）
    ├── spec-runner-homing/     # Spec_Runner 归巢调研（P-019 done：外部路径依赖面取证 = 零代码依赖，三方案裁决 C1 维持双仓 / C2 懒加载分层 / C3 编号协调）
    ├── step-gate/              # P-020 决策产物管线吃狗粮全流程（ADR-0010 首例：STEP_GATE_CHECKLIST v1.2 accepted 三问 8/8 + DESIGN v1.0 + CHECKLIST_FUNC v1.1 accepting——decision 事件 + step-gate 命令落地 spec_runner v1.1.0）
    ├── defect-fixes/           # P-022 缺陷修复批（done：DESIGN v1.2 verified + CHECKLIST_FUNC v1.0 accepting——gate auto-commit A+B（spec_runner v1.2.0）+ DIS-008 规则化 AGENTS.md 两条）
    ├── agents-md-bridge/       # AGENTS.md 桥文件生成（P-021，CER C-01：根 AGENTS.md = SPEC_PROCESS 操作摘要桥，ADR-0010 三问审核通过，Layer-0）
    ├── drift-gate/             # drift-gate 缺口报告（P-023 登记 + P-029 实施 + P-052/P-053/P-054 观察项/激活：RESEARCH v1.3（§4.4 制品状态一致性看护观察项 + §4.4.4 激活裁决：方向 A 否决 / 方向 B 激活）+ DESIGN v1.1（§9 实施追记）+ IMPLEMENTATION + CHECKLIST——「意图→证据→缺口」定位对账落地 repo_stats，pattern_lib_version 2 激活）
    ├── hook-surface/           # hook 面扩展调研评估（P-030：RESEARCH v1.1，Layer-0 概念调研登记（v1.1 审查修复轮 2026-09-09）——CER「ADR 三层 enforcement」候选触发驱动评估：分层 hook 实践 + --no-verify 旁路不可根除（block-no-verify 12 向量）+ forbid-ban 通道 deny-list/allowlist 形态；禁止事项 6 条机械化可行性矩阵（3 可机械 / 3 过程性不可）；gate 三问 Q2 未满 → 不实施止于懒加载 gate + ADR-0010 失效条件②观察项）
    ├── step-gate-enforcement/  # step-gate 流程强制（P-024 出路 A 实施：pre-commit 第四 hook step-enforce + spec_runner step-enforce 命令——批次级提交门禁，ADR-0011 accepted A+C 决策落地，只读零副作用）
    ├── independent-verify/     # 独立验证（P-025 出路 C 实施：spec_runner verify-anchor 命令——decision 锚点真实性机械核查（文件存在 + 章节精确匹配 + 行号上界），审查臂查系统真实状态，只读零副作用）**→ P-042 v1.19 契约补全**（DESIGN **v1.1→v1.2**：§4.1.2 **不变量 `J2 ⊆ J1`** + 六类差异定性（唯一方向性偏离 = **d 类根级载体**）+ **已知偏离显式登记** + **Q-A 不扩展行号区间 / Q-B 认单向包含** + **候选扩权触发条件**（零代码、判定逐例不变））**→ P-042 v1.20 触发条件可核化**（DESIGN **v1.2→v1.3**：新增 **§4.1.3**——触发条件① 改写为可机械判定的「`spec_runner anchor-audit` 报出 `J2\J1` 差集非空」+ 只读子命令 `anchor-audit`（`[--session <sid>]`，exit 0/1/2，**不接门禁**）；VERSION **1.4.0→1.5.0**、selftest **43/43→47/47**；`ANCHOR_RE` 与 `_resolve_anchor` 判定逐例不变））**→ P-064 `§` 编号空间收口**（DESIGN **v1.3→v1.4**：抽 `SECTION_ID` 共用常量 + 字母编号受理 + 三条口径定死）**→ P-091 候选扩权**（DESIGN **v1.4→v1.5**：`ANCHOR_RE` **去前缀白名单** ⇒ 不变量 `J2 ⊆ J1` **在构造上成立**；`anchor-audit` **语义重定位为不变量守门**〔`[TRIGGER]` → `[DEFECT]`〕；selftest **71/71→73/73**；真机 **114 session / 850 锚点（存量口径 = 不含本批 session；加入本批 session 后现值 = 115 session / 860 锚点（+10）；差集仍 0） / `J2\J1` = 0**）
    ├── loop-engineering/       # loop engineering 循环工作流调研（P-028：RESEARCH v1.2，Layer-0 概念调研登记——社区 loop engineering 溯源 + 开源项目 + 学术论文 + 本仓单向性诊断 + L1/L2/L3 循环形态收益代价，可组建循环且 L1 起步但本次止于懒加载 gate 不实施，同 P-023 先例；v1.1 外部证据注入 = IAL-SCAN 不收敛实证 + Perils of Self-Feedback self-bias 放大 + 工程成本实证；v1.2 错误放大抑制 = 蒸馏异心智注入 8 条证据 + 四重硬约束）
    ├── arc-probe/              # ARC 决策图谱试点调研 + 替代框架调研 + 选型对比 + 缺陷规避（P-031/P-032/P-033/P-034 四批 + P-057 订正 + P-088 H-2 图质量评估：RESEARCH v1.6——CER §3.4.1 优先候选吃狗粮评估：npm 0.8.0 实态试跑（Windows 命令面可用）+ 0.x 平台缺陷双实证（arc --version 0.1.0≠0.8.0 / skill 命令 B:\~BUN 路径崩溃 / issue #30 linux bun 缺失）+ H2 部分证伪（ADR 导入关系不自动映射，需预链接）；v1.1 替代调研 = 6 候选全景无完全替代，ARC 保持主选；v1.2 选型评分 = ARC 升级 4.2 显著优于四单维补位（adr-explorer 3.2 次高仅只读看板）；v1.3 缺陷规避矩阵 = 官方 Windows 二进制直链 + 版本 0.8.0 快照固化（sha256）+ 命令白名单 + 预链接脚本 + 90 天观察项；v1.4 深入社区复核修正 A-11 事实错误（driver 命令 #25/#26 已发布非计划中，A-20/A-21 取证）——止于调研评估，试点实施待用户裁决）
    └── arc-rollout/            # ARC 升级实施（P-035 done：规避矩阵落地——tools/arc/ 薄壳封装器 arc_wrap.py（命令白名单拦截 skill/崩溃面）+ arc_prelink.py（ADR 依赖簇→depends_on 边预链接）+ arc.sha256.md（0.8.0 版本固化，与官方一致）+ data/.arc 8 ADR 图（7 depends_on 边，trace/impact 递归可用）；实测发现 link 合法边按实体类型动态决定（--help ≠ 运行时）；零 hook/校验器改动，仅 dc_validator .arc 排除 + gitignore；ALTERNATIVE D6 不接门禁）
    └── promptfoo-first-run/    # promptfoo 首轮评测调研-懒加载分析（P-036：RESEARCH v1.1——端点认知修正 = 三机推理集群已组建（D:\RPC 手册 v1.8，C 站 09-09 接入）OpenAI 兼容端点 E2E 已验证（网关 :4000 + A/B/C :8080），原"端点不可达"为漂移前旧地址作废；promptfoo 问题域说明（声明式断言/测试矩阵/CI 退出码/red team 四子问题）+ red team 157 插件 6 类能力快照（financial 族与本仓断言分级同构观察）+ H3 研判 = 评测价值低（静态语料无攻击面）+ 扩展暂时挂起（用户裁决 2026-09-10，待工作站集群完善后升级评估）零工具改动）
    ├── deepeval-arm/            # DeepEval 臂实施可行性吃狗粮评估（P-037：RESEARCH v1.0——6A+1B+2C+0H；既有评估 = CER §3.2 C-04 仅浅层候选定位（P-010 双臂 = promptfoo 内部 provider，CER「第二臂」为调研层概念需新契约）；本机实测 deepeval v4.2.2 CLI 面 + OpenAIModel(base_url=主控站 :1234/v1) 直连 LM Studio qwen2.5-7b-instruct Faithfulness=1.00/GEval=1.00 端到端通过 → 实施资质全达标；A-6 = qwen3.8-27b-uncensored 生成空输出（端点侧模型异常，非 deepeval 兼容）；gate 三问 = Q1 Layer-1/Q2 端点已就绪但评测样本库未建/Q3 副作用 0 → 止于懒加载 gate（触发 = 评测样本库就绪/用户指定首用例）；零工具改动 I-1）**→ P-038 升级实施**（2026-09-10：`scripts/deepeval_m7_eval.py` selftest/eval/record 三件套落地 + 真实吃狗粮首测评 LLM-judge 边界实证 → M7 样本㉞）
    ├── distributed-agent/      # 分布式 Agent 执行调研（P-039：RESEARCH **v1.4**，**43A+11B+7C+7H**——**v1.1 补充调研（§7）**：P-a/P-b 两子命题拆分裁决（Claude Code 嵌套子代理默认关闭 / RAH 71.75%→81.36% / MAST FC1 41.77% / 复利误差 0.95^10=59.9% / opencode 扇出实证边界 / 四重硬约束）→ **P-a 可行（Layer-1 触发驱动）/ P-b 本仓判负（降级 Layer-0）** + **v1.2 补充调研（§8）**：**P-c 降级设计**（主控站派发+审核 / 工作站单项任务 / 强制决策-证据链）——A-23~A-30（本仓决策-证据链机械可验证 / 每步恰一条 hook 级强制 / 集群 accept 判据 + 运行契约 / review--peer 分层 + O-24 断点① / CoT 不忠实实证 / AgentGuard+in-toto+Sigstore 同构 / IETF SCITT / W3C PROV）→ **P-c 可行且优先级最高（正是 O-24 断点①「产出后无机器复核门」的设计方向）** + **v1.3 补充调研（§9+§10）**：三条前置深入（锚点化 ↔ 内容导出身份+摘要绑定 / 判据前置 ↔ 预注册 + PACT VTC / 机械优先 ↔ Asimov 双门）——A-31~A-42（Kettle TEE / IETF SEP / certify-or-abstain 101 证书+1411 弃权 / 机械前置门禁 29.6%→42.0% / AIDP Delegation / ACP Lease / 交接契约六要素）+ **§10 P-c 交互协议**（六相 P0 立契→P1 领取→P2 执行→P3 回收→P4a 机械→P4b 语义→P5 裁决 + 三信封 + 失败处置矩阵）→ **三条红线：完成信号权只在主控站 / L1 机械门先于 L2 语义门 / 判据与 golden 哈希 P0 固化**——社区案例分层（A2A v1.0 协议 / durable execution / 编排模式集 / 异构验证量化 / 同源偏差实证 / SDD 多 agent 六模式 / exo）+ 两仓交叉盘点（本仓可分布接口 + 三硬约束 + D:\RPC 已建 agent 基建与缺口）+ ADR-0010 三问逐候选裁定（A2A 词表/durable 模式/异构验证/worktree 隔离 = Layer-0 概念吸收；orchestrator 框架 + exo 否决；A2A SDK 懒加载登记）；最高价值落点 = 异构验证物理化；端点实测全不可达 → 止于调研不实施）
    ├── academic-writing-workflow/ # 学术推理写作工作流（P-040；历史详情见 docs/wiki-history/CODE_WIKI-index-details.md）
    ├── board-generator/         # 任务看板生成器（P-041：RESEARCH C-7 显式触发落地——L0 门禁钩子「提交即刷板」：DESIGN v1.0 verified + IMPLEMENTATION v1.0 verified + CHECKLIST v1.0 accepting；scripts/board_gen.py 纯派生 docs/BOARD.md（单行认知块+3 状态分组+NEXT 队列）+ pre-commit 第五 hook board-gen；I-1~I-6 单写路径/确定性/幂等/零依赖/纯派生/不增真值）**→ P-042 记前身**（可视化层剥离为 project-console）**→ P-043 退役**（`board_gen.py` / `docs/BOARD.md` 已移除，承接者 = `scripts/console_gen.py` / `docs/CONSOLE.md`）
    ├── project-console/         # 项目控制台（P-042；历史详情见 docs/wiki-history/CODE_WIKI-index-details.md）
    ├── downstream-compliance/  # 下游符合性（P-049：ADR-0006 决策 5/6 落地——**J-1~J-4 可复算检查器** `scripts/downstream_compliance.py` + 判定表三列格式与骨架生成器（**表本体归消费仓**，本仓不代填代判）；对 Cpp_Hub 首轮实跑：**J-1 入库状态分叉**（AEF 已入库 / DIS-007 未入库，根因 = `.gitignore:82` 的 `docs/discoveries/` **整目录**被忽略）/ **J-2 `0 0` 同步**（**R-2 消解**）/ **J-3 首测**差异 1.4.2-vs-1.1 与 1.3-vs-1.1 / **J-4 回流 0 次**（40 天窗）；四件套 = RESEARCH v1.0（8A+3B+4C+2H）+ DESIGN/IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting；ADR-0006 §C/§D **proposed → accepted** + 新增 §B2 重审 #2；连带 `dc_validator` `.arc` 排除**单点化**（`EXCLUDE_DIRS` + `is_excluded`，selftest 十四 fixture 16/16））
    ├── rework-and-decision-paths/ # 回写流与多方案决策路径（P-050：能力盘点调研 + 后续阶段批，RESEARCH **v1.15**（**27A+14B+7C+6H**）+ DESIGN **v1.11** + IMPLEMENTATION **v1.6** + CHECKLIST **v1.8** accepting（**+ P-069 三问续研 Layer-1 最小实施**：`backflow-audit` + 受控回边受理 + **P-089 U-10′**：`fork` 注册扩展三件直写返工图 + **P-092 U-8**：`finalize` 决策强制 `metadata.upstream_impact` 三态〔门禁硬性组 `_finalize_impact_check`；过渡期边界 P ≥ 92〕+ **P-097 回写自动化闭环条件裁定（U-9 末环）**：四段闭环、U-9 维持 defer〔闭环条件已钉、明文不提前开〕+ **全链 E2E 八腿证成**〔仓外夹具、真值源零污染〕，selftest **81/81**）——**Q1 回写流判定 = 部分具备（有原语、缺语义）**：`spec_runner fork`（`--session --seq --new`）是**唯一能产出新事件流的命令**（回到上游第 i 步的机械通路**已存在**），回写实践已发生但靠人工（P-028 v1.1 新 session `specwf-p028-20260909v2` 重入 / P-023 两条 decision 回溯补记）；**失效表达严重不对称** = ADR 层已有 `superseded` + `upstream` 反向 + bi-temporal（`valid_until`），而**四件套 design 词表只有 `draft/in-review/verified`** 且全仓词表「不得自造」⇒ 上游被推翻时**无合法状态可标记作废**、只能追记；**Q2 判定 = 部分具备**：依赖图（ARC 8 实体/7 边）仅覆盖 ADR 层、多方案加权评分（P-033 五维矩阵）未契约化、gap 三元组仅视图对账用、M7 形态分桶可沉淀失效模式，而**故障依赖链 / 顺序依赖（关键路径）/ 短期长期成本收益三项全空白**；社区对照 = 螺旋模型（go-back 返工 + 累计成本半径）、Boehm 错误代价 1×→200×+、AWS/Azure ADR「新建替代记录 + Superseded 互链」/ FTA（AND-OR 门 + 最小割集）、CPM-PERT（拓扑序 + 松弛量 0 即关键路径）、ATAM-CBAM（效用树 + 收益/成本比）、CoD-WSJF + 技术债利息；**结构性结论** = 本仓**状态表达远强于关系表达**，缺口全落在「关系」侧；最小切口（**后续阶段批 v1.1 已收敛**）= **只增 `superseded` 一词、不增字段**（DC1 零改动；`superseded_by` 降备选），三项空白各自单独评估；**登记不实施**、触发驱动、副作用 0；局限含 **H1 `fork` 是否已实际用于回写未实测**。**v1.1 补充扫描（§3.8，用户追加第三问）** = 三项候选成立（① PROGRESS 四态**实际退化为一态**：词表 `pending / in-progress / blocked / done` 实测 **done 50 / 其余 0**，「等待触发」只能以编号代偿——`PROGRESS.md` L102「P-009 记为 5 而非 4」；② 决策记录契约十字段**零机械消费**：`decision_maker/valid_from/valid_until` 全仓命中 12 文件**全为文档**、`scripts/` 零消费，而 `confidence: 0.9` 已写 153 次 / 33 session；③ CHECKLIST 条目级**无机械重数**——`repo_stats` 只解析 P 号，是全仓「声明 = 重数纪律」唯一豁免）+ **一项负结果**（`upstream` 候选**被推翻**：其契约语义是「上游权威源声明」（`PLAN.md` L51），本仓为权威源 ⇒ 99/100 为 `null` 是**正确值**而非闲置）+ 两项反例（`confidence` D2 已裁固定占位 / ADR `superseded` 零命中=失效未发生）⇒ **结构性结论精确化 = 本仓状态表达只有「完成态」一档真实可用**；**⚠️ 同轮自查更正（用户质疑「我记得看板里面有记录」触发）**：初稿写「**不**擅长记录什么被卡住 / 作废 / 在等」**不成立**——`console_gen.py` `derive_state` **已备该表达机制**（`blocked`/无 session→`Needs Attention`、软性→`Ready to Verify`、非终态→`Recommended` 三档 + `next_step()` 推导下一步），但 `done` 首分支短路 + PROGRESS 50/50 全 `done` ⇒ 后四分支不可达、`CONSOLE.md` 三档恒显「（无）」×3、`next_step()` 不可达，且 I-7 禁止视图层自救 ⇒ 更正为「**机制已备而空转**」（缺的是「值」不是「机制」），候选 ① **由「缺表达」升级为「机制空转」**；两项自我更正共性错因 = **以字面印象代替机制核查**。**→ 后续阶段批（交付 A 已实施 / 交付 B 止于规格）**：交付 A = `dc_validator` M4 扩**双分支**（分支② §10.1 验收统计：规范+自洽→通过 / 算术不洽→P1 / 异形→**skip**；`CHECKLIST_TEMPLATE` §10.1 补规范约束）——selftest **15→24/24**、**123 文件 0 违规**、新 CHECKLIST **自我样本通过**；交付 B 守 **I-15 零运行时足迹**，**v1.1 规格自审修订 10 项**（3 P1 / 3 P2 / 4 P3，含命令面订正与「不增字段」改判）；新增不变式 **I-11~I-15**；决策流 `specwf-p050-20260927v3`/`v4` 双链 `step-gate` exit 0 + `verify-anchor` 全真实；M7 样本 **㊱ ㊲** 入账）
    └── rework-graph/           # 回写返工图（P-051：**分叉关联登记 + 触发条件 + 只读对账**——RESEARCH **v1.1**（**16A+5B+4C+3H**）+ DESIGN **v1.2**（**P-089：§4.1 写入端注记**——`fork` 注册扩展可追加写入）+ IMPLEMENTATION **v1.1** + CHECKLIST **v1.3** accepting（**Step 8 独立审查 6 项整改 + 真异基座独立 pass 7 项发现 = 6 整改 + 1 复核证伪，32/32 验收通过 + ⑬ 事件流补建批**）；`docs/rework-graph.json`（返工图真值源，`forks: []` + 1 条 `non_rework` 豁免）+ `scripts/rework_graph_check.py`（三段式对账器，判定表 **19 条** + selftest **30/30**）；**关键信号 = `fork` 复制行保留源 `session` 名 ⇒ 孤儿扫描可机械检出**；路径 A（`fork` 零改动）、不接门禁）
    ├── iteration-backflow/     # 迭代回写形态件（P-058：四元登记块 / 决策矩阵模板 / 净收敛纪律——Layer-0「模板 + 纪律」，零代码；四件套 RESEARCH v1.0 + DESIGN v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0）
    ├── ci-gate/                # L2 CI 门禁（P-070：**远程兜底强制**——新增 `.github/workflows/ci.yml`（触发 push(main)/PR/dispatch；windows-latest + Python 3.11；`contents: read`），复验**六 hook 等价/超集**命令 + **内嵌自测六件**；**fail-closed**；**只在本仓触发、对消费仓零强制**（跨仓 L3 属 P-039 P-c 未实现）；四件套 RESEARCH v1.1（**5A+3B+3C+2H**）+ DESIGN v1.2（**I-1~I-6** + §4 五行 hook↔CI 映射 + **D6 强制力开关**）+ IMPLEMENTATION v1.2（**DR-1/DR-2/DR-4**）+ CHECKLIST v1.2 accepting（**23/22/0/1**）；**追加轮 = 直推绕过处置（选 B）：Require PR（`approvals=0`）+ `enforce_admins=true` ⇒ 直推 main 被拒**；**⑨ actions 升 `checkout@v5` / `setup-python@v6`**）
    ├── pmo-rpc-reuse/           # PMO 手册对 RPC 框架（D6/D7）的复用价值分析（P-165：RESEARCH **v1.1**，**20A+5B+7C+3H**；E1 直读 `D:\RPC` 任务卡/架构/问题账本 + E2 转引缺口与已否决；B1 增量只在编排层最小可视化+停止规则 / B2 RPC 在完成标准机械性与授权机读化上已更强 / B3 形态级补位；**v1.1 补 §8 编排机制对照** = CAP / acpx / A2A / arXiv（T1 单源）+ RPC DESIGN §7.3 / BLINDSCAN-v2（E1），B4 原则同构 / B5 差距分层 / C-6 借形态不借运行时 / C-7 物理约束不可编排化；零代码、`D:\RPC` 零写入）
    ├── graph-structure-upgrade/ # 图结构升级与 RPC 集群接入前置调研（P-125/P-126/P-127：RESEARCH **v1.2**，**37A+15B+7C+9H**；A 薄图路径——任务卡附加字段 + 只读图构建/校验 + pilot；G1/G2/G3 分离；R1-R12 五段缓解 + 外部引文 T1 核验 + **U-6 测量方案（基率/双样本/故障矩阵）+ U-7 P4 前置三件（V-EXPORT/V-FENCE/V-LEASE）**）
    ├── todo-graph-analysis/    # 待办优先级与依赖分析自动化调研（P-153 / P-154 / P-155 / P-158 / P-159 / P-160：RESEARCH **v1.5**，**47A+5B+15C+0H**；历史回溯 = 图编排三批 + 五条硬否决；实施条件三档判定；现状能力盘点 + 四路线对比 + 最小闭环草案（detail 注释零列变更 / trigger 六类封闭枚举 / 就绪集三桶 / 不做 CPM）；**§12 外部锚点 12 条 T1**（Taskwarrior / GitHub / Task Master / Beads / Kahn 1962 / Steward 1981）+ **§13 两裁决建议**（C-10 暂不开代码面、先做数据面 / C-11 允许占用 P 号 + 语义护栏）；关联判定 = 同算法族、不同工程；**P-155 = 两裁决执行**（C-10 数据面：2 条 pending 工作项 / C-11 编号口径 + 护栏；U-1 → closed）；**P-158 = P-156/P-157 外部锚点 6 条 T1**（Nygard / MADR / Microsoft ADR / 单一真值源 / CQRS / outbox）；**P-159 = 概念分层澄清**（§7.5 三层分工：依赖分析 / 处理顺序 / 优先级分析 + C-12~C-14〔偏序 / 划边界 / 混同即表演〕）；**P-160 = 外部打分体系对照**（§12.5：RICE / WSJF / Taskwarrior（反例）/ Jira priority vs rank 四位点 + 跨项目 Full_Weather 矩阵 E2 + C-15）；零代码）
    ├── decision-model-borrowing/ # Jev 类决策模型全景调研与借鉴（P-166 大型任务：RESEARCH **v2.4**，**43A+11B+13C+8H**；v1.0 机制层 = Jev 官站 + DMN/Toulmin/IBIS + 本仓 E1；**§9 Jev vs Qwen3.8-27B**（arXiv 2610.06625 七项复现 + Open-Jev Qwen3-4B）；**§10 三个代表模型**（Chinese-Jev / Bespoke Nimble 9B / Julia 1）+ 20+ 竞品；**§11 六模型矩阵与选型**（C-6 三层选型 / C-7 复刻回放）；**§12 决策审计视角**（P-015 Semantica / P-016 契约 / P-035 ARC ⇒ 三层：契约已落地 / 重放已落地 / 语义检索缺位）；B4~B11；**§13 工作流改善 / 单基座对照 / 社区与学术案例 / RPC 部署可行性**（Wavera 96.1 vs 84.6 + cascade 97.5%；What Can't Jev Decide 状态更新 53–80%；SecureWorks 29% 漏放关闭；RPC 三门槛 = 能装 ✅ / 能跑 ⚠️ / 能被调用 ❌；C-9~C-13；**§16 分阶段执行路线**（P1 记录层零模型 → P2 单基座辅助 → P3 专用模型影子 → P4 escalate-only → P5 可选级联；Spec 止于 P1/P2，RPC 才到 P4/P5）；**v2.4 §17 = 阶段调研输入与证据门槛**（P1 标准级、P2 建议源码级、P3+ 必须源码级；3 类来源各 ≥1 + 1 可运行 + 2 失败模式 + 1 否决方案）；零代码）
    ├── spec-runner-review-remediation/ # spec_runner 评审整改调研 + U-1 裁决 + SW-2 加固（P-168 / P-169 / P-170：RESEARCH **v1.1 → v1.3**，**27A+12B+8C+7H**（v1.2 = §10 裁决记录；v1.3 = U-5 关闭 + SW-1 已实施）；**P-170 = DESIGN / IMPLEMENTATION / CHECKLIST v1.0（编码加固）**；v1.0 三问 + v1.1 §9 U-1 外部锚点（CACM / One-Version / clone genealogy / GitHub / GitLab / Apache Attic / Maven / npm / SVN）；SW-1 双源漂移 = 外仓声明冻结却 52 session / 244 gate / 0 decision、最后写入 2026-11-22、两份通用模板 L51 仍指 `F:\Spec_Runner` v1.0.0（519 行）vs 仓内 v1.11.0（1586 行）；SW-2 编码 = `run_cli` `text=True` 无 encoding + `check()` 未 reconfigure（F48 `⊆`）；H12 = T1/T3 路径集与强制升级均为本仓参照，学术仓全落 T3；B-1~B-12 + C-1~C-8（C-1 已裁决 = 终态 A + 过渡 B，见 v1.2 §10；C-2/C-3/C-7/C-8 已实施（P-172）/ C-5 未实施）+ U-1 裁决部分关闭 / U-2~U-4（**U-5 已关闭**）；**P-170 实施（done）**（SW-2 编码加固，T1；DESIGN v1.0 + IMPLEMENTATION **v1.1** + CHECKLIST **v1.1**（§6 异基座轮 E′）；runner **1.11.1**：入口 replace 策略 + 子进程 UTF-8 + F82；两份适配器 `_exec` env；实跑 selftest 84/84 + 三校验器 0 违规 + 门禁链 exit 0；E′ 轮（生成端≠复核端）未发现新问题）
    ├── decision-record-pilot/  # P1 决策记录试点（P-167：**已收口 → done（2026-11-30）**；DESIGN **v1.2**（§1.1 判据修订 = 独立复核者 ≥3 名〔人类优先；AI 独立上下文轮可替代〕+ 一致率改复核者两两中位数 ≥80% + 耗时降观察项 + §1.2 收口结论；status verified；R-P167-2 / R-P167-3）+ P1_EVIDENCE_PACK **v1.2**（已填，§8 通过；verified）+ P1_TRIAL_SHEET **v1.5**（v1.4 + §5 收口行 + §6 第 8 条；verified）+ P1_EVIDENCE_PACK / TRIAL 细节 = §3.3 B 轮 + §3.4 多轮 C/D + §7 人类盲测包 + §7.5 粘贴模板 + §8 摘录；读数 = 伪选项 0%（五轮均 0）/ 判定池 B/C/D 两两中位 **85%** ⇒ **P1 通过（AI 独立轮口径）**；**异基座轮 E（2026-11-30）**：B↔E 70% / C↔E 65% / D↔E 75%，六对中位观察 77.5%（§7.5 登记不判定）、E 伪选项 0、N/A 与 B/D 一致；主填↔B/C/D/E = 65%/70%/70%/55%（grounding 外点）；发现 = 行号锚点漂移 6 处 + N/A 边界歧义 + 跨基座 mixed 边界差异；零模型、零代码、零门禁变更；人类轮未执行〔可选金标准，材料保留〕；后续 = P-171（已登记 pending））
    ├── spec-runner-dual-source-archive/ # SW-1 双源归档执行（P-172：**done**；DESIGN / IMPLEMENTATION **v1.1** / CHECKLIST **v1.1**（+ §4 异基座轮 E″，C1~C8 不变）+ MIGRATION **v1.1**（U-3 + §5 直连接入与事件流规范〔P-174〕）；外仓 FREEZE 横幅 + 冻结提交 `e981541` + NTFS ACL 只读（写探针 4/4 DENIED、52 session 保留）；模板 **v1.2** / 成品 **v1.3**（`<SPEC_RUNNER_DIR>` 占位 + fail-fast exit 2 + 旧入口弃用告警 + `step-gate` / `verify-anchor` 透传）；版本钉住 **≥1.11.1**；U-5 关闭；零删除）
    ├── decision-record-contract-v12/ # 决策记录契约 v1.2-draft + 警告级 lint（P-171：**done**；契约 **v1.1 → v1.2**（`version: 1.2` / `active` / draft-candidate；§1.1 C-1 三键 + §1.2 C-2 四态 + I-5；八字段与 I-1~I-4 零变化；不扩 DC2 词表）+ `scripts/decision_record_lint.py`（显式声明作用域 / C1a~C1d + C2 / 恒 exit 0）+ `tests/test_decision_record_lint.py` 9/9；实跑 1001 decision（含本批 5 条）/ 作用域内 0 / 0 警告；四文档 RESEARCH A10/B4/C3/H3 + DESIGN D1~D5 + IMPLEMENTATION + CHECKLIST accepting 30/30；**E 轮（GLM 复核）**：预注册十面符合 + 观察 3 条（session b））
    └── backflow-governance-conventions/ # 补回流：a003d98 3 条仓治理惯例去项目化（P-173：**done**；PLAN **v1.9.2**（DC1 范围注 + DC3 本地留存子注）+ SPEC_PROCESS **v1.7.3**（fixture 来源注）；四文档 RESEARCH A9/B4/C3/H3 + DESIGN D1~D5 + IMPLEMENTATION + CHECKLIST accepting 32/32；3 条上限、仅新文档/新 fixture、存量不追溯、零代码零门禁；判档 T1（触 DC1/DC3 定义）；**异基座轮 E 十面符合 + 观察 3 条非缺陷**（2026-12-04，session `specwf-p173-20261204b`））
```

### 2.2 逻辑架构分层

```mermaid
flowchart TB
    subgraph L4["工件层（spec/templates/）"]
        T1[RESEARCH_TEMPLATE]
        T2[DESIGN_TEMPLATE]
        T3[IMPLEMENTATION_TEMPLATE]
        T4[CHECKLIST_TEMPLATE]
    end
    subgraph L3["决策层（adr/）"]
        A4[ADR-0004 异质性+隔离四要素]
        A5[ADR-0005 审计证据绑定]
        A6[ADR-0006 双份权威源+回流通道]
        A7[ADR-0007 文档契约+命名空间]
        A8[ADR-0008 门禁+双向链路]
        A9[ADR-0009 发现日志]
    end
    subgraph L2["方法论层（docs/）"]
        D7[Discovery 007 不对称证据审计]
        AE[ASSERTION_EVIDENCE_FRAMEWORK A/B/C 分级]
    end
    subgraph L1["流程层（根目录）"]
        SP[SPEC_PROCESS.md 10步流程+6规则+ADD]
    end
    SP -->|引用教训| A4 & A5
    SP -->|Step 1-2 强化| AE
    AE -->|实例化记录| D7
    SP -->|规定产出形态| T1 & T2 & T3 & T4
    A5 -->|固化为| SP
    A4 -->|固化为| SP
```

四层职责：

| 层 | 目录 | 职责 | 变更频率 |
|----|------|------|---------|
| **流程层** | 根 `SPEC_PROCESS.md` | 工作流宪法：10 步流程、Review 规则、ADD 审计、取证矩阵 | 随 ADR 升版 |
| **决策层** | `adr/` | 记录"为什么这样设计流程"的架构决策（背景/决策/替代方案/后果/验证/失效条件） | 追加式 |
| **方法论层** | `docs/` | 可独立复用的专项方法（断言分级证据框架）+ 其发现过程记录（Discovery） | 低 |
| **工件层** | `spec/templates/` | feature 开发时直接复制的 4 份文档骨架 | 极低 |

### 2.3 核心工作流总览（10 步 × 5 阶段）

```mermaid
flowchart TD
    P1["Phase 1 调研"] --> S1["Step 1: MCP 多工具调研"] --> S2["Step 2: RESEARCH.md (+Review)"]
    P2["Phase 2 设计"] --> S3["Step 3: DESIGN.md"] --> S4["Step 4: Review 排幻觉"]
    P3["Phase 3 实施"] --> S5["Step 5: IMPLEMENTATION.md"] --> S6["Step 6: Review 排幻觉"]
    P4["Phase 4 验收"] --> S7["Step 7: CHECKLIST.md"] --> S8["Step 8: 四文档一致性 Review"]
    P5["Phase 5 实现"] --> S9["Step 9: TDD 实现"] --> S10["Step 10: ADD 审计验收 + 取证矩阵"]
    S2 --> S3
    S4 --> S5
    S6 --> S7
    S8 --> S9
    S10 -->|P1 清零| DONE([feature 完成])
    S10 -->|发现 P1/P2| S9
```

### 2.4 工作流架构全景图

![Spec 工作流架构全景图](docs/assets/readme/workflow.svg)

> 上图与 README 共用同一套 Anthropic 风格视觉资产（`docs/assets/readme/`）：5 阶段 × 10 步流向（Review 门禁步浅橘底标识）/ 四文档管道 / 审计反馈回路（P1 清零出口）/ RULE 行 / ADD 审计 + DC1-DC4 契约。

**5 阶段 × 10 步流程**：

| 阶段 | 步骤 | 角色 | 产出 |
|------|------|------|------|
| Phase 1 调研 | Step 1-2 | 用 MCP 工具链（paper-search / english-search / WebSearch）收集证据，标注置信度；Step 2 Review 排除虚构文献、版本号、arXiv 编号 | RESEARCH.md |
| Phase 2 设计 | Step 3-4 | 架构选择、模块划分、接口定义；Step 4 检查"设计是否基于已验证调研""有无论证驱动归因扭曲" | DESIGN.md |
| Phase 3 实施 | Step 5-6 | 工程细节：依赖版本、兼容性、接口签名；Step 6 验证 stdlib API 下限、PyPI 版本真实性 | IMPLEMENTATION.md |
| Phase 4 验收 | Step 7-8 | 编写可测试 Checklist；Step 8 对四文档做两两对齐（RESEARCH↔DESIGN↔IMPLEMENTATION↔CHECKLIST） | CHECKLIST.md |
| Phase 5 实现 | Step 9-10 | TDD 先写测试再写实现；Step 10 执行 ADD 审计，产出取证矩阵（E1-E5 证据绑定） | 代码 + 审计报告 |

**Review 门禁**：Step 2/4/6/8 的 Review 非"同次生成打勾"——RULE-1 强制独立 pass 执行。Step 2 还包含门禁语义（v1.4，ADR-0008）：FALSIFIED 断言已改写、CONFLICT/STEP_GAP 已仲裁、双源满足，满足前禁止进入 Step 3。

每个 feature 在 `spec/<feature>/` 下产出 4 份文档（RESEARCH → DESIGN → IMPLEMENTATION → CHECKLIST），实现代码在别处（本仓库只管流程不管代码）。

---

## 3. 主要模块职责（逐文档详解）

### 3.1 [SPEC_PROCESS.md](./SPEC_PROCESS.md) —— 流程宪法

**职责**: 定义 10 步 Spec 流程、6 条 Review 独立性规则、ADD 审计方法（内联）、取证矩阵规范、ADR/开发日志的记录约定、新 feature 启动流程。是整个工作流的唯一权威入口。

**关键内容块**:

| 内容块 | 位置 | 说明 |
|--------|------|------|
| 10 步流程图 | 文首 | ASCII 图，5 阶段 × 10 步，每步标注工具与产出路径 |
| 文档目录结构 | §文档目录结构 | `spec/<feature>/` 四文档约定 |
| Review 独立性规则 1-6 | §Review 检查清单 | 反幻觉核心机制（见 §3.3） |
| ADD 内联方法 | §与 ADD 的关系 | Iron Law + 审计四阶段 + 产出修复循环（v1.2.1 起自包含） |
| 取证矩阵 | §取证矩阵 | E1-E5 证据分级表 + 矩阵形态示例 + 风险分级执行 + 复核方式 |
| 与 ADR 关系 | §与 ADR 的关系 | 何时立 ADR（选型/边界调整/重大选型） |
| 启动流程 | §启动新 feature 的流程 | 6 步操作清单 |

#### 10 步流程逐步说明

| Step | 阶段 | 动作 | 产出 | Review 点 |
|------|------|------|------|----------|
| 1 | 调研 | 用 mcp_paper-search / mcp_english-search / mcp_research-tools / mcp_scholar-mirror / WebSearch / WebFetch / SearchCodebase 调研 | （素材） | — |
| 2 | 调研 | 按 RESEARCH 模板成文；验证所有文献引用（arXiv 编号/作者/年份）；标注置信度 | `spec/<feature>/RESEARCH.md` | Step 2 Review（5 项） |
| 3 | 设计 | 架构选择、模块划分、接口定义、数据流 | `DESIGN.md` | — |
| 4 | 设计 | 检查设计是否基于已验证调研、有无未验证假设、有无论证驱动归因扭曲 | — | Step 4 Review（5 项，含替代方案≥2、职责边界） |
| 5 | 实施 | 工程细节：版本、依赖、兼容性、接口签名；排除低效操作 | `IMPLEMENTATION.md` | — |
| 6 | 实施 | 依赖版本真实性、stdlib API 下限检查、签名可实现性 | — | Step 6 Review（6 项） |
| 7 | 验收 | 每个验收项可测试、有明确通过条件 | `CHECKLIST.md` | — |
| 8 | 验收 | 四文档两两对齐检查 + 派生需求登记 | — | Step 8 Review（6 项，须在四文档完稿后执行） |
| 9 | 实现 | 先写测试（基于 CHECKLIST）再写实现；**测试通过 ≠ 设计落地** | 代码+测试 | — |
| 10 | 实现 | 运行全部验收项；执行 ADD；产出取证矩阵；记开发日志；更新 PROGRESS.md | 审计报告 | 取证矩阵受规则 6 约束 |

### 3.2 Review 六大规则（反幻觉机制核心）

> 位于 `SPEC_PROCESS.md` §Review 检查清单。六条规则按"防什么失效模式"组织：

![六条 Review 规则与 E1-E5 证据分级](docs/assets/readme/rules.svg)

| # | 规则 | 防的失效模式 | 关键条款 |
|---|------|-------------|---------|
| RULE-1 | **时序独立** | review checkbox 与正文同一次 Write 打勾（M6 并发自查） | checkbox 只能在文档完稿后的独立 pass 勾选；同次生成的须标 `[自查·并发]` 待复核升级为 `[已复核]` |
| RULE-2 | **统计溯源** | 从 pytest 总数推算分项通过数（M2 §10.1 虚报） | 验收统计只能来自逐项核对表（每行附测试名/实测值），禁止推算 |
| RULE-3 | **隔离四要素**（v1.2 升级） | skip-and-forget 反模式 | 被隔离测试须有 Owner / Deadline（30 天修复或删除）/ 降权运行（仍跑仍记录，只是不阻塞）/ Re-qualification（恢复阻塞需证明稳定性） |
| RULE-4 | **单 Agent 自查声明** | 既写又审的结构性无对抗 | 同 agent 自查结论标 `自查（单视角）`；文献依据：同上下文反思纠错率 <2%（arXiv:2510.08308），自我纠错盲区率 64.5%（arXiv:2507.02778） |
| RULE-5 | **审查异质性约束**（v1.2 预注册） | 同质 Multi-Agent Debate 无效且贵（36 场景胜率<20%、3-5x token，arXiv:2502.08788） | reviewer 与 implementer 用**异构基座**（不同模型家族）；reviewer 输出**只标记、永不改写实现**（单向权限，防 answer corruption） |
| RULE-6 | **审计证据绑定**（v1.3） | 无证据绑定的"全绿表演"（✅ 成本 O(1)、复核成本 O(n)） | 审计报告必含取证矩阵；四条子规则见 §3.5 |

> 规则稳定 ID（RULE-1~6）与机读登记块（来源事故/失效条件/拦截记录）见 `SPEC_PROCESS.md` §规则登记（DC4，P-003 落地）。

### 3.3 ADD 审计子系统（Audit-Driven Development）

> 位于 `SPEC_PROCESS.md` §与 ADD 的关系（v1.2.1 起内联，不再依赖外部 skill）。

**Iron Law（铁律）**: `测试通过 ≠ 设计落地` —— 测试只能证明代码做了*某件事*，不能证明做的是*设计要求的那件事*。这是 Step 10 独立于 Step 9 的全部理由。

**审计四阶段**:

| 阶段 | 审什么 | 方向 | 典型失效 |
|------|--------|------|---------|
| Phase 0: Spec 质量门 | DESIGN.md 本身 | —— | 规格模糊（"合理处理"）则不可审计，退回重写 |
| Phase 1: 完整性 | 设计元素在代码中有实现吗 | design → code | 设计了错误处理分支，代码里没有 |
| Phase 2: 忠实度 | 实现与设计一致吗 | 双向对照 | 静默偏离：自作主张的简化/重排/"等价"改写 |
| Phase 3: 必要性 | 代码行为都有设计依据吗 | code → design | 无依据行为 = 未受控派生需求 |
| Phase 4: 语义 | 字面合规但违背设计意图吗 | 意图层 | 机械合规但意图错位（原型案例：定价数学正确但定价对象错了） |

**产出与修复循环**:
- 问题分级：**P1** 阻断验收 / **P2** 应修 / **P3** 提示（每项附代码位置 + 设计条文引用）
- 循环：检测 → 修复 → 复审，直至 P1 清零
- **审计者永不自动修复**（与规则 5 单向权限同构，防自信但错误的批评腐蚀实现）
- 审计报告记入开发日志

> 注意：~~`CHECKLIST_TEMPLATE.md` §8.2 的问题分级表为 P0/P1/P2/P3 四级（比正文多一级 P0），两处存在轻微不一致~~ **已解决（P-003 T8a/T8b，2026-08-18）**：CHECKLIST 模板 §8.2 删 P0 行、§10.2 同步改为"所有 P1 项通过"——问题严重性分级全仓统一 P1/P2/P3 三级；"P0"仅存"P0 审计项"一种语义（见 §6.4 消歧）。

### 3.4 取证矩阵（v1.3 新增，Step 10 审计报告标准节）

> 规则 6 的操作形态。每行一条取证记录，三要素：**取证手段（含等级）× 覆盖项（审计项编号集合）× 结果（诚实结果列）**。

**证据五分类（按可重放性定级）**:

| 等级 | 类型 | 特性 | 附加约束 |
|------|------|------|---------|
| E1 | 可重放命令（git diff / pytest / --collect-only） | 第三方可原样重放 | 无 |
| E2 | 运行时脚本取证 | 可重跑但**场景自选** | 须附场景选择理由，或含对抗性场景（防场景选择偏差） |
| E3 | 静态读码行号 | 可核对但**随重构腐烂** | 强制绑定 commit hash（`L124@<hash>` 格式） |
| E4 | 盲区扫描 / 判断陈述 | 不可直接重放 | 必须以"发现 N 项"语气（零发现须声明扫描范围），禁裸✅ |
| E5 | 推测 / 未执行 | 无证据 | **禁止出现在审计结论中**，只能进"未覆盖项"清单 |

**四条子规则**:
1. **双向映射**：每个审计项至少绑一条 E1-E4 证据；每条证据标注覆盖的审计项集合
2. **诚实结果列**（Goodhart 防御）："发现 N 项"（N≥1）合法正常；禁止定额化（不得要求"必须发现问题"）；零发现不直接判合规，触发**降级重扫**（换更高等级证据或换角度重扫一次，仍零发现方可记合规并声明范围）
3. **最高等级绑定**：E1/E2 可得却只绑 E4 = 静默降级（伪造成本回归 O(1)）
4. **风险分级执行**：P0 审计项（不变式、隔离边界、安全相关——注意此处 P0 是*审计项风险*分级）全量执行 + 必须 E1/E2；其余抽查执行

**机制原理**（威慑论证，非已证定理）: 写"✅"成本 O(1) 而复核成本 O(n)；抽查概率 p>0 时，形式化审查期望成本 ≥ p×证据重放成本；E1 伪造须预生成工件、成本≈真实执行 —— 约束把"假装审查"的最低成本抬升至"真实审查"的成本。

**复核方式**: 复审者优先抽两类行 —— "高等级可得却绑低等级"（静默降级嫌疑）与 E4 行；行号证据按 commit hash 回溯历史版本核对。

### 3.5 [docs/ASSERTION_EVIDENCE_FRAMEWORK.md](./docs/ASSERTION_EVIDENCE_FRAMEWORK.md) —— 断言分级证据框架

**职责**: 约束**调研阶段**（Step 1-2）的 LLM 产出质量。核心思想：**生成端强制证据，审计端不信任引文 —— 不对称配置**。

**断言三级分类**:

| 级别 | 定义 | 生成端要求 | 审计端手段 |
|------|------|-----------|-----------|
| **A 事实类** | 单点外部可验证（版本/公式/参数语义/章节页码/函数签名/源码行为） | URL + 原文引文（≤3 行、可 grep）；缺则入"假设区"禁入正文 | 机械核验（脚本：链接存活 + 引文页内 grep + 首页身份） |
| **B 推断类** | 综合多源推理（"X 与 Y 不同"/"共 N 套"/"无库实现 Z"） | 编号推理链、逐步注源、禁"显然" | 探针 + 双盲重推导（链接核验对 B 类**无效**） |
| **C 判断类** | 决策/优先级/scope 取舍 | rationale + 假设声明 | 只查假设是否显式 |

**附加规则**: 阻断性断言双源（≥2 独立来源，否则标 `[单源-待二核]`）；引文禁止转述；自动下载 PDF 须先验证首页身份（EuropePMC PMID 错配教训）。

**红线**: *引文核验只证明"看过该页"，不证明"结论可从该页推出"* —— B 类永远需要独立重推导。

**B 类三阶段审计**（详见 §4.1 的脚本接口）:
1. **机械反证探针**（脚本、零 LLM）：按推理算子查对照表生成探针 —— 等价/互斥→赋值语句 grep；存在/不存在→候选库枚举零命中；计数→枚举全集再数；传递/依赖→调用图 BFS；跨库一致→同输入数值 diff
2. **双盲重推导**：auditor 只见 {命题, 源证据}，不见原推理文本（防锚定效应复制跳步）；与原链 difflib 比对 → 结论不一致=CONFLICT 进仲裁；**结论一致但步数不同=STEP_GAP**（跳步藏身处，不是通过，须复查差额步）
3. **仲裁**：仅裁决分歧步，不重跑全链

**来源**: Phase 7C 调研审计复盘 —— 3 审计 agent 全量重查 126 条声明，发现调研报告（本身是"排幻觉清单"）含 8 处实质错误（7A+1B），反事实验证 7/8 可被"链接+引文"生成期拦截，唯一 B 类（CI5"三套临界值表"）由机械探针终结。

### 3.6 [docs/007_hallucination_audit_asymmetric_evidence.md](./docs/007_hallucination_audit_asymmetric_evidence.md) —— Discovery 007

**职责**: 上述框架的**发现过程记录**（研究日志形态），状态 toolized（DC2 词表化改标，原 RESOLVED；v1.3 追记 DR-6——命题扩展至人写校验工具，见 §7）。

**核心发现**: 幻觉点清单的作者（调研 agent）与清单要防的对象（弱记忆/凭印象断言）是同一类系统 —— 清单本身必然继承同类缺陷。错误三形态：
- **I. 无据断言**（全源零命中仍写出）——危害极高
- **II. 弱记忆填充**（版本号/章节号/数值常量错位）——危害中
- **III. 把正确事实标成幻觉**（证据全对、综合推理错）——**危害最高**，下游会"修正"到错误方向，且无法被"要求给链接"拦截

另含工具链副发现（EuropePMC 回退错配 PDF / Sci-Hub 失效 / Semantic Scholar openAccessPdf 最有效 / PDF 排版分拆容错 / **官方文档不是真值**——statsmodels 与 arch 官方文档都写错 ZA 1992 刊名）及潜在论文方向（arXiv AI4Research / NeurIPS 工作流短文，需 ≥2 个调研周期量化数据）。

### 3.7 [adr/](./adr/) —— 架构决策记录

**职责**: 记录流程规范本身的架构决策。每份 ADR 含标准节：元数据 / 背景 / 决策 / 考虑的替代方案（≥2 个否决项）/ 后果（正面/负面/中性）/ 验证（文献验证表 + 待验证项 + **失效条件**）/ 修订历史。

| ADR | 日期 | 决策 | 固化到 SPEC_PROCESS |
|-----|------|------|--------------------|
| [ADR-0004](./adr/ADR-0004-adopt-external-benchmark-heterogeneity-quarantine.md) | 2026-08-01 | 采纳外部对标结论（MAD 文献清算 / 业界 quarantine 四要素 / DO-178C RTM 双向追溯），选择性吸收 5 项修订 | 规则 3 升级四要素、规则 5 异质性+单向权限、Step 8 派生需求登记（v1.2） |
| [ADR-0005](./adr/ADR-0005-audit-evidence-binding-spec-workflow.md) | 2026-08-16 | Step 10 审计报告增设取证矩阵，受 5 条规则约束（证据五分类/双向映射/诚实结果列/最高等级绑定/风险分级） | 规则 6 + 取证矩阵操作模板（v1.3） |
| [ADR-0006](./adr/ADR-0006-assertion-framework-dual-copy-authority.md) | 2026-08-16 | 断言框架双份并存（本仓 v1.0 vs Cpp_Hub v1.1 同日漂移一代）→ 本仓库为权威源 + 回流通道（人工纪律）；回流频度 <1 次/季度触发重审 | 框架 v1.2 回吸收；2026-08-17 回流通道首次批量使用（P-002）。**v1.1 草案（2026-09-23）**：失效条件重审 #1（①未命中；②形式解除但重开残余 **R-1** 指针未入库·**R-2** 提交未推送；③回流 **0 次**、窗口 **37/90 天未满** → 复核到期 **2026-11-15**）+ **决策 5** 判定权拆分（规范来源集中 × 符合性判定逐仓显式；**不复活方案 C**）+ **决策 6** 机械漂移检查 **J-1~J-4**（`git`+`grep` 级，零新依赖）。**R-3 处置（2026-09-26，P-048）**：`.arc` 快照 **2/8 漂移**（`D-003` 停 v1.0 / `D-008` 停 v1.7）→ **全量重建清债**（8/8 追平 + **ID 逐字不变** + 7 边完整）+ **J-3 泛化**（「跨仓下游副本」→「**任意副本**：跨仓下游 + 本仓派生物」）+ 新增 `tools/arc/arc_drift_check.py`（零 ARC 二进制依赖、**不接三校验器**——守 P-035 D6）；并订正 R-3 的 `version` 归属措辞（属**被嵌入原文自带 front-matter**，非 ARC 独立字段）。**v1.1 定稿 + 落地（2026-09-26，P-049）**：决策 5/6 **proposed → accepted**；新增 **§B2 失效条件重审 #2（E2）**（J-1 AEF 指针**已入库** / `DIS-007` **未入库**且根因 = `.gitignore:82` 的 **`docs/discoveries/` 整目录**被忽略，非「单文件」；**R-2 消解**——`origin/main...HEAD` = `0 0`；J-3 首测 1.4.2／1.3 vs 冻结 1.1；J-4 回流 0 次 / 40 天窗）；落地 = `spec/downstream-compliance/` + `scripts/downstream_compliance.py`；**v1.4（2026-10-22，P-117 重审 #4）**（提前复算 66/90 天；真实回流 0 / 54 commits；分母严格 0 / 内容 1〔`a003d98`〕；维持 accepted、终裁仍 2026-11-15；P3 指针哈希 `96edc5c` → `1782ada`） + **v1.5（2026-10-22，P-118 分母口径预注册）**（裁决 7 = **C 双口径**：严格程序口径为主判据〔可机械复算〕、内容口径仅敏感性〔`a003d98` 强 / 加 `7e630b4` 弱 ⇒ 1～2 均可辩护〕；到期规则预注册〔主 0 + 敏感 ≥1 **仍判 (b)**〕；重定义条件③ 隔离为 **2026-11-15 独立议题**） + **v1.6（2026-10-22，P-119 条件③ 重定义操作化预登记）**（裁决 8 = **C 双触发、到期生效**：正证据 / 负触发 / 皆无 ⇒ 不可判；判据精化 = 可复算枚举 + 可审计裁断；处置新增「**补回流**」首选；条件③ 原文本批不改） + **v1.7（2026-10-22，P-120 裁决 9 = C）**（补回流留到期后；J-4 枚举面改双仓〔机械 grep 仅候选〕+ 事件登记制 + 修复型回流不计入正证据 + 正负并存负优先 + 到期日先 §B6 ② 后裁 §B7〔替换非自动生效〕；P2 = 命令可复算 ≠ 事件可枚举） + **v1.8（2026-10-22，P-121 裁决 10 = A）**（附录 A 回流事件登记表：单元 = 事件/批；RF-001 = 2026-08-17 边界事件 boundary=true / counted=false；P2 = 事件「次」vs commit 计数错位） + **v1.9（2026-10-24，P-122 裁决 11 = A）**（固定 90 天窗口 W1-W5 + 网关启动日归属 + 附录 A 扫描执行卡：`--until` / 候选表 / 工具化触发；P2 = 窗口无右边界 + 事件归属未定义） + **v1.10（2026-10-24，P-123 裁决 12 = A）**（附录 B 到期日执行卡：复算 → §B6 ② → 裁 §B7 替换 → 双触发 → 落档；四处 live v1.7 指针改「执行日当前版本 → 下一版」；P2 = live 规则版本目标错位） + **v1.11（2026-12-03，P-156 裁决 13 = A）**（W1 到期复算：Cpp_Hub **101** / 本仓 **240** commits；分子 **0**；严格分母 **0**；内容口径强 **1** `a003d98` + 弱 **≥5** ⇒ 旧条件③ **仍判 (b) 不可判** + **正式替换为 §B7 双触发**（延迟替换，逾期 18 天已登记）；正 0 / 负 ≥1 ⇒ 重审 ⇒ **补回流立项 P-173**；附录 A 增 W1 扫描记录；P-163 预注册 S1/S2/S9 = N/A、S10 出具） |
| [ADR-0007](./adr/ADR-0007-unified-document-contract.md) | 2026-08-17 | 统一文档契约五决策：M7_EVIDENCE_LOG 唯一活载体 / G1-G4→DC1-DC4（K8s+SE+ICSE 实证佐证）/ 命名空间登记补全 / design 入 type 词表 / 状态词英文 token | 附录 A 命名空间权威登记 + 附录 B P0 消歧；PLAN v1.5 联动待 P-003 |
| [ADR-0008](./adr/ADR-0008-spec-process-review-gate-and-bidirectional-check.md) | 2026-08-17 | Step 2 Review 升格门禁（R4 语义 (a)-(d)，内部 E1 实证三例：pilot 拦截/M6 全绿表演/计数错漏网）+ Step 8 双向引用/断言延续 | SPEC_PROCESS v1.4 门禁块 + Step 8 +2 项 |
| [ADR-0009](./adr/ADR-0009-discoveries-log-mechanism.md) | 2026-08-17 | Discoveries 三态索引（open/resolved/toolized）+ Step 2/10 双集成点——学习回路"事故→规则"载体；DIS-008 首登（同文件并行 Edit 静默回滚）；2026-08-19 失效条件首次重审 = 机制保留（零新增系登记纪律设计结果） | docs/discoveries/README.md + SPEC_PROCESS 集成点 ×2 |
| [ADR-0010](./adr/ADR-0010-lazy-loading-architecture-gate.md) | 2026-09-08 | 懒加载架构原则——Layer-0/Layer-1 分层作为候选吸收的强制门禁（三问：放哪层/激活条件/未激活零副作用） | 新增门禁位点三处（吸收裁决表/候选池维护/tools 目录对账）；验收条件挂 P-020 首例走三问 |
| [ADR-0011](./adr/ADR-0011-step-gate-trigger-dependency-and-theatrical-decision.md) | 2026-09-09 | step-gate 未生效排查（P-021/022/023 三连批决策链缺失）——确认触发依赖 + 表演性决策软肋；**决策 = A+C 组合收口（accepted）**，B 排除暂缓 | A 落地 = pre-commit 第四 hook step-enforce（P-024）；C 落地 = verify-anchor（P-025）；2026-09-11 **v1.8 追记**（决策链缺失存量清偿：回溯补建 5 条 session，明示补建性质不追溯勾销失效条件命中） |

**ADR-0005 的范围声明**（重要）: 仅约束 spec 工作流的审查验收环节，**不改变**金融数学推理框架（sixlayer/六层架构/Lean4 验证策略）的任何设计；若 sixlayer L5 要复用须另立 ADR。

**ADR-0004 的 5 项决策要点**: (1) L1 对抗审查加异质性（异构基座）+ 单向权限（reviewer 永不改写实现）约束；(2) skip 审计升级 quarantine 四要素；(3) 反向追溯告警 P3→P1；(4) 新增派生需求登记（derived requirements，DO-178C §5.5.e 语义）；(5) 增量 mutation + equivalent mutant 排除。

### 3.8 [spec/templates/](./spec/templates/) —— 模板系统

4 份模板与 10 步流程的产出严格对应，每份内嵌对应 Step 的 Review 自查 checkbox：

| 模板 | 对应 Step | 关键章节 | 特点 |
|------|----------|---------|------|
| [RESEARCH_TEMPLATE](./spec/templates/RESEARCH_TEMPLATE.md) | 1-2 | 调研目标/方法（工具表）/发现（文献条目含验证状态✅⚠️）/综合分析（置信度★）/幻觉抑制审查/对设计的输入/参考文献 | 文献条目强制"验证状态"字段 |
| [DESIGN_TEMPLATE](./spec/templates/DESIGN_TEMPLATE.md) | 3-4 | 设计目标/依据（调研结论→设计决策追溯表）/架构/接口定义/替代方案（≥2 否决）/数据结构/错误处理/**不变式**/职责边界审查 | 不变式 = ADD 审计依据；显式职责边界（ADR-0002 语义） |
| [IMPLEMENTATION_TEMPLATE](./spec/templates/IMPLEMENTATION_TEMPLATE.md) | 5-6 | 技术栈版本表/依赖版本验证表/文件结构/模块实施/兼容性（含 stdlib）/错误处理实施/不变式实施/测试策略/实施步骤 | 每接口标注"签名一致性: 与 DESIGN §4.x 一致✅"；低效操作排除表 |
| [CHECKLIST_TEMPLATE](./spec/templates/CHECKLIST_TEMPLATE.md) | 7-8, 10 | 文档一致性验收（四文档两两对齐表+术语一致性表）/功能/接口/不变式/错误处理/性能/兼容性验收/**ADD 审计（Phase 0 质量门打分 + 发现分级 + Iron Law 四类盲区检查）**/验收统计与决定/签字 | 验收统计须逐项核对（规则 2）；§8.1 Spec 质量门五维打分（可测试约束/模块映射/接口契约/修正项/跨模块契约，档位 A/B/C） |

---

## 4. 关键"类与函数"说明（接口契约层）

> 本仓库自 P-007 起含**最小工具层**：`scripts/dc_validator.py`（DC 契约校验器，仓库内，见 §4.4）。断言审计器 `assertion_audit.py` 仍**有意不进本仓库**（本地 scripts/ 惯例），但其接口契约在 `ASSERTION_EVIDENCE_FRAMEWORK.md` 中完整公开，此处汇总。

### 4.1 外部关联工具: `scripts/assertion_audit.py`（B 类断言审计器）

**状态**: 本地工具，不在本仓库；内置 CI5/NP/计数/STEP_GAP 四个离线自检示例，commit c0d1d09 时 `demo` 4/4 通过。auditor 可插拔（manual / OpenAI 兼容端点，支持 LM Studio 三机）。

**CLI 接口**:

```bash
# 离线自检（4 个内置示例：CI5 证伪 / NP 存活 / 计数证伪 / STEP_GAP 检出）
python scripts/assertion_audit.py demo

# 审计闭环：从调研报告的 ```assertions 机读块提取并审计 B 类断言
python scripts/assertion_audit.py audit --input <报告.md> \
    --auditor openai --base-url <LM Studio端点> --report <审计输出.md>
```

**核心函数**（§4.3 脚本骨架，三阶段流水线）:

```python
def audit_class_b(assertion, source_evidence, auditor_agent):
    """
    assertion:       {conclusion, op_type, claimed_chain}
    source_evidence: 各依赖源的 A 级证据（已核验为真）
    auditor_agent:   独立 agent（未见过原报告的推理文本 —— 双盲硬条件）

    Phase 1: probe = PROBE_REGISTRY[assertion.op_type]   # 机械探针，零 LLM
             命中 → Verdict(False, "mechanically-falsified", evidence)
    Phase 2: 双盲重推导 → 结论不一致=CONFLICT / 步数差=STEP_GAP / 一致=PASS
    Phase 3: 仲裁（仅 CONFLICT/STEP_GAP 触发，只裁决分歧步）
    """
```

**`PROBE_REGISTRY` 算子-探针对照**（6 个 op，5 个有探针）:

| op 类型 | 断言形态 | 探针 | probe.params |
|---------|---------|------|--------------|
| equivalence | "X 与 Y 相同/不同" | 赋值/调用语句 grep（`falsify_on_hit`） | falsifier_pattern + direction |
| existence | "没有库实现 Z" | 候选库枚举 + 符号零命中 | symbols + candidates + claim |
| counting | "共 N 套" | 枚举全集再数（非记忆计数） | definition_pattern + expected_count |
| transitivity | "A 基于 B" | import/调用链 BFS | entry + target |
| cross_library | "库1 与库2 公式相同" | 同输入两端数值 diff | cmd_a + cmd_b + keys + tol |
| causal | "因 X 所以 Y" | **无机械探针**，probe 置 null | — |

**审计状态词表**（固定，不得自造；框架 v1.3 起 STEP_GAP 分型两态）: `FALSIFIED`（机械证伪）/ `SURVIVED`（存活）/ `CONFLICT`（双盲结论相反）/ `STEP_GAP_CLOSED`（疑跳步已被一手证据机械闭合）/ `STEP_GAP_OPEN`（疑跳步待仲裁）/ `UNCERTAIN` / `PENDING`（待人工）/ `NO_PROBE`

### 4.2 机读接口: 报告内嵌 ```assertions 登记块

调研报告（按框架 §7 模板生成）的**附录 B** 必须含机器可读断言登记块，字段与 `assertion_audit.py` 严格一致 —— 使"报告成为审计工具的直接输入"（报告即审计输入闭环）:

```json
[
  {
    "id": "B1",
    "conclusion": "<结论陈述一句>",
    "op": "equivalence|existence|counting|transitivity|cross_library|causal",
    "claimed_chain": [
      {"step": 1, "text": "<步骤>", "source": "<依赖源label|null>"}
    ],
    "sources": [
      {"label": "<源名>", "path": "<本地路径|null>", "url": "<URL|null>", "quote": "<引文|null>"}
    ],
    "probe": {"type": "<与op对应>", "files": ["<文件/目录>"], "params": {}}
  }
]
```

**正文标注规则**（R1-R6）: 每条断言行内标 【A】/【B#ID】/【C】；【A】紧跟 "(源: URL; 引文: ≤3行)"；【B#ID】正文只写结论、证据只在附录 B；阻断性断言双源；假设区 [H#] 与正文严格分离；FALSIFIED 断言必须改写并记修订。

### 4.3 调研工具链（Step 1 依赖的 MCP 服务）

| 工具 | 用途 |
|------|------|
| mcp_paper-search | 学术论文搜索（arXiv/PubMed/Semantic Scholar 等 10+ 库） |
| mcp_english-search | 网络/PDF/新闻/学术搜索 |
| mcp_research-tools | arXiv/Semantic Scholar 检索、文献下载、LaTeX 编译、研究图谱 |
| mcp_scholar-mirror | 镜像检索、按年检索、DOI 取文（NP2 裁决的关键路径） |
| WebSearch / WebFetch | 通用搜索与页面抓取（引用验证主力） |
| SearchCodebase | 现有代码库语义搜索 |

### 4.4 仓库内工具: `scripts/dc_validator.py`（DC 契约校验器，P-007）

**职责**: 把 DC1-DC5 文档契约 + R7 计数规则从"事后审计发现"（P2-1/P2-3 均由此暴露）前移为"提交瞬间拦截"。契约的机器可读定义——权威源 = PLAN v1.9 §1 DC1-DC5（DC5 = P-106）+ ADR-0007 D4/D5 + 框架 v1.4 R7；六条不变式（只读/确定性/零新规则/单一真值源/异构于生成端/版本引用全仓对账 I-6，DESIGN §8）。零第三方依赖（stdlib 手写 front-matter 解析），推荐 `python -S -E` 运行。退出码：0 通过 / 1 违规 / 2 工具自身错误。

| 检查模块 | 内容 |
|---------|------|
| front-matter（M1） | 可解析（首行式/标题后式两形态）；装饰性 `---` 分隔线不误判（开围栏后首个非空行须为 `key: value` 形态——dry-run 实测误报修复，selftest F10 回归） |
| 七字段 + 词表（M2/M3） | DC1 字段齐全；DC2 type 六类 / status 二档（词表常量逐字符复制自 DESIGN §6.3，I-4 单一真值源） |
| 命名空间（M4） | DC4 id 全仓唯一 |
| 断链（M4） | DC3 档 1 相对链接可解析（档 2-4 外部/源项目标注豁免） |
| 计数（M5） | §0 统计表计数 = `grep -c` 机械重数（R7——拦截形态 II 手填计数，M7 样本⑨⑩ 的拦截通道） |
| 版本引用（DC5 · P-106） | 六类头部声明行（基于实施/基于设计/基于调研/设计来源/设计依据/被验收物）内的版本 = 目标 front-matter `version`；两种写法；**全仓扫描**（I-6）；P2 |

**CLI**:

```bash
python -S -E scripts/dc_validator.py                     # 全仓全检查（默认 --check-all）
python -S -E scripts/dc_validator.py file1.md file2.md   # 指定文件（pre-commit staged 语义）
python -S -E scripts/dc_validator.py --check-counting    # 单项组合（--check-frontmatter/--check-namespace/--check-links/--check-version-ref）
python -S -E scripts/dc_validator.py --selftest          # 内嵌自测（63 fixture）
pre-commit run dc-validator --all-files                  # hook 通道（.pre-commit-config.yaml，repo: local）
```

**selftest 计数惯例**: 计数由 expect 调用自增，不手填——v1.0 曾硬编码"12/12"实调 13 个 expect（DR-6，DESIGN §10.2 风险 1 预注册命中，M7 样本⑨），修复即 R7 原则应用于工具自身。

### 4.5 仓库内工具: `scripts/m7_stats.py`（M7 统计校验器，P-011）

**职责**: 把 M7 证据账本的聚合统计从手工登记变为 **hits 机读块声明 + 机械重数校验**，并把校验前移到提交瞬间（R7 同构——dc_validator 管 §0 统计表，本工具管 M7 账本；两者退出码 0/1/2 语义逐字一致）。权威源 = [M7_HITS_DESIGN](spec/m7-hits-block/M7_HITS_DESIGN.md) §4；六条不变式（默认只读 + 写守卫 / 确定性 / 零新规则 / 单一真值源（表头名序校验防列重排）/ 异构于生成端 / 声明 = 重数）。零第三方依赖。

| 校验面（check_id） | 内容 |
|---------|------|
| 样本表（m7-sample） | 编号 1..N 连续 / 列数 7 / 日期合法（P2）/ 形态II复发前导整数 / 发现列 P 标记和 ≤ 前导总数；非标准发现单元格（样本③ 形态）P3 非阻断计入 cells_nonstandard |
| 分桶表（m7-bucket） | 行算术（小计 = 行和）/ 列算术（合计 = 列和）/ 单元格域 {整数, —} |
| 跨表（m7-xtable） | 分桶合计 = pre_ledger 基线 + 样本"形态II复发"列和（手工登记"加样本忘加分桶"主失效模式的拦截项） |
| hits 块（m7-hits） | 块唯一 + JSON 可解析 + 逐字段声明 = 重数 |

**CLI**（登记工作流：手工追加样本行 → `--write` 重生成 → commit 时 hook 复验）:

```bash
python scripts/m7_stats.py                              # 校验 M7 账本（默认）
python scripts/m7_stats.py --write                      # 校验先行，重数值重写 §5 hits 块（写守卫：失衡账本拒写）
python scripts/m7_stats.py --write --seed-pre-ledger 6  # hits 块缺失时 bootstrap（基线人工声明）
python scripts/m7_stats.py --selftest                   # 内嵌自测（56 断言）
pre-commit run m7-stats --all-files                     # hook 通道（files 收窄至 M7 路径）
```

**hits 机读块字段**（M7 §5，无时间态字段——确定性）: samples / form2_by_field（version/section/constant/line/count/quote/mapping）/ form2_total / form2_pre_ledger（声明量，先于账本的 Phase 7C 基线 6）/ form2_from_samples / findings（p1/p2/p3/unlabeled/cells_nonstandard——历史非整齐形态如实容纳，禁止回改）。

### 4.6 仓库内工具: `scripts/repo_stats.py`（视图层枚举校验器，P-014）

**职责**: 把聚合视图文档（CODE_WIKI / discoveries 索引 / README 双语 / evidence.svg）的手写枚举计数从"无失效检测的缓存副本"（[DIS-010](docs/discoveries/README.md)）变为 **stats 机读块声明 + 模式扫描对账**。权威源 = [REPO_STATS_DESIGN](spec/repo-stats/REPO_STATS_DESIGN.md) §4 + CODE_WIKI §10 stats 块（模式库/载体分类/声明/基准的数据唯一登记处，I-4 数据驱动——代码零模式常量）；七条不变式；与 m7_stats 的本质差异 = **对账器非再生成器**（无 --write，prose 位点永不代改，只报偏差）。零第三方依赖。

| 校验面（check_id） | 内容 |
|---------|------|
| stats 块（rs-stats） | 块唯一 + JSON schema + 模式可编译 + truth 绑定域 + 载体存在性 |
| 真值枚举（rs-truth） | 七通道真值（FS/hits/DIS/派生）+ doc_registry front-matter 版本 |
| 声明对账（rs-decl） | declared 逐键 = 机械重数（P1） |
| 模式扫描（rs-pattern） | living 载体命中值 = 真值（P2）/ facade 命中值 = 快照基准（P3 非阻断） |
| 清单比对（rs-list） | §2.1 树 spec/ 子目录双向 + §9 索引行双向 + doc_registry 载体行版本（链接形态定位） |

**CLI**（对账制工作流：真值源前进 → 人工同步 prose 与 stats 声明 → verify 全绿 → commit）:

```bash
python scripts/repo_stats.py              # verify 全量对账（本地直跑）
python scripts/repo_stats.py --selftest   # 内嵌自测（20 fixture + F7 双变体 + I-1 只读断言，不触工作树）
pre-commit run repo-stats --all-files     # hook 通道（作用域 = 视图载体集 ∪ 真值源集，DESIGN §3.4）
```

### 4.7 仓库内工具: `scripts/pf_m7_eval.py`（promptfoo 评测运行器，P-010）

**职责**: 把「同一报告 × 同基座/异基座审查」从手动切基座升级为 **声明式对比评测**——`promptfooconfig.yaml` 定义双 provider 臂（base-model/cross-model）+ 测试矩阵，本工具封装运行/解析/登记三环节。与三校验器分工不同：**非 pre-commit hook**（评测由端点就绪触发，非提交瞬间拦截）。权威源 = [PROMPTFOO_M7_EVAL_DESIGN](spec/promptfoo-m7-eval/PROMPTFOO_M7_EVAL_DESIGN.md)；Python 侧零第三方依赖（promptfoo CLI 以子进程调用，不进 Python 依赖树）。方案 Z 哲学：**端点不可达即阻断（exit 1 不调 promptfoo），绝不假造评测数据**（I-6）。

| 环节 | 内容 |
|------|------|
| run | env 三件套重定向（沙箱 SQLite 绕过，RESEARCH A4）+ 双臂 TCP 预检门控 + provider 变量注入（${endpoint}/${model}/${endpoint2}/${model2}，不硬编码 IP）→ 调 promptfoo eval 子进程 |
| record | results.json 机械解析（provider.label / success / gradingResult.pass / latencyMs / cost 直取 JSON，不经 LLM 转述，I-4）→ M7 §1 样本行草案（发现列 P 分级留人工归并，防假精确） |
| selftest | 13 断言 / 6 fixture（F1-F6：解析/门控/兜底/异常路径，不依赖外部端点） |

**CLI**（首轮评测由端点就绪触发——三机 LM Studio 端点 2026-08-23 实测均不可达，方案 Z 门控如实阻断）:

```bash
python scripts/pf_m7_eval.py run --config spec/promptfoo-m7-eval/promptfooconfig.yaml \
    --endpoint http://<A机>:1234 --model <基座> --endpoint2 http://<B机>:1234 --model2 <异基座>
python scripts/pf_m7_eval.py record --results results.json   # 机械解析 + M7 样本行草案
python scripts/pf_m7_eval.py selftest                        # 内嵌自测（13 断言）
```

**错误处理**（DESIGN §7 全四行）: 端点不可达 → P1 提示 + exit 1（不调 promptfoo）；promptfoo 未安装 → FileNotFoundError 兜底 + 安装提示 + exit 1；未知异常 → 顶层 try/except + exit 2；退出码语义与三校验器逐字一致（0/1/2）。

---

## 5. 依赖关系

### 5.1 文档间内部依赖

```mermaid
flowchart LR
    SP[SPEC_PROCESS.md v1.7.0]
    A4[ADR-0004]
    A5[ADR-0005]
    AE[ASSERTION_EVIDENCE_FRAMEWORK]
    D7[Discovery 007]
    T[4×Templates]
    AUD[(assertion_audit.py<br/>仓库外)]
    META[(META_AUDIT_*.md<br/>仓库外·悬空)]
    A4 -->|决策依据| SP
    A5 -->|决策依据| SP
    SP -->|Step 2 强化引用| AE
    AE -->|发现记录| D7
    D7 -->|实例化| AE
    SP -->|产出形态| T
    AE <-.->|接口契约| AUD
    A4 & A5 -.->|相对路径引用| META
```

关键依赖语义:
- **ADR → SPEC_PROCESS**: ADR 记录决策，SPEC_PROCESS 是其固化落点（v1.2 ← ADR-0004；v1.3 ← ADR-0005）
- **v1.2.1 自包含化**: SPEC_PROCESS 正文已内联 ADR-0001~0003 的教训（归因扭曲案例、职责边界语义）与 M6/M2 案例 —— 仓库中**不存在** ADR-0001~0003 文件，但不影响 SPEC_PROCESS 独立使用
- **框架 ↔ 工具**: ASSERTION_EVIDENCE_FRAMEWORK 公开 assertion_audit.py 的接口契约，工具本体在本地 scripts/（不进库）

### 5.2 悬空引用（迁移时注意，P-003 DC3 标注后账目）

| 引用位置 | 指向 | 状态（DC3 四档归类） |
|---------|------|------|
| ADR-0004/0005 元数据"相关文档" | `META_AUDIT_EXTERNAL_BENCHMARK.md`、`META_AUDIT_IMPROVEMENT_REPORT.md` | `[外部·未随迁]`——f:\ 根 + Cpp_Hub + Crucix 三处零命中实证（DC3 第 3 档） |
| ADR-0004 | `ADR-0003-pure-technical-lean4-solution.md` | `[外部·未随迁]`——同上三处零命中实证（断档显式登记于 ADR-0007 附录 A，不补写） |
| Discovery 007 | `PHASE7C_RESEARCH.md` | `[源项目·Cpp_Hub/docs/research/PHASE7C_RESEARCH.md]`——探针实证可解析（DC3 第 2 档） |
| Discovery 007 / 框架 | `scripts/assertion_audit.py` | `[本地工具·仓库外]`——本地 scripts/ 惯例，不进库（DC3 第 4 档） |

### 5.3 外部文献依赖（规则的证据基础）

| 依据 | 来源 | 支撑的规则 |
|------|------|-----------|
| MAD 同质辩论 36 场景胜率<20%、3-5x token；异质性是增益主源 | arXiv:2502.08788（ICLR 2025）+ arXiv:2311.17371（ICML 2024） | 规则 5 异质性约束 |
| 辩论使模型 33% 更可能强化偏见；answer corruption | When Debate Fails（2025，⚠️二手转述） | 规则 5 单向权限 |
| LLM 自我纠错盲区率 64.5%；fresh context 有效 | arXiv:2507.02778 | 规则 4/5 |
| 同上下文"再想一遍"纠错率 <2% | arXiv:2510.08308 | 规则 4 |
| 双向追溯 / 派生需求单独标识验证 / 独立验证分级 | DO-178C §5.5.e、§6.3（适航标准） | Step 8 派生需求、取证矩阵双向映射 |
| 增量 mutation / mutant 选择 | Google, IEEE TSE 2022 | ADR-0004 决策 5 |
| quarantine 四要素（owner/deadline/re-qualify/降权运行） | deflaky.com + pie.inc 行业实践 | 规则 3 |
| LLM-as-judge 自我偏好；RAG 引文核验≠结论可推出 | Zheng et al. 2023（MT-Bench）；Gao et al. 2023（RARR） | 断言框架 §2 缺口论证 |

### 5.4 运行环境依赖

| 依赖 | 用途 | 必需性 |
|------|------|--------|
| Markdown 渲染环境（支持 mermaid 的查看器） | 阅读流程图 | 建议 |
| MCP 工具集（§4.3） | Step 1 调研、NP2 类 DOI 取文 | Step 1 必需 |
| `scripts/assertion_audit.py` | B 类断言审计闭环、demo 自检 | 仅调研审计时需要（须从源项目获取） |
| `scripts/dc_validator.py`（Python 3.12 实测，零依赖） | DC 契约提交瞬间拦截（`python -S -E` 直跑或 pre-commit hook） | 建议（pre-commit 4.6.2 + `pre-commit install` 后自动） |
| LM Studio 端点（OpenAI 兼容） | assertion_audit 的 auditor 后端 | 可选（有 manual 模式） |
| pytest / git | Step 9-10 的 E1 级证据生成 | 目标项目侧 |

---

## 6. 项目运行与使用方式

> 本仓库"运行" = 按流程执行工作流。三种典型用法：

### 6.1 启动新 feature（标准路径）

1. 在目标项目的 `spec/` 下创建 `<feature>/` 目录
2. 从本仓库 `spec/templates/` 复制 4 个模板到该目录（RESEARCH / DESIGN / IMPLEMENTATION / CHECKLIST）
3. 从 Step 1 开始执行 10 步流程（§3.1 表格），每步完成打勾对应的 Review（遵守规则 1 时序独立：**完稿后的独立 pass 才能勾选**）
4. 每步完成后更新目标项目 `docs/PROGRESS.md`
5. 产生架构决策时按 ADR 模板（`spec/templates/ADR_TEMPLATE.md`）记 ADR 到 `adr/`
6. 完成后记开发日志到 `docs/dev-log/`（`DEV-LOG-XXX-<feature>-<action>.md`：做了什么/决策依据/遇到的问题/下一步）

> **路径约定差异**: ~~SPEC_PROCESS 约定 `docs/spec/<feature>/`，模板物理位于 `spec/templates/`~~ **已统一（P-003 S2，2026-08-18）**：feature 目录约定 = `spec/<feature>/`（SPEC_PROCESS v1.4 与本仓库物理结构一致，`docs/spec/` 全仓 grep 零命中）。

### 6.2 调研审计闭环（断言框架路径）

1. 调研 agent 按 `ASSERTION_EVIDENCE_FRAMEWORK.md` §3 的 prompt 约束模板执行（每断言标 A/B/C 级 + 规定形式证据）
2. 报告按 §7 模板骨架生成：断言统计表（§0）→ 正文（R1-R6 标注规则）→ 附录 B ```assertions 机读块 → 附录 C 假设区
3. 运行 `python scripts/assertion_audit.py audit --input <报告.md> --auditor openai --base-url <端点> --report <输出.md>`
4. 审计结论以 "## 审计结论 (日期)" 章节追加回报告末尾，逐断言回填状态词表（FALSIFIED/SURVIVED/CONFLICT/STEP_GAP/...）
5. FALSIFIED → 正文改写并记修订；STEP_GAP/CONFLICT → 进仲裁；`[单源-待二核]` → 补第二源或降级假设区；假设区条目在进 spec 前须转为 A/B 或清除

### 6.3 迁移到其他项目

v1.2.1 起 SPEC_PROCESS 自包含，整仓复制即可使用：
- 正文中的 M6/M2 等历史案例为源项目实测教训，**迁移时可替换为新项目自身案例，规则本身不变**
- 悬空引用（§5.2）不阻塞使用：SPEC_PROCESS 不依赖那些文件的内容
- 建议为目标项目的历史决策补立 ADR（本仓库的 adr/ 可作为格式范本）

### 6.4 已知注意事项

- **两处 P0/P1-P3 分级语义**：~~ADD 问题严重性分级（CHECKLIST 模板另有 P0 级）~~ **分级差异已消解（P-003 T8a，2026-08-18）**——问题严重性全仓统一 P1/P2/P3；现存唯一 P0 语义 = 取证矩阵的"P0 审计项"（不变式/隔离边界/安全相关的高风险审计项，须全量 + E1/E2 证据），完整消歧见 ADR-0007 附录 B
- **规则 1 的执行纪律**：同一次生成的 review 章节必须标 `[自查·并发]`，事后独立 pass 复核后才能升级 `[已复核]` —— 这是 M6 教训的直接防线
- **审计者永不自动修复**：任何 review/audit 输出只标记问题，修复由实现者执行后交复审
- **官方文档不是真值**：关键断言需双源（statsmodels/arch 官方文档均写错过 ZA 1992 刊名）
- **提交契约拦截（P-007 起；P-011 加 m7-stats；P-014 加 repo-stats；P-024 加 step-enforce；P-041 加 board-gen → **P-043 更名 console-gen**）**：`.pre-commit-config.yaml` 装 repo-local 六 hook——dc-validator（`files: \.md$`：front-matter/词表/命名空间/断链/计数）+ m7-stats（`files: ^docs/M7_EVIDENCE_LOG\.md$`：hits 块声明 = 重数 + 表算术 + 跨表对账）+ repo-stats（作用域 = 视图载体集 ∪ 真值源集：stats 块声明 = 机械重数 + 模式扫描 + 清单比对）+ step-enforce（`files: ^spec/<feature>/(RESEARCH|DESIGN|IMPLEMENTATION|CHECKLIST*).md$`：应走管线批次 commit 须有决策流，ADR-0011 出路 A）+ console-gen（`files:` = `docs/PROGRESS.md` / `tools/spec_runner/sessions/*.jsonl` / spec 四文档：生成 `docs/CONSOLE.md` 并 `git add` → **提交即刷新**，P-043；前身 = P-041 board-gen）+ blackbox-tests（`files: ^(tests/.*\.py|scripts/(step_enforce|spec_map)\.py)$`：外置黑盒回归 15 用例，P-111）——违规在提交瞬间被机械拦截；绕过 hook 的直接提交前须手动跑 `python -S -E scripts/dc_validator.py` + `python scripts/m7_stats.py` + `python scripts/repo_stats.py` + `python scripts/console_gen.py` + `python -m unittest discover -s tests`（b541705 教训：绕过 hook 的提交会积累到下一次全量校验才爆）

---

## 7. 历史教训案例库（规则的实证来源）

| 案例 | 失效模式 | 沉淀为 |
|------|---------|--------|
| M1 | 自查确认偏差（有外部证据却不修正 = 重演 M1） | ADR-0004 否决"维持原建议"的理由 |
| M2 §10.1 | 从 pytest 总数推算分项，4 项零测试虚报 7/7 通过 | 规则 2 统计溯源 |
| M6 并发自查 | review checkbox 与正文同次 Write 打勾 | 规则 1 时序独立 |
| M6 `Decimal.ulp` | "版本已验证"声明失实（3.12+ API 跑在 3.11，22 测试失败） | Step 6 stdlib API 下限检查 |
| ADR-0001 案例 | 论证驱动归因扭曲（2008 CDO 多因案例被裁剪为单因） | Step 4 Review 检查项 |
| ADR-0002 决策 | 职责边界混淆（职责外 vs 能力边界） | Step 4 Review + DESIGN 模板 §2.3 |
| Phase 7C（126 条→8 错，7A+1B） | 幻觉清单自身含幻觉；类型 III"把正确标成幻觉"不可被链接拦截 | 断言分级框架 + assertion_audit.py |
| 形态 II 计数复发（M7 样本①-㉙，69 处；样本⑭⑮㉔㉘ 非形态 II——格式/撞名类） | 防幻觉产物自身计数虚报（LANGGRAPH A=14→11；dc_validator selftest 12/12→13/13；ADR0006 A=7→8；治理收束轮 feature 目录 5→6 + 样本数混轴 16→11——收束轮自身产出含错，规律② 至今最强实例） | R7 机械计数规则 + M7 账本分桶 + pre-commit M5 模块（提交瞬间拦截，覆盖 §0 统计表）+ **m7_stats hits 块（P-011：账本自身统计也进机械对账——登记计数错误的账本不再裸奔）** + **repo_stats 视图层对账（P-014：视图载体声明=重数——㉒ 首证边界外计数词仍需 review 臂兜底）** + 全仓 grep 机械枚举对账（兜底层，拦截 prose 计数） |
| NP2 τ_T(k) | λ̂−λ̃ 差形式全源零命中（无据断言）；裁决经 scholar-mirror → Semantic Scholar 绿色副本 → pypdf 提取 eq.(12) 四源冻结 β̂₀² | A 类强制证据规则、双源规则 |
| EuropePMC 回退 | DOI 查询返回无关 PLOS One 论文（链接有效内容错配） | 证据身份验证规则 |

**待验证项**（M7 试点移交）: 异构 reviewer 检出率增益、quarantine 四要素执行摩擦、派生需求登记文书成本、证据绑定版 vs 普通版审计报告的可抽查率/检出率差、零发现降级重扫触发频率。

---

## 8. 术语表

| 术语 | 定义 |
|------|------|
| **Spec 流程** | 10 步 5 阶段的文档驱动开发流程（调研→设计→实施→验收→实现） |
| **ADD** | Audit-Driven Development，审查驱动开发；Iron Law：测试通过 ≠ 设计落地 |
| **ADR** | Architecture Decision Record，架构决策记录 |
| **MCP** | Model Context Protocol，LLM 外接工具协议（paper-search 等调研服务） |
| **RTM** | Requirements Traceability Matrix（DO-178C），需求追溯矩阵；双向 = 每需求有测试 ∧ 每测试有需求依据 |
| **派生需求 (derived requirement)** | 非 upstream 推导、实施中自行产生的需求；无上游追溯链，须单独标识与验收（DO-178C §5.5.e） |
| **隔离四要素 (quarantine)** | Owner / Deadline(30天) / 降权运行 / Re-qualification |
| **异构基座** | reviewer 与 implementer 使用不同模型家族（Heter-MAD 增益主源） |
| **单向权限** | reviewer 输出只标记、永不直接改写实现（防 answer corruption） |
| **answer corruption** | 自信但错误的批评带偏/覆盖本来正确的实现 |
| **取证矩阵** | Step 10 审计报告标准节：取证手段 × 覆盖项 × 结果 |
| **E1-E5** | 证据按可重放性五级：可重放命令/运行时脚本/静态行号(绑 commit hash)/盲区扫描/推测(禁入结论) |
| **诚实结果列** | 约束过程不约束结论倾向；"发现 N 项"合法，零发现触发降级重扫 |
| **降级重扫** | 零发现时换更高等级证据或换角度重扫一次，仍零发现方可记合规 |
| **断言 A/B/C 分级** | 事实类(单点可验证)/推断类(综合多源)/判断类(决策权衡) |
| **不对称配置** | 生成端强制证据，审计端不信任引文（引文核验只证明"看过该页"） |
| **双盲重推导** | auditor 只见 {命题, 源证据}，独立推理后与原链比对（防锚定） |
| **STEP_GAP / STEP_GAP_CLOSED / STEP_GAP_OPEN** | 双盲结论一致但重推导步数更多 → 原链跳步藏身处（不是通过）；v1.3 起判定必落两态——CLOSED（差额步已被一手证据机械闭合，免仲裁）/ OPEN（未闭合，进仲裁）；历史报告旧词读作 OPEN |
| **机械反证探针** | 按推理算子生成的脚本化证伪手段（grep/枚举/调用图/数值 diff），零 LLM |
| **Goodhart 防御** | 约束证据形态而非结论倾向，防规则退化为"每行必须✅"的新形式主义 |
| **P0 审计项** | 不变式/隔离边界/安全相关的审计项（须全量执行 + E1/E2 证据）；≠ 问题严重性 P0-P3 |
| **`[自查·并发]` / `[已复核]`** | review 章节的时序标记（规则 1） |
| **`[单源-待二核]`** | 阻断性断言仅单一来源时的标注，须补第二源 |
| **假设区 [H#]** | 无证据断言的隔离区，禁止进入正文结论 |

---

## 9. 文档索引

| 文件 | 一句话定位 |
|------|-----------|
| [SPEC_PROCESS.md](./SPEC_PROCESS.md) | 流程宪法：10 步流程 + 6 条 Review 规则 + 门禁 + ADD + 取证矩阵（v1.8.2，自包含）+ **自包含口径与迁移最小集**（P-112 新增）+ **批次档位与裁剪理由**（P-113 新增：T1 完整管线 / T3 轻批两档 + Layer 路径判档 + 强制升级条款 + 裁剪理由记录；T2 小流程保留先例）+ **迭代收敛与未决项登记**（P-058 新增）+ **Step 工具与提示词契约**（P-108 新增：最小工具集 ≤2 / 硬约束只收可核验形态 / 降级链 / 来源三层 / 引用核验四步 / taste 可审查化 / TDD 双要素 / 学术八条）+ **契约取证字段形态**（P-163 新增：F1 来源日期 / F2 来源版本 / F3 降级链三段式 / F4 引用验证表〔外部引用 ≥3 条必须建表〕/ F5 先失败记录〔红→绿两读数〕；缺项唯一合法状态 = 「未验证」；零门禁）+ **状态载体体积与归档触发**（P-176 新增：体积阈值常量〔单文件 250 KB / 单行 8,000 字符〕+ 四项实施硬约束 + 归档纪律；阈值已由 P-182 `rs-size` 机械化）+ **四项文本订正**（P-177：判档 sessions 例外 / 行数节长命令 / 生效时点基线豁免 / 阈值降级经验常量〔待校准〕）+ **RULE-5 弱判据**（P-186：T1 批须 M7 输入面隔离样本，`step_enforce` 阻断）+ **外部复用五节**（P-187：DC6 结构校验 + Step 6 七条）+ **A-E1 本机可复算变体**（P-190：E1 行 三要素，ADR-0012） |
| [adr/ADR-0004](./adr/ADR-0004-adopt-external-benchmark-heterogeneity-quarantine.md) | 采纳外部对标：异质性约束 + 隔离四要素 + RTM 反向追溯 + 派生需求（→ v1.2） |
| [adr/ADR-0005](./adr/ADR-0005-audit-evidence-binding-spec-workflow.md) | 审计证据绑定：取证矩阵五规则（→ v1.3） |
| [adr/ADR-0006](./adr/ADR-0006-assertion-framework-dual-copy-authority.md) | 双份权威源决策 + 回流通道（2026-08-17 首次批量使用）+ **v1.1 草案**（失效条件重审 #1 / 决策 5 判定权拆分 / 决策 6 机械漂移检查 J-1~J-4）+ **R-3 处置（2026-09-26，P-048）**（`.arc` 快照 **2/8 漂移** → 全量重建清债 **8/8 追平 + ID 逐字不变** + **J-3 泛化**为「任意副本」+ `arc_drift_check.py` 可复算核查；守 P-035 **D6** 不接门禁）+ **v1.1 定稿（2026-09-26，P-049）**（决策 5/6 **proposed → accepted** + 新增 **§B2 重审 #2**：R-2 消解 / R-1 精化 + 落地 `spec/downstream-compliance/` 与 `scripts/downstream_compliance.py`） + **v1.2（2026-09-29，P-056 §B3 重审 #3）**（三项失效条件均**不构成改判**：①用户裁决方案 A 未命中 / ②形式解除（R-1 存续未扩大、R-2 维持消解）/ ③**未满窗不判负**（观测窗 43/90 天）；独有读数 = Cpp_Hub `docs/COMPLIANCE_TABLE.md` **未落盘**（决策 5 落地形态未闭环）；条件③ 裁定维持 **2026-11-15**；`date` 陈旧项订正；独立 pass（异基座）检出 J-4 窗口计数高估 1 已订正） + **v1.3（2026-10-01，P-063 到期重审议题登记）**（**记录型追加、不改判**；新识别条件③ **缺分母**——只数分子、无法区分「通道失效」与「上游无输入」，本次实测 **分母 0 / 分子 0** ⇒ 读数不具判别力 + **分母不可机械补**（"去项目化通用方法论"无定形）+ 到期**三态判定路径** + 命中后三条出路（重定义条件③ / 降级声明式权威 / 退回方案 A）；附带 = `docs/adr/README` §编号空间登记「ADR-001~019」补时点标注）；**v1.4（2026-10-22，P-117 重审 #4）**（提前复算 66/90 天；真实回流 0 / 54 commits；分母严格 0 / 内容 1〔`a003d98`〕；维持 accepted、终裁仍 2026-11-15；P3 指针哈希 `96edc5c` → `1782ada`） + **v1.5（2026-10-22，P-118 分母口径预注册）**（裁决 7 = **C 双口径**：严格程序口径为主判据〔可机械复算〕、内容口径仅敏感性〔`a003d98` 强 / 加 `7e630b4` 弱 ⇒ 1～2 均可辩护〕；到期规则预注册〔主 0 + 敏感 ≥1 **仍判 (b)**〕；重定义条件③ 隔离为 **2026-11-15 独立议题**） + **v1.6（2026-10-22，P-119 条件③ 重定义操作化预登记）**（裁决 8 = **C 双触发、到期生效**：正证据 / 负触发 / 皆无 ⇒ 不可判；判据精化 = 可复算枚举 + 可审计裁断；处置新增「**补回流**」首选；条件③ 原文本批不改） + **v1.7（2026-10-22，P-120 裁决 9 = C）**（补回流留到期后；J-4 枚举面改双仓〔机械 grep 仅候选〕+ 事件登记制 + 修复型回流不计入正证据 + 正负并存负优先 + 到期日先 §B6 ② 后裁 §B7〔替换非自动生效〕；P2 = 命令可复算 ≠ 事件可枚举） + **v1.8（2026-10-22，P-121 裁决 10 = A）**（附录 A 回流事件登记表：单元 = 事件/批；RF-001 = 2026-08-17 边界事件 boundary=true / counted=false；P2 = 事件「次」vs commit 计数错位） + **v1.9（2026-10-24，P-122 裁决 11 = A）**（固定 90 天窗口 W1-W5 + 网关启动日归属 + 附录 A 扫描执行卡：`--until` / 候选表 / 工具化触发；P2 = 窗口无右边界 + 事件归属未定义） + **v1.10（2026-10-24，P-123 裁决 12 = A）**（附录 B 到期日执行卡：复算 → §B6 ② → 裁 §B7 替换 → 双触发 → 落档；四处 live v1.7 指针改「执行日当前版本 → 下一版」；P2 = live 规则版本目标错位） + **v1.11（2026-12-03，P-156 裁决 13 = A）**（W1 到期复算：Cpp_Hub **101** / 本仓 **240** commits；分子 **0**；严格分母 **0**；内容口径强 **1** `a003d98` + 弱 **≥5** ⇒ 旧条件③ **仍判 (b) 不可判** + **正式替换为 §B7 双触发**（延迟替换，逾期 18 天已登记）；正 0 / 负 ≥1 ⇒ 重审 ⇒ **补回流立项 P-173**；附录 A 增 W1 扫描记录；P-163 预注册 S1/S2/S9 = N/A、S10 出具） |
| [adr/ADR-0007](./adr/ADR-0007-unified-document-contract.md) | 统一文档契约五决策 + 命名空间登记权威（附录 A/B） |
| [adr/ADR-0008](./adr/ADR-0008-spec-process-review-gate-and-bidirectional-check.md) | Step 2 门禁 + Step 8 双向链路（→ v1.4） |
| [adr/ADR-0009](./adr/ADR-0009-discoveries-log-mechanism.md) | Discoveries 发现日志机制（学习回路载体） |
| [adr/ADR-0010](./adr/ADR-0010-lazy-loading-architecture-gate.md) | 懒加载架构原则：候选吸收三问门禁（Layer-0/Layer-1 + 激活条件 + 零副作用） |
| [adr/ADR-0011](./adr/ADR-0011-step-gate-trigger-dependency-and-theatrical-decision.md) | step-gate 未生效排查：触发依赖 + 表演性决策软肋 + **决策 = A+C 组合（accepted）** |
| [adr/ADR-0012](./adr/ADR-0012-assertion-a-e1-local-replayable-variant.md) | A 类断言「本机可复算（A-E1）」变体——C-5 裁决请求（finance2kg 提出）：**Q1 是 / Q2 三要素为界 / Q3 是**（accepted，2026-12-24 P-190 受理；ADR-0006 RF-002） |
| [docs/007](./docs/007_hallucination_audit_asymmetric_evidence.md) | Discovery 007：幻觉清单自身含幻觉的发现记录（126→8 错误复盘） |
| [docs/ASSERTION_EVIDENCE_FRAMEWORK.md](./docs/ASSERTION_EVIDENCE_FRAMEWORK.md) | 断言分级证据框架 v1.5.0：A/B/C + 不对称配置 + B 类三阶段审计 + STEP_GAP 两态 + R7 计数机械枚举 + §1.1 A-E1 本机可复算变体（三要素，ADR-0012） |
| [docs/DECISION_RECORD_CONTRACT.md](./docs/DECISION_RECORD_CONTRACT.md) | 决策记录契约 v1.2（draft-candidate，FWK-DECISION-RECORD）：Semantica schema 吸收——八字段 + **§1.1 C-1 闭集三键** + **§1.2 C-2 锚点 support 四态** + 三载体映射（M7/ADR/PROGRESS）+ 关系类型 + I-1~I-5（severity 无损分流；方向 A 导入唯一映射权威；P-171 升版不扩 DC2 词表） |
| [docs/EXTERNAL_VALIDITY_PREREG.md](./docs/EXTERNAL_VALIDITY_PREREG.md) | 外部有效性预注册 v1.1（FWK-EXTERNAL-VALIDITY，P-114 裁决 4 = B 档；**v1.1 = P-136 采 framework-deep-review D.4 方案 E**：§4.1 M6-M10 五项辅助指标〔不参与判据不接门禁〕+ 干预协议 + §12 修订历史；三锁 = §5/§6 与 M1-M5 逐字不变；D.4 的 status 改 registered 建议未采纳——DC2 枚举约束）：多基线单案例设计（3 外仓错开 + 前后测）+ 10 项机械指标（M1-M5 判据 + M6-M10 辅助）+ 预注册判据冻结 + 效度威胁六项 + 数据落 M7；触发 = G-11b 点名（registered / unexecuted） |
| [docs/PMO_TASK_ASSIGNMENT_HANDBOOK.md](./docs/PMO_TASK_ASSIGNMENT_HANDBOOK.md) | 外部资料快照（P-164）：PMO 任务分派流程与研发角色手册 35 页转换稿（12 角色花名册 / 标准流程与 2 个固定关卡 / 派活七要素模板 / 档案四件 / 红线）+ **附录 A 转换批注**（四条可借鉴：派活文件范围与完成标准、阻塞/待确认升状态词、最少必需关卡=2、失败 2 次即停与授权留痕；四条不借：12 角色花名册 / `docs/pmo/` 档案 / 覆盖率门槛 / 飞书同步）；**非本仓权威**，冲突以源 PDF 为准 |
| [docs/M7_EVIDENCE_LOG.md](./docs/M7_EVIDENCE_LOG.md) | M7 证据账本：审查对比臂样本 1-57 + 形态 II 复发分桶（162 处/7 字段类型）+ §5 hits 机读块 + 命中率 baseline（唯一活载体，ADR-0007 D1） |
| [docs/discoveries/README.md](./docs/discoveries/README.md) | 发现三态索引：DIS-007（toolized）/ DIS-008（open）/ DIS-009（resolved）/ DIS-010（toolized）；维护纪律含首次重审记录（2026-08-19） |
| [docs/PROGRESS.md](./docs/PROGRESS.md) | 待办登记：P-001~P-190 在册 190 项（167 行已归档至 docs/PROGRESS-ARCHIVE-*.md；主表保留 P-157 + 最近 20 批；P-178 拆行；历史详情见 [索引详情](./docs/wiki-history/CODE_WIKI-index-details.md)） |
| [tests/test_hook_blackbox.py](./tests/test_hook_blackbox.py) | 外置黑盒回归（P-111：step_enforce 包装层 9 类 CLI 契约 + spec_map 3 类契约 + guard proof ×3；stdlib unittest，CI + 第 6 道 pre-commit hook blackbox-tests） |
| [docs/CONSOLE.md](./docs/CONSOLE.md) | 项目控制台（**纯派生视图**：双主键分层（feature 分组 / P 卡片）+ 三级行动队列 Needs Attention→Ready to Verify→Recommended + Mermaid 三视图（决策链 stateDiagram / 架构 flowchart）+ 派生状态机（状态取 PROGRESS 原词，I-7）；**P-044 增补** = feature 表**描述列**（制品 H1 优先链，C-9）+ **§5.1 per-feature 流程默认折叠**（锚点目录 + 折叠块，排除 Mermaid `click`，C-10）+ 架构图**「显式关系」口径**（hook→script + script→真值源 + import 边，C-12）+ **I-8 显式缺口**（未声明脚本清单）；**P-046 承载修复与步骤表** = hook 链**弃表格改逐 hook 列表块**（`id` —— `name` 作用 / 命令 / 触发范围（正则独立成行）/ 传入文件名三态，C-13）+ §5.1 折叠块内**步骤级动态描述六列表**（步骤 / 制品 / 主题 / 创建时间 / 简要描述 / 修改历史，事件流主源，C-14）+ **I-9 承载安全**（表格单元格外部文本一律过 `_cell()`；长无断点 token 不入表格单元格）；**P-047 = 锚点双属性（C-15）+ 映射改调共享模块**（`spec_map` 为映射唯一实现，§9 行标注优先 → PROGRESS 兜底 → `—`；I-10 语义同源）——产物 **722 行 / 44526 B**（双属性锚 26/26；import 边首次非空）；`scripts/console_gen.py` 生成，pre-commit `console-gen` 提交即刷新，P-043 / P-044 / P-046 / P-047） |
| [docs/adr/README.md](./docs/adr/README.md) | ADR 本地索引（命名空间权威 → ADR-0007 附录 A） |
| [docs/dev-log/](./docs/dev-log/) | DEV-LOG-001~029（事件叙事）：001（doc-contract+ADR-0006）/ 002（cpp-hub-absorption）/ 003（precommit-dc-validator）/ 004（治理收束）/ 005（m7-hits-block）/ 006（repo-stats）/ 007（promptfoo-m7-eval）/ 008（`§` 编号空间收口 + ADR-0006 到期议题登记，P-064/P-063）——以上为**当时实时记录**；**009~029 = 2026-10-01 统一回补批**（事后叙事，每批次一份，**P-042 至 P-062 共 21 份**：009 P-042 控制台调研裁定 / 010 P-043 控制台实施 / 011 P-044 视图增补 / 012 P-045 补充调研 / 013 P-046 承载修复 / 014 P-047 锚点与映射收敛 / 015 P-048 ARC 快照清债 / 016 P-049 下游符合性 / 017 P-050 能力盘点 / 018 P-051 返工图 / 019 P-052 状态漂移治理 / 020 P-053 ADR-0008 回写 / 021 P-054 drift-gate 激活裁决 / 022 P-055 盘点 / 023 P-056 ADR-0006 重审 #3 / 024 P-057 门面快照 / 025 P-058 迭代回写形态件 / 026 P-059 盘点 2026-10-01 / 027 P-060 门面无界形态 / 028 P-061 M5 候选登记 / 029 P-062 M5 方向 A 实施） |
| [spec/cpp-hub-absorption/](./spec/cpp-hub-absorption/) | P-002 第二次回流四件套：DESIGN v1.1（verified）+ IMPLEMENTATION + CHECKLIST（39/40 已验收） |
| [spec/cpp-hub-gap-analysis/](./spec/cpp-hub-gap-analysis/) | P-004 差距分析 RESEARCH（16A+4B）+ AUDIT（形态 II 三实例谱系） |
| [spec/doc-contract/](./spec/doc-contract/) | 文档规范改造方案（PLAN v2.1，P-003 done + P-052 DC2 判别规则扩宽 + **P-042 v1.8 §1 新增 DC2.1 任务状态词表（+「来源」列，轴正交子块）** + **P-106 v1.9 §1 新增 DC5 版本引用一致性**：DC1-DC5 契约 + §6 M7 账本指针化 + **P-187 v2.0 §1 新增 DC6 实施复用证据结构** + **P-188 v2.1 DC6-5 决策陈述行 / DC6-1 表头定位**） |
| [spec/adr0006-pointer/](./spec/adr0006-pointer/) | ADR-0006 决策 3 迁移指针调研（P-001 依据，已执行） |
| [spec/langgraph-upgrade/](./spec/langgraph-upgrade/) | LangGraph 框架化调研 v1.2（P-006 done：不整体迁移，薄壳 runner 方案 B） |
| [spec/precommit-dc-validator/](./spec/precommit-dc-validator/) | DC 契约校验器四件套（P-007/P-008 done：dc_validator.py + pre-commit hook，verified；**P-090 增量：M5 第四排除上下文「行内代码跨度」〔CommonMark 反引号配对标 + F22-F26〕**；**P-106 增量：DC5 版本引用一致性 M6〔`check_version_refs` + I-6 全仓扫描 + F27-F33〕**） |
| [spec/deepseek-harness/](./spec/deepseek-harness/) | DeepSeek Harness 调研与吸收裁决（P-012 done，RESEARCH v1.0） |
| [spec/skill-enhancement/](./spec/skill-enhancement/) | 开源 skill 生态增强调研（P-013 done，RESEARCH v1.1） |
| [spec/m7-hits-block/](./spec/m7-hits-block/) | M7 hits 机读块四件套（P-011 done：m7_stats.py + hits 块 + m7-stats hook） |
| [spec/repo-stats/](./spec/repo-stats/) | 视图层枚举校验器四件套（P-014 done：repo_stats.py + CODE_WIKI §10 stats 块 + repo-stats hook，对账器非再生成器） |
| [spec/promptfoo-m7-eval/](./spec/promptfoo-m7-eval/) | promptfoo 对比臂评测四件套 + config 模板（P-010 done：pf_m7_eval.py 评测运行器 + 双臂矩阵 + 方案 Z 端点门控，CHECKLIST accepting） |
| [spec/semantica-absorption/](./spec/semantica-absorption/) | Semantica（semantica-agi）图原生决策溯源框架调研（P-015 done：RESEARCH v1.4，结论 = 暂不结合，先例检索补位候选议程；v1.1 = review 深度审计批 / v1.2 = 源码补充核验批（9 条源码直读级断言）/ v1.3 = A+B 联合实现分析（契约-实现分层，候选议程完整规格）/ v1.4 = 独立 pass 机制归属修正（find_similar_decisions 检索两路径分述）） |
| [spec/decision-schema/](./spec/decision-schema/) | 决策记录 schema 吸收 B 方案契约批（P-016 done：DESIGN v1.1（D1-D4 决策）+ CHECKLIST v1.1（22/22 通过，独立 pass 完成）——产出 FWK-DECISION-RECORD v1.1） |
| [spec/spec-runner/](./spec/spec-runner/) | Spec_Runner 薄壳 runner（P-009 done：RESEARCH v1.0 + DESIGN v1.0（D1-D7）+ IMPLEMENTATION v1.0（verified，锚 Spec_Runner commit 4ea703d）+ CHECKLIST v1.0（22/22 accepting）——runner 已可用，LG H2 解除；LG H3/dsh H2 随端点解锁） |
| [spec/community-ecosystem/](./spec/community-ecosystem/) | P-018 社区同类框架生态调研（RESEARCH v1.24；P-178 拆行，全文见 [索引详情](./docs/wiki-history/CODE_WIKI-index-details.md)） |
| [spec/spec-runner-homing/](./spec/spec-runner-homing/) | Spec_Runner 归巢（P-019 done：RESEARCH v1.1（6A+2B+3C+2H）——依赖面取证 = 零代码依赖；v1.1 用户裁决修正 C1 改判采纳并入（A6 实证 Spec_Runner 无 remote/全 commit 服务本仓）→ 实施批：8 文件并入 tools/spec_runner/（hash 核对）+ 上游修订注三处 + 四件套齐 + CHECKLIST 独立 pass 7/7 accepted） |
| [spec/step-gate/](./spec/step-gate/) | P-020 决策产物管线吃狗粮全流程（ADR-0010 首例：STEP_GATE_CHECKLIST v1.2 accepted（三问 8/8 全过 → P-020 获准立项）+ DESIGN v1.0（decision 事件 schema 八字段 + step 序表五步 + step-gate 三类规则 exit 0/1/2）+ CHECKLIST_FUNC v1.1 accepting 12/12（spec_runner.py v1.1.0 + selftest 26/26 + 五步链 exit 0 实证）） |
| [spec/defect-fixes/](./spec/defect-fixes/) | P-022 缺陷修复批（DESIGN v1.2 verified + CHECKLIST_FUNC v1.0 accepting——gate auto-commit A+B 修复（spec_runner v1.2.0：门控默认关 + 精确 sid 单文件 + 会话目录 git 根派生 + selftest 28/28）+ DIS-008 规则化（AGENTS.md 禁止事项两条 + 第 4/5 次复发追记）） |
| [spec/agents-md-bridge/](./spec/agents-md-bridge/) | AGENTS.md 桥文件生成（P-021 done，CER C-01 落地：DESIGN v1.1 verified（§1.1 收益分析：工具互操作入口 / 行为对齐+护栏前置 / 零成本正收益 / 方法论收益四层 + H1 诚实边界=升级触发驱动）+ CHECKLIST v1.0 accepted 20/20 + 独立 pass 4/4——根 AGENTS.md = SPEC_PROCESS 操作摘要桥（五段，零可漂移声明 I-1）；ADR-0010 三问懒加载审核正式执行（Layer-0/生成即激活/副作用 0，通过）；doc_registry + repo_stats 同步） |
| [spec/drift-gate/](./spec/drift-gate/) | P-023 概念登记 + **P-029 实施批**（DESIGN **v1.1**（§9 实施追记 + 懒加载 gate 重审：Q1 Layer-0→Layer-1 / Q2 用户裁决激活 / Q3 行为兼容）+ RESEARCH **v1.3**（§4.4 制品状态一致性看护观察项 + §4.4.4 激活裁决：A 否决 / B 激活）+ IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting）：**「意图→证据→缺口」缺口报告落地 repo_stats**——`CheckResult.gap` 三元组（rs-decl/树缺登幻影/§9 缺行幻影/doc_registry 版本 4 处填充）+ `_gap_report()` 块 + version 门控（`pattern_lib_version >= 2` 自动输出）+ selftest F21-F24 = 27/27；CODE_WIKI §10 stats 块 pattern_lib_version **1→2** 激活（声明=重数） |
| [spec/hook-surface/](./spec/hook-surface/) | P-030 hook 面扩展调研评估（RESEARCH v1.1——CER「ADR 三层 enforcement」候选触发驱动评估：社区三轮 WebSearch 取证（分层 hook 实践 pre-commit 快查 <5s / pre-push 复验 <15s / CI 兜底；`--no-verify` 旁路不可根除 = block-no-verify 12 向量全放行；forbid-ban 通道 deny-list + allowlist 形态）+ 本仓禁止事项 6 条机械化可行性矩阵（记录性 #2/#4 已完全机械化 / 过程性 #3/#5/#6 不可机械拦截 / #1 仅 pre-push 复验可兜底）+ gate 三问 Q2 激活条件未满 → **当前不实施止于懒加载 gate** + hook 面扩展登记 ADR-0010 失效条件②观察项；零工具改动 I-1；Layer-0 概念调研登记，同 P-028/P-023 先例；v1.1 审查修复轮（2026-09-09，用户指令「审查上一轮评估过程」）= MySQL 杂词清除 + hook 口径统一 + 成本实测值 + E4 标注（M7 样本 ㉜）；复核轮 ㉝ 机械收尾 + CER C 行口径同步） |
| [spec/step-gate-enforcement/](./spec/step-gate-enforcement/) | P-024 step-gate 流程强制（出路 A 实施：DESIGN v1.1（P-027 覆盖盲区追记）+ RESEARCH v1.0 + CHECKLIST v1.0 accepting——ADR-0011 accepted A+C 决策落地 = pre-commit 第四 hook step-enforce + spec_runner step-enforce 命令（批次级提交门禁，只读零副作用）） |
| [spec/independent-verify/](./spec/independent-verify/) | P-025 独立验证（DESIGN v1.5；P-178 拆行，全文见 [索引详情](./docs/wiki-history/CODE_WIKI-index-details.md)） |
| [spec/loop-engineering/](./spec/loop-engineering/) | P-028 loop engineering 循环工作流调研（RESEARCH v1.2——社区 loop engineering 概念溯源（2026-06 Steinberger/Osmani 五步闭环，错误=新上下文）+ 开源项目（OpenClaw Observe-Plan-Act / LangGraph 图循环 / AutoGPT / AutoGen / EvoAgentX / EdgeClaw）+ 学术论文（Reflexion / MAR 确认偏误实证 / ERL 启发式 / EvolveR / AI4AI-Bench RSI 未成熟）+ 本仓单向性诊断（循环底座 80% 已备）+ L1/L2/L3 循环形态收益代价；结论 = 可组建循环且 L1 起步，**本次止于懒加载 gate 不实施**（同 P-023 先例），Layer-0 概念调研登记；v1.1 外部证据注入 = IAL-SCAN 不收敛实证 + Perils of Self-Feedback self-bias 放大 + Illusions of Reflection 反思反例 + 工程成本实证，未发现推翻结论反例；v1.2 错误放大抑制专向调研 = 蒸馏异心智注入（Reasoning Scaffolding 结构信号 / MPT 多 persona / Council Mode 异构共识 -35.9% / Tool-MAD 异构工具）+ 四重硬约束（Interaction Tax 交互擦除多样性 / Belief Entrenchment 辩论强化偏误 / Spiral of Silence 少数派淹没需 locked dissenter / Co-Failure Ceiling 共同错误 β 上限），登记异心智注入臂 = 异基座独立 pass 升级候选） |
| [spec/arc-probe/](./spec/arc-probe/) | P-031 ARC 决策图谱试点调研 + **P-032 替代框架调研 + P-033 选型对比 + P-034 缺陷规避调研 + P-057 陈旧勾选/「32 ADR」事实订正**（RESEARCH v1.6——CER §3.4.1 优先候选吃狗粮评估：**本机实态试跑**（Windows node v24 + 临时安装 @kegesch/arc 0.8.0）命令面 init/add/list/check/next/trace/graph/import 全可用 + check 分类/JSON 输出正常；**0.x 平台缺陷双实证** = `arc --version` 0.1.0（≠ 包版本 0.8.0）+ `arc skill` Windows 崩溃（`B:\~BUN` 构建路径硬编码泄漏）+ issue #30（linux/pnpm 无 bun → `env: bun` 失败，与 README「no bun required」矛盾）；**H2 假设部分证伪** = 本仓 ADR-0007 导入成功（title/status 中文保真）但 date=导入日期 + depends/driven_by 关系全空（图关系不自动映射，需预链接）；**v1.1 替代调研** = 6 候选全景核验 + phodal/adr 本机实测——无候选在「关系图谱递归 + 零依赖 agent 面」维度完全替代 ARC，ARC 保持主选（缺陷处置 = 规避命令面 + 等 1.0）；**v1.2 选型对比** = 加权评分（关系图谱 30%/兼容 25%/性能 10%/维护 15%/agent 面 20%）：**ARC 升级 4.2 显著优于四单维补位**（次高 adr-explorer 3.2 仅只读看板），单维补位仅登记辅助观测（优选 adr-explorer 可视化看板）；**v1.3 缺陷规避矩阵** = 官方 Windows 二进制直链（sha256 可校验）+ 版本 0.8.0 快照固化 + 命令白名单（排除 skill 崩溃面）+ import 预链接脚本（FWK-DECISION-RECORD 映射）+ 90 天停滞观察项对冲 bus factor=1；**v1.4 深入社区复核** = **修正 A-11 事实错误**（driver 命令 #25 next/context/gaps + #26 Vision 实体已于 2026-06-01/05-31 发布，gaps 并入 check——原「计划中未发布」取证过时，A-20/A-21 补证）+ 版本节奏精确化（A-22）；agent surface（CLI+JSON+skill）+ init-agent 与本仓 AGENTS.md 桥同构；**gate 三问：止于调研评估，试点实施待用户裁决**（同 P-015 先例）+ **P-088 H-2 图质量量化评估**（2026-10-12）：孤儿 **1/8** · 有效链接 **100%** · `check` **8 issues + 1 warning** · 漂移 **4/8**（详见 RESEARCH §5.4）） |
| [spec/arc-rollout/](./spec/arc-rollout/) | P-035 ARC 升级实施（四件套：DESIGN v1.0（D1-D7）+ IMPLEMENTATION v1.0 verified + CHECKLIST v1.0 accepting——规避矩阵落地：**tools/arc/ 薄壳工具链**——arc_wrap.py 命令白名单封装器（skill/init-agent 崩溃面拦截 exit 2）+ arc_prelink.py ADR 预链接脚本（frontmatter depends→depends_on 边，ADR id→D 动态映射）+ arc.exe（0.8.0，sha256 8f4b3089 与官方一致，版本固化 arc.sha256.md）+ data/.arc 8 ADR 决策图（7 depends_on 边，trace/impact 递归可用）；**实测发现 link 合法边按实体类型动态决定**（decision→decision 仅 enables/supersedes/depends_on，--help ≈ 运行时）；零 hook/校验器逻辑改动（dc_validator 仅 .arc 目录排除），D6 不接门禁与 step-gate 正交） |
| [spec/promptfoo-first-run/](./spec/promptfoo-first-run/) | P-036 promptfoo 首轮评测调研-懒加载分析（RESEARCH **v1.1**——端点认知修正：三机推理集群已组建（D:\RPC 手册 v1.8，C 站 2026-09-09 接入）OpenAI 兼容端点 E2E 已验证（网关 scott-lau-GTR-Pro.local:4000 + A/B/C 三站 :8080）——原"端点不可达"为漂移前旧地址作废；**promptfoo 问题域说明**（声明式断言/测试矩阵/CI 退出码/red team 四子问题）；**扩展暂时挂起（用户裁决 2026-09-10）**——待工作站集群完善后升级评估，零工具改动 I-1） |
| [spec/deepeval-arm/](./spec/deepeval-arm/) | P-037 DeepEval 臂实施可行性吃狗粮评估（RESEARCH **v1.1**，6A+2B+3C+0H——既有评估确认 = CER §3.2 C-04 仅浅层候选定位（P-010「双臂」= promptfoo 内部 base/cross-model provider，CER「第二臂」为调研层概念需新契约）；**本机实测** = deepeval **v4.2.2**（Python 3.11.16）CLI 面 generate/inspect/diagnose/gate + diagnose 5 级配置优先级；**端点端到端** = OpenAIModel(base_url=主控站 127.0.0.1:1234/v1) 直连 LM Studio qwen2.5-7b-instruct **FaithfulnessMetric=1.00 + GEval=1.00**（中文语料）→ **实施资质全达标**；A-6 端点层注意项 = qwen3.8-27b-uncensored 生成空输出（模型异常非兼容问题）；**v1.1 升级价值分析**（用户指令「DeepEval 臂升级价值是什么」）= 新增 §5 三重增量（①事实忠实定量化 FaithfulnessMetric 量化幻觉 ②可解释审计 reason 即证据锚点 ③判据可塑形 GEval 编码纪律）+ B2/C-3；ADR-0010 三问 = Q1 Layer-1 / Q2 端点已就绪但评测样本库未建 / Q3 副作用 0 → **资质达标但止于懒加载 gate**（触发 = 评测样本库就绪/用户指定首用例）；零工具改动 I-1）**→ P-038 升级实施**（2026-09-10：`scripts/deepeval_m7_eval.py` selftest/eval/record 三件套 + 真实吃狗粮首测评（127.0.0.1:1234 + qwen2.5-7b）→ LLM-judge 忠实性量尺边界实证（忠实用例语义等价改写误判 0.0 / 负例正确 0.0）→ M7 样本㉞） |
| [spec/distributed-agent/](./spec/distributed-agent/) | P-039 分布式 Agent 执行调研（RESEARCH **v1.4**，**43A+11B+7C+7H**——v1.0 13A+4B+3C+3H + **v1.1 补充调研（§7）**：每步 agent 化（P-a）× 微工作流嵌套（P-b）两子命题拆分裁决——A-14~A-22（Claude Code 嵌套默认关闭 / RAH 71.75%→81.36% / RLM / opencode #18100 递归退化 / MAST FC1 41.77% / 复利误差 0.95^10=59.9% / 错误级联治理 ≥89% / opencode 扇出实证边界 / 四重硬约束）+ B5/B6 + C-4 + H4；**裁定 = P-a 可行（登记 Layer-1 触发驱动，复用 D:\RPC agent-cli）/ P-b 本仓判负（降级 Layer-0 概念，不引入递归编排运行时）** + **v1.2 补充调研（§8）**：降级设计（**P-c** = 主控站派发+审核 / 工作站单项任务 / 强制决策-证据链）——A-23~A-30（本仓决策-证据链机械可验证部分：FWK-DECISION-RECORD 八字段 + step-gate 三类规则 + verify-anchor 三形态 / 「每步恰一条 decision」hook 级强制 / 集群任务卡 accept 可执行判据 + `.agent-run.json` + golden 防自证 / review--peer 四层与 O-24 断点① / CoT 不忠实实证 55.4% / AgentGuard+in-toto+SLSA+Sigstore+Signet 同构 / IETF SCITT AIR + Evidence Chains / W3C PROV + Decision Lineage）+ B7/B8 + C-5 + H5；**裁定 = P-c 可行且优先级最高（机制现成度最高 / 复利误差不适用 / gate 保持完整；正是 O-24 断点①「产出后无机器复核门」的设计方向）**；前置三条 = 证据链锚点化 + accept 判据先于派发写定 + 机械优先 LLM 次之 + **v1.3 补充调研（§9+§10）**：三条前置深入（锚点化 ↔ 内容导出身份 + 摘要绑定 / 判据前置 ↔ 预注册承诺装置 + PACT VTC `criteria_hash` / 机械优先 ↔ Asimov 双门 P3 Deterministic First）——A-31~A-42（Kettle TEE 证明 / IETF SEP / 预注册 / certify-or-abstain 101 证书+1411 弃权 vs judge 认证错误输出 54-100% / 机械优先 $0 vs $0.005-0.05 / 机械前置门禁 29.6%→42.0% / AIDP Delegation 生命周期 / ACP Lease·Checkpoint·Event / 交接契约六要素）+ B9/B10 + C-6 + H6 + **§10 P-c 交互协议**（六相状态机 + 三种信封 TaskContract/RunReport/Verdict + 失败处置矩阵 + 与既有标准映射）；**三条设计红线 = ① 完成信号权只在主控站 ② L1 机械门先于 L2 语义门且 L2 无权改写实现 ③ 判据与 golden 哈希在 P0 固化**——社区案例七层分层 + 两仓（本仓/D:\RPC）交叉盘点 + ADR-0010 三问逐候选裁定：Layer-0 概念吸收 4 项 / 否决 2 项（orchestrator 框架 + exo）/ 懒加载登记 1 项；最高价值落点 = 异构验证物理化；端点实测全不可达 → 止于调研不实施） |
| [spec/academic-writing-workflow/](./spec/academic-writing-workflow/) | P-040 学术推理写作工作流调研（RESEARCH v1.28；P-178 拆行，全文见 [索引详情](./docs/wiki-history/CODE_WIKI-index-details.md)） |
| [spec/board-generator/](./spec/board-generator/) | P-041 任务看板生成器（DESIGN v1.0 verified + IMPLEMENTATION v1.0 verified + CHECKLIST v1.0 accepting——RESEARCH C-7 显式触发落地：`scripts/board_gen.py` 纯派生 `docs/BOARD.md`（单行认知块 + 3 状态分组 + NEXT 队列；确定性禁 wall clock / 幂等 / 零依赖）+ pre-commit 第五 hook `board-gen`（生成 + git add → **提交即刷板**）；I-1~I-6；selftest 11/11）。**→ P-042 记前身**（可视化层剥离为 project-console）**→ P-043 退役**（承接者 = project-console） |
| [spec/project-console/](./spec/project-console/) | P-042 项目控制台（RESEARCH v1.32；P-178 拆行，全文见 [索引详情](./docs/wiki-history/CODE_WIKI-index-details.md)） |
| [spec/downstream-compliance/](./spec/downstream-compliance/) | P-049 下游符合性（ADR-0006 决策 5/6 落地——RESEARCH **v1.1**（**8A+3B+4C+2H**）+ DESIGN **v1.1** / IMPLEMENTATION **v1.2** + CHECKLIST **v1.1** accepting〔**2026-09-29 P-056 追加修复轮**：**J-4 判据两处实现缺陷**——裸日期 `--since` → `approxidate` 以当前时钟补齐时刻致读数随执行时刻漂移（**39/36/35**）+ `--grep` 缺 **`-E`** 致回流标记**恒 0 假阴性**；修后权威读数 = 总 **40**（钉死 `+0800` 0 点）/ 标记 **1**（= 指针提交自身）；详 [IMPLEMENTATION §3.4](./spec/downstream-compliance/IMPLEMENTATION.md)〕）：**调研对象 = 消费仓实况**（对 `F:\Cpp_Hub` 实跑 J-1~J-4，E2）——**J-1** AEF 副本指针**已入库**、`DIS-007` 副本指针**未入库**（同批指针入库状态**分叉**；根因经 `check-ignore` 定性为 `.gitignore:82` 的 **`docs/discoveries/` 整目录**被忽略，**非**「单文件」）/ **J-2** `rev-list --left-right --count` = **`0 0`** ⇒ **R-2 消解**（「ahead 11 未推送」记载失效）/ **J-3 首测**（副本冻结 **1.1** vs 权威源 **1.4.2** 与 **1.3**，此前无任何机械记录）/ **J-4** 40 天窗、回流 **0** 次（唯一 grep 命中为指针提交 `96edc5c` 自身）；**核心发现 = 手记残余状态 3 天内自身漂移**（一处消解 + 一处根因失真）⇒「人工纪律」载体不可靠性二次实证；**交付** = `scripts/downstream_compliance.py`（J-1~J-4 可复算检查器 + `--emit-table` 三列骨架；只读消费仓、只写 stdout；三态 exit 0/1/2；**不接三校验器**——守 ADR-0006 §D 定位）；**决策 5 边界** = 本仓给格式与生成器，**判定表本体归消费仓**；**连带缺陷修复** = `dc_validator` 的 `.arc` 排除在 `os.walk` 与显式传参两处**语义分叉** → 抽 `EXCLUDE_DIRS`/`is_excluded` **单点化**（I-10 同源）+ selftest **十三 → 十四 fixture**（缺陷场景 18 违规 → 0；`pre-commit` dc-validator Failed → Passed；16/16 PASS）；**实收** = dc_validator 四件套 0 违规 + `step-gate` 五步链 exit 0 + `verify-anchor` **10 锚点全真实** + 三校验器全绿；DR-1（exit 判定序掩盖 blocking）/ DR-2（**无表时报「差异未记录」属双重归因** → 改 `— 无判定表`）/ DR-3（J-3 差异量首测）；H1（判据集最小充分性）/ H2（三列充分性）登记 |
| [spec/rework-and-decision-paths/](./spec/rework-and-decision-paths/) | P-050 回写流与多方案决策路径（RESEARCH v1.15；P-178 拆行，全文见 [索引详情](./docs/wiki-history/CODE_WIKI-index-details.md)） |
| [spec/rework-graph/](./spec/rework-graph/) | P-051 回写返工图（**分叉关联登记 + 触发条件 + 只读对账**；RESEARCH **v1.1**（**16A+5B+4C+3H**）+ DESIGN **v1.2**（**P-089：§4.1 写入端注记**——`fork` 注册扩展可追加写入，格式保真 + fail-fast 子集，完整判定仍单点在对账器）+ IMPLEMENTATION **v1.1** + CHECKLIST **v1.3** accepting）——**Q = 回写「完整形态」三件（分叉原语 / 原-新流关联登记 / 触发条件）当前可否实现**：本仓现状 = **1 有 2 缺**（`spec_runner fork` 已有；关联登记 P-050 已自登记为缺口；触发条件无）；**RPC 侧范式**（E1 直读）= 边 `provenance` 义务（双封闭枚举 + **各类「缺」判无效**）+ `cap_state` 三值 / `on_exceed_kind` 四值封闭枚举 + `plan-review-loop` 自陈 `cap_state: undecided`（**机制可搬、数值不可自动**）。**判定 = 机制层可实现（路径 A）**；**交付** = `docs/rework-graph.json`（返工图**真值源**：`forks: []`（**本仓尚无真实返工回写**）+ 1 条 `non_rework` 豁免（P-009 `fork` 能力演示））+ `scripts/rework_graph_check.py`（**三段式「声明 → 实测 → 对账」**；**关键信号 = `fork` 复制行保留源 `session` 名 ⇒ 孤儿扫描可机械检出**；判定表 **19 条** + selftest **30/30**）；**`fork` 零改动 / stdlib 零依赖 / 不接门禁**（守 I-4/I-3/I-6，同 `downstream_compliance` 先例）；替代方案 5 全否决（流内自带关联 B / 扩展 repo_stats C / 新建 `inventory/` D / 接门禁 E）；不变式 **I-1~I-7**；**实施期 3 发现 DR-1/DR-2/DR-3**（关键信号获证 / `non_rework` 缺位会致能力演示误报 / 载体 YAML→JSON 改判）；CHECKLIST **32/32 验收通过**（v1.2 真异基座独立 pass 已执行 / v1.3 事件流补建批） |
| [spec/todo-graph-analysis/](./spec/todo-graph-analysis/) | P-153/P-154/P-155/P-158/P-159/P-160 待办优先级与依赖分析自动化调研（RESEARCH **v1.5**，**47A+5B+15C+0H**；历史回溯 = 图结构编排三批（P-125/P-126/P-127）+ 五条硬否决 + LangGraph 否决 + P-039 orchestrator 禁重提；实施条件三档判定（薄图「形式条件齐但无真实负载」/ 全引擎不具备 / 待办分析须 §7.12(四) 触发② 用户裁决）；现状能力盘点（`spec_map` 只取四列 / `console_gen` 已解析 priority 但不排序 / `derive_state` 已消费 pending / `dep_graph` 仅 import 边 / `rework_graph_check` 四段范式 / `--check` 逐字节）；四路线 A/B/C/D + 四条不可行；最小闭环 = 决策态入 P 行 + `trigger` 六类封闭枚举 + 就绪集三桶（不做 CPM）；关联判定 = 同算法族、不同工程；**v1.1 = P-154 外部锚点 12 条 T1**（Taskwarrior 虚拟标签与 ID/UUID / GitHub issue dependencies / Task Master next 与依赖校验 / Beads ready 与 hash ID / Kahn 1962 / Steward 1981）+ **两裁决建议**（C-10 暂不开代码面、先做数据面；C-11 允许占用 P 号 + 语义护栏）；**P-155 = 两裁决执行**（C-10 数据面：P-156 ADR-0006 到期复算 / P-157 三链共振应答包，均 `pending` + `trigger`；C-11 编号口径与 `T-` 护栏；U-1 → closed；准入收缩实测 8~10 → **2**）；**P-158 = P-156/P-157 外部锚点 6 条 T1**（Nygard 2011 / MADR 4.0.0 / Microsoft ADR 与单一真值源 / CQRS / Transactional outbox；含义 = 到期复算产出新记录 + supersede 互链；第二消费者从 PROGRESS 派生而非双写）；**P-159 = 概念分层澄清**（§7.5 三层分工：依赖分析 / 处理顺序 / 优先级分析 + C-12~C-14〔偏序 / 划边界 / 混同即表演〕）；**P-160 = 外部打分体系对照**（§12.5：4 条 T1 = RICE / WSJF / Taskwarrior urgency（反例：依赖做成分值 ⇒ 阻塞非硬约束）/ Jira priority vs rank 两位点；+ 跨项目 Full_Weather `PRIORITY_MATRIX` v3.1 形态解剖（E2，不构成本仓事实；其总账为手写视图自曝三处漂移）+ 三层位点对照表 + **C-15**）；零代码） |
| [spec/graph-structure-upgrade/](./spec/graph-structure-upgrade/) | P-125/P-126/P-127 图结构升级与 RPC 集群接入前置调研（RESEARCH **v1.2**，**37A+15B+7C+9H**；A 薄图路径；G1/G2/G3 分离；P4 三判据 + ADR；P-126 = R1-R12 五段缓解 + 外部引文 T1 核验（订正 Build Systems arXiv ID 误引）；P-127 = **U-6 测量方案**（基率支配 / 双样本 / 三层故障矩阵 / Wilson CI）+ **U-7 P4 前置三件**（V-EXPORT / V-FENCE / V-LEASE；lease ≠ fencing）） |
| [spec/framework-deep-review/](./spec/framework-deep-review/) | P-128 历史详情（P-178 拆行；全文见 [索引详情](./docs/wiki-history/CODE_WIKI-index-details.md)） |
| [spec/ci-gate/](./spec/ci-gate/) | P-070 历史详情（P-178 拆行；全文见 [索引详情](./docs/wiki-history/CODE_WIKI-index-details.md)） |
| [spec/iteration-backflow/](./spec/iteration-backflow/) | P-058 迭代回写形态件（**DESIGN v1.0** + RESEARCH v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0——把 [P-042 §7.19](spec/project-console/RESEARCH.md) 三处缺口**定形**：**四元登记块**（判据 / 触发条件 / 当前倾向 / 证据等级）落 SPEC_PROCESS **v1.4 → v1.5** 新增「迭代收敛与未决项登记」节 + **净收敛纪律**（每轮须关闭 ≥1 未决项或新开必带触发条件，否则不予立项）+ **Type-1/2 委派**（可逆项先做再改、不启动矩阵）+ **新建 DECISION_MATRIX_TEMPLATE**（选项 × 七维度 + 收敛出口 + R7 同构）⇒ 模板 5→6；**不新增 RULE 编号**（不触 DC4 扩权，无需 ADR）/ **零代码** / **不接门禁**） |
| [spec/progress-compaction/](./spec/progress-compaction/) | P-178 渐进式拆行与归档分片（RESEARCH v1.0 + DESIGN v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting；判档 T1：受约束拆行 + 季度分片 + repo_stats T4 合并扫描） |
| [spec/gate-hardening/](./spec/gate-hardening/) | P-179 批1 门禁完备性加固 9 条（RESEARCH v1.0 + DESIGN v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting；判档 T1：digest 扩域 / 入口 fail-closed / 档位×路径 / gate 新鲜度 / rules 结构 / hook 失败入流 / 触发面 / 账本中断） |
| [spec/gate-scope/](./spec/gate-scope/) | P-182 批3 门禁范围收窄与体积阈值机械化（RESEARCH v1.0 + DESIGN v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting；判档 T1：`rs-size` 阈值 / P2-17 选项 A / P1-4 实证） |
| [spec/rule-registry/](./spec/rule-registry/) | P-185 批6 RULE 三字段机读化（RESEARCH v1.0 + DESIGN v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting；判档 T1：`rules` 块三字段 + `check_rules` 结构校验，selftest 56/56） |
| [spec/r8-gate/](./spec/r8-gate/) | P-186 批7 RULE-5 复核机械化（RESEARCH v1.0 + DESIGN v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting；判档 T1：`step_enforce` 弱判据〔T1 批 + M7 输入面隔离样本，P≥186 只前向〕） |
| [spec/reuse-gate/](./spec/reuse-gate/) | P-187 批8 实施复用门禁（RESEARCH v1.0 + DESIGN v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting；判档 T1：IMPLEMENTATION §11 五节 + `dc_validator` DC6 结构校验〔只前向 P≥187，只验形态〕+ Step 6 七条；R9-2 / R9-6 已由 P-188 闭环） |
| [spec/dc6-hardening/](./spec/dc6-hardening/) | P-188 批9 DC6 判据加固（RESEARCH v1.0 + DESIGN v1.0 + IMPLEMENTATION v1.0 + CHECKLIST v1.0 accepting；判档 T1：DC6-5 决策陈述行〔删除词表兜底〕+ DC6-1 表头定位 / ID 宽容 / 不可解析 P3；selftest 56 → 63/63） |
| [spec/templates/RESEARCH_TEMPLATE.md](./spec/templates/RESEARCH_TEMPLATE.md) | Step 2 调研文档模板 |
| [spec/templates/DESIGN_TEMPLATE.md](./spec/templates/DESIGN_TEMPLATE.md) | Step 3 设计文档模板（含不变式与职责边界） |
| [spec/pmo-rpc-reuse/](./spec/pmo-rpc-reuse/) | P-165 PMO 手册对 RPC 框架（D6/D7）的复用价值分析（RESEARCH **v1.1**，**20A+5B+7C+3H**）：E1 直读 `D:\RPC`（任务卡实键无 `depends_on` / 文件范围为散文 / accept-golden 主控独立断言 / OPEN-ISSUES 160 行·✅156·仍开 4）+ E2 转引既有跨仓调研；**B1** 增量只在编排层最小可视化 + 停止规则 / **B2** RPC 在完成标准机械性与授权机读化上已强于 PMO / **B3** 形态级补位；**v1.1 补 §8 编排机制对照** = CAP / acpx / A2A / arXiv 2505.14569（T1 单源）+ RPC `DESIGN §7.3` / `BLINDSCAN-v2`（E1）；B4 原则同构不落后 / B5 差距分层（卡字段 → 事件流派生 replay → 适配层）/ C-6 借形态不借运行时 / C-7 物理约束不可编排化；零代码、`D:\RPC` 零写入） |
| [spec/decision-model-borrowing/](./spec/decision-model-borrowing/) | P-166 Jev 类决策模型全景调研与借鉴（**大型任务**，RESEARCH **v1.0 → v2.4**，**43A+11B+13C+8H**）：v1.0 机制层 = Jev 官站（四原语 / 原子问题 / confidence / unknown）+ 第三方五测 + DMN/Toulmin/IBIS + 本仓 E1（187 session·886 decision·9.8% 显式提替代）；**v2.0 §9 = Jev vs Qwen3.8-27B**（arXiv 2610.06625 七项复现：准确率相当 / 无成本优势 / 速度优势 / 校准不总优于 Qwen27B；Open-Jev Qwen3-4B + LoRA + 温度 = AUROC .974 / ECE .052 / 64.5 ms）；**§10 = 三个代表模型**（Chinese-Jev 中文超 Jev 1.24% / 医疗 +4.0% / 15 ms；Bespoke Nimble 9B 90.1% / ECE .054 / 配方公开；Julia 1 144M·CPU / 73.15% vs Jev 72.70%）+ 20+ 竞品；**§11 = 六模型矩阵与选型**（C-6 三层选型 / C-7 复刻回放）；**v2.1 §12 = 决策审计视角**（P-015 Semantica v1.4：方向 A 候选未触发 / B 已实施 / C 否决；P-016 契约八字段 + I-1~I-4；P-035 ARC 8 ADR / 7 边、不接门禁）⇒ 三层 = 契约已落地 / 重放已落地 / 语义检索缺位；B4~B11；**v2.2 §13 = 工作流改善 / 单基座对照 / 社区与学术案例 / RPC 部署可行性**（Wavera 96.1 vs 84.6 + cascade 97.5%；What Can't Jev Decide 状态更新 53–80%；SecureWorks 29% 漏放关闭；RPC 三门槛 = 能装 ✅ / 能跑 ⚠️ / 能被调用 ❌）；C-1~C-13 均未实施；**v2.3 §16 = 分阶段执行路线**（P1 记录层零模型 → P2 单基座辅助 → P3 专用模型影子 → P4 escalate-only → P5 可选级联；Spec 止于 P1/P2，RPC 才到 P4/P5）；**v2.4 §17 = 阶段调研输入与证据门槛**（P1 标准级、P2 建议源码级、P3+ 必须源码级；3 类来源各 ≥1 + 1 可运行 + 2 失败模式 + 1 否决方案）；零代码） |
| [spec/spec-runner-review-remediation/](./spec/spec-runner-review-remediation/) | P-168 / P-169 spec_runner 评审整改调研 + U-1 裁决（RESEARCH **v1.1 → v1.2**，**27A+12B+8C+7H**；v1.1 §9 补充 U-1 外部锚点 = CACM / One-Version / clone genealogy / GitHub / GitLab / Apache Attic / Maven relocation / npm deprecate / SVN vendor branch；**v1.2 = P-169 §10 裁决记录 = 终态 A（仓内真值 + 外仓只读归档）+ 过渡 B（弃用告警 + 版本钉住 + 迁移清单），C 否决**）：**SW-1 双源漂移**——外仓 HEAD `340be827` / 2026-11-22 / 243 commits，52 session / 244 gate / 0 decision（factorv3 22 / factorlab 10 / finagent 7 / macrodata 6 / oe 5 / specwf 1 / myproj 1），两份通用模板 L51 均指 `F:\Spec_Runner`，v1.0.0/519 行 vs v1.11.0/1586 行，外仓零 `step-gate`/`verify-anchor`/`decision`；**SW-2 编码**——`run_cli` `text=True` 无 encoding（L1016-1018）、`check()` 未 reconfigure + F48 `⊆`、L172 已有正确先例；**H12 档位跨仓**——判档路径集 L561 + 强制升级 L562-567 均为本仓参照，学术仓全落 T3，实际纪律 = 执行卡 §2 + A-92；B-1~B-12 + C-1~C-8（C-1 已裁决 = 终态 A + 过渡 B，§10；C-2~C-8 未实施）+ U-1 裁决部分关闭 / U-2~U-4 / **U-5**（归档执行一致性）；**P-170 实施（blocked）**（SW-2 编码加固，T1；DESIGN / IMPLEMENTATION / CHECKLIST v1.0；runner **1.11.1** + F82；两份适配器 `_exec` env；动态验证待工作区信任恢复）；外仓零写入；回退 R-P168-1 / R-P169-1 / R-P170-1） |
| [spec/decision-record-pilot/](./spec/decision-record-pilot/) | P-167 P1 决策记录试点（**2026-11-30 收口 → done**；DESIGN **v1.2**（v1.0 → v1.1 → v1.2：§1.1 判据修订 = 复核者 ≥3 名独立复核者〔AI 独立上下文轮可替代人类，异基座轮加分项〕+ 一致率改复核者两两中位数 ≥80% + 耗时降观察项 + **§1.2 收口结论**；status verified；回退 R-P167-2 / R-P167-3）+ P1_EVIDENCE_PACK **v1.2**（已填，§8 通过；verified）+ P1_TRIAL_SHEET **v1.5**（§3.3 复核者 B + §3.4 多轮 C/D + **§3.5 异基座轮 E** + **§5 收口行 + §6 第 8 条** + §7 人类盲测包 + §7.5 粘贴模板 + §8 摘录；verified））：P-166 §16.2 / §17 的最小第一步——C-3 五测路由 / C-4 Toulmin 三键 / 20 条历史 decision 的 C-1/C-2 试填；零模型、零代码、零门禁变更；**读数（v1.1 判据）：伪选项 0%（五轮均 0）/ 判定池 B/C/D 两两一致中位 85%（B↔C 85% / B↔D 80% / C↔D 85%）⇒ P1 通过（AI 独立轮口径）**；**异基座轮 E（2026-11-30）**：B↔E 70% / C↔E 65% / D↔E 75%、六对中位观察 77.5%（§7.5 登记不判定）、E 伪选项 0 / N/A 与 B/D 一致；主填↔B/C/D/E = 65%/70%/70%/55%（grounding 外点）；发现 = 行号锚点漂移 6 处 + N/A 归类边界歧义 + 跨基座 mixed 边界使用差异；人类轮未执行（可选金标准）；后续 = P-171（已登记 pending）；收口回退 R-P167-3；回退 R-P167-1 / R-P167-2） |
| [spec/spec-runner-dual-source-archive/](./spec/spec-runner-dual-source-archive/) | SW-1 双源归档执行（P-172，**done**）：执行 U-1 裁决执行侧（C-2 / C-3 / C-7 / C-8）——外仓 `F:\Spec_Runner` **FREEZE**（README 横幅 + 冻结提交 `e981541` + NTFS ACL 只读：`sessions/` 52 文件 / `templates/` / runner / README；写探针 **4/4 DENIED**、读取正常、历史不删除）+ 仓内模板 **v1.2 / v1.3**（`<SPEC_RUNNER_DIR>` 占位 + `_require_runner()` **fail-fast exit 2** + 旧入口**弃用告警** + **`step-gate` / `verify-anchor` 透传**）+ 本仓 README 真值归属段 + **MIGRATION.md v1.1（U-3：7 前缀 / 迁移步骤 / 版本钉住 ≥1.11.1 / pin `aedd226` + §5 直连接入与事件流规范〔P-174：在册 2 项目 / 前缀命名 / 入库审计〕）**；判据 J1~J8 全绿（verify-anchor 真跑 10 真实 0 硬 0 软）；边界 = ACL 为护栏非安全边界 / 下游接入未测（H-2）；**异基座轮 E″（2026-11-30，GLM-5.3-Flash）**：先判后对账，J1~J8 复测全符合、对账无分歧、观察 3 条非缺陷（IMPLEMENTATION **v1.0 → v1.1** §3 / CHECKLIST **v1.0 → v1.1** §4，C1~C8 判定不变）；回退 R-P172-1 / R-P172-2 |
| [spec/decision-record-contract-v12/](./spec/decision-record-contract-v12/) | P-171 决策记录契约 v1.2-draft + 警告级 lint（**done**；契约 v1.1 → v1.2〔draft-candidate〕：§1.1 C-1 闭集三键 + §1.2 C-2 support 四态 + I-5；`scripts/decision_record_lint.py` 显式声明作用域 + 恒 exit 0；测试 9/9；实跑 1001 decision（含本批 5 条）/ 作用域内 0 / 0 警告；不扩 DC2 词表、零 hook、零 pass/fail；**E 轮（GLM 复核）**：预注册十面符合 + 观察 3 条） |
| [spec/backflow-governance-conventions/](./spec/backflow-governance-conventions/) | P-173 补回流：a003d98 3 条仓治理惯例去项目化（**done**；PLAN **v1.9.2**（DC1 范围注 + DC3 本地留存子注）+ SPEC_PROCESS **v1.7.3**（fixture 来源注）；四文档 accepting 32/32；3 条上限、仅新文档/新 fixture、存量不追溯、零代码零门禁；判档 T1；**异基座轮 E 十面符合 + 观察 3 条非缺陷**（2026-12-04，session `specwf-p173-20261204b`）） |
| [spec/templates/IMPLEMENTATION_TEMPLATE.md](./spec/templates/IMPLEMENTATION_TEMPLATE.md) | Step 5 实施文档模板（依赖/签名/兼容性验证表） |
| [spec/templates/CHECKLIST_TEMPLATE.md](./spec/templates/CHECKLIST_TEMPLATE.md) | Step 7 验收 checklist 模板（含 ADD Phase 0 质量门与验收统计） |
| [DECISION_MATRIX_TEMPLATE](./spec/templates/DECISION_MATRIX_TEMPLATE.md) | —（辅助模板，不绑定单一 Step） | 选项 × 七维度（成本 / 收益 / 可维护性 / 兼容 / 升级潜力 / 短期 / 长期）+ **收敛出口**（必填）+ **Type-1/2 判定** | 每格附**证据等级 + 读数日期**；格内含计数须 = 机械重数（**R7 同构**）；**P-058 新增** |
| [spec/templates/ADR_TEMPLATE.md](./spec/templates/ADR_TEMPLATE.md) | ADR 模板（P-003 Step F 新增：元数据/范围声明/背景/决策/替代方案/后果/验证骨架，DC1 front-matter） |
| [spec/templates/DECISION_MATRIX_TEMPLATE.md](./spec/templates/DECISION_MATRIX_TEMPLATE.md) | 决策矩阵模板（**P-058 新增**：选项 × 七维度 + 每格证据等级/读数日期 + **收敛出口必填** + **Type-1/2 判定**；**R7 同构** = 格内计数须附复算命令；**Type-2 可逆项不启动矩阵**） |
| [spec/stage-tooling-contract/](./spec/stage-tooling-contract/) | P-107 分阶段工具与提示词契约调研（RESEARCH **v1.5**，**23A+9B+13C+4H**——十步现状取证：**仅 Step 1 有工具条款**、7 步为隐性惯例；本机实接 5 MCP + 213 skill；外部证据五条（**SkillsBench +16.6pp 且聚焦优于堆叠** / **RAG-MCP 13.62%→43.13%（工具数量增长致降质）** / **TDAD：TDD 提示词单独更差（9.94% vs 6.08%）** / **引用幻觉 14–95% 且 LLM 验证器 38%** / **taste judge 0.543 vs 人类 0.741（TASTE）**）；逐阶段映射表 + 四类重点（来源三层阶梯 / 引用核验四步 / taste 可审查化 / 学术推理八条）；结论 = **B 档最小绑定**（Layer-0、零门禁），C 档全编排否决；v1.1 = U-2 全量核验 19/19 + 9 处转述订正；v1.2 = U-3 八条独立成文（指针化）；**v1.3 = P-161 §6.5 分阶段外部锚点与七维取证复核**（结论 = 外部检索唯一硬约束在 Step 1 / 七维矩阵已存在但仅 Type-1 触发且维度无操作化；建议 C-6~C-9）；**v1.4 = P-162 §6.6 社区阶段映射对照**（Spec Kit / OpenSpec / BMAD；判断 B9 = 补产物契约 + 门位点；建议 C-10~C-12）；**v1.5 = P-163 §6.7 契约取证字段形态化与前瞻预注册**（6 样本核对 = S10 6/6 vs S1 / S2 / S7 / S9 形态面 0~50%；C-13 F1-F5；预注册 = 观测对象 / 成功线 0 未出具 / 窗口 3 批或 2026-12-31）） |

---

## 10. 机读声明块（stats）

> **用途**: `scripts/repo_stats.py`（P-014，[DIS-010](docs/discoveries/README.md) 处置落地）的扫描契约唯一登记处——模式库（数据非代码：正则 / 真值绑定 / 作用域 / 捕获组，I-4）、载体两级分类（living = 阻断；facade = 时点快照 + 真值指针，P3 非阻断）、实体计数声明（声明 = 机械重数，rs-decl）、门面快照基准与误报白名单。运行：`python scripts/repo_stats.py`（verify）；提交瞬间由 pre-commit hook `repo-stats` 复验。
> **维护工作流（对账制，非再生成制）**: 真值源前进（新样本 / 新 feature 目录 / 新文档 / 新 hook）→ 人工同步视图 prose **与**本块声明 → verify 至全绿 → commit。工具只报偏差、永不代改——与 m7_stats 的 `--write` 再生成制相反（prose 不可机械重建）。
> **drift-gate 激活（pattern_lib_version 2，2026-09-09 P-029 实施批）**: 「意图→证据→缺口」闭环缺口报告能力已纳入模式库——rs-decl/rs-list 结果带缺口三元组（gap），version ≥2 时对账自动输出 `[gap-report]` 块（缺口明细 + 载体分布）；drift-gate 由 Layer-0 概念登记升级为工具层能力（spec/drift-gate/ DESIGN v1.1）。
> **试扫否决记录（pattern_lib_version 1）**: PT-3（DIS 范围对账）否决——T6 真值口径为 discoveries 全文 DIS 编号 min/max（索引含源项目 DIS-001~006 行 → 真值 1-10），与本仓序列声明的 prose 形态语义不同轴，登记必产误报；DIS 范围漂移暂无机械看护（低频位点，人工同步兜底）。
> **门面 samples 表达改无界形态（pattern_lib_version 3，2026-10-01 P-060 门面批）**: PT-2/PT-2E 原用**带圈区间**捕获（门面 `样本 ①-㊳`），但带圈 Unicode 三段**止于 ㊿（50）**、`circled_to_int` 只解 1-35（U+2460-U+2473 / U+3251-U+325F）⇒ samples 达 **38 ＞ ㉟ = 35** 后门面位点**静默失效**（工具报 P3=0 是「**未匹配**」而非「对得上」；2026-09-29 P-057 暴露）。处置 = 门面改**无界阿拉伯区间**（`样本 1-38` / `samples 1–38`）+ PT-2/PT-2E 改**阿拉伯区间捕获**（对门面 `样本 1-38` / `samples 1–38` 取区间上界与 `hits.samples` 比对 / EN 同理）⇒ 该位点**恢复自动对账**。**带圈形态不再作为门面表达**；「扩带圈区间至 ㊿」**已否决**（有界补丁，越过 50 必复发）。
> **已知未覆盖**: evidence.svg 复发规律数大数节点（TRUTH_KEYS 封闭枚举无对应绑定键）；README.en 词形数字（Five）；§2.1 树 scripts/ 文件级条目（树清单比对契约仅覆盖 spec/ 子目录）；PT-4/PT-8 以负向后顾排除述史/引用形态（PT-4：`(?<!L)` 行号引用「L4 feature 目录」+ `(?<![.\d])` 版本号片段「v1.5 feature 目录」；PT-8：`(?<!扩为)`——历史叙事非当前态声明，不走 suppress 白名单，suppress 为文件粒度会误杀同文件其余位点）。doc_registry 载体行定位 = 链接形态（文件链接或父目录链接），label 子串会误命中叙事行（dev-log 行「002（cpp-hub-absorption）」，F20）。
> **PT-8 扩为无界（pattern_lib_version 4，2026-10-21 P-111 第 6 hook 批）**: 第 6 道本地 hook `blackbox-tests` 接入后当前态声明为 `repo-local 六 hook`；原 PT-8 字符类止于「五」⇒ 会**静默不匹配**（P3=0 是「未匹配」而非「对得上」，同 PT-2 带圈区间教训）。改为**无界中文数字捕获** `(双|两|[一二三四五六七八九十]+)`，与 `declared.hooks` **5 → 6** 同批；不再走「逐个追加字符」的有界补丁。

```stats
{
  "pattern_lib_version": 4,
  "carriers": {
    "living": ["CODE_WIKI.md", "docs/discoveries/README.md"],
    "facade": ["README.md", "README.en.md", "docs/assets/readme/evidence.svg"]
  },
  "patterns": [
    {"id": "PT-1", "regex": "形态 II [^。\\n；]{0,20}?(\\d+) 处", "truth": "hits.form2_total"},
    {"id": "PT-1E", "regex": "(\\d+) logged recurrences", "truth": "hits.form2_total", "scope": ["README.en.md"]},
    {"id": "PT-2", "regex": "样本 ?(\\d+)[-–](\\d+)", "truth": "hits.samples", "group": 2},
    {"id": "PT-2E", "regex": "samples ?(\\d+)[-–](\\d+)", "truth": "hits.samples", "scope": ["README.en.md"], "group": 2},
    {"id": "PT-4", "regex": "(?<!L)(?<![.\\d])([一二三四五六七八九十]+|\\d+) feature 目录", "truth": "fs.spec_feature_dirs"},
    {"id": "PT-5", "regex": "dev-log ×(\\d+)", "truth": "fs.dev_logs"},
    {"id": "PT-5B", "regex": "DEV-LOG-\\d{3}~(\\d{3})", "truth": "fs.dev_logs"},
    {"id": "PT-6A", "regex": "ADR-(\\d{4})~(\\d{4})\\s*([一二三四五六七八九十\\d]+)份", "truth": "fs.adr_files", "group": 3},
    {"id": "PT-6B", "regex": "架构决策记录（([一二三四五六七八九十\\d]+)份", "truth": "fs.adr_files", "scope": ["CODE_WIKI.md"]},
    {"id": "PT-6C", "regex": "架构决策记录 ×(\\d+)", "truth": "fs.adr_files", "scope": ["README.md"]},
    {"id": "PT-6D", "regex": "decision records ×(\\d+)", "truth": "fs.adr_files", "scope": ["README.en.md"]},
    {"id": "PT-6E", "regex": "([一二三四五六七八九十\\d]+)份 ADR", "truth": "fs.adr_files", "scope": ["README.md"]},
    {"id": "PT-7A", "regex": "(\\d+) 个(?:标准)?模板（", "truth": "fs.templates", "scope": ["CODE_WIKI.md"]},
    {"id": "PT-7B", "regex": "(\\d+) 个模板", "truth": "fs.templates", "scope": ["README.md"]},
    {"id": "PT-7C", "regex": "(\\d+) templates", "truth": "fs.templates", "scope": ["README.en.md"]},
    {"id": "PT-7D", "regex": "([一二三四五六七八九十\\d]+)份可直接复制", "truth": "fs.templates", "scope": ["README.md"]},
    {"id": "PT-8", "regex": "repo-local (双|两|[一二三四五六七八九十]+) hook", "truth": "fs.hooks"},
    {"id": "PT-9", "regex": "视图层合计 (\\d+) 处", "truth": "derived.view_layer_total"},
    {"id": "PT-10", "regex": "占形态 II 总量 (\\d+)%", "truth": "derived.view_layer_pct"},
    {"id": "PT-11", "regex": "P-(\\d{3})~P-(\\d{3})", "truth": "fs.progress_tasks", "group": 2}
  ],
  "declared": {
    "spec_feature_dirs": 55,
    "adr_files": 9,
    "dev_logs": 29,
    "scripts": 12,
    "templates": 6,
    "hooks": 6,
    "progress_tasks": 190
  },
  "view_layer_samples": [11, 16, 17, 18, 19, 20, 21],
  "doc_registry": [
    {"label": "SPEC_PROCESS.md", "path": "SPEC_PROCESS.md"},
    {"label": "iteration-backflow", "path": "spec/iteration-backflow/DESIGN.md"},
    {"label": "ASSERTION_EVIDENCE_FRAMEWORK", "path": "docs/ASSERTION_EVIDENCE_FRAMEWORK.md"},
    {"label": "cpp-hub-absorption", "path": "spec/cpp-hub-absorption/CPP_HUB_ABSORPTION_DESIGN.md"},
    {"label": "doc-contract", "path": "spec/doc-contract/PLAN.md"},
    {"label": "langgraph-upgrade", "path": "spec/langgraph-upgrade/LANGGRAPH_UPGRADE_RESEARCH.md"},
    {"label": "deepseek-harness", "path": "spec/deepseek-harness/DEEPSEEK_HARNESS_RESEARCH.md"},
    {"label": "skill-enhancement", "path": "spec/skill-enhancement/SKILL_ENHANCEMENT_RESEARCH.md"},
    {"label": "semantica-absorption", "path": "spec/semantica-absorption/SEMANTICA_ABSORPTION_RESEARCH.md"},
    {"label": "decision-schema", "path": "spec/decision-schema/DESIGN.md"},
    {"label": "spec-runner", "path": "spec/spec-runner/SPEC_RUNNER_DESIGN.md"},
    {"label": "community-ecosystem", "path": "spec/community-ecosystem/COMMUNITY_ECOSYSTEM_RESEARCH.md"},
    {"label": "spec-runner-homing", "path": "spec/spec-runner-homing/SPEC_RUNNER_HOMING_RESEARCH.md"},
    {"label": "step-gate", "path": "spec/step-gate/STEP_GATE_CHECKLIST.md"},
    {"label": "defect-fixes", "path": "spec/defect-fixes/DESIGN.md"},
    {"label": "agents-md-bridge", "path": "spec/agents-md-bridge/DESIGN.md"},
    {"label": "drift-gate", "path": "spec/drift-gate/DESIGN.md"},
    {"label": "hook-surface", "path": "spec/hook-surface/RESEARCH.md"},
    {"label": "step-gate-enforcement", "path": "spec/step-gate-enforcement/DESIGN.md"},
    {"label": "independent-verify", "path": "spec/independent-verify/DESIGN.md"},
    {"label": "loop-engineering", "path": "spec/loop-engineering/RESEARCH.md"},
    {"label": "arc-probe", "path": "spec/arc-probe/RESEARCH.md"},
    {"label": "arc-rollout", "path": "spec/arc-rollout/DESIGN.md"},
    {"label": "promptfoo-first-run", "path": "spec/promptfoo-first-run/RESEARCH.md"},
    {"label": "deepeval-arm", "path": "spec/deepeval-arm/RESEARCH.md"},
    {"label": "distributed-agent", "path": "spec/distributed-agent/DISTRIBUTED_AGENT_RESEARCH.md"},
    {"label": "academic-writing-workflow", "path": "spec/academic-writing-workflow/RESEARCH.md"},
    {"label": "board-generator", "path": "spec/board-generator/DESIGN.md"},
    {"label": "project-console", "path": "spec/project-console/RESEARCH.md"},
    {"label": "downstream-compliance", "path": "spec/downstream-compliance/DESIGN.md"},
    {"label": "rework-and-decision-paths", "path": "spec/rework-and-decision-paths/RESEARCH.md"}
  ],
  "facade_baseline": {
    "README.md": {"as_of": "2026-12-24", "values": {"hits.samples": 58, "hits.form2_total": 166, "fs.adr_files": 9, "fs.templates": 6}},
    "README.en.md": {"as_of": "2026-12-24", "values": {"hits.samples": 58, "hits.form2_total": 166, "fs.adr_files": 9, "fs.templates": 6}},
    "docs/assets/readme/evidence.svg": {"as_of": "2026-12-08", "values": {"hits.samples": 58, "hits.form2_total": 166}}
  },
  "suppress": [
    {"pattern_id": "PT-4", "file": "CODE_WIKI.md", "note": "版本头 mega-line 混合历史事件叙事（v1.12 第 14 feature 目录 = 时点快照值）与当前态声明，PT-4 逐命中比对无法区分语义——spec_feature_dirs 改由 declared + rs-list（目录树清单比对）覆盖，2026-09-08 P-018 轮首次暴露登记"},
    {"pattern_id": "PT-1", "file": "CODE_WIKI.md", "note": "同 PT-4 族：版本头历史段含 form2_total 旧值（v1.11 等「67→68」变更叙事 = 时点值），与当前态混淆——hits.form2_total 改由 m7_stats hits 块唯一声明 + 当前态位点手动同步，2026-09-08 P-018 ㉙ 轮暴露登记"},
    {"pattern_id": "PT-2", "file": "CODE_WIKI.md", "note": "同 PT-1 族：版本头历史段含 samples 旧值（「26→27」等变更叙事）——hits.samples 改由 m7_stats hits 块唯一声明，2026-09-08 P-018 ㉙ 轮暴露登记"}
  ],
  "size_policy": {
    "max_bytes": 256000,
    "max_line_chars": 8000,
    "carriers": ["docs/PROGRESS.md", "CODE_WIKI.md", "SPEC_PROCESS.md"],
    "baseline": []
  }
}
```
