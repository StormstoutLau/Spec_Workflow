# SW-1 双源归档执行：验收清单

---

id: spec-runner-dual-source-archive-CHECKLIST
type: design
version: 1.1
status: accepting
date: 2026-11-30
depends: [spec-runner-dual-source-archive-DESIGN, spec-runner-dual-source-archive-IMPLEMENTATION]
upstream: [P-172]

---

> **批次**: P-172（SW-1 批 · Layer-1 / T1）
> **修订**: v1.1（2026-11-30，异基座轮 E″：新增 §4 复核记录〔J1~J8 逐项复测 + 观察 3 条〕；C1~C8 判定不变）
> **判据来源**: [DESIGN.md](DESIGN.md) §1 J1~J8（预注册）
> **结论**: **全部通过**（2026-11-30 实跑；证据见 [IMPLEMENTATION.md](IMPLEMENTATION.md) §2/§3；异基座轮 E″ 复核无分歧见 §4）

## 1. 判据核对

| # | 判据 | 结果 | 证据 |
|---|---|---|---|
| C1 | 外仓 README 含 FREEZE 横幅 + 迁移目标 + 版本/HEAD + 恢复命令 | **通过** | 横幅首屏直读；含 `FREEZE` / `F:\Spec_Workflow\tools\spec_runner` / `340be827` / `v1.0.0` / `icacls … /remove:d` |
| C2 | 外仓写入被拒（新建 + 追加）；既有 52 session 保留 | **通过** | 探针 4/4 DENIED；`sessions/*.jsonl` = 52；`git status` 空 |
| C3 | 仓内两份模板默认值不含 `F:\Spec_Runner`；未配置 fail-fast | **通过** | 通用模板 `RUNNER=<SPEC_RUNNER_DIR>`；`dry-run gate probe` exit **2**；成品指向本仓 |
| C4 | 最低版本门槛 ≥1.11.1；旧入口弃用告警（非阻断） | **通过** | `MIN_RUNNER_VERSION="1.11.1"`；临时副本探针 stderr 告警 + exit 0 |
| C5 | `step-gate` / `verify-anchor` 透传可用 | **通过** | step-gate dry-run exit 0；verify-anchor 真跑 exit 0（10 真实 / 0 硬 / 0 软） |
| C6 | `examples` 陈旧 `F:\Spec_Runner\sessions` 注释 0 处 | **通过** | grep 计数 0 |
| C7 | 三侧表述一致（本仓 README / CODE_WIKI / 外仓 README） | **通过** | 同一口径：唯一真值 + FREEZE 只读 + 弃用指针 + ≥1.11.1；CODE_WIKI v1.232 同步 |
| C8 | 迁移清单存在（U-3）：7 前缀 + 未测标注 + 动作 + 回退 | **通过** | [MIGRATION.md](MIGRATION.md) §2/§3/§4 |

## 2. 红绿读数

| 探针 | 期望 | 实测 |
|---|---|---|
| 外仓新建 session | 拒绝 | DENIED |
| 外仓追加既有 session | 拒绝 | DENIED |
| 外仓写 README / runner | 拒绝 | DENIED / DENIED |
| 通用模板未配置 RUNNER | exit 2 + 指引 | exit 2 |
| 旧入口 RUNNER | 告警、不阻断 | stderr 告警 + exit 0 |
| 不存在路径 RUNNER | exit 2 + 指引 | exit 2 |
| step-gate 透传 | 命令装配正确 | dry-run exit 0 |
| verify-anchor 透传 | 只读真跑通过 | exit 0（10/0/0） |
| 模板编译（含 SyntaxWarning 升级） | 无告警 | exit 0 |
| runner 本体 | 零改动 | `VERSION = "1.11.1"` 不变 |

## 3. 回退

- **R-P172-1**（整体）：仓内还原（2 模板 + README + 删 4 文档 + 删 P-172 行 + 视图 + 删 session + 计数还原）；外仓 `icacls … /remove:d` 解除只读 + 横幅还原/删除（历史数据不删）+ `git revert e981541`。
- **R-P172-2**（仅模板）：还原 `templates/spec_runner_adapter.py` → v1.1、`templates/examples/spec_workflow_adapter.py` → v1.2（含 env 注入行保留）；外仓冻结不受影响。

## 4. 异基座轮 E″（2026-11-30，用户指令「执行异构复审」）

