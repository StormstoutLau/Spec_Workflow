# Spec_Runner 迁移清单（U-3）

---

id: spec-runner-dual-source-archive-MIGRATION
type: design
version: 1.0
status: verified
date: 2026-11-30
depends: [spec-runner-dual-source-archive-DESIGN, spec-runner-review-remediation-RESEARCH]
upstream: [spec/spec-runner-review-remediation/RESEARCH.md §10, P-172]

---

> **用途**: U-1 裁决（外仓 FREEZE）后的下游迁移清单（U-3 承接）。
> **边界（诚实）**: 前缀与 session 数来自 A-4（2026-11-30 全量解析）；**接入方式（直连 / 复制模板 / 自建壳）未测（H-2）**——本表按前缀登记，逐项状态 = 待下游确认；迁移窗内不一次性切断。

## 1. 版本钉住

| 项 | 值 |
|---|---|
| 唯一真值 | 本仓 `tools/spec_runner/spec_runner.py` |
| 最低版本 | **1.11.1**（含 `step-gate` / `verify-anchor` / 编码加固） |
| 本仓 pin commit | `aedd226`（P-170 交付提交） |
| 旧入口（只读） | `F:\Spec_Runner\spec_runner.py`（v1.0.0 / HEAD `340be827`，FREEZE） |

## 2. 前缀清单（外仓 52 session）

| 前缀 | 旧仓 session 数 | 接入方式 | 所用版本 | 迁移动作 | 状态 |
|---|---|---|---|---|---|
| factorv3 | 22 | 未测（H-2） | 未知（旧仓 v1.0.0 或自建壳） | 改 `RUNNER` 指向本仓 / `probe` 自检 / 钉住 ≥1.11.1 | 待确认 |
| factorlab | 10 | 未测（H-2） | 未知 | 同上 | 待确认 |
| finagent | 7 | 未测（H-2） | 未知 | 同上 | 待确认 |
| macrodata | 6 | 未测（H-2） | 未知 | 同上 | 待确认 |
| oe | 5 | 未测（H-2） | 未知 | 同上 | 待确认 |
| specwf | 1 | 本仓自举（examples 成品） | ≥1.11.1（已指真值） | 仅版本核对 | 已完成 |
| myproj | 1 | 模板探针（接入自检样本） | 旧模板 v1.0.0 | 换用通用模板 v1.2 后重探 | 待确认 |

合计 **52**（复活旧仓不可写，故本清单是迁移窗唯一动作面）。

## 3. 单项迁移步骤

1. 复制本仓 `tools/spec_runner/templates/spec_runner_adapter.py`（**v1.2**）到目标项目 `scripts/`；
2. 改 `RUNNER` = `<Spec_Workflow>/tools/spec_runner/spec_runner.py`（≥1.11.1）；`PREFIX` / `CWD` / `GATES` 按项目配置；
3. `python scripts/spec_runner_adapter.py probe` —— 探针 gate 入流即接入成功；
4. 需要决策管线时使用 `step-gate` / `verify-anchor` 子命令（v1.2 起透传）；
5. 将所用版本（SemVer 或 commit）记入目标项目 README / 配置注释（版本钉住）。

## 4. 回退

- **本清单回退**：删本文件 + 删 P-172 行中的清单指针（属 **R-P172-1** 子项）。
- **下游单项回退**：恢复旧 `RUNNER` 配置即可；旧仓仍存在（只读、已弃用），但**不再接收新 session**。
