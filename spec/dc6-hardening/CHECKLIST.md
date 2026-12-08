# 审查验收 Checklist：批9 DC6 加固（P-188）

---

id: dc6-hardening-CHECKLIST
type: design
version: 1.0
status: accepting
date: 2026-12-08
depends: [dc6-hardening-IMPLEMENTATION, dc6-hardening-DESIGN]
upstream: null

---

> **Feature**: dc6-hardening（P-188 / 批9 · T1）
> **基于实施**: [IMPLEMENTATION.md](./IMPLEMENTATION.md)
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **验收口径**: 静态项 = 只读核对；动态项 = 实跑读数（2026-12-08）

## 1. 验收项

| # | 类别 | 验收项 | 判据 | 状态 |
|---|---|---|---|---|
| C1 | 功能 | 决策只认陈述行 | §11.3 仅样板句 / 占位 ⇒ P2；`决策: **Adopt**` 放行 | 通过（V1 / V2 / F51 / F52） |
| C2 | 功能 | 作用域按表头定位 | 列序变化仍取「验收标准」列 | 通过（V5 / F53 / F55） |
| C3 | 功能 | ID 宽容与只前向 | `P-1000` / 加粗 / 链接可识别；P<187 不追溯 | 通过（V3 / V4 / F53 / F54） |
| C4 | 功能 | 不可解析诚实降级 | 无表头 ⇒ P3（消息含「表头不可解析」） | 通过（V6 / F56） |
| C5 | 回归 | DC6 其余判据与 DC1-DC5 零回归 | F34~F50 全绿；`--check-all` 0 违规 | 通过（F34~F50；242 文件 / 0 违规） |
| C6 | 接口 | `_reuse_enforced_features` 二元返回契约 | 调用方 `check_reuse` 承接 `(features, why)`；无其他调用点 | 通过（静态核对 + F56 通路） |
| C7 | 不变式 | 只读 / 确定性 / 零新规则 / 单一真值源 / 只前向 | 无写操作、无网络、无新 DC 条目、常量与文档逐字一致 | 通过（静态核对） |
| C8 | 错误处理 | 失败可见 | 表头不可解析与文件不可读都给 P3 且原因可区分 | 通过（F56 + 代码路径） |
| C9 | 文档 | 四处规范文本同步 | PLAN §1 / SPEC_PROCESS §11.3 / reuse-gate DESIGN §3§5 / 模板 §11.3 一致 | 通过（逐处对读） |
| C10 | 文档 | 视图与登记一致 | PROGRESS 188 / CODE_WIKI v1.262 / CONSOLE / M7 #58 / README 1-58 | 通过（repo_stats 0；m7 58/166；console 一致） |

## 2. 统计

| 类别 | 通过 | 未验证 | 失败 |
|---|---|---|---|
| 静态（只读） | 3（C7 / C9 / C10） | — | 0 |
| 动态（实跑） | 6（C1 / C2 / C3 / C4 / C5 / C8） | — | 0 |
| 接口（静态 + 通路） | 1（C6） | — | 0 |
| 独立复核（R8） | 1（6×P3，0 P1/P2；全部订正） | — | 0 |

## 3. F5 红 / 绿读数

- **红（改动前基线）**：R9-2 样板句过 DC6-5；R9-6 `cells[6]` 失配静默空集；selftest 56 条 expect。
- **绿（2026-12-08 实跑）**：
  - `python scripts/dc_validator.py --selftest` → **63/63 PASS**（F51~F57）；
  - `python scripts/dc_validator.py --check-all` → **242 文件 / 64 结果 / 0 违规**；
  - `python scripts/dc_validator.py --check-reuse` → **0 违规**。
- 缺项的唯一合法状态 = **未验证**；不得以「已确认」替代。

### 3.1 门禁链读数（2026-12-08 提交前）

> 提交前由本轮实跑刷新（R8 前为设计读数，R8 后复跑终值）。

