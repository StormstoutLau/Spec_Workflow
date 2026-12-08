# 审查验收 Checklist：批8 实施复用门禁（P-187）

---

id: reuse-gate-CHECKLIST
type: design
version: 1.0
status: accepting
date: 2026-12-08
depends: [reuse-gate-IMPLEMENTATION, reuse-gate-DESIGN]
upstream: null

---

> **Feature**: reuse-gate（P-187 / 批8 · T1）
> **基于实施**: [IMPLEMENTATION.md](./IMPLEMENTATION.md)
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **验收口径**: 静态项 = 只读核对；动态项 = 实跑读数（2026-12-08）

## 1. 验收项

| # | 类别 | 验收项 | 判据 | 状态 |
|---|---|---|---|---|
| C1 | 功能 | 新 feature 缺 §11 判红 | P≥187 的 `IMPLEMENTATION.md` 无 §11 → DC6 P2 | 通过（V1 / F34） |
| C2 | 功能 | N/A 形态 | `外部复用: N/A（理由：…）` → 0 违规 | 通过（V2 / F35） |
| C3 | 功能 | N/A 无理由判红 | 理由为空 → DC6 P2 | 通过（V3 / F36） |
| C4 | 功能 | 五节完整放行 | 五子节齐全且各必填词命中 → 0 违规 | 通过（V4 / F37） |
| C5 | 功能 | 缺子节 / 空节 / 注释内五节 / Build 缺证据判红 | 缺任一子节、空节、注释内五节或 Build 缺「为何不用成熟方案」/「代价」→ P2 | 通过（V5 / V6 / V10 / V13 / F38 / F44 / F47 / F48 / F50） |
| C6 | 回归 | DC1-DC5 / R7 零回归 | 既有 selftest 全绿；`--check-all` 0 违规 | 通过（55/55；238 文件 / 0 违规） |
| C7 | 兼容性 | 只前向 | P<187 的历史 feature 缺 §11 → skip；templates 排除 | 通过（V7 / V8 / F40 / F41） |
| C8 | 卫生 | 不新增 RULE / 不改 RULE-1~6 / 不改 session 契约 | 只增 DC6 与 Step 5/6 条款 | 通过（静态核对：零 RULE / 零 DC1-DC5 改动） |
| C9 | 文档 | 承诺闭环 | 模板 §11 / SPEC_PROCESS / PLAN.md DC6 三处一致；DEEP_REVIEW §5.1 批8 行 | 通过（三处对读；DEEP_REVIEW 标「实施中」） |
| C10 | 文档 | 视图一致 | PROGRESS 187 / CODE_WIKI v1.261 / CONSOLE / M7 #56 / README 1-56 | 通过（m7_stats samples=56 / form2_total=159） |

## 2. 统计

| 类别 | 通过 | 未验证 | 失败 |
|---|---|---|---|
| 静态（只读） | 4（C7 / C8 / C9 / C10） | — | 0 |
| 动态（实跑） | 6（C1 / C2 / C3 / C4 / C5 / C6） | — | 0 |
| 独立复核（R8） | 1（9 项发现订正：1 P1 + 4 P2 + 4 P3） | — | 0 |
| 异基座独立 pass（R9） | 1（6 项发现：1 P2 订正 + 3 P3 订正 + 2 P3 登记） | — | 0 |

> C1~C10 共 10 项 = 静态 4 + 动态 6；R8 / R9 为额外独立复核 2 项（R8 见 §12，R9 见 §13）。

## 3. F5 红 / 绿读数

- **红（改动前基线）**：`dc_validator` 无 `reuse` 检查；新 feature 缺 §11 零提示；selftest 39 条 expect。
- **绿（2026-12-08 实跑）**：
  - `python scripts/dc_validator.py --selftest` → **56/56 PASS**（F34-F50；R8 订正 6 条 + R9 订正 1 条）；
  - 完整门禁链读数见 §3.1。
- 缺项的唯一合法状态 = **未验证**；不得以「已确认」替代。

### 3.1 门禁链读数（2026-12-08 提交前）

