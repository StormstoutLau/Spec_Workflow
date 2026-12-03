# 调研文档：决策记录契约 v1.2-draft（C-1 闭集三键 + C-2 锚点四态 + 警告级 lint）

---

id: decision-record-contract-v12-RESEARCH
type: design
version: 1.0
status: verified
date: 2026-12-04
depends: [FWK-DECISION-RECORD, decision-model-borrowing-RESEARCH, decision-record-pilot-DESIGN, SPEC-PROCESS]
upstream: null

---

> **Feature**: decision-record-contract-v12（P-171 / Layer-1 · T1）
> **任务来源**: 用户指令「执行 P-171 契约 v1.2-draft + lint」+ PROGRESS P-171 登记行
> **Spec 步骤**: Step 1-2
> **范围边界**: 只做契约增量与**警告级** lint；不改 `step-gate` pass/fail、不加阻断 hook、不进入 P2/P3。

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 10 | 仓内文件直读（契约 / 来源调研 / 校验器 / runner / sessions / hooks） |
| B 推断类 | 4 | 由 A 类推出的判定（见附录 B） |
| C 类（决策） | 3 | 本批建议（C-1~C-3） |
| 假设区 | 3 | 未实测项（见 §6 假设区 H1~H3） |

## 1. 目标

把 P-166 登记的 **C-1（闭集三键）/ C-2（锚点 support 四态）** 按 **C-8（单一 schema 纪律）** 增量并入 `FWK-DECISION-RECORD`，并落一个**警告级** lint；同时回答两个前置问题：① 在 DC2 词表无 `draft` 的约束下如何表达 v1.2-draft；② lint 的作用域与机械消费面应如何预注册才不违反「不改 pass/fail」。

## 2. 方法

### 2.1 来源清单（F1 日期 / F2 版本）

| # | 来源 | 版本 / 标识 | 读取方式 | 日期 | 等级 |
|---|---|---|---|---|---|
| S1 | [docs/DECISION_RECORD_CONTRACT.md](../../docs/DECISION_RECORD_CONTRACT.md) | `version: 1.1` / `status: active` | 直读 | 2026-12-04 | E1 |
| S2 | [spec/decision-model-borrowing/RESEARCH.md](../decision-model-borrowing/RESEARCH.md) | `version: 2.4` | 直读 | 2026-12-04 | E1 |
| S3 | [spec/decision-record-pilot/DESIGN.md](../decision-record-pilot/DESIGN.md) + P1_TRIAL_SHEET | DESIGN `v1.2` / SHEET `v1.5` | 直读 | 2026-12-04 | E1 |
| S4 | [scripts/dc_validator.py](../../scripts/dc_validator.py) | 仓内当前版（DC2 词表 L31-41） | 直读 | 2026-12-04 | E1 |
| S5 | [tools/spec_runner/spec_runner.py](../../tools/spec_runner/spec_runner.py) | `VERSION = "1.11.1"`（`_decision_chain` / `cmd_verify_anchor`） | 直读 | 2026-12-04 | E1 |
| S6 | `tools/spec_runner/sessions/*.jsonl` | 213 文件 / 996 decision 事件 | 全量计数 | 2026-12-04 | E1 |
| S7 | `.pre-commit-config.yaml` | 6 道 hook | 直读 | 2026-12-04 | E1 |

### 2.2 降级链（F3）

无外部检索需求（本批为仓内契约增量）；未发生降级。

## 3. 取证

【A】A-1 契约 v1.1 的 schema = 八字段 + 两时点（§1 表 10 行），并含 §2 三载体映射、§3 D1-D4 注记、§4 I-1~I-4（S1）。

【A】A-2 C-1 原文：决策事件增**闭集三键**——`options[]`（≥2，含 `status_quo` 或 `abstain`）、`chosen`、未选项的 `reject_reason`；机械校验 `chosen ∈ options` / 无重复 / 非选中项均有理由（S2 §C L130）。

【A】A-3 C-2 原文：锚点增 `support` **四态**——`supported` / `contradicted` / `mixed` / `insufficient_evidence`，默认「未验证」；`verify-anchor` 继续只查存在性（S2 L132）。

