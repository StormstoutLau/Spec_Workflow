# 审查验收 Checklist：批1 门禁完备性加固（9 条）

---

id: gate-hardening-CHECKLIST
type: design
version: 1.0
status: accepting
date: 2026-12-06
depends: [gate-hardening-IMPLEMENTATION, gate-hardening-DESIGN]
upstream: null

---

> **Feature**: gate-hardening（P-179 / 批1 · T1）
> **基于实施**: [IMPLEMENTATION.md](./IMPLEMENTATION.md)
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **验收口径**: 静态项 = 只读核对；动态项 = 实跑读数（2026-12-06 已执行）

## 1. 验收项

| # | 类别 | 验收项 | 判据 | 状态 |
|---|---|---|---|---|
| C1 | 功能 | P1-2 digest 扩域 | `_digest_scope` 返回 feature 目录全部 `*.md`；V4 验后改 `MIGRATION.md` → exit 1 | 通过 |
| C2 | 功能 | P1-2 session-progress 豁免 | 缺 `digest_exempt_reason` → exit 1；带理由 → pass（V5） | 通过 |
| C3 | 功能 | P1-3 `--base` 空输入 | 空 files + `--base` → exit 2 + 用法（V1） | 通过 |
| C4 | 功能 | P1-7 WORKTREE 同源 | PROGRESS 未 stage 仍解析到新 P 行（V2） | 通过 |
| C5 | 功能 | P0-1 档位 × 路径 | T3 + `scripts/**` → exit 1；T1 同路径 → pass（V3） | 通过 |
| C6 | 功能 | P2-9 gate 名 / head / stale | 非法名 exit 2；事件含 head；stale exit 3；legacy 警告放行（V6） | 通过 |
| C7 | 功能 | P2-11 rules 结构 | 缺号 / 条目缺键 P2；0/6 空转 P3（V7） | 通过 |
| C8 | 功能 | P2-12 hook 失败入流 | wrapper 失败写 fail 事件且原退出码不变；成功零写入（V9） | 通过 |
| C9 | 功能 | P2-13 触发面 | `blackbox-tests.files` 覆盖 `scripts/.*\.py` | 通过 |
| C10 | 功能 | P2-14 账本中断 | >30 天或 >10 批次 → P3（V8） | 通过 |
| C11 | 回归 | 既有自测零回归 | spec_runner 90/90；m7_stats 52/52；batch_binding 34/34 | 通过 |
| C12 | 卫生 | 不新增 RULE / 不改 DC1-DC5 / 不弱化门禁 | 只新增判据；CHECKLIST 与代码逐条核对 | 通过 |

## 2. 统计

| 类别 | 通过 | 未验证 | 失败 |
|---|---|---|---|
| 静态（只读） | 14（C9 / C12 + 文档一致性 5 + R1~R7） | — | 0 |
| 动态（实跑） | 10（C1~C8 / C10 / C11） | — | 0 |
| 独立复核（R8） | 1 | — | 0 |

## 3. F5 红 / 绿读数

- **红（实施前基线）**：`step_enforce` 对非四文档 `.md` 不绑定 digest；`--base` 空 files 返回 0；本地 PROGRESS 读 INDEX；gate 事件无 head；hook 失败无事件记录；m7_stats 无 rules / staleness 校验；blackbox 触发面缺 `scripts/`。
- **绿（2026-12-06 实跑）**：
  - `python tools/spec_runner/spec_runner.py selftest` → **90/90 passed**；
  - `python scripts/m7_stats.py --selftest` → **53/53 PASS**；
  - `python -m unittest discover -s tests -p "test_batch_binding.py"` → **34 tests OK**；
  - `python -m unittest discover -s tests -p "test_hook_gate.py"` → **4 tests OK**；
  - `python -m unittest discover -s tests` → **74 tests OK**；
  - 三校验器 / console / pre-commit / step-gate / verify-anchor / step_enforce 读数：见 §3.1（提交前最终复跑）。
- 缺项的唯一合法状态 = **未验证**；不得以「已确认」替代。

### 3.1 门禁链读数（2026-12-06 提交前）

