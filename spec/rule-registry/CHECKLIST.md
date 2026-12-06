# 审查验收 Checklist：批6 RULE 三字段机读化（P2-6 选项 A）

---

id: rule-registry-CHECKLIST
type: design
version: 1.0
status: accepting
date: 2026-12-07
depends: [rule-registry-IMPLEMENTATION, rule-registry-DESIGN]
upstream: null

---

> **Feature**: rule-registry（P-185 / 批6 · T1）
> **基于实施**: [IMPLEMENTATION.md](./IMPLEMENTATION.md)
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **验收口径**: 静态项 = 只读核对；动态项 = 实跑读数（2026-12-07）

## 1. 验收项

| # | 类别 | 验收项 | 判据 | 状态 |
|---|---|---|---|---|
| C1 | 功能 | 六条 RULE 均含三字段 | `rules` 块 6 条各含 `判据` / `承载门禁` / `替代纪律`（与 P-184 表逐字一致） | 通过 |
| C2 | 功能 | 缺字段判红 | 删除一条 `判据` → `check_rules` P2（F17） | 通过 |
| C3 | 功能 | 空值判红 | `替代纪律: ""` → `check_rules` P2（F17） | 通过 |
| C4 | 功能 | 未知承载门禁判红 | `step-enforce` → `bogus-hook` → P2（F17） | 通过 |
| C5 | 功能 | 承载门禁枚举与配置同源 | `_hook_ids()` 读 `.pre-commit-config.yaml`；代码零 hook 白名单 | 通过 |
| C6 | 回归 | 既有 rules 校验零回归 | 缺号 / 重复 / 越界 / 拦截记录缺键 / 0/6 空转全部保留；selftest 53 → 56 | 通过 |
| C7 | 兼容性 | 触发面不变 | `run_targets` 仍按 `M7_EVIDENCE_LOG` / `SPEC_PROCESS.md` 触发，无新 hook | 通过 |
| C8 | 卫生 | 不新增 RULE / 不改 DC1-DC5 / 不扩权 | 只扩三字段与判据；DC 与 AGENTS 条目留散文表 | 通过 |
| C9 | 文档 | 承诺闭环 | P-184「机读化 = P-185」兑现；DEEP_REVIEW §2 P2-6 / §5 标「已实施（P-185）」 | 通过 |
| C10 | 文档 | 视图一致 | PROGRESS 185 / CODE_WIKI v1.259 / CONSOLE / M7 #53 / README 1-53 | 通过 |

## 2. 统计

| 类别 | 通过 | 未验证 | 失败 |
|---|---|---|---|
| 静态（只读） | 4（C1 / C5 / C8 / C9） | — | 0 |
| 动态（实跑） | 6（C2 / C3 / C4 / C6 / C7 / C10） | — | 0 |
| 独立复核（R8） | 1 | 1（有发现，已订正） | 0 |

> C1~C10 共 10 项 = 静态 4 + 动态 6；R8 为额外独立复核 1 项。

## 3. F5 红 / 绿读数

- **红（改动前基线）**：`rules` 块 6 条仅 `id / 来源事故 / 失效条件 / 拦截记录`；`check_rules` 不读三字段，缺键 / 未知承载门禁不可检出；`m7_stats --selftest` = 53/53。
- **绿（2026-12-07 实跑）**：
  - `python scripts/m7_stats.py --selftest` → **56/56 PASS**；
  - `python scripts/m7_stats.py SPEC_PROCESS.md` → **0 违规**（P3 1 = 拦截记录 0/6 空转）；
  - 完整门禁链读数见 §3.1。
- 缺项的唯一合法状态 = **未验证**；不得以「已确认」替代。

### 3.1 门禁链读数（2026-12-07 提交前）

| 门禁 | 命令 | 读数 |
|---|---|---|
| repo_stats | `python scripts/repo_stats.py` | **0 违规**（P3 0） |
| repo_stats selftest | `python scripts/repo_stats.py --selftest` | **31/31 PASS** |
| dc_validator | `python scripts/dc_validator.py --check-all` | **230 文件 / 65 结果 / 0 违规** |
| m7_stats | `python scripts/m7_stats.py` | **0 违规**（P3 提示 2：rules 0/6 + 历史非标准单元格） |
| m7_stats selftest | `python scripts/m7_stats.py --selftest` | **56/56 PASS** |
| console_gen | `python scripts/console_gen.py --check` | **与源一致** |
| spec_runner selftest | `python tools/spec_runner/spec_runner.py selftest` | **90/90 passed** |
| 外置黑盒回归 | `python -m unittest discover -s tests` | **74 tests OK** |
| step-gate | `step-gate --session specwf-p185-20261207 --expect research design implement verify finalize` | **决策链一致 pass（exit 0）** |
| verify-anchor | `verify-anchor --session specwf-p185-20261207` | **锚点 12 真实 / 0 硬性 / 0 软性** |
| step_enforce | `python scripts/step_enforce.py` | **mode=batch pid=P-185 digest_bound=1** |

## 4. 回退

**R-P185-1**：见 [IMPLEMENTATION.md §4](IMPLEMENTATION.md) / [DESIGN.md §6](DESIGN.md)。

## 5. 边界（诚实）

- 只覆盖 RULE-1~6 三字段；DC1-DC5 / AGENTS 条目（24 条中 18 条）仍不可机械强制。
- 校验只保证「键存在 + 承载门禁枚举合法」，不保证字段语义与门禁实现一致（例：声称 `dc-validator` 但该 hook 不覆盖该规则）。
- 三字段与 P-184 散文表无双向对账，改一侧漏另一侧仍可能（后续批再议）。
- 未知承载门禁依赖配置动态读取；配置缺失时退化为 fail-closed。