【A】A-4 C-8 原文：继续以 `FWK-DECISION-RECORD` 为唯一决策记录 schema，把 C-1/C-2 作为**同一契约的增量**，不另建第二套 schema（S2 L220）。

【A】A-5 DC2 词表（S4 L31-41）：`framework` 的 status 允许集 = `active` / `deprecated`，**无 `draft`**；`design` 才有 `draft / in-review / verified / superseded`。

【A】A-6 `step-gate` 的检查面（S5 `_decision_chain`）：八字段齐 + `metadata.step_id/step_seq` + `evidence` 非空 + step 位序/重复 + 锚点**形态**；**不含** options/chosen/reject_reason/support。

【A】A-7 `verify-anchor` 只验锚点**存在性**（文件 / § 节 / 行号可解析），不判断支持关系（S5 `cmd_verify_anchor`）。

【A】A-8 会话实测（S6，2026-12-04）：`sessions/*.jsonl` 共 **213** 文件；`event = decision` 共 **996** 条；含 `"options"` 的 **0** 条；含 `"support"` 的 **0** 条。

【A】A-9 P-167 收口读数（S3）：P1 按 v1.1 判据**通过（AI 独立轮口径）**——伪选项率 0%（主填 / B / C / D 四轮）、判定池两两一致中位 **85%**；**人类轮未执行**。

【A】A-10 当前 pre-commit 共 **6** 道 hook（S7），其中无决策记录 schema lint。

## 4. 判断（B）

见附录 B 机读登记。

- **B-1**：C-1/C-2 可按 C-8 以**增量**并入同一契约（不建第二套 schema）——机制上只需在 §1 追加可选字段组与一条不变式。
- **B-2**：因 A-8 的 0/0，采用「**显式声明才检查**」的作用域可做到**零历史告警**；若反向采用「缺省即告警」，会在 996 条历史事件上产生噪声并实质改变旧记录的解释。
- **B-3**：警告级 lint 与 I-4（不进验证端）**正交**——lint 只读 session 事件、不产出裁决；只要恒 exit 0 且不接 hook，就不改变 `step-gate` 的 pass/fail（A-6）。
- **B-4**：在 A-5 的词表约束下，「v1.2-draft」只能以**版本号 1.2 + 文档内 draft-candidate 标注**表达；扩词表属于修改 DC2 契约（T1 强制升级面），不应在本批夹带。

## 5. 建议（C）

- **C-1**：契约 `FWK-DECISION-RECORD` **v1.1 → v1.2**（draft-candidate）——新增 §1.1 C-1 三键（可选声明、声明即整组校验）、§1.2 C-2 support 四态（缺省 `insufficient_evidence`）、I-5（lint 非阻断）；八字段与 I-1~I-4 不变。
- **C-2**：新增 `scripts/decision_record_lint.py`——只读 sessions、只查显式声明事件、恒 exit 0、不接 hook；支持 `--session` / `--sessions-dir` / `--json`。
- **C-3**：新增 `tests/test_decision_record_lint.py`（9 例：合法零告警 / C1a~C1d / C2 / 历史越界 / 恒 exit 0）。

## 6. 假设区

- **[H1]** C-1 转正后的「伪选项率」变化**未测**——P-167 只测了人工试填，未测「写入事件流 + lint」后的行为变化（无对照）。
- **[H2]** 其他消费仓是否采用 C-1/C-2 **未知**（本批只在本仓落地）。
- **[H3]** lint 的误报率仅有 9 例构造样本，**无真实使用样本**；「同义反复」判定为启发式（小词表 + 等值判定），非语义判定。

## 附录 B. B 推断类断言清单（机读登记）

```json
[
  {"id": "B1", "claim": "C-1/C-2 可按 C-8 增量并入同一契约", "basis": ["A-2", "A-3", "A-4", "A-1"]},
  {"id": "B2", "claim": "显式声明才检查可做到零历史告警", "basis": ["A-8"]},
  {"id": "B3", "claim": "警告级 lint 与 I-4 正交且不改变 step-gate", "basis": ["A-6", "A-7"]},
  {"id": "B4", "claim": "v1.2-draft 只能以版本号 + draft-candidate 标注表达", "basis": ["A-5"]}
]
```
