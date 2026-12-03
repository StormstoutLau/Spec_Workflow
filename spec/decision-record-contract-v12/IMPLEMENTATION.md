# 实施文档：决策记录契约 v1.2-draft（C-1 闭集三键 + C-2 锚点四态 + 警告级 lint）

---

id: decision-record-contract-v12-IMPLEMENTATION
type: design
version: 1.0
status: verified
date: 2026-12-04
depends: [decision-record-contract-v12-DESIGN, decision-record-contract-v12-RESEARCH]
upstream: null

---

> **Feature**: decision-record-contract-v12（P-171 / Layer-1 · T1）
> **Spec 步骤**: Step 5-6
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **基于调研**: [RESEARCH.md](./RESEARCH.md)

## 1. 实施概述

本批只做两件事：① 把 `FWK-DECISION-RECORD` 从 **v1.1 → v1.2**（文档内标注 **draft-candidate**，`status` 保持 `active`），以**可选扩展**形态并入 C-1 闭集三键与 C-2 锚点 support 四态；② 新增**警告级** lint（`scripts/decision_record_lint.py`）及 9 例测试。零 hook 改动、零 `step-gate` pass/fail 变更、零第三方依赖、不进入 P2/P3。

## 2. 变更清单

| # | 文件 | 变更 | 内容 |
|---|---|---|---|
| 1 | [docs/DECISION_RECORD_CONTRACT.md](../../docs/DECISION_RECORD_CONTRACT.md) | v1.1 → **v1.2** | front-matter `version: 1.2` / `date: 2026-12-04` / `status: active`；头注 draft-candidate；新增 §1.1 C-1、§1.2 C-2、§4 I-5；§5 修订历史加 v1.2 行 |
| 2 | [scripts/decision_record_lint.py](../../scripts/decision_record_lint.py) | **新建** | stdlib-only lint：作用域 = 显式声明事件；C1a~C1d + C2；恒 exit 0；`--session` / `--sessions-dir` / `--json` |
| 3 | [tests/test_decision_record_lint.py](../../tests/test_decision_record_lint.py) | **新建** | 9 例：合法 / C1a / C1b / C1c / C1d（含平凡理由）/ C2 / 历史越界 / 恒 exit 0 |
| 4 | `spec/decision-record-contract-v12/` | **新建** | RESEARCH / DESIGN / IMPLEMENTATION / CHECKLIST 四文档（本批） |
| 5 | [docs/PROGRESS.md](../../docs/PROGRESS.md) | 行更新 | P-171 `pending → done` + 执行读数 |
| 6 | CODE_WIKI / CONSOLE / session | 视图 + 事件流 | v1.236 与计数重算；CONSOLE 重新生成；`specwf-p171-20261204` 五步链 |

### 2.1 契约增量（文件 1）

- **§1.1**：`options`（≥2 / 非空 ≤200 / 无重复 / 须含 `status_quo` 或 `abstain`）、`chosen`（∈ options）、`reject_reason`（未选项逐条、禁「无」/同义反复）；三键位于记录**顶层**，**未声明 = 不适用**，**声明任一即整组校验**。
- **§1.2**：`evidence[].support` 四态 `supported / contradicted / mixed / insufficient_evidence`，缺省 `insufficient_evidence`；**不改变** `verify-anchor` 的存在性判定。
- **§4 I-5**：lint 为**警告级、非阻断**，不接 pre-commit、不改 `step-gate`；转正须另立裁决。
- 八字段、两时点、§2 映射表、I-1~I-4 **逐字未动**。

### 2.2 lint（文件 2）

- 常量：`SUPPORT_STATES` / `C1_KEYS` / `RE_STATUS_QUO`（允许 `status_quo（不做）` 括注）/ `TRIVIAL_REASONS`（小词表启发式）。
- 作用域：仅 `event = decision`，且显式声明 C-1 键或 `metadata.evidence[].support`；**未声明不检查**。
- 检查：C1a（list / ≥2 / 非空 str ≤200 / 无重复）、C1b（含 `status_quo` 或 `abstain`）、C1c（`chosen` ∈ `options`）、C1d（未选项均有非平凡理由）、C2（support 枚举）。
- 输出：`[WARN] <file>:seq<seq> <code> <detail>` + 汇总行；`--json` 机读；**恒 exit 0**（目录缺失 / 坏行亦 0）。

### 2.3 测试（文件 3）

| 用例 | 断言 |
|---|---|
| `test_valid_record_zero_warnings` | 合法声明零告警 |
| `test_duplicate_options` | 重复 options → C1a |
| `test_missing_status_quo` | 缺 status_quo/abstain → C1b |
| `test_chosen_not_in_options` | chosen 不在闭集 → C1c |
| `test_missing_reject_reason` | 未选项无理由 → C1d |
| `test_trivial_reject_reason` | 理由「无」/「不选」→ C1d ×2 |
| `test_bad_support_state` | support 非法枚举 → C2 |
| `test_legacy_event_out_of_scope` | 未声明 C-1/C-2 的旧事件 → 作用域内 0（零历史告警） |
| `test_exit_zero_with_warnings` | 有警告 / 坏输入仍 exit 0 |

## 3. 实跑读数（E1，2026-12-04）

### 3.1 单元测试

```text
python -m unittest tests.test_decision_record_lint -v
Ran 9 tests in 0.0xx s
OK
TEST_EXIT=0
```

### 3.2 lint 真实会话

```text
python scripts/decision_record_lint.py
decision_record_lint: 0 警告 / 决策事件 1001（作用域内 0）
LINT_EXIT=0
```

> 本批 session 落档前为 996（RESEARCH A-8）；落档后 **1001**（含本批 5 条 decision，均未声明 C-1/C-2）⇒ 作用域内 0、零历史告警（I-D2 成立）。

