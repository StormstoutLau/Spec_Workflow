# 设计文档：批8 实施复用门禁（P-187）

---

id: reuse-gate-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-08
depends: [reuse-gate-RESEARCH, SPEC-PROCESS, doc-contract-refactor]
upstream: null

---

> **Feature**: reuse-gate（P-187 / 批8 · T1）
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **判档**: **T1**——改动路径含 `scripts/dc_validator.py`（Layer-1 路径集）；另改 DC 契约定义（`spec/doc-contract/PLAN.md`，强制升级条款第 2 条「修改 DC1-DC5 契约定义」→ 本批扩为 DC6）。不新增 RULE 编号、不改 RULE-1~6、不改 session 契约。

## 1. 设计目标

给 IMPLEMENTATION 文档一个**固定的外部复用论证形态**，并把其中可机械识别的子集做成 DC6 结构校验；同时给 Step 6 增加七条复核项（人工 + 证据出口）。**只前向**：P ≥ 187 的新 feature 实施文档适用，历史 21 份不追溯。

## 2. 五节形态（D1）

IMPLEMENTATION.md 新增一节 **`## 11. 外部复用证据`**（保持既有 §1~§10 编号不变，追加 §11），二选一：

**形态 A：N/A（无外部复用）**

```text
## 11. 外部复用证据

> 外部复用: N/A（理由：<非空理由>）
```

**形态 B：完整五节**

| 子节 | 必须内容 | 机械检查（DC6） |
|---|---|---|
| §11.1 外部方案扫描 | ≥2 个候选（仓库/包、版本或 commit、许可证、维护状态、成熟度证据、适配度）；单候选须写「单候选」+「理由」 | 候选表行 ≥2 或「单候选」+「理由」；表头含「许可证」「适配度」 |
| §11.2 算法/源码级锚点 | `repo@commit/path#Lx-Ly` 或「函数/类名 + 版本」；输入输出、复杂度、边界、错误处理、并发/平台约束、测试向量 | 匹配 `@[0-9a-f]{7,40}` 或 `#L\d+`；含「复杂度」 |
| §11.3 复用决策 | Adopt / Adapter / Fork / Build 四选一；默认顺序 Adopt→Adapter→Fork→Build；Build 须六条件之一 + 「为何不用成熟方案」+ 代价；每个被拒候选写「拒绝理由」+「代价」（「社区不成熟」不得为唯一理由） | 决策词 ∈ 四词；Build ⇒ 两关键词；出现「拒绝」⇒ 两关键词 |
| §11.4 集成与回退 | 版本 pin、API 映射、适配层边界、失败回退、升级路径、安全/许可证检查 | 含「回退」「升级路径」 |
| §11.5 验证锚点 | 复用上游测试 / golden vector；Fork 须列补丁清单与向上游回馈计划 | 含「golden vector」/「上游测试」/「补丁清单」任一 |

**触发条件**：仅当批次引入或变更外部依赖、上游代码、协议/算法、第三方服务，或做 Fork/Adapter 时使用形态 B；否则使用形态 A（N/A + 理由）。**纯仓内改动亦须写形态 A**——形式强制，但不要求填充不存在的论证。

## 3. DC6 判据（D2）

| # | 判据 | 结果 |
|---|---|---|
| DC6-1 | 作用域（只前向）：`spec/<feature>/IMPLEMENTATION.md` 且 feature 关联 P≥187；`spec/templates/**` 排除；PROGRESS 不可读 ⇒ P3 诚实降级 | 范围外 skip |
| DC6-2 | 二形态：存在 `## …外部复用证据` 节 + ① `外部复用: N/A（理由：<非空>）` 或 ② 五节 | 缺节 / N/A 无理由 / 形态并存 ⇒ **P2** |
| DC6-3 | 五节：外部方案扫描 / 源码级锚点 / 复用决策 / 集成与回退 / 验证锚点 | 缺任一或空节 ⇒ **P2**（消息列缺失项） |
| DC6-4 | §11.1 候选表行 ≥2，或含「单候选」+「理由」；表头含「许可证」「适配度」 | 不满足 ⇒ **P2** |
| DC6-5 | §11.3 决策词 ∈ {Adopt, Adapter, Fork, Build}；Build ⇒ 含「为何不用成熟方案」+「代价」；出现「拒绝」⇒ 含「拒绝理由」+「代价」 | 不满足 ⇒ **P2** |
| DC6-6 | §11.2 含锚点形态（`@<7-40 hex>` 或 `#L<数字>`）且含「复杂度」 | 不满足 ⇒ **P2** |
| DC6-7 | §11.4 含「回退」与「升级路径」 | 不满足 ⇒ **P2** |
| DC6-8 | §11.5 含「golden vector」/「上游测试」/「补丁清单」任一 | 不满足 ⇒ **P2** |
| DC6-9 | 违规等级：结构违规 = **P2**（阻断提交）；只验形态，不验论证真实性 | 记录等级 |

**诚实边界**：

- 只验证**结构形态**，不验证论证真实性；「许可证兼容」「版本存在」「上游源码一致」仍由 Step 6 人工复核 + R8/R9 独立复核。
- 围栏与 HTML 注释内容**不参与任何形态判定**（R9 F1 订正：N/A、子节发现、词表与锚点检查整文先剔除再解析——注释内五节不满足 DC6-3/4/5/7/8）。
- 只前向：`REUSE_MIN_P = 187`；P < 187 的 feature 跳过（历史 21 份零迁移）。
- PROGRESS 不可读时 DC6 不执行并输出 **P3 诚实降级**（不伪装通过，也不误伤）。
- 与 F1-F5 的关系：F1-F5 不变；F4 的「≥3 外部引用建表」在 Step 2，DC6 的 §11.1 是**实施阶段的复用决策表**，两者不互相替代。