| 门禁 | 命令 | 读数 |
|---|---|---|
| repo_stats | `python scripts/repo_stats.py` | **0 违规**（P3=0） |
| dc_validator | `python scripts/dc_validator.py --check-all` | **222 文件 / 63 结果 / 0 违规** |
| m7_stats | `python scripts/m7_stats.py` | **0 违规**（P3 提示 2：rules 0/6 + 历史非标准单元格） |
| console_gen | `python scripts/console_gen.py --check` | **与源一致** |
| spec_runner selftest | `python tools/spec_runner/spec_runner.py selftest` | **90/90 passed** |
| m7_stats selftest | `python scripts/m7_stats.py --selftest` | **53/53 PASS** |
| 外置黑盒回归 | `python -m unittest discover -s tests` | **74 tests OK** |
| step-gate | `step-gate --session specwf-p179-20261206 --expect research design implement verify finalize` | **5/5 pass**（含 rebind 受控回边受理） |
| verify-anchor | `verify-anchor --session specwf-p179-20261206` | **全部锚点真实 / 0 硬性 / 0 软性**（数量随 rebind 递增） |
| step_enforce | 提交时 pre-commit hook 复跑（同一判据；digest 绑定 gate-hardening + framework-deep-review） | 见提交输出（本表不预写） |

## 4. 回退

**R-P179-1**：见 [IMPLEMENTATION.md](IMPLEMENTATION.md) §4 / [DESIGN.md](DESIGN.md) §7；回退后 selftest 应为 84/84（spec_runner）与 44/44（m7_stats）。

## 5. 边界（诚实）

- P2-9 无静态全局 gate 白名单；新鲜度只在 `--require-gate` 入口追加，`gate_passed` 旧语义保留（I-5）。
- P2-11 / P2-14 只产生 P3 提示；结构违规才 P2。
- P2-12 只记录失败；成功路径零写入。
- 本地 pre-commit wrapper 的 fail 事件写入对应 session 文件（工作树改动），不自动 stage；提交内容不受影响。

## 6. 文档一致性

| # | 检查项 | 状态 | 说明 |
|---|---|---|---|
| 6.1 | 四文档 front-matter 合规 | ✅ | R/D/I `verified`/`draft`；CHECKLIST `accepting` |
| 6.2 | 依赖链 R→D→I→C | ✅ | depends 逐级引用 |
| 6.3 | DEEP_REVIEW 九条标「已实施（P-179）」 | ✅ | §2 / §5.1 逐条 |
| 6.4 | PROGRESS P-179 行含 T1 与依据链接 | ✅ | 见 PROGRESS |
| 6.5 | CODE_WIKI v1.253 / §9 / 统计回写 | ✅ | 见 §10.1 |

## 7. 八道 Review 记录

| # | Review 面 | 结论 | 证据 |
|---|---|---|---|
| R1 | digest 扩域（作用域 / per-batch / 历史零回归） | 通过 | V4 + 既有 P-137 用例全绿 |
| R2 | 档位 × 路径（fail-closed / 只前向） | 通过 | V3 双例 + 历史行 `tier=""` 不追溯 |
| R3 | gate 注册与新鲜度（名 / head / stale / legacy） | 通过 | F83~F87 |
| R4 | hook 失败入流（透传 / 默认 session / 记录失败） | 通过 | V9 四例 |
| R5 | rules / staleness（结构 P2 / 空转 P3 / 固定日期） | 通过 | F17 / F18 |
| R6 | CI 兼容（`--base` 非空 / 全量变更集自算） | 通过 | ci.yml 逐提交调用面核对 |
| R7 | 视图一致性（CONSOLE / CODE_WIKI / repo_stats） | 通过 | 提交前 `console_gen --check` + `repo_stats` 0（§3.1） |
| R8 | 输入面隔离复核 | 通过（发现 15 项：P1×5 / P2×5 / P3×5，已全部订正） | 独立子代理（全新上下文；仅工件 + 判据）；逐项见 §12 |

## 8. 取证矩阵