### 3.3 门禁链（收尾复跑）

| 检查 | 命令 | 读数（E1） | 退出 |
|---|---|---|---|
| DC 契约 | `python scripts/dc_validator.py --check-all` | 全仓通过（含契约 v1.2 / 四文档 front-matter） | 0 |
| 视图枚举 | `python scripts/repo_stats.py` | 0 违规（declared `scripts` 11 / `spec_feature_dirs` 47 / `progress_tasks` 173） | 0 |
| 控制台 | `python scripts/console_gen.py --check` | 与派生视图一致 | 0 |
| step-gate | `python tools/spec_runner/spec_runner.py step-gate --session specwf-p171-20261204 --expect research design implement verify finalize` | 五步链完整、锚点形态合法 | 0 |
| 锚点存在性 | `python tools/spec_runner/spec_runner.py verify-anchor specwf-p171-20261204` | 真实锚点全通过（0 硬 / 0 软） | 0 |
| 批次强制 | `python scripts/step_enforce.py --base HEAD docs/PROGRESS.md tools/spec_runner/sessions/specwf-p171-20261204.jsonl spec/decision-record-contract-v12/*.md spec/decision-record-pilot/DESIGN.md` | batch 模式 + `digest_bound=1`（四文档 + 关联 pilot DESIGN 的 sha256 绑定） | 0 |

## 4. 边界（诚实）

1. **不扩 DC2 词表**：`framework` 仍只允许 `active / deprecated`；「v1.2-draft」由版本号 + 文档内 draft-candidate 表达（DESIGN D1）。
2. **不改任何门禁**：`step-gate` / `verify-anchor` / `dc_validator` / `repo_stats` / `console_gen` / pre-commit 六 hook 零改动；lint 不接入任何阻断链（I-5）。
3. **零真实使用样本**：lint 误报率仅有 9 例构造样本，「同义反复」为小词表启发式（RESEARCH [H3]）。
4. **不进入 P2/P3**：P2 锚点语义扩展、P3 其他借用项本批不触碰。
5. **历史 0 声明**：996 条历史 `decision` 事件无一显式声明 C-1/C-2，故本批无法产出真实分布读数（RESEARCH A-8 / B-2）。

## 5. 兼容性

| 面 | 结论 |
|---|---|
| v1.1 八字段 / 两时点 / §2 映射 / I-1~I-4 | 零变化（§1.1/§1.2 为追加节） |
| 旧 `decision` 事件 | 未声明新字段 ⇒ 不检查、不告警（I-D2） |
| `step-gate` / `verify-anchor` | 零改动；认证面不含新字段 |
| DC2 校验器 | 契约 v1.2 `type: framework` / `status: active` 合法 |
| 依赖 | 仅 Python 标准库（`argparse` / `json` / `os` / `re` / `sys`） |

## 6. 接口实施

```text
python scripts/decision_record_lint.py                    # 全量 sessions（警告级）
python scripts/decision_record_lint.py --session <SID>    # 单 session
python scripts/decision_record_lint.py --sessions-dir DIR --json
```

**签名一致性**：与 DESIGN §5 一致 ✅。退出码恒 0（I-D1）；非 JSON 输出格式与 DESIGN §5 示例一致。

## 7. 不变式实施

| 不变式（DESIGN §6） | 实施位置 | 验证 |
|---|---|---|
| I-D1 lint 恒 exit 0 | `main()` 末尾无条件 `return 0`；异常路径不抛 | `test_always_exit_zero` |
| I-D2 未声明不告警 | `_iter_events` 后作用域过滤（`in_scope`） | `test_legacy_out_of_scope` + 真实会话 0 警告 |
| I-D3 旧语义零变化 | 契约追加 §1.1/§1.2/I-5，旧节逐字未动 | `dc_validator --check-all` + diff 审阅 |

## 8. 测试策略

- 单元：9 例（见 §2.3），覆盖 5 个检查码 + 作用域边界 + 恒 exit 0。
- 集成：真实 `sessions/` 全量跑（996 decision / 0 声明）验证零历史告警。
- 门禁：§3.3 六项复跑。

## 9. 幻觉抑制审查（Step 6 Review）

- [x] 无外部依赖 / 无虚构库：仅标准库；未查询 PyPI（不需要）。
- [x] 接口签名与 DESIGN §5 一致；无不可实现的类型组合。
- [x] 实施与设计对齐：D1 版本策略 / D2 三键 / D3 四态 / D4 作用域与消费面 / D5 兼容 逐项落地。
- [x] 无设计未覆盖的实施；无低效操作（单遍扫描，O(事件数)，无重复 I/O）。

## 10. 实施步骤

| Step | 内容 | 证据 |
|---|---|---|
| 1 | 契约 v1.1 → v1.2（§1.1 / §1.2 / I-5 / 修订历史 / 头注） | 契约 front-matter + 节 |
| 2 | 新建 `scripts/decision_record_lint.py` | §3.2 实跑 |
| 3 | 新建 `tests/test_decision_record_lint.py` | §3.1 9/9 |
| 4 | 四文档落档 | 本目录 |
| 5 | 视图回写（PROGRESS / CODE_WIKI / CONSOLE） | §3.3 |
| 6 | session 五步链 + digest 绑定 + 门禁复跑 | §3.3 |

## 11. ADR-0010 三问

- **Q1 Layer** = Layer-1（改契约真值源 + 新增 `scripts/` / `tests/`）。
- **Q2 授权** = 用户指令「执行 P-171 契约 v1.2-draft + lint」。
- **Q3 副作用** = 契约 v1.1 → v1.2（可逆）+ 新脚本 + 新测试 + 四文档 + 视图；零 hook、零 pass/fail、零依赖。