## 4. Step 6 复核七条（D4）

| # | 复核项 | 证据出口 |
|---|---|---|
| S6-1 | 外部锚点 URL + commit/tag + 路径/行号可解析（仓内用 `verify-anchor`；外仓人工回读） | §11.2 锚点表 + 复核记录 |
| S6-2 | 依赖版本在 npm/PyPI/GitHub Release 真实存在 | 查询命令 + 日期 + 版本号 |
| S6-3 | ≥3 条外部引用建 F4 表 | §文献/引用验证表（复用 F4 形态） |
| S6-4 | 每个 Build 决策有「为何不用成熟方案」证据与代价表 | §11.3 |
| S6-5 | 许可证兼容（含传递依赖） | §11.1 许可证列 + 结论 |
| S6-6 | 算法声明与上游源码一致，不接受只引用博客（T4 只作线索） | T1 锚点 + 回读记录 |
| S6-7 | 上游测试/golden vector、回退点、升级路径明确 | §11.5 / §11.4 |

**时序纪律**：七条必须在**实施文档完稿后**执行并贴读数；禁止预填「通过」（RULE-1 时序独立 + P-185 提前签收教训）。

## 5. 只前向与映射（D3）

- `REUSE_MIN_P = 187`；feature→P 映射**只取 PROGRESS 表第 6 列（验收标准）**的 `spec/<feature>/` 链接，不整行扫描——依据列常引用上游旧 feature（A-33 实证），整行扫描会把历史 feature 追溯纳入。列位以 PROGRESS 表头为准，代码零白名单。
- 同一 feature 只要有一条 P ≥ 187 的行即纳入（新 feature 即如此）；历史 feature 的旧行 < 187 ⇒ 跳过。
- 回退 = 常量置哨兵值（如 9999）⇒ DC6 整体降为观察（无红、零其他行为变更）。

## 6. 模板与规则同步（D5）

| 落点 | 改动 |
|---|---|
| `spec/templates/IMPLEMENTATION_TEMPLATE.md` | 追加 §11（N/A 与完整五节两形态占位） |
| `spec/templates/DECISION_MATRIX_TEMPLATE.md` | 增指针：复用决策用 IMPLEMENTATION §11.3 表（不复制） |
| `SPEC_PROCESS.md` | Step 5 增五节条款；Step 6 增七条；§规则登记映射表增 DC6 行；版本 1.7.9 → 1.8.0 |
| `spec/doc-contract/PLAN.md` | §1 增 DC6 定义；§0 增 v2.0 行 |
| `scripts/dc_validator.py` | 新增 `check_reuse` + `ALL_CHECKS` 增 `reuse` + `--check-reuse`；selftest 增 fixture |
| `CODE_WIKI.md` | v1.261 banner + 树 / §9 / stats（feature 54 / P 187） |

## 7. 测试设计

| # | 用例 | 期望 |
|---|---|---|
| V1 | 新 feature（P≥187）缺 §11 | P2 |
| V2 | N/A + 理由 | 0 违规 |
| V3 | N/A 无理由 | P2 |
| V4 | 完整五节合规 | 0 违规 |
| V5 | 缺一个子节 | P2（消息列缺失项） |
| V6 | Build 决策缺「为何不用成熟方案」/「代价」 | P2 |
| V7 | 旧 feature（P<187）缺 §11 | skip |
| V8 | `spec/templates/**` | skip |
| V9 | 候选仅 1 行且无「单候选」理由 | P2 |
| V10 | 五节标题存在但正文为空 | P2（R8 订正：空节 fail-closed） |
| V11 | 围栏内 `外部复用: N/A` | 不短路，按完整形态判 |
| V12 | N/A 与五节并存 | P2（形态并存） |
| V13 | Build 缺「代价」/ 被拒候选缺「代价」 | P2 |
| V14 | 候选表头缺「许可证」 | P2 |

## 8. 不变式

- **I-1 只读**：DC6 只读文件与 PROGRESS，不写任何文件。
- **I-2 确定性**：无时间态；同日重跑同结果。
- **I-3 零新 RULE**：DC6 是文档契约，不新增 RULE 编号。
- **I-4 单一真值源**：feature→P 复用 `spec_map`；形态定义以本 DESIGN 为准，模板只给占位。
- **I-5 不弱化**：DC1-DC5 / R7 / R8 判据零改动。
- **I-6 只前向**：`REUSE_MIN_P=187`；历史文档不追溯。

## 9. 回退

**R-P187-1**：`git revert` 本批后应回到——① `dc_validator` 无 `check_reuse` / `REUSE_MIN_P` / `reuse` 检查项与 fixture；② IMPLEMENTATION 模板回 §10 结尾；③ DECISION_MATRIX 指针删除；④ SPEC_PROCESS 回 v1.7.9（Step 5/6 条款与映射表 DC6 行删除）；⑤ PLAN.md 回 v1.9.2（DC6 节与 v2.0 行删除）；⑥ DEEP_REVIEW 批8 行删除；⑦ PROGRESS P-187 行删除 / CODE_WIKI 回 v1.260 / CONSOLE 重生成；⑧ M7 样本 #56 删除并 `m7_stats --write`；⑨ README 三载体回 1-55 / 154；⑩ 删除 `spec/reuse-gate/` 与 `specwf-p187-20261208.jsonl`。