> **独立性（诚实）**：生成端（SW-1 执行轮，DeepSeek-V4.1-Flash）≠ 复核端（本轮 GLM-5.3-Flash）= **真异基座**（依据 = 环境切换通知，仓内不可机械验证）；但 E″ = 编排者自身主代理实例，**非全新上下文、非全盲**（编排层信息先前轮次可见），独立性弱于人类轮。登记纪律沿用 P-167 §7.5 / P-170 E′ 先例：**更高等级参考证据，不改变 C1~C8 判定**。

### 4.1 口径

先判后对账：只读 [DESIGN §1](DESIGN.md)（J1~J8）与 §2（D1~D5），逐项开文件实测并先锁定判定，之后才对账本表 §1~§2 与 [IMPLEMENTATION §2~§3](IMPLEMENTATION.md)。

### 4.2 逐项复核读数（E″）

| # | 判据 | E″ 实测 | 判定 |
|---|---|---|---|
| J1 | 外仓 FREEZE 横幅 | 首屏直读：FREEZE / 唯一真值迁移 / ≥1.11.1 / HEAD `340be827` / v1.0.0 / 243 commits / 恢复与重新冻结命令齐全；冻结后 HEAD = `e981541` | 符合 |
| J2 | 外仓写入被拒 + 52 session 保留 | 写探针 4/4 `UnauthorizedAccessException`（新建 session / 追加既有 session / README 写句柄 / runner 写句柄）；读正常；52 不变；`git status` 空 | 符合 |
| J3 | RUNNER 不含旧路径 + fail-fast | 两模板 `RUNNER` 默认值分别为占位 / 本仓真值路径；`gates` exit 0（不触碰 runner，§3 已如实记录）；`dry-run gate probe` / `status`（占位未改）均 **exit 2** + 指引 | 符合 |
| J4 | 版本门槛 + 弃用告警非阻断 | 两模板 `MIN_RUNNER_VERSION="1.11.1"`；临时副本（RUNNER=外仓）`dry-run` → stderr `[deprecated]` 告警 + **exit 0**（非阻断） | 符合 |
| J5 | `step-gate` / `verify-anchor` 透传 | 成品适配器真跑：step-gate（`specwf-p172-20261130`）exit 0「决策链一致 pass」；verify-anchor exit 0（**10 真实 / 0 硬 / 0 软**） | 符合 |
| J6 | 陈旧注释 0 | grep `F:\Spec_Runner\sessions` = **0** 处（`LEGACY_RUNNER_DIR` 为告警常量，非陈旧注释） | 符合 |
| J7 | 三侧表述一致 | 仓内 README / CODE_WIKI v1.232 / 外仓 README 关键词同口径（唯一真值 / FREEZE 只读 / 不接收新 session / 不删除 / ≥1.11.1 / pin `aedd226`） | 符合 |
| J8 | 迁移清单 | [MIGRATION.md](MIGRATION.md) §1~§4：版本钉住表（≥1.11.1 / pin `aedd226`）/ 7 前缀（22+10+7+6+5+1+1 = 52）/ 接入方式未测（H-2）标注 / 5 步迁移 / 两级回退 | 符合 |

编译与卫生：两模板 `-W error::SyntaxWarning -m py_compile` exit 0；runner 本体零改动（`spec_runner.py` 不在本批变更集）。

### 4.3 观察与结论

| # | 观察 | 定级 |
|---|---|---|
| O1 | DESIGN J3 核验方式写「执行 `gates` 子命令读数」，但 `gates` 本身不触发 fail-fast（exit 0，仅列 GATES 表；IMPLEMENTATION §3 已如实记录）；fail-fast 实际经 `dry-run` / `status`（触碰 runner 的路径）验证 exit 2。判据实质满足，核验方式描述偏松 | 观察非缺陷 |
| O2 | IMPLEMENTATION §3 的 verify-anchor 真跑对象为 `specwf-p167-20261130b`；E″ 改在本批 session `specwf-p172-20261130` 上真跑，同样 exit 0（10/0/0）——补充覆盖，无矛盾 | 观察非缺陷 |
| O3 | E″ 写探针的 README / runner 拒绝以「打开写句柄（未写入即关闭）」方式验证，与执行轮探针形式不同、机制等价（`UnauthorizedAccessException`，文件内容零改动） | 观察非缺陷 |

**结论**：J1~J8 逐项符合；与 CHECKLIST §1~§2 / IMPLEMENTATION §2~§3 对账**无分歧、未发现新问题**；观察 3 条均非缺陷、不改变 C1~C8 判定。CHECKLIST 维持 **accepting**（人类轮验收仍可选）。