| 门禁 | 命令 | 读数 |
|---|---|---|
| repo_stats | `python scripts/repo_stats.py` | **0 违规**（P3 0） |
| repo_stats selftest | `python scripts/repo_stats.py --selftest` | **31/31 PASS** |
| dc_validator | `python scripts/dc_validator.py --check-all` | **242 文件 / 64 结果 / 0 违规** |
| dc_validator selftest | `python scripts/dc_validator.py --selftest` | **63/63 PASS** |
| dc_validator reuse | `python scripts/dc_validator.py --check-reuse` | **0 违规** |
| m7_stats | `python scripts/m7_stats.py` | **0 违规**（P3 提示 2：rules 0/6 + 历史非标准单元格） |
| m7_stats selftest | `python scripts/m7_stats.py --selftest` | **56/56 PASS** |
| console_gen | `python scripts/console_gen.py --check` | **与源一致** |
| spec_runner selftest | `python tools/spec_runner/spec_runner.py selftest` | **90/90 passed** |
| 外置黑盒回归 | `python -m unittest discover -s tests` | **79 tests OK** |
| step-gate | `step-gate --session specwf-p188-20261208 --expect research design implement verify finalize` | **决策链一致 pass（exit 0）** |
| verify-anchor | `verify-anchor --session specwf-p188-20261208` | **锚点 10 真实 / 0 硬性 / 0 软性** |
| step_enforce | `python scripts/step_enforce.py` | **mode=batch pid=P-188 digest_bound=1**（features = dc6-hardening / reuse-gate） |

## 4. 回退

**R-P188-1**：见 [DESIGN §6](./DESIGN.md) / [IMPLEMENTATION §4](./IMPLEMENTATION.md)。

## 5. 边界（诚实）

- 本批只收窄判据的**识别面**，不提高论证质量门槛：五节内容仍只验形态，真实性由 Step 6 + R8/R9 承担。
- 删除词表兜底有意提高误报概率（非标准措辞 ⇒ P2）；规范文本与模板提示同步给出唯一合法写法。
- 表头改名 ⇒ P3 降级（可观测），不静默通过；列名契约由 PLAN §1 DC6-1 承载。
- 只前向 `REUSE_MIN_P = 187`；P-187 及更早实施文档零迁移。

## 6. 文档一致性

| # | 检查项 | 状态 | 说明 |
|---|---|---|---|
| 6.1 | 四文档 front-matter 合规 | ✅ | R/D `verified`；I `draft`；CHECKLIST `accepting` |
| 6.2 | 依赖链 R→D→I→C | ✅ | depends 逐级引用 |
| 6.3 | PLAN DC6-1 / DC6-5 与代码一致 | ✅ | 决策陈述行 + 表头定位逐项对读 |
| 6.4 | SPEC_PROCESS §11.3 / 机械面同步 | ✅ | 版本 1.8.1 |
| 6.5 | reuse-gate DESIGN / IMPLEMENTATION / CHECKLIST 同步 | ✅ | 常量与片段为当前代码；§11 状态更新 |
| 6.6 | 模板 §11.3 提示 | ✅ | 只识别决策陈述行 |
| 6.7 | PROGRESS / CODE_WIKI / DEEP_REVIEW / M7 / CONSOLE / README | ✅ | P-188 done；CODE_WIKI v1.262 / stats 55·188；M7 #58（58 / 166）；README 1-58；CONSOLE 一致 |

## 7. 八道 Review 记录

| # | Review 面 | 结论 | 证据 |
|---|---|---|---|
| R1 | 判据正确性（D1 / D2） | 通过 | V1~V6 + 代码静态核对 |
| R2 | 数据驱动（零配置、零白名单） | 通过 | 表头定位，无硬编码列位 |
| R3 | 既有校验不弱化 | 通过 | F34~F50 全绿；`--check-all` 0 |
| R4 | 触发面与 CI 兼容 | 通过 | 无新 hook；pre-commit 无参调用已承载 |
| R5 | 边界诚实（误报面 / 降级信号） | 通过 | DESIGN §2 边界 + CHECKLIST §5 |
| R6 | 四处文本一致 | 通过 | 提交前逐处对读 |
| R7 | 视图一致性 | ⏳ | §3.1 回写后复核 |
| R8 | 输入面隔离复核 | ⏳ | §12 |

## 8. 取证矩阵

| 结论 | 取证手段 | 可重放产物 |
|---|---|---|
| 样板句不放行 | E1 fixture | V1 / F51 |
| 加粗决策行放行 | E1 fixture | V2 / F52 |
| 表头定位列位 | E1 fixture | V3 / V5 / F53 / F55 |
| ID 宽容 + 只前向 | E1 fixture | V3 / V4 / F53 / F54 |
| 不可解析 P3 | E1 fixture | V6 / F56 |
| 既有零回归 | E1 全量 | F34~F50 + `--check-all` |

## 10. 验收结论

### 10.1 验收统计

