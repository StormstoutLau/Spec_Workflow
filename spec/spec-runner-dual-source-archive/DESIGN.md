# SW-1 双源归档执行：设计

---

id: spec-runner-dual-source-archive-DESIGN
type: design
version: 1.0
status: verified
date: 2026-11-30
depends: [spec-runner-review-remediation-RESEARCH, FWK-ASSERTION, ADR-0010]
upstream: [spec/spec-runner-review-remediation/RESEARCH.md §5, §9.5, §10]

---

> **Feature**: spec-runner-dual-source-archive（P-172 / SW-1 批）
> **任务来源**: 用户指令「执行 SW-1 批（外仓写入授权）」+ [U-1 裁决 §10.3](../spec-runner-review-remediation/RESEARCH.md)
> **Spec 步骤**: Step 3（设计）→ Step 4/5
> **定位**: 执行 U-1 裁决的**执行侧**（C-2 / C-3 / C-7 / C-8），不重开裁决、不删除外仓、不改 runner 语义。

---

## 0. 边界

| 项 | 本批处置 |
|---|---|
| 真值 | 维持 U-1 裁决：本仓 `tools/spec_runner/` = 唯一真值；外仓 = 只读历史存档 |
| 外仓删除 | **不做**（Attic「不删除」语义）；历史 session 全保留 |
| runner 语义 | 零改动（`spec_runner.py` 不变；外仓 runner 不开发——存档态） |
| 门禁 | 零新增阻断（lint/告警均为非阻断；本批不加 pre-commit 钩子） |
| 下游 | 仅提供迁移指针与清单；不写入任何下游仓（H-2：接入方式未测） |
| 计数 | `spec_feature_dirs` 45 → 46；`progress_tasks` 171 → 172 |

## 1. 判据（预注册，机械可核）

| # | 判据 | 核验方式 |
|---|---|---|
| J1 | 外仓 README 含 **FREEZE 横幅**（冻结状态 + 迁移目标 + 版本/HEAD + 恢复命令），且稳定入口保留 | 文本直读 + 关键字段 grep |
| J2 | 外仓**写入被拒**：新建 session 与追加既有文件均失败；既有 52 session 保留 | 写入探针（期望拒绝）+ 计数 |
| J3 | 仓内两份模板 `RUNNER` 默认值**不含** `F:\Spec_Runner`；未配置时 **fail-fast（exit 2 + 指引）** | 执行 `gates` 子命令读数 |
| J4 | 模板含**最低版本门槛**（≥1.11.1，含 `step-gate` / `verify-anchor`）；旧入口配置触发**弃用告警**（非阻断） | 注释直读 + 临时副本探针 |
| J5 | 模板可透传 `step-gate` / `verify-anchor`（B-3 能力缺口） | dry-run + 只读真跑 |
| J6 | `examples` 中 `F:\Spec_Runner\sessions` 陈旧注释 **0** 处 | grep |
| J7 | 三侧表述一致：本仓 `tools/spec_runner/README.md` / `CODE_WIKI` / 外仓 README 同口径 | 关键词对照 |
| J8 | 迁移清单存在（U-3）：7 个前缀 + 接入方式「未测」标注 + 迁移动作 + 回退 | 文本直读 |

## 2. 设计决策

- **D1 只读机制 = NTFS ACL deny-write（可逆）+ 文件只读标记**。对外仓 `sessions/`、`templates/`、`spec_runner.py`、`README.md` 施加 `icacls /deny <user>:(OI)(CI)(WD,AD)`；恢复命令写入 FREEZE 横幅。**不**修改外仓 runner 代码（存档不开发）。
  - **诚实边界**：ACL 是**护栏**而非安全边界——owner 可自行 `icacls /remove:d` 恢复；本批不设审计钩子。
- **D2 可见状态 = README FREEZE 横幅**（首屏第一段，含 `FREEZE` 字面量 + HEAD `340be827` + 版本 `1.0.0` + 迁移目标 + 恢复命令）。不新增徽标文件（避免多源状态）。
- **D3 模板默认值 = 不可误用占位 + fail-fast**：`<SPEC_RUNNER_DIR>` 占位；`_require_runner()` 在占位未改 / 文件不存在时打印指引并 exit 2；`F:\Spec_Runner` 旧入口触发 stderr 弃用告警（**不阻断**，符合迁移窗语义）。
- **D4 决策管线透传**：适配器新增 `step-gate` / `verify-anchor` 两子命令（透传 runner，exit 透传），闭合 B-3「新接入项目决策步序能力缺口」。
- **D5 版本钉住**：下游最低 **1.11.1**（`step-gate` / `verify-anchor` + 编码加固）；本仓 pin commit `aedd226`（P-170 交付提交），记录于本仓 README 与迁移清单。

## 3. 回退

- **R-P172-1（本批整体）**：① 仓内 = 还原两份模板（RUNNER 默认值 / 透传 / 告警）+ 还原 `tools/spec_runner/README.md` 真值归属段 + 删 `spec/spec-runner-dual-source-archive/` 四件 + 删 PROGRESS P-172 行 + 视图回写 + 删 session `specwf-p172-20261130` + `spec_feature_dirs` 46 → 45、`progress_tasks` 172 → 171；② 外仓 = `icacls <path> /remove:d <user>` 解除只读 + 还原 / 删除 FREEZE 横幅（历史数据不删除）+ 回退冻结提交（仅横幅提交，`git revert`）。
- **R-P172-2（仅模板）**：还原 `templates/spec_runner_adapter.py` 与 `templates/examples/spec_workflow_adapter.py` 至 v1.1 / v1.2（含 env 注入行）；外仓冻结不受影响。

## 4. ADR-0010 三问

- **Q1 Layer** = **Layer-1**（改 `tools/spec_runner/templates/` 代码 + 外仓治理写入 + 文档）。
- **Q2 授权来源** = 用户指令「执行 SW-1 批（外仓写入授权）」。
- **Q3 副作用** = 外仓：README 改写 + 新增 1 个冻结提交 + ACL 只读（可逆）；仓内：2 份模板 + 1 份 README + 4 份文档；零删除、零依赖、零门禁变更。