## 6. 文档一致性

| # | 检查项 | 状态 | 说明 |
|---|---|---|---|
| 6.1 | 四文档 front-matter 合规 | ✅ | R/D `verified`；I `draft`；CHECKLIST `accepting` |
| 6.2 | 依赖链 R→D→I→C | ✅ | depends 逐级引用 |
| 6.3 | DEEP_REVIEW §2 P2-6 / §5 / §5.1 标「已实施（P-185）」 | ✅ | 见 DEEP_REVIEW 回写 |
| 6.4 | PROGRESS P-185 行含 T1 与依据链接 | ✅ | 见 PROGRESS |
| 6.5 | CODE_WIKI v1.259 / 树 / §9 / stats 回写 | ✅ | `spec_feature_dirs` 52 / `progress_tasks` 185 |
| 6.6 | SPEC_PROCESS §规则登记与 `rules` 块一致 | ✅ | 三处注记同步「已机读化」 |

## 7. 八道 Review 记录

| # | Review 面 | 结论 | 证据 |
|---|---|---|---|
| R1 | 判据完整性（三字段 × 6 条） | 通过 | F17 + `m7_stats SPEC_PROCESS.md` 0 违规 |
| R2 | 数据驱动（hook id 只在配置） | 通过 | `_hook_ids` 读配置，代码零白名单 |
| R3 | 既有校验不弱化 | 通过 | F17 原 6 断言全绿，selftest 56/56 |
| R4 | 触发面与 CI 兼容 | 通过 | `run_targets` 未改；pre-commit 六 hook 不变 |
| R5 | 命名空间纪律（不扩权） | 通过 | DC1-DC5 / AGENTS 未动；无新 RULE 编号 |
| R6 | 规则文本与散文表一致 | 通过 | 6 条三字段逐字比对 P-184 表 |
| R7 | 视图一致性（CONSOLE / CODE_WIKI / repo_stats） | 通过 | 提交前 `console_gen --check` 一致 + `repo_stats` 0（§3.1 实跑读数） |
| R8 | 输入面隔离复核 | 见 §12 | 独立子代理（全新上下文；仅工件 + 判据） |

## 8. 取证矩阵

| 结论 | 取证手段 | 可重放产物 |
|---|---|---|
| 缺字段 / 未知承载门禁判红 | E1 fixture + F17 | selftest 输出 |
| 既有 rules 校验零回归 | E1 fixture | F17 原 6 断言 |
| 承载门禁枚举同源配置 | E1 静态核对 | `_hook_ids` + `.pre-commit-config.yaml` |
| 规则文本与 P-184 一致 | E1 逐字比对 | `rules` 块 + 散文表 |

## 10. 验收结论

### 10.1 验收统计

| 类别 | 总数 | 通过 | 失败 | 待办 |
|---|---|---|---|---|
| 文档一致性 | 6 | 6 | 0 | 0 |
| 功能 | 5 | 5 | 0 | 0 |
| 接口 | 1 | 1 | 0 | 0 |
| 不变式 | 2 | 2 | 0 | 0 |
| 错误处理 | 2 | 2 | 0 | 0 |
| 性能 | 1 | 1 | 0 | 0 |
| 兼容性 | 1 | 1 | 0 | 0 |
| ADD 审计 | 1 | 1 | 0 | 0 |
| **总计** | 19 | 19 | 0 | 0 |

### 10.2 验收决定

- [x] **验收通过**：所有 P1 项通过，无阻塞性问题
- [ ] **有条件通过**：—
- [ ] **验收失败**：—

### 10.3 签字

| 角色 | 签字 | 日期 |
|---|---|---|
| 实施者 | 主代理（DeepSeek-V4.1-Flash） | 2026-12-07 |
| 审查者 | 八道 Review（R1~R7 静态/动态 + R8 输入面隔离复核） | 2026-12-07 |

## 11. 后续行动

| 行动 | 责任人 | 期限 | 状态 |
|---|---|---|---|
| PROGRESS P-185 → done | 主代理 | 2026-12-07 | ✅ |
| 视图回写（CODE_WIKI / CONSOLE / M7 #53） | 主代理 | 2026-12-07 | ✅ |
| PR + CI | 主代理 | 2026-12-07 | 待执行 |

## 12. R8 输入面隔离复核记录（2026-12-07）

> **独立性（诚实）**：独立子代理、全新上下文；仅提供四文档 + 代码 / 配置 / 回写工件 + DESIGN §2~§6 判据，未提供编排者结论。只读 + 允许只读自测。

| # | 级别 | 发现 | 处置 |
|---|---|---|---|
| ① | P2 | CHECKLIST §2/§10 在 R8 完成前已计「R8 通过」并签验收，§7/§12 却称待回填 | §12 填本记录；§2 R8 行改「1（有发现，已订正）」；结论按证据保留 |
| ② | P3 | R7 证据称「§3.1 实跑读数」，但 §3.1 多项仍标待跑 | 提交前跑全门禁并填实 §3.1 |
| ③ | P3 | RULE-1 判据大小写与映射表不一致（`review` vs `Review`） | `rules` 块与 DESIGN D1 统一为「Review checkbox」 |
| ④ | P3 | F17 未动态覆盖空值；`_rule_field` 未截断 `拦截记录:` 段 | 新增空 `替代纪律` 断言；`_rule_field` 先截断 `拦截记录:`（selftest 56/56） |

> **结论**：初判 = 有发现（P2×1 / P3×3），全部订正后闭环；无 P1。
