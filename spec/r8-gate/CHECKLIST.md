# 审查验收 Checklist：批7 RULE-5 复核机械化（弱判据）

---

id: r8-gate-CHECKLIST
type: design
version: 1.0
status: accepting
date: 2026-12-08
depends: [r8-gate-IMPLEMENTATION, r8-gate-DESIGN]
upstream: null

---

> **Feature**: r8-gate（P-186 / 批7 · T1）
> **基于实施**: [IMPLEMENTATION.md](./IMPLEMENTATION.md)
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **验收口径**: 静态项 = 只读核对；动态项 = 实跑读数（2026-12-08）

## 1. 验收项

| # | 类别 | 验收项 | 判据 | 状态 |
|---|---|---|---|---|
| C1 | 功能 | T1 + 样本 → pass | M7 §1 行含 `P-186` 与「输入面隔离」→ exit 0 | 通过 |
| C2 | 功能 | T1 + 无样本 → 红 | 无样本行 → exit 1，消息含关键词 | 通过 |
| C3 | 功能 | T3 不要求 | T3 批无样本 → pass | 通过 |
| C4 | 功能 | 只前向 | P-185 T1 无样本 → pass（< 186） | 通过 |
| C5 | 功能 | fail-closed | M7 节缺失 / 表行缺失 → 空样本 → T1 红（代码只读核对） | 通过 |
| C6 | 回归 | 既有用例零回归 | `test_batch_binding` 34 → 39 全绿；digest / 档位 / 维护模式不变 | 通过 |
| C7 | 兼容性 | 触发面不变 | pre-commit 仍 `step-enforce` 单 hook；无新 hook / 无新参数 | 通过 |
| C8 | 卫生 | 不新增 RULE / 不改 DC1-DC5 / 不改 session 契约 | 只改 RULE-5 承载字段；runner 零改动 | 通过 |
| C9 | 文档 | 承诺闭环 | DEEP_REVIEW §5.1「待 ≥3 样本后再议机械化」→ 已实施（P-186） | 通过 |
| C10 | 文档 | 视图一致 | PROGRESS 186 / CODE_WIKI v1.260 / CONSOLE / M7 #54 / README 1-54 | 通过 |

## 2. 统计

| 类别 | 通过 | 未验证 | 失败 |
|---|---|---|---|
| 静态（只读） | 4（C5 / C7 / C8 / C9） | — | 0 |
| 动态（实跑） | 6（C1 / C2 / C3 / C4 / C6 / C10） | — | 0 |
| 独立复核（R8） | 1（5 项发现订正，经 R9 异基座复验） | — | 0 |
| 异基座独立 pass（R9） | 1（4 项 P3 订正） | — | 0 |

> C1~C10 共 10 项 = 静态 4 + 动态 6；R8 / R9 为额外独立复核 2 项。

## 3. F5 红 / 绿读数

- **红（改动前基线）**：`step_enforce` 不读 M7；T1 批无「输入面隔离」样本仍通过；`test_batch_binding` = 34 用例。
- **绿（2026-12-08 实跑）**：
  - 5 个新用例全绿；`python -m unittest tests.test_batch_binding` → **39 tests OK**；
  - 完整门禁链读数见 §3.1。
- 缺项的唯一合法状态 = **未验证**；不得以「已确认」替代。

### 3.1 门禁链读数（2026-12-08 提交前）

| 门禁 | 命令 | 读数 |
|---|---|---|
| repo_stats | `python scripts/repo_stats.py` | **0 违规**（P3 0） |
| repo_stats selftest | `python scripts/repo_stats.py --selftest` | **31/31 PASS** |
| dc_validator | `python scripts/dc_validator.py --check-all` | **234 文件 / 64 结果 / 0 违规** |
| m7_stats | `python scripts/m7_stats.py` | **0 违规**（P3 提示 2：rules 0/6 + 历史非标准单元格） |
| m7_stats selftest | `python scripts/m7_stats.py --selftest` | **56/56 PASS** |
| console_gen | `python scripts/console_gen.py --check` | **与源一致** |
| spec_runner selftest | `python tools/spec_runner/spec_runner.py selftest` | **90/90 passed** |
| 外置黑盒回归 | `python -m unittest discover -s tests` | **79 tests OK** |
| step-gate | `step-gate --session specwf-p186-20261208 --expect research design implement verify finalize` | **决策链一致 pass（exit 0）** |
| verify-anchor | `verify-anchor --session specwf-p186-20261208` | **锚点 12 真实 / 0 硬性 / 0 软性** |
| step_enforce | `python scripts/step_enforce.py` | **mode=batch pid=P-186 digest_bound=1** |

