# 实施文档：补回流——`a003d98` 3 条仓治理惯例去项目化

---

id: backflow-governance-conventions-IMPLEMENTATION
type: design
version: 1.0
status: verified
date: 2026-12-04
depends: [backflow-governance-conventions-DESIGN, backflow-governance-conventions-RESEARCH]
upstream: null

---

> **Feature**: backflow-governance-conventions（P-173 / T1）
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **Spec 步骤**: Step 5-6

## 1. 实施概述

把 3 条惯例分别并入既有条款：PLAN DC1 范围注、PLAN DC3 子注、SPEC_PROCESS fixture 来源注；同步版本号（PLAN 1.9.2 / SPEC_PROCESS 1.7.3）与视图。零代码、零新门禁、仅约束新文档 / 新 fixture。

## 2. 变更清单

| # | 文件 | 变更 | 内容 |
|---|---|---|---|
| 1 | [spec/doc-contract/PLAN.md](../doc-contract/PLAN.md) | `1.9.1 → 1.9.2` | DC1 适用范围注（L59-60）+ DC3 本地留存引用注（L109-111）+ 修订历史行 |
| 2 | [SPEC_PROCESS.md](../../SPEC_PROCESS.md) | `1.7.2 → 1.7.3` | 文末新增「fixture 来源标注」子节（L603-605）+ 修订历史行 |
| 3 | `spec/backflow-governance-conventions/` | 新建 | RESEARCH / DESIGN / IMPLEMENTATION / CHECKLIST 四文档 |
| 4 | [CODE_WIKI.md](../../CODE_WIKI.md) | 视图 | 当前态版本引用同步（PLAN / SPEC_PROCESS）+ 本批 banner + feature 树/§9 行 |
| 5 | [docs/PROGRESS.md](../../docs/PROGRESS.md) | 行更新 | P-173 `in-progress → done` + 执行读数 |
| 6 | session | 事件流 | `specwf-p173-20261204` 五步 + 四文档 + downstream-compliance digest |

### 2.1 条款文本（逐字）

**D1（PLAN DC1，L59-60）**：上表「每份文档」指每份需要进入 DC 契约面的文档；DC1 七字段强制面仅覆盖 `spec/<feature>/` 新 feature 文档；存量 `docs/**` 不追溯回填；M2 对无 front-matter 文件保持 `skip`；已有 front-matter 文档仍按七字段校验。

**D2（PLAN DC3，L109-111）**：本地留存 / 仓库外路径可作 provenance；按四档标注（优先档 4 / 档 2）；档位前缀是 M5 既有豁免面；断链属有意取舍；正文须给可独立理解结论；不新增第 5 档、不改 M5；仅新文档。

**D3（SPEC_PROCESS，L603-605）**：`tests/fixtures/` 引入外部出版物副本须注明来源 + 可获得性；受版权限制不得入库者显式说明；不得放来源不明副本；仅新 fixture、不追溯、零新门禁。

## 3. 实跑读数（E1，2026-12-04）

### 3.1 条款存在性

```text
grep -n "适用范围（P-173" spec/doc-contract/PLAN.md      → L59 命中
grep -n "本地留存 / 仓库外引用注" spec/doc-contract/PLAN.md → L109 命中
grep -n "fixture 来源标注（P-173" SPEC_PROCESS.md        → L603 命中
```

### 3.2 版本一致性

```text
spec/doc-contract/PLAN.md front-matter version: 1.9.2
SPEC_PROCESS.md front-matter version: 1.7.3
dc_validator --check-all → DC5 0 违规
```

### 3.3 门禁链

| 检查 | 命令 | 读数（E1） | 退出 |
|---|---|---|---|
| DC 契约 | `python scripts/dc_validator.py --check-all` | 195 文件 / 48 结果 / 0 违规 | 0 |
| 视图枚举 | `python scripts/repo_stats.py` | 0 违规（`spec_feature_dirs` 48 / `progress_tasks` 173） | 0 |
| 控制台 | `python scripts/console_gen.py --check` | 与派生视图一致 | 0 |
| step-gate | `python tools/spec_runner/spec_runner.py step-gate --session specwf-p173-20261204 --expect research design implement verify finalize` | 五步链完整 | 0 |
| verify-anchor | `python tools/spec_runner/spec_runner.py verify-anchor --session specwf-p173-20261204` | 12 真实 / 0 硬 / 0 软 | 0 |
| step_enforce | `python scripts/step_enforce.py --base HEAD <本批受判文件>` | batch + `digest_bound=1` | 0 |