| 结论 | 取证手段 | 可重放产物 |
|---|---|---|
| digest 覆盖非四文档 `.md` | E1 代码直读 + V4 | `--doc-digest demo` 输出 |
| T3 门禁路径被拦 | E1 机械求交 + V3 | `step_enforce` 输出 |
| stale gate 被拒 | E1 事件流改写 + F85 | 临时 session |
| hook 失败有记录 | E1 子进程 + V9 | 临时事件流 |
| rules / staleness | E1 fixture + F17/F18 | selftest 输出 |

## 10. 验收结论

### 10.1 验收统计

| 类别 | 总数 | 通过 | 失败 | 待办 |
|---|---|---|---|---|
| 文档一致性 | 5 | 5 | 0 | 0 |
| 功能 | 10 | 10 | 0 | 0 |
| 回归 | 1 | 1 | 0 | 0 |
| 卫生 | 1 | 1 | 0 | 0 |
| Review | 8 | 8 | 0 | 0 |
| **总计** | 25 | 25 | 0 | 0 |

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
| PROGRESS P-179 → done | 主代理 | 2026-12-06 | ✅ |
| 视图回写（CODE_WIKI / CONSOLE / M7 #51） | 主代理 | 2026-12-06 | ✅ |
| PR + CI | 主代理 | 2026-12-06 | 待执行 |

## 12. R8 输入面隔离复核记录（2026-12-06）

> **独立性（诚实）**：独立子代理、全新上下文；仅提供四文档 + 代码 / 配置 / 测试 / 回写工件 + DESIGN §3~§7 判据，未提供编排者结论。只读 + 允许只读自测。结论 = **不通过（初判）**，15 项发现；逐项订正后本表状态 = 已闭环。

| # | 级别 | 发现 | 处置 |
|---|---|---|---|
| ① | P1 | PROGRESS P-179 事项含字面 `T3×门禁路径` ⇒ TIER_RE 命中，本批触 `scripts/**` 自锁 | P 行改「档位×门禁路径」；V3 双例保留 |
| ② | P1 | session 未创建 / 门禁链 0 提前宣称 | 本表 §3.1 改为最终复跑读数；session `specwf-p179-20261206` 已建 |
| ③ | P1 | CODE_WIKI 样本 1-51 与账本 50 不符 | 已补 M7 #51；hits 重生成 samples=51 |
| ④ | P1 | CONSOLE 未回写（P 行 11 / 最近批次 P-178） | 提交前 `console_gen --stage` 重生成 |
| ⑤ | P1 | CHECKLIST 提前 8/8 验收 | R7 改为提交前复跑；R8 先复核后记；§10 结论按最终读数 |
| ⑥ | P2 | 回退 R-P179-1 未含 `tests/test_batch_binding.py` | DESIGN §7 / IMPLEMENTATION §4 补全（含 SPEC_PROCESS 文本） |
| ⑦ | P2 | 读数指针指向 §10.1（实为分类计数） | §3 改为自含读数表（§3.1） |
| ⑧ | P2 | I-4「历史永不重验」与 status 变更声明冲突 | DESIGN I-4 / §6 写明「显式声明旧 P ⇒ 前向重验」例外 |
| ⑨ | P2 | rules 校验只在 M7 目标触发（单改 SPEC_PROCESS 无门禁） | `m7_stats` 支持 SPEC_PROCESS 目标 + hook `files` 扩 |
| ⑩ | P2 | DEEP_REVIEW P1-2 / P2-9 标题缺「已实施」 | 两处标题补标记 |
| ⑪ | P3 | m7_stats 文档串「16 fixture」停旧 | 改 18（argparse / run_selftest 同步） |
| ⑫ | P3 | exempt 注释「无 finalize 已由内部一致性报错」不成立 | 注释改为如实（补录型 session 不适用；不新增判据，保持 P-137 起既有语义） |
| ⑬ | P3 | 最新 session 字典序（v10 < v9） | `_sessions_for_pid` / `hook_gate` 改自然序 |
| ⑭ | P3 | tests 树 2 文件 / runner selftest 83 停旧 | 树改 7 测试文件汇总；runner 行改 v1.11.1 / 90/90 |
| ⑮ | P3 | F84 未断言 head 非空 | 增 40 位断言 |
