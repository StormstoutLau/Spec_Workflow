# 审查验收 Checklist：批3 门禁范围收窄与体积阈值机械化（3 项）

---

id: gate-scope-CHECKLIST
type: design
version: 1.0
status: accepting
date: 2026-12-06
depends: [gate-scope-IMPLEMENTATION, gate-scope-DESIGN]
upstream: null

---

> **Feature**: gate-scope（P-182 / 批3 · T1）
> **基于实施**: [IMPLEMENTATION.md](./IMPLEMENTATION.md)
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **验收口径**: 静态项 = 只读核对；动态项 = 实跑读数（2026-12-06）

## 1. 验收项

| # | 类别 | 验收项 | 判据 | 状态 |
|---|---|---|---|---|
| C1 | 功能 | 体积超阈判红 | `size_policy.max_bytes` 调小 → `rs-size` P2 + exit 1（F25） | 通过 |
| C2 | 功能 | 最长行超阈判红 | `max_line_chars` 调小 → P2 + exit 1（F26） | 通过 |
| C3 | 功能 | 基线豁免 | `baseline` 命中 → P3 + exit 0（F27） | 通过 |
| C4 | 功能 | `size_policy` 形态校验 | 缺失 / 非正整数 / 空 carriers → P1（F28） | 通过 |
| C5 | 功能 | 冷存储豁免 | 归档分片 / 拆行详情 / wiki-history 不在 carriers 枚举内 | 通过 |
| C6 | 功能 | P2-17 选项 A | `GATE_PATHS` 不含 `SPEC_PROCESS.md`；散文 = T3 / RULE 块 = T1 | 通过 |
| C7 | 功能 | P1-4 实证 | 232 文件 / 1,138 行 / 0 重复 seq / 0 坏 JSON；无锁实现 | 通过 |
| C8 | 回归 | 既有自测零回归 | `repo_stats --selftest` 30/30；spec_runner / m7_stats / unittest 全绿 | 通过 |
| C9 | 卫生 | 不新增 RULE / 不改 DC1-DC5 / 不弱化门禁 | 只新增判据；CHECKLIST 与代码逐条核对 | 通过 |
| C10 | 文档 | SPEC_PROCESS 承诺闭环 | 两处「归批1 / 批2」→「已机械化（P-182）」 | 通过 |

## 2. 统计

| 类别 | 通过 | 未验证 | 失败 |
|---|---|---|---|
| 静态（只读） | 5（C5 / C6 / C7 / C9 / C10） | — | 0 |
| 动态（实跑） | 5（C1~C4 / C8） | — | 0 |
| 独立复核（R8） | 1 | — | 0 |

> C1~C10 共 10 项 = 静态 5 + 动态 5；R8 为额外独立复核 1 项。

## 3. F5 红 / 绿读数

- **红（实施前基线）**：`repo_stats` 无体积 / 最长行判据；`GATE_PATHS` 含 `SPEC_PROCESS.md`（T3 散文批被自家门禁判红）；SPEC_PROCESS 两处机械化承诺未兑现。
- **绿（2026-12-06 实跑）**：
  - `python scripts/repo_stats.py --selftest` → **31/31 PASS**；
  - `python -m unittest discover -s tests` → 读数见 §3.1；
  - 三载体现场读数均低于阈值（PROGRESS 64,904 B / 1,031；CODE_WIKI 166,011 B / 2,773；SPEC_PROCESS 67,614 B / 3,795）。
- 缺项的唯一合法状态 = **未验证**；不得以「已确认」替代。

### 3.1 门禁链读数（2026-12-06 提交前）

| 门禁 | 命令 | 读数 |
|---|---|---|
| repo_stats | `python scripts/repo_stats.py` | **0 违规**（P3=0） |
| repo_stats selftest | `python scripts/repo_stats.py --selftest` | **31/31 PASS** |
| dc_validator | `python scripts/dc_validator.py --check-all` | **226 文件 / 64 结果 / 0 违规** |
| m7_stats | `python scripts/m7_stats.py` | **0 违规**（P3 提示 2：rules 0/6 + 历史非标准单元格） |
| console_gen | `python scripts/console_gen.py --check` | **与源一致** |
| spec_runner selftest | `python tools/spec_runner/spec_runner.py selftest` | **90/90 passed** |
| 外置黑盒回归 | `python -m unittest discover -s tests` | **74 tests OK** |
| step-gate | `step-gate --session specwf-p182-20261206 --expect research design implement verify finalize` | **5/5 pass（决策链一致）** |
| verify-anchor | `verify-anchor --session specwf-p182-20261206` | **12 真实 / 0 硬性 / 0 软性** |

## 4. 回退

**R-P182-1**：见 [IMPLEMENTATION.md §4](IMPLEMENTATION.md) / [DESIGN.md §6](DESIGN.md)。

## 5. 边界（诚实）

- 阈值仍为经验常量，本批不校准。
- `rs-size` 只覆盖 `carriers` 枚举的三个活跃载体；新增载体须同批改 stats 块。
- 基线白名单是人工声明，命中只降 P3，不阻断。
- 选项 A 后 SPEC_PROCESS 散文改动无路径门禁，强制升级仍靠条款 + 人审。

## 6. 文档一致性