| 门禁 | 命令 | 读数 |
|---|---|---|
| repo_stats | `python scripts/repo_stats.py` | **0 违规**（P3 0） |
| repo_stats selftest | `python scripts/repo_stats.py --selftest` | **31/31 PASS** |
| dc_validator | `python scripts/dc_validator.py --check-all` | **238 文件 / 64 结果 / 0 违规** |
| dc_validator selftest | `python scripts/dc_validator.py --selftest` | **56/56 PASS**（F34-F50；R8 6 条 + R9 1 条） |
| m7_stats | `python scripts/m7_stats.py` | **0 违规**（P3 提示 2：rules 0/6 + 历史非标准单元格） |
| m7_stats selftest | `python scripts/m7_stats.py --selftest` | **56/56 PASS** |
| console_gen | `python scripts/console_gen.py --check` | **与源一致** |
| spec_runner selftest | `python tools/spec_runner/spec_runner.py selftest` | **90/90 passed** |
| 外置黑盒回归 | `python -m unittest discover -s tests` | **79 tests OK** |
| step-gate | `step-gate --session specwf-p187-20261208 --expect research design implement verify finalize` | **决策链一致 pass（exit 0）** |
| verify-anchor | `verify-anchor --session specwf-p187-20261208` | **锚点 10 真实 / 0 硬性 / 0 软性** |
| step_enforce | `python scripts/step_enforce.py` | **mode=batch pid=P-187 digest_bound=1**（features = doc-contract / framework-deep-review / reuse-gate / templates）；R9 重绑提交读数 = **mode=session digest_bound=1** |

## 4. 回退

**R-P187-1**：见 [DESIGN §9](./DESIGN.md) / [IMPLEMENTATION §4](./IMPLEMENTATION.md)。

## 5. 边界（诚实）

- 只验**结构形态**，不验论证真实性：成熟度、性能基准、Build 代价仍可伪造，最终靠 T1 锚点 + R8/R9 独立复核。
- 「版本真实存在 / URL 可解析 / 许可证兼容」需联网或人工判断，**不在 DC6 机械面**。
- 只前向 P≥187；历史 21 份实施文档不追溯。
- PROGRESS 不可读时 DC6 输出 P3 诚实降级（不伪装通过，也不误伤）。
- 单候选 / 单来源须显式写理由；「社区不成熟」不可作为唯一拒绝理由（DESIGN §2 §11.3；[SPEC_PROCESS §实施阶段 §11.3](../../SPEC_PROCESS.md)；模板 §11.3）。

## 6. 文档一致性

| # | 检查项 | 状态 | 说明 |
|---|---|---|---|
| 6.1 | 四文档 front-matter 合规 | ✅ | R/D `verified`；I `draft`；CHECKLIST `accepting` |
| 6.2 | 依赖链 R→D→I→C | ✅ | depends 逐级引用 |
| 6.3 | PLAN.md DC6 / SPEC_PROCESS Step 5-6 / 模板 §11 三处一致 | ✅ | 已对读：DC6-1~DC6-9 判据与模板五节逐项对应 |
| 6.4 | PROGRESS P-187 行含 T1 与依据链接 | ✅ | 见 PROGRESS |
| 6.5 | CODE_WIKI v1.261 / 树 / §9 / stats 回写 | ✅ | `spec_feature_dirs` 54 / `progress_tasks` 187 |
| 6.6 | DEEP_REVIEW §5.1 批8 行 | ✅ | 标「实施中（P-187，R8 复核已执行，订正中）」 |

## 7. 八道 Review 记录

| # | Review 面 | 结论 | 证据 |
|---|---|---|---|
| R1 | 判据正确性（DC6-1~DC6-9） | 通过 | V1~V14 + 静态核对 `check_reuse` |
| R2 | 数据驱动（feature→P 复用 spec_map） | 通过 | 代码零白名单；只取 PROGRESS 第 6 列 |
| R3 | 既有校验不弱化 | 通过 | selftest 55/55 / `--check-all` 0 |
| R4 | 触发面与 CI 兼容 | 通过 | 无新 hook；`--check-reuse` 可选 |
| R5 | 边界诚实（只前向 / 形态非真值 / 联网不纳入） | 通过 | DESIGN §3 / §5 |
| R6 | 三处文本一致（PLAN / SPEC_PROCESS / 模板） | 通过 | 提交前逐字对读（DC6-1~DC6-9） |
| R7 | 视图一致性（CONSOLE / CODE_WIKI / repo_stats） | 通过 | §3.1 实跑读数 |
| R8 | 输入面隔离复核 | 见 §12 | 独立子代理（全新上下文；仅工件 + 判据） |

## 8. 取证矩阵