### 3.4 T1 八道 Review 出口

| Review | 出口 |
|---|---|
| Step 2 调研 Review | RESEARCH §3 逐条 E1 + F4 验证表 |
| Step 4 设计 Review | DESIGN §10 五项勾选 + 替代方案否决 |
| Step 6 实施 Review | 本文 §9（依赖 / 条款 / 对齐 / 低效） |
| Step 8 一致性 Review | CHECKLIST §1（四文档对齐） |
| 契约面 Review | DC1 七字段零改动 / DC3 四档零新增 |
| 版本面 Review | PLAN 1.9.2 / SPEC_PROCESS 1.7.3 + DC5 0 违规 |
| 门禁面 Review | 六项 exit 0；无新 hook / 新判据 |
| 边界 Review | 3 条上限 / 不追溯 / 不新建规范 |

## 4. 边界（诚实）

1. 存量 `D:\RPC` / `F:\Cpp_Hub` 等未标注引用**不追溯**（RESEARCH H3）。
2. 本仓无 `tests/fixtures/`，惯例 #8 落地后**零执行样本**（RESEARCH H2）。
3. 不改 `dc_validator` / `repo_stats` / `console_gen` / `step-gate` 判据；不新增 hook。
4. 3 条为上限；不借机扩大范围。

## 5. 兼容性

| 面 | 结论 |
|---|---|
| DC1 七字段 / 词表 | 零改动；已有 front-matter 文档仍按七字段校验 |
| DC3 四档 | 零新增；M5 判据零改动 |
| 存量 `docs/**` | 不追溯；无 front-matter 文件保持 `skip` |
| 存量 fixture | 无（目录不存在）；不追溯 |
| 版本引用 | CODE_WIKI 当前态同步；DC5 全仓 0 违规 |

## 6. 条款位置

| 条款 | 文件 | 位置 |
|---|---|---|
| DC1 范围注 | `spec/doc-contract/PLAN.md` | DC1 位置约定之后（L59-60） |
| DC3 子注 | `spec/doc-contract/PLAN.md` | DC3 四档表之后（L109-111） |
| fixture 来源注 | `SPEC_PROCESS.md` | 契约取证字段节末尾（L603-605） |

## 7. 不变式实施

| 不变式（DESIGN §6） | 实施位置 | 验证 |
|---|---|---|
| I-D1 DC1 七字段零改动 | PLAN DC1 表未动，仅加范围注 | `git diff` 审阅 + dc_validator |
| I-D2 DC3 四档零新增 | 表未动，仅加子注 | `git diff` 审阅 |
| I-D3 不新增 RULE / 门禁 | SPEC_PROCESS 仅加文末子节 | 无 hook 改动 |
| I-D4 仅新文档 / 新 fixture | 三条均写明「不追溯」 | 条款文本 |

## 8. 测试策略

- 文档测试：三条 grep 命中（§3.1）+ 版本 front-matter（§3.2）。
- 门禁测试：§3.3 六项。
- 反向检查：`git diff` 确认 DC1 表 / DC3 表 / 校验器零改动。

## 9. 幻觉抑制审查（Step 6 Review）

- [x] 无外部依赖 / 无虚构库：本批仅文档改动。
- [x] 条款与 DESIGN D1~D3 逐字一致。
- [x] 实施与设计对齐：3 条、3 位置、3 版本动作。
- [x] 无设计未覆盖的实施；无低效操作（无代码）。

## 10. 实施步骤

| Step | 内容 | 证据 |
|---|---|---|
| 1 | PLAN DC1 范围注 + 版本 1.9.2 | §3.1 / §3.2 |
| 2 | PLAN DC3 子注 | §3.1 |
| 3 | SPEC_PROCESS fixture 注 + 版本 1.7.3 | §3.1 / §3.2 |
| 4 | 四文档落档 | 本目录 |
| 5 | 视图回写（PROGRESS / CODE_WIKI / CONSOLE） | §3.3 |
| 6 | session 五步 + digest + 门禁 | §3.3 |

## 11. ADR-0010 三问

- **Q1 Layer** = Layer-1（改文档契约定义 + 流程宪法）。
- **Q2 授权** = 用户指令「开P 173 按照吃狗粮执行」→「好的，执行吧」。
- **Q3 副作用** = 两处契约注 + 一处流程注；纯文档、可逆；零代码、零门禁。