## 4. 回退

**R-P186-1**：见 [IMPLEMENTATION.md §4](IMPLEMENTATION.md) / [DESIGN.md §6](DESIGN.md)。

## 5. 边界（诚实）

- 只验**登记存在性**，不验审查者真异构 / 真独立；伪造 M7 行可绕过（已属账本纪律违规）。
- 词表固定为「输入面隔离」；改名须同批改常量与规则文本。
- 样本行须显式写 P 号；只写批次名不识别。
- M7 节缺失 / 损坏时 fail-closed，可能误伤 T1 提交（m7_stats hook 通常先拦格式问题）。
- 只前向：P < 186 的历史 T1 批不追溯。

## 6. 文档一致性

| # | 检查项 | 状态 | 说明 |
|---|---|---|---|
| 6.1 | 四文档 front-matter 合规 | ✅ | R/D `verified`；I `draft`；CHECKLIST `accepting` |
| 6.2 | 依赖链 R→D→I→C | ✅ | depends 逐级引用 |
| 6.3 | DEEP_REVIEW §5 P1-5 / §5.1 批7 标「已实施（P-186）」 | ✅ | 见 DEEP_REVIEW 回写 |
| 6.4 | PROGRESS P-186 行含 T1 与依据链接 | ✅ | 见 PROGRESS |
| 6.5 | CODE_WIKI v1.260 / 树 / §9 / stats 回写 | ✅ | `spec_feature_dirs` 53 / `progress_tasks` 186 |
| 6.6 | SPEC_PROCESS RULE-5 承载字段与映射表一致 | ✅ | `step-enforce` + 弱判据注记 |

## 7. 八道 Review 记录

| # | Review 面 | 结论 | 证据 |
|---|---|---|---|
| R1 | 判据正确性（T1 / P≥186 / 样本匹配） | 通过 | 5 用例 + 静态核对 `_verify_independent_review` |
| R2 | 数据驱动（样本只在 M7、档位只在 P 行） | 通过 | 代码零白名单 |
| R3 | 既有校验不弱化 | 通过 | `test_batch_binding` 39/39；digest / 档位 / 维护模式不变 |
| R4 | 触发面与 CI 兼容 | 通过 | 无新 hook；`step-enforce` 入口不变 |
| R5 | 边界诚实（只前向 / fail-closed / 伪独立不可防） | 通过 | DESIGN §2 / §5；CHECKLIST §5 |
| R6 | 规则文本与映射表一致 | 通过 | RULE-5 承载门禁 / 替代纪律逐字比对 |
| R7 | 视图一致性（CONSOLE / CODE_WIKI / repo_stats） | 通过 | 提交前 `console_gen --check` 一致 + `repo_stats` 0（§3.1 实跑读数） |
| R8 | 输入面隔离复核 | 见 §12 | 独立子代理（全新上下文；仅工件 + 判据） |
| R9 | 异基座独立 pass（GLM-5.3-Flash 全新上下文子代理） | 通过 | §13；4 项 P3 订正 |

## 8. 取证矩阵

| 结论 | 取证手段 | 可重放产物 |
|---|---|---|
| T1 无样本判红 | E1 fixture | `test_r8_t1_without_sample_fails` |
| T1 有样本放行 | E1 fixture | `test_r8_t1_with_sample_passes` |
| T3 / P<186 跳过 | E1 fixture | 对应用例 |
| 既有零回归 | E1 全量 | `test_batch_binding` 39/39 |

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

### 10.3 签字

| 角色 | 签字 | 日期 |
|---|---|---|
| 实施者 | 主代理（DeepSeek-V4.1-Flash） | 2026-12-08 |
| 审查者 | 九道 Review（R1~R7 静态/动态 + R8 输入面隔离复核 + R9 异基座独立 pass） | 2026-12-08 |