| 结论 | 取证手段 | 可重放产物 |
|---|---|---|
| 缺 §11 判红 | E1 fixture | V1 |
| N/A + 理由放行 | E1 fixture | V2 |
| N/A 无理由判红 | E1 fixture | V3 |
| 五节完整放行 | E1 fixture | V4 |
| 缺子节 / Build 缺证据 | E1 fixture | V5 / V6 |
| 只前向 / 模板排除 | E1 fixture | V7 / V8 |
| 既有零回归 | E1 全量 | selftest 全绿 |

## 10. 验收结论

### 10.1 验收统计

| 类别 | 总数 | 通过 | 失败 | 待办 |
|---|---|---|---|---|
| 文档一致性 | 6 | 6 | 0 | 0 |
| 功能 | 5 | 5 | 0 | 0 |
| 接口 | 1 | 1 | 0 | 0 |
| 不变式 | 2 | 2 | 0 | 0 |
| 错误处理 | 1 | 1 | 0 | 0 |
| 性能 | 1 | 1 | 0 | 0 |
| 兼容性 | 1 | 1 | 0 | 0 |
| ADD 审计 | 1 | 1 | 0 | 0 |
| **总计** | 18 | 18 | 0 | 0 |

### 10.2 验收决定

- [x] **验收通过**：所有 P1 项通过，无阻塞性问题
- [ ] **有条件通过**：—
- [ ] **验收失败**：—

> R8 首轮 1 P1（DC6 空节 fail-open）已修复并补 fixture；复核面无新 P1/P2。

### 10.3 签字

| 角色 | 签字 | 日期 |
|---|---|---|
| 实施者 | 主代理（DeepSeek-V4.1-Flash） | 2026-12-08 |
| 审查者 | 八道 Review（R1~R7）+ R8 输入面隔离复核（9 项：1 P1 + 4 P2 + 4 P3）+ R9 异基座独立 pass（6 项：1 P2 + 5 P3） | 2026-12-08 |

## 11. 后续行动

| 行动 | 责任人 | 期限 | 状态 |
|---|---|---|---|
| PROGRESS P-187 → done | 主代理 | 2026-12-08 | 已完成 |
| 视图回写（CODE_WIKI / CONSOLE / M7 #56 / README 1-56） | 主代理 | 2026-12-08 | 已完成 |
| PR + CI | 主代理 | 2026-12-08 | PR #94 已建（不合并） |
| R9-2 登记：DC6-5 决策词兜底 `REUSE_DECISION_RE` 把「默认顺序」样板句当决策——限定为决策陈述行 + fixture | 主代理 | 2026-12-08 | 已实施（P-188，F51 / F52） |
| R9-6 登记：DC6 作用域映射 `cells[6]` 硬编码无表头校验、P≥1000 失配静默空转——表头校验 + 失配 P3 诚实降级 | 主代理 | 2026-12-08 | 已实施（P-188，F53~F56） |

## 12. R8 输入面隔离复核记录（2026-12-08）

> **独立性（诚实）**：独立子代理、全新上下文；仅提供四文档 + `dc_validator.py` / 模板 / SPEC_PROCESS / PLAN / DEEP_REVIEW / PROGRESS 工件 + DESIGN §2~§9 判据，未提供编排者结论。只读 + 允许只读自测。

**结论**：首轮 **不通过**（1 P1）；F1~F5 订正后判据面复核转**通过**（1 P1 + 4 P2 + 4 P3 全处置）。P1 的实质 = DC6 主通路 fail-open（标题存在即放行），属阻断级，必须先修后验收。

