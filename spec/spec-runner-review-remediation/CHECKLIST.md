# 审查验收 Checklist：spec_runner 编码加固（SW-2 / P-170）

---

id: spec-runner-review-remediation-CHECKLIST
type: design
version: 1.1
status: accepting
date: 2026-11-30
depends: [spec-runner-review-remediation-IMPLEMENTATION, spec-runner-review-remediation-DESIGN]
upstream: null

---

> **Feature**: spec-runner-review-remediation（P-170 / SW-2 · Layer-1 / T1）
> **创建日期**: 2026-11-30
> **修订**: v1.1（2026-11-30，异基座轮 E′：新增 **§6 复核记录**——生成端 DeepSeek-V4.1-Flash ≠ 复核端 GLM-5.3-Flash；结论 = 未发现新问题 + 观察 1 条；不改变 C1~C8 判定）
> **验收口径**: 静态项 = 只读核对；动态项 = 实跑读数（2026-11-30 已执行）；缺项唯一合法状态 = 未验证

## 1. 验收项

| # | 类别 | 验收项 | 判据 | 状态 |
|---|---|---|---|---|
| C1 | 功能 | 入口错误策略 | `_harden_console_streams()` 存在，`main()` 首行调用；仅改 errors 不改 encoding | 通过 |
| C2 | 功能 | selftest 双端一致 | `run_cli` 有 `encoding="utf-8", errors="replace"` 且 env 含 `PYTHONIOENCODING=utf-8` | 通过（84/84 含全部子进程调用） |
| C3 | 功能 | 适配器双端一致 | 通用模板与自举成品的 `_exec` 均注入子进程 env | 通过（`dry-run` 两份 exit 0） |
| C4 | 回归 | F82 用例存在且机械判定 | cp936 探针 + `⊆` + exit 0 且无 `UnicodeEncodeError`；移除守卫应红（I-P170-4） | 通过（F82 PASS；机制探针证明无守卫 exit 1） |
| C5 | 回归 | 既有断言零回归 | `selftest` = **84/84** | 通过（84/84 passed） |
| C6 | 卫生 | 零新依赖 / 新命令 / schema | 只改既有函数与文档 | 通过 |
| C7 | 文档 | README 一致 | 计数 84 与 F82 条目 | 通过 |
| C8 | 流程 | 独立 pass | 独立上下文复核 D1~D4（RULE-1 时序独立） | 通过（AI 子代理，非人类签字） |

## 2. 统计

| 类别 | 通过 | 未验证 | 失败 |
|---|---|---|---|
| 静态（只读） | 7（C1~C8 静态面） | — | 0 |
| 动态（实跑） | 3（C4 / C5 / C8） | — | 0 |

**结论 = 通过（实跑 + AI 独立复核口径）**；提交与人类签字待用户。

## 3. F5 红 / 绿读数

- **红（首轮）**：`python scripts/dc_validator.py --check-all` → **exit 1 / 44 违规**（P1=3 / P2=41）；`python scripts/console_gen.py --check` → **exit 1**（视图过期）。
- **绿（订正后）**：
  - `python tools/spec_runner/spec_runner.py selftest` → **84/84 passed**（F82 PASS）；
  - `python scripts/dc_validator.py --check-all` → **183 文件 / 48 结果 / 0 违规**；
  - `python scripts/m7_stats.py` → **0 违规**（P3 提示 1）；`python scripts/repo_stats.py` → **0 违规**；
  - `python scripts/console_gen.py --check` → **与源一致**；
  - `step-gate` / `verify-anchor`：P-170 **exit 0 / 10 真实 0 硬 0 软**；P-169 与 P-168（两轮）均 **exit 0**。
- **机制探针（非仓内脚本，2026-11-30）**：cp936 下 `print(chr(8838))` 无守卫 **exit 1**（UnicodeEncodeError）；加 `reconfigure(errors="replace")` 后 **exit 0**（输出 `?`）。
- 缺项的唯一合法状态 = **未验证**；不得事后补写、不得以「已确认」替代。

## 4. 回退

**R-P170-1**：见 [IMPLEMENTATION.md](IMPLEMENTATION.md) §4；回退后 selftest 应为 83/83。

## 5. 边界（诚实）

- **解除条件已于 2026-11-30 满足**：`selftest` 84/84 → 三校验器 0 违规 → `console_gen --check` 一致 → 门禁链（P-168/P-169/P-170）exit 0 → 独立复核（AI 子代理）。
- 评审的「三种控制台组合」未逐一独立复现（H-1 保留外部读数口径）；F82 覆盖 cp936 单点。
- 本表状态 = `accepting`（AI 独立复核口径，人类签字可选）；提交与最终 `done` 由用户裁量。
- 外仓零写入；SW-1 / H12 不在本表。

## 6. 异基座轮复核（Reviewer E′，2026-11-30）

> **触发**：环境基座切换通知（生成端 DeepSeek-V4.1-Flash → 复核端 GLM-5.3-Flash）+ 用户指令「执行异构复审」。
> **独立性（诚实）**：**生成端 ≠ 复核端（真异基座）**——本批代码与文档由前轮（DeepSeek 基座）写入，本轮由 GLM 基座复核；但 E′ = 编排者自身主代理实例，**非全新上下文子代理、非全盲**（编排层信息在先前轮次可见），独立性弱于人类轮；异基座依据 = 环境切换通知，**仓内不可机械验证**。
> **口径**：先判后对账——只读 [DESIGN §3](DESIGN.md) D1~D4 判据，逐项开文件实测锁定判定后，才对账 §1 表与 [IMPLEMENTATION §3](IMPLEMENTATION.md) 读数。

### 6.1 E′ 逐项实测

| 项 | 判据 | E′ 实测 | 结论 |
|---|---|---|---|
| D1 | 入口仅 `reconfigure(errors)` 不改 encoding；main 首行调用 | `spec_runner.py` L945-955（try/except 覆盖 AttributeError/ValueError）+ L959 首行 | 符合 |
| D2 | selftest 双端一致（父端解码 = 子端输出 = utf-8） | L1029 env 注入 + L1032-1035 `encoding/errors` 成对；env 基底剥离 GIT_AUTOCOMMIT 后叠加，无泄漏 | 符合 |
| D3 | 两份适配器 `_exec` 注入子进程 env 且父端解码不破坏 | 模板 L204 / 成品 L232 同构；`text/encoding/errors` 三参数保留 | 符合 |
| D4 | F82 机械判定且可失败（移除守卫即红） | 探针 `dict(env, PYTHONIOENCODING="cp936")` 正确覆盖 utf-8 基底；断言 = exit 0 ∧ stderr 无 UnicodeEncodeError；机制探针已证无守卫 exit 1 | 符合 |
| 卫生 | 零新依赖 / 命令 / schema（I-P170-3） | 改动仅既有函数与文档 | 符合 |

### 6.2 E′ 复跑与结论

- **复跑**：`python tools/spec_runner/spec_runner.py selftest` → **84/84 passed**（与验证轮读数一致，exit 0）。
- **结论 = 未发现新问题**；**观察 1 条（非缺陷）**：F82 直调 `_harden_console_streams()` 而非经 `main()` 全路径——机制同一（main 首行调用同一 helper），覆盖面可接受；若未来入口路径分叉，须补全路径探针。
- **处置**：按 P-167 §7.5 同款纪律登记为**更高等级参考证据**，**不改变 C1~C8 判定**；人类轮签字仍可选。