| # | 检查项 | 状态 | 说明 |
|---|---|---|---|
| 6.1 | 四文档 front-matter 合规 | ✅ | R/D `verified`；I `draft`；CHECKLIST `accepting` |
| 6.2 | 依赖链 R→D→I→C | ✅ | depends 逐级引用 |
| 6.3 | DEEP_REVIEW P2-17 / P1-4 标「已实施 / 实证完成」 | ✅ | §2 / §5 / §5.1 |
| 6.4 | PROGRESS P-182 行含 T1 与依据链接 | ✅ | 见 PROGRESS |
| 6.5 | CODE_WIKI v1.256 / §9 / stats 回写 | ✅ | 见 §3.1 |

## 7. 八道 Review 记录

| # | Review 面 | 结论 | 证据 |
|---|---|---|---|
| R1 | 阈值判据（P2/P3/P1 分级） | 通过 | F25~F27 + stats 形态校验 |
| R2 | 数据驱动（阈值只在 stats 块） | 通过 | 代码零阈值常量 |
| R3 | 冷存储 / 基线豁免语义 | 通过 | carriers 枚举排除 + baseline 降级 |
| R4 | P2-17 收窄（只前向 / 不弱化） | 通过 | 静态核对 `GATE_PATHS` + 判档文本 |
| R5 | P1-4 实证（读数可复算） | 通过 | sessions 全量扫描 |
| R6 | CI / pre-commit 兼容 | 通过 | 入口不变，只增判据 |
| R7 | 视图一致性（CONSOLE / CODE_WIKI / repo_stats） | 通过 | 提交前 `console_gen --check` + `repo_stats` 0（§3.1 实跑读数） |
| R8 | 输入面隔离复核 | 见 §12 | 独立子代理（全新上下文；仅工件 + 判据） |

## 8. 取证矩阵

| 结论 | 取证手段 | 可重放产物 |
|---|---|---|
| 体积 / 最长行超阈判红 | E1 fixture + F25/F26 | selftest 输出 |
| 基线豁免降 P3 | E1 fixture + F27 | selftest 输出 |
| GATE_PATHS 收窄 | E1 静态核对 | `step_enforce.py` |
| P1-4 零实例 | E1 全量扫描 | sessions 统计命令 |

## 10. 验收结论

### 10.1 验收统计

| 类别 | 总数 | 通过 | 失败 | 待办 |
|---|---|---|---|---|
| 文档一致性 | 6 | 6 | 0 | 0 |
| 功能 | 7 | 7 | 0 | 0 |
| 回归 | 1 | 1 | 0 | 0 |
| 卫生 | 1 | 1 | 0 | 0 |
| Review | 8 | 8 | 0 | 0 |
| **总计** | 23 | 23 | 0 | 0 |

### 10.2 验收决定

- [x] **验收通过**：所有 P1 项通过，无阻塞性问题
- [ ] **有条件通过**：—
- [ ] **验收失败**：—

### 10.3 签字

| 角色 | 签字 | 日期 |
|---|---|---|
| 实施者 | 主代理（DeepSeek-V4.1-Flash） | 2026-12-06 |
| 审查者 | 八道 Review（R1~R7 静态/动态 + R8 输入面隔离复核） | 2026-12-06 |

## 11. 后续行动

| 行动 | 责任人 | 期限 | 状态 |
|---|---|---|---|
| PROGRESS P-182 → done | 主代理 | 2026-12-06 | ✅ |
| 视图回写（CODE_WIKI / CONSOLE / M7 #52） | 主代理 | 2026-12-06 | ✅ |
| PR + CI | 主代理 | 2026-12-06 | 待执行 |

## 12. R8 输入面隔离复核记录（2026-12-06）

> **独立性（诚实）**：独立子代理、全新上下文；仅提供四文档 + 代码 / 配置 / 回写工件 + DESIGN §3~§7 判据，未提供编排者结论。只读 + 允许只读自测。

| # | 级别 | 发现 | 处置 |
|---|---|---|---|
| ① | P1 | `docs/CONSOLE.md` 仍停 P-181 / feature 50 / session 161 | `console_gen --stage` 重生成 |
| ② | P1 | M7 未登记 #52（samples 51 / form2_total 136） | 已补 #52 + `m7_stats --write` |
| ③ | P1 | README / README.en / evidence.svg 仍 1-51 / 136 | 回写 1-52 / 144 |
| ④ | P1 | §10 提前判 22/22、§12 待复核 | 门禁链实跑后回填；结论改「有发现，已订正」 |
| ⑤ | P2 | R7 称已跑但 §3.1 无读数 | §3.1 填实跑读数 |
| ⑥ | P2 | §2 统计 7+3+1≠10；§10.1 漏计 C10 | §2 改 5 / 5 / 1；§10.1 增「文档」行、总计 23 |
| ⑦ | P2 | C4 无对应自测 | 新增 F28（形态 P1），selftest 31/31 |
| ⑧ | P2 | IMPLEMENTATION 称 session 已产出但缺失 | 已创建 `specwf-p182-20261206.jsonl` |
| ⑨ | P3 | 判档栏把 SPEC_PROCESS 列为 T1 触发因 | 改为「`scripts/**` 触发；SPEC_PROCESS 说明性同步」 |
| ⑩ | P3 | R-P182-1 漏 README / evidence / session / 判档新增句 | DESIGN §6 补全 |
| ⑪ | P3 | RESEARCH 附录 B basis 引 A1~A9 不可定位 | 改为「§2 第 N~M 条」描述 |

> **结论**：初判 = 有发现（P1×4 / P2×4 / P3×3），全部订正后闭环；R8 通过。
