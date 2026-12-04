# Spec_Runner 迁移清单（U-3）

---

id: spec-runner-dual-source-archive-MIGRATION
type: design
version: 1.1
status: verified
date: 2026-12-04
depends: [spec-runner-dual-source-archive-DESIGN, spec-runner-review-remediation-RESEARCH]
upstream: [spec/spec-runner-review-remediation/RESEARCH.md §10, P-172, P-174]

---

> **用途**: U-1 裁决（外仓 FREEZE）后的下游迁移清单（U-3 承接）；**v1.1 起含 §5 直连接入与事件流规范（P-174）**。
> **边界（诚实）**: §2 前缀与 session 数来自 A-4（2026-11-30 全量解析）；**H-2「接入方式未测」已由 P-174 部分消解**——factor_pipeline / CDO 两个直连项目实测（§5.1），其余前缀仍待下游确认；迁移窗内不一次性切断。

## 1. 版本钉住

| 项 | 值 |
|---|---|
| 唯一真值 | 本仓 `tools/spec_runner/spec_runner.py` |
| 最低版本 | **1.11.1**（含 `step-gate` / `verify-anchor` / 编码加固） |
| 本仓 pin commit | `aedd226`（P-170 交付提交） |
| 旧入口（只读） | `F:\Spec_Runner\spec_runner.py`（v1.0.0 / HEAD `340be827`，FREEZE） |

## 2. 前缀清单（外仓 52 session）

> 本节只覆盖**外仓历史 session 的迁移**；已直接接入本仓 runner（事件流实时落本仓 `sessions/`）的项目见 **§5.1**。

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

## 5. 直连接入与事件流规范（P-174 补充，v1.1）

> **定位**: §1~§4 解决「旧仓 → 本仓」的**迁移**；本节解决迁移完成后的**持续接入**——外部项目直接以 `RUNNER = <Spec_Workflow>/tools/spec_runner/spec_runner.py` 调用本仓 runner，gate 事件流落在本仓 `sessions/`。**零代码、零新门禁**；本节不可机械拦截，唯一机械面是 §5.3 的既有正则隔离。
> **来源**: 用户指令「先处理外部项目事件流接入规范成文」+ 3 份已入库外部 session（`38419c3`）实测 + P-168 `[H2]`「接入方式未测」。

### 5.1 在册直连项目

| 项目 | session 前缀 | 命令工作目录 | 接入方式 | 版本 | 证据（E1） |
|---|---|---|---|---|---|
| factor_pipeline | `factorpipe` | `f:\Coding\factor_pipeline` | 适配器壳 `scripts/spec_runner_adapter.py` 直连本仓 runner（`RUNNER` 硬编码本仓路径） | ≥1.11.0（记录于其 EXECUTION 文档） | 4 份 session 入库：`factorpipe-probe-20261117`（1 gate）、`factorpipe-govbase-step5-20261117`（2 gate）、`factorpipe-govbase-step9-20261117`（32 gate），36 gate / 0 fail；其 `docs/EXECUTION_V3.6.0_GOVERNANCE_BASE.md` L1101 明写「session 落 `F:\Spec_Workflow\tools\spec_runner\sessions\factorpipe-*.jsonl`」 |
| CDO（CDO_8.1） | `cdo` | `D:\Article\Working paper\CDO\CDO_8.1` | 同形态（探针实证；适配器细节未取证） | 未记录 | `cdo-probe-20261201`（1 gate pass） |

「在册」= 其 gate 事件流已实际入库。新增直连项目按 §5.2 命名后可自行向本表追加一行并升次版本（T3 文档批即可）。

### 5.2 命名规范

- 形态：`{PREFIX}-{name}-{yyyymmdd}`（runner 模板默认；见 `tools/spec_runner/README.md` §接入自检）。
- `PREFIX` = 项目短名（小写字母 / 数字 / 连字符），**全仓唯一**，不得复用既有前缀。
- **禁止** 整体匹配 `specwf-p\d{3}-`：`specwf` 前缀 + `p` + 三位数字是本仓批次的受判形态，外部项目占用会撞入 `step_enforce` 受判面与 P 号体系（后果 = 被判「批次声明缺失」，而非静默忽略）。
- 已用前缀登记：`factorv3` / `factorlab` / `finagent` / `macrodata` / `oe` / `myproj`（外仓迁移，§2）+ `factorpipe` / `cdo`（直连在册，§5.1）。

### 5.3 落点与隔离

- 默认落点 = 本仓 `tools/spec_runner/sessions/`（由 runner `__file__` 派生；与 cwd 无关）。
- 需项目本地留存时设 `SR_SESSIONS_DIR=<项目本地目录>`（runner 既有能力，非本规范新增）。
- **机械隔离面（既有，非新增门禁）**：`scripts/step_enforce.py` 的 `SESSION_RE` 只把 `specwf-p\d{3}-*.jsonl` 识别为批次 session，`_sessions_for_pid` 只 glob `specwf-{key}-*` ⇒ 其他前缀不进入批次判定、不参与 P-137 的 `evidence_digest` 校验、不影响 sorted-last session 语义。
- `repo_stats` / `console_gen` 不扫描 sessions 目录内容 ⇒ 外部事件流不改变视图计数与 `declared` 读数。

### 5.4 入库与审计

- 外部 gate 流水**可按批入库**，也可仅留在工作区（定期清理）；入库**不占 P 号**、不写 CODE_WIKI `declared` 计数。
- 入库提交信息建议 `chore(sessions):` + 项目名 + gate 计数（先例 `38419c3`：4 份 / 36 gate / 0 fail）。
- 外部 session **不构成**本仓批次证据：不得用于 `step-gate` / `verify-anchor` 的批次判定，也不得替代 PROGRESS P 行要求的取证锚点。

### 5.5 边界（诚实）

- 命名约束是**约定而非门禁**：当前无校验器拦截前缀冲突；唯一起机械作用的是 §5.3 的正则隔离。若未来出现外部 `specwf-pNNN` 命名，正确处置是改外部命名而非加门禁。
- 「在册」只表示事件流已入库，**不等于**已核验其接入配置正确（版本钉住 / 适配器实现）；CDO 的 runner 版本未记录。
- 本表**不枚举**未接入的下游自建壳与其它机器副本（P-168 `[H4]` 同类边界）。
- 本节不改变 §1 的版本钉住与旧仓 FREEZE 语义；不覆盖 `step-gate` / `verify-anchor` 的批次语义。
- **回退（R-P174-1）**：删 §5 + §2 指针 + 还原 front-matter（v1.0 / date 2026-11-30 / upstream 去 P-174）+ 删 PROGRESS P-174 行 + 视图回写 + 删 session `specwf-p174-20261204`。
