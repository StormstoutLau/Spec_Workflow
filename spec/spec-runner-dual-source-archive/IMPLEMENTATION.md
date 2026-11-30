# SW-1 双源归档执行：实施记录

---

id: spec-runner-dual-source-archive-IMPLEMENTATION
type: design
version: 1.1
status: verified
date: 2026-11-30
depends: [spec-runner-dual-source-archive-DESIGN, spec-runner-review-remediation-RESEARCH]
upstream: [P-172]

---

> **批次**: P-172（SW-1 批 · Layer-1 / T1）
> **修订**: v1.1（2026-11-30，异基座轮 E″：§3 补 E″ 复核读数行；对账无分歧）
> **范围**: C-2（外仓冻结执行件）+ C-3（模板与适配器修复）+ C-7（归档三模式并集）+ C-8（迁移指针与版本钉住）
> **授权**: 用户指令「执行 SW-1 批（外仓写入授权）」

## 1. 变更清单

| # | 文件 | 变更 |
|---|---|---|
| 1 | `F:\Spec_Runner\README.md`（外仓） | 置 **FREEZE 横幅**：只读归档状态 / 不接收新 session / 不删除 / 迁移目标与版本钉住 / 归档快照 / 恢复命令；原文保留于横幅下 |
| 2 | `F:\Spec_Runner`（外仓） | 冻结提交 `e981541`（1 file, +19 −3）；随后对 `sessions/`、`templates/`、`spec_runner.py`、`README.md` 施加 NTFS ACL deny-write（`(WD,AD)`，目录含 `(OI)(CI)`） |
| 3 | `tools/spec_runner/templates/spec_runner_adapter.py` | **v1.1 → v1.2**：`RUNNER` 默认值改 `<SPEC_RUNNER_DIR>` 占位 + `_require_runner()` fail-fast（exit 2）+ 旧入口弃用告警 + `MIN_RUNNER_VERSION=1.11.1` + `step-gate` / `verify-anchor` 透传（解析前分流，避开 REMAINDER 限制） |
| 4 | `tools/spec_runner/templates/examples/spec_workflow_adapter.py` | **v1.2 → v1.3**：同上代码 + 清理陈旧事件流路径注释（`F:\Spec_Runner\sessions\...` → `<repo>/tools/spec_runner/sessions/...`） |
| 5 | `tools/spec_runner/README.md` | 真值归属段改裁决口径（唯一真值 / FREEZE / 弃用指针 / 版本钉住 / 迁移清单链接）；新增 P-172 模板变更说明 |
| 6 | `spec/spec-runner-dual-source-archive/MIGRATION.md` | 新建（U-3 清单：7 前缀 / 版本钉住 / 单项迁移步骤 / 回退） |
| 7 | `spec/spec-runner-review-remediation/RESEARCH.md` | **v1.2 → v1.3**：U-5 关闭；C-2/C-3/C-7/C-8 标已实施；§5 / §9.5 / §10.3 / §8 状态同步 |

## 2. 外仓执行记录（E1）

| 项 | 读数 |
|---|---|
| 冻结前 HEAD | `340be827dfe90f860e2e8a61fdb55d91d82903ed`（2026-11-22 / 243 commits / v1.0.0） |
| 冻结提交 | `e981541`（`chore(freeze): 只读归档——真值迁移至 Spec_Workflow/tools/spec_runner (>=1.11.1)`） |
| 历史数据 | 52 个 session 全部保留；`git status --porcelain` = 空 |
| ACL 作用面 | `sessions/`（52 文件）、`templates/`（2 文件）、`spec_runner.py`、`README.md` |
| 写探针（期望拒绝） | 新建 session = **DENIED** / 追加既有 session = **DENIED** / 写 README = **DENIED** / 写 `spec_runner.py` = **DENIED** |
| 读探针（期望通过） | README 首屏可读（含 FREEZE 字样）、session 计数 52 |
| 恢复命令 | `icacls F:\Spec_Runner /remove:d %USERNAME% /T`（写入横幅） |

## 3. 仓内实跑读数

| 检查 | 读数 |
|---|---|
| 模板编译（`-W error::SyntaxWarning`） | exit 0（无转义告警） |
| 通用模板 `gates`（未配置 RUNNER） | exit 0（`gates` 不触发执行） |
| 通用模板 `dry-run gate probe`（占位未改） | **exit 2** + 「RUNNER 未配置」指引 |
| 临时副本（RUNNER=外仓）`dry-run gate probe` | **弃用告警**（stderr）+ exit 0（非阻断） |
| 临时副本（RUNNER=不存在路径） | **exit 2** + 「找不到 runner」指引 |
| 成品 `dry-run step-gate --session … --expect …` | exit 0（正确装配 runner 命令） |
| 成品 `verify-anchor --session specwf-p167-20261130b`（只读真跑） | **exit 0**：锚点 10 真实 / 0 硬性 / 0 软性 |
| `examples` 陈旧路径注释 | grep `F:\Spec_Runner\sessions` = **0** 处 |
| runner 本体 | **零改动**（`spec_runner.py` v1.11.1 不变；selftest 不受影响） |
| **E″ 复核（异基座轮，GLM-5.3-Flash）** | J1~J8 逐项复测全**符合**：写探针 4/4 DENIED / 占位 `dry-run` 与 `status` exit 2 / 弃用告警非阻断 exit 0 / step-gate + verify-anchor 真跑 exit 0（10/0/0，对象 `specwf-p172-20261130`）/ 陈旧注释 grep 0 / 编译 0 告警 / MIGRATION 7 前缀齐；对账无分歧、未发现新问题（观察 3 条非缺陷，详见 [CHECKLIST §4](CHECKLIST.md)） |

## 4. 边界与诚实声明

1. **ACL 是护栏而非安全边界**：owner 可执行横幅中的恢复命令解除只读；本批不设审计钩子、不做账户级隔离。
2. **外仓不可再写**：冻结后任何新 session（含旧模板指向外仓的调用）都会失败——这是终态 A 的预期行为；下游需按 `MIGRATION.md` 迁移。
3. **下游未实测**（H-2）：7 个前缀项目的实际接入方式与所用版本未逐一确认；清单状态 = 待确认。
4. 旧入口弃用告警为**非阻断**（迁移窗语义，C-8）；移除旧仓库不在本批范围（裁决明确「不删除」）。
5. 外仓冻结提交只改 README；runner 代码与历史 session 零改动（A-2/A-3 事实在冻结后仍可复核）。