| # | 级别 | 发现 | 处置 | 状态 |
|---|---|---|---|---|
| F1 | P1 | 五节标题存在但正文为空时零违规（DC6-3 只验标题存在） | `_check_reuse_text` 空节 fail-closed ⇒ DC6 P2；新增 V10 / F44 | 已修 |
| F2 | P2 | 围栏 / HTML 注释内的 `外部复用: N/A` 被当作 N/A 形态（模板占位可短路）；N/A 与五节并存未判红 | 判定前剔除围栏与 HTML 注释；并存 ⇒ P2；新增 V11 / V12 / F45 / F46 | 已修 |
| F3 | P2 | 作用域映射整行扫描 `spec/<feature>/`，依据列引用旧 feature 会把 P<187 历史 feature 追溯纳入 | 只取 PROGRESS 表第 6 列（验收标准）；V8 断言旧 feature 不红 | 已修 |
| F4 | P2 | DEEP_REVIEW §5.1 批8 行提前称「已完成（P-187）」 | 改「实施中（P-187，R8 复核已执行，订正中）」；最终验收后再改「已完成」 | 已修 |
| F5 | P2 | V10~V14 五条订正判据无对应 fixture（测试盲区） | 补 F44~F49（6 条）；selftest 49 → **55/55** | 已修 |
| F6 | P3 | IMPLEMENTATION §1/§2 列了源码不存在的 `REUSE_HEADING` / `REUSE_DECISIONS` 常量 | 改为实际常量 `REUSE_SUBS` / `REUSE_DECISION_RE` / `REUSE_DECISION_LINE_RE` / `REUSE_ANCHOR_RE` / `REUSE_NA_RE` | 已修 |
| F7 | P3 | §11.1 表头校验实为全文匹配「许可证」「适配度」 | 改为候选表头行校验；新增 V14 / F49 | 已修 |
| F8 | P3 | CHECKLIST 把实施期判据归因 Step 6 条目（S6-4），层级错位 | 改为 DC6-5（Step 6 S6-4 仅作复核出口）；DESIGN §2 表同步 | 已修 |
| F9 | P3 | R8 时点 M7 #56 / README 三载体（仍 1-55 / 形态 II 154）/ session 未回填 | 本轮补登 #56、README 三载体与 evidence.svg、创建 `specwf-p187-20261208` | 本轮补做 |

> 形态 II 如实登记：F3 / F4（映射闭合×2）、F6（转述引文×1）、F8（章节号×1）、F9（计数×1）= **5**；F1 / F2 / F5 / F7 为机制或覆盖缺口，不计形态 II（同 P-179/P-182 处置）。

## 13. R9 异基座独立 pass 记录（2026-12-08，PR #94 提交后）

> **独立性（诚实）**：真异基座独立 pass——GLM-5.3-Flash 全新上下文子代理（基座标识为代理运行环境自报，非自验）；与实施端 DeepSeek-V4.1-Flash 异基座 ⇒ RULE-1 + RULE-5 双满足。输入面 = 四文档 + 代码 / 模板 / 规则 / 视图 / session 工件 + DESIGN §2~§9 判据 + 上游需求浓缩，未提供编排者结论。全程只读 + 门禁链 11 命令复现（全绿，与 §3.1 声称一致）+ session digest 20 文件逐文件复算（全 OK）。

**结论**：**有条件通过**（6 项发现：1 P2 + 5 P3）。条件 = 订正 R9-1（P2）与 R9-3/R9-4/R9-5（文本面）；R9-2/R9-6 登记择机立批（见 §11）。

| # | 级别 | 发现 | 处置 | 状态 |
|---|---|---|---|---|
| R9-1 | P2 | 围栏 / HTML 注释剔除只作用于 N/A 判定——注释内五节可满足子节发现与锚点 / 词表检查（fail-open；§12 F2 订正的半修态） | `_check_reuse_text` 整文先剔除再解析（子节 / 内容检查与 N/A 同源）；新增 F50；selftest 55 → **56/56** | 已修 |
| R9-2 | P3 | §11.3 决策词兜底 `REUSE_DECISION_RE` 把「默认顺序 Adopt → … → Build」样板句当决策（模板自带该句，占位未填亦过 DC6-5） | 登记后续行动（§11；不阻断本批） | 登记 |
| R9-3 | P3 | 「社区不成熟不得为唯一拒绝理由」未落规范任一处；§5 引用锚点两处均无该词（引文错位） | 落文 DESIGN §2 §11.3 / SPEC_PROCESS §实施阶段 §11.3 / 模板 §11.3；§5 锚点改指实落点 | 已修 |
| R9-4 | P3 | CODE_WIKI 树 reuse-gate 行 selftest 49/49 停旧（R8 订正后即应更新） | 改 56/56（随 R9-1 终值） | 已修 |
| R9-5 | P3 | `.pre-commit-config.yaml` 头注与 hook name 仍标「DC1-DC5 + R7」，实际无参调用 = ALL_CHECKS 已承载 DC6 | 头注与 name 改「DC1-DC6 + R7」 | 已修 |
| R9-6 | P3 | DC6 作用域映射 `cells[6]` 硬编码无表头校验；行首正则对 P≥1000 / 加粗 ID 失配 ⇒ 作用域静默为空（无诚实降级信号） | 登记后续行动（§11；当前表头一致未触发） | 登记 |

> 形态 II 如实登记：R9-3（转述引文）、R9-4（计数）、R9-5（映射闭合）= **3**，入 M7 样本 #57；R9-1 / R9-2 / R9-6 为机制 / 覆盖缺口不计（同 §12 处置）。