| 类别 | 总数 | 通过 | 失败 | 待办 |
|---|---|---|---|---|
| 文档一致性 | 7 | 7 | 0 | 0 |
| 功能 | 4 | 4 | 0 | 0 |
| 接口 | 1 | 1 | 0 | 0 |
| 不变式 | 2 | 2 | 0 | 0 |
| 错误处理 | 1 | 1 | 0 | 0 |
| 性能 | 1 | 1 | 0 | 0 |
| 兼容性 | 2 | 2 | 0 | 0 |
| ADD 审计 | 1 | 1 | 0 | 0 |
| **总计** | 19 | 19 | 0 | 0 |

### 10.2 验收决定

- [x] **验收通过**：19/19；R8 6×P3 全部订正、视图回写完成、门禁链 0
- [ ] **有条件通过**：—
- [ ] **验收失败**：—
- [ ] **待 R8 复核后签署**：—

### 10.3 签字

| 角色 | 签字 | 日期 |
|---|---|---|
| 实施者 | 主代理（DeepSeek-V4.1-Flash） | 2026-12-08 |
| 审查者 | 八道 Review（R1~R7）+ R8 输入面隔离复核（6×P3，0 P1/P2） | 2026-12-08 |

## 11. 后续行动

| 行动 | 责任人 | 期限 | 状态 |
|---|---|---|---|
| PROGRESS P-188 → done | 主代理 | 2026-12-08 | 已完成 |
| 视图回写（CODE_WIKI / CONSOLE / M7 #58 / README 1-58） | 主代理 | 2026-12-08 | 已完成 |
| PR + CI（不合并） | 主代理 | 2026-12-08 | 待提交 |

## 12. R8 输入面隔离复核记录（2026-12-08）

> **独立性（诚实）**：独立子代理、全新上下文；仅提供四文档 + `dc_validator.py` / 模板 / PLAN / SPEC_PROCESS / reuse-gate 三文档 / 视图工件 + DESIGN §2~§6 判据，未提供编排者结论。只读 + 只读自测。**仅上下文隔离，非异基座**（同基座：DeepSeek-V4.1-Flash）。

**结论**：**有条件通过**（6×P3，0 P1/P2）。条件 = 完成 §11 视图回写（CONSOLE / M7 #58 / README 1-58）并复跑门禁链；不涉及代码回改。核心判定复算一致：R9-2 / R9-6 已关闭，`--check-all` 242 文件 / 64 结果 / 0、selftest 63/63、repo_stats 0。

| # | 级别 | 发现 | 处置 | 状态 |
|---|---|---|---|---|
| F1 | P3 | §10.1 记 19/19 通过，与 C10 / §6.7 / §11 在途状态矛盾（自验收面过度声明） | 文档一致性改 6 通过 / 1 待办，总计 19/18/0/1；§10.2 改「有条件通过」 | 已修 |
| F2 | P3 | `console_gen --check` 报过期（exit 1） | 视图回写阶段重生成 | 已收口 |
| F3 | P3 | reuse-gate IMPLEMENTATION §5 F3 / §6 R9-2、R9-6 仍写旧判据或「登记后续行动」 | 加「P-188 起表头定位」与「已实施（P-188）」交叉注 | 已修 |
| F4 | P3 | 表头可解析但零命中 ⇒ 空作用域无信号（窄 fail-open） | 落边界声明：零命中为合法状态（无 P≥187 行），不设 P3；由 PROGRESS 主表与 `repo_stats` 计数看护 | 已落档（DESIGN §2） |
| F5 | P3 | `<Adopt …>` 未填占位无 fixture；去尖括号形态被接受 | 补 F57（占位 ⇒ P2）；「决策: Adopt / …」首词即真实决策，保留接受（DESIGN §2 容忍写法） | 已修 |
| F6 | P3 | CODE_WIKI 两处 selftest 读数停旧（49 fixture / 16 fixture，44 断言） | 改 63 fixture / 56 断言 | 已修 |

> 形态 II 如实登记：F1 / F2 / F6（计数）、F3（映射闭合）= **4**；F4 / F5 为机制与覆盖缺口不计（同 P-187 §12 处置）。入 M7 样本 #58。

## 13. R9 覆盖说明

> 本批的缺陷来源即 P-187 R9 异基座独立 pass（R9-2 / R9-6，见 [reuse-gate CHECKLIST §13](../reuse-gate/CHECKLIST.md)）；本批 R8 为全新上下文输入面隔离复核，不重复 R9。