## 11. 后续行动

| 行动 | 责任人 | 期限 | 状态 |
|---|---|---|---|
| PROGRESS P-186 → done | 主代理 | 2026-12-08 | ✅ |
| 视图回写（CODE_WIKI / CONSOLE / M7 #54） | 主代理 | 2026-12-08 | ✅ |
| PR #93 + CI | 主代理 | 2026-12-08 | ✅（首跑 verify pass 1m44s；R9 收尾批同链复跑） |

## 12. R8 输入面隔离复核记录（2026-12-08）

> **独立性（诚实）**：独立子代理、全新上下文；仅提供四文档 + 代码 / 规则 / 测试 / 回写工件 + DESIGN §2~§6 判据，未提供编排者结论。只读 + 允许只读自测。

| # | 发现 | 级别 | 处置 | 状态 |
|---|---|---|---|---|
| 1 | CONSOLE 未重生成（仍 P 行 18 / feature 52） | P1 | `console_gen --stage` 重生成；§3.1 核对 | 已订正 |
| 2 | §2/§10 在 R8 完成前已计「R8 通过」并签验收，§12 却称待回填 | P2 | §2 R8 行改「1（有发现，已订正）」；§3.1 填实跑读数；本表回填 | 已订正 |
| 3 | CODE_WIKI 第 80/752 行仍写样本 1-52 / 形态 II 144（P-185 遗留） | P2 | 更新为 1-54 / 151；`facade_baseline` 同步 54 / 151 | 已订正 |
| 4 | DEEP_REVIEW §5.1「不改 RULE-5」与新批7 行字面冲突 | P3 | 改「已机械化（P-186）」+ 弱判据边界说明 | 已订正 |
| 5 | 测试缺 P-1860 边界；M7 读工作树与 digest 读 index 不一致 | P3 | 增 `test_r8_pid_superstring_fails`（39/39）；`_read_m7_text` 改读 index | 已订正 |

**合计**：5 项（1 P1 / 2 P2 / 2 P3），全部订正；形态 II 计数 4（计数×2 / 映射闭合×2）入 M7 #54。

**剩余边界（诚实）**：只验登记存在性；「有词无 P 号」「M7 §1 节缺失」无专用 fixture（后者 fail-closed 由代码只读核对）；真独立性不可由本判据证明。

## 13. 异基座独立 pass 记录（2026-12-08，R9）

> **独立性（诚实）**：审查子代理 GLM-5.3-Flash、全新上下文，与实施端 DeepSeek-V4.1-Flash 异基座 ⇒ RULE-1 + RULE-5 双满足（M7 #55）；输入面 = 四文档 + 16 文件改动 + DESIGN 判据，未提供编排者结论；只读 + 只读自测（CI 模式 `--base 03368dd^` 等价复现 §3.1 全链读数）。未覆盖面：stage 态本地模式未重现（以 CI 模式替代）、digest 未逐一手算（依赖工具重数 + 39/90 用例背书）、CI workflow 源码未读（只看 checks 结果）。

| # | 发现 | 级别 | 处置 |
|---|---|---|---|
| 1 | DESIGN R-P186-1 ②「无 4 个 R8 用例」实为 5（V4b 系 R8 订正增补后回退条款未同步） | P3 | 改「5 个（V1/V2/V3/V4/V4b）」 |
| 2 | evidence.svg 底部日期注停 2026-12-06，大数字已更新为 12-08 | P3 | 改 2026-12-08（随 M7 #55 视图刷新） |
| 3 | §2「1（有发现，已订正）」置于未验证列，列语义与注记错位 | P3 | 移入通过列并注「经 R9 复验」 |
| 4 | maintenance/session-progress 排除仅一行带过，依赖的 `resolve()` 结构与 whitespace-only 扫描面未落档 | P3 | DESIGN §3 补排除面论证 + 既有缺口登记 |

**合计**：4 项（4 P3），全部订正；形态 II 3（计数×1 / 数值常量×1 / 映射闭合×1）入 M7 #55。审查结论：**通过**。
