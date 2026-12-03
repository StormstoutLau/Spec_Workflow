# 决策记录契约 v1.2-draft 与警告级 lint：设计

---

id: decision-record-contract-v12-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-04
depends: [decision-record-contract-v12-RESEARCH, FWK-DECISION-RECORD, ADR-0010]
upstream: [spec/decision-model-borrowing/RESEARCH.md §C]

---

> **Feature**: decision-record-contract-v12（P-171 / Layer-1 · T1）
> **任务来源**: 用户指令「执行 P-171 契约 v1.2-draft + lint」
> **前置**: P-167 收口 done（P1 通过，AI 独立轮口径；人类轮未执行）

## 1. 设计目标

1. 把 C-1 / C-2 并入 `FWK-DECISION-RECORD`（单一 schema，C-8）；
2. 在 DC2 词表无 `draft` 的约束下诚实表达 draft 状态；
3. 提供**警告级** lint，且不改变任何门禁语义。

## 2. 设计依据

| 调研发现 | 设计决策 | 引用 |
|---|---|---|
| C-1/C-2 是同一契约的增量（C-8） | D2 / D3 写入契约 §1.1 / §1.2 | RESEARCH A-2~A-4 |
| DC2 `framework` 无 `draft` | D1 版本 1.2 + draft-candidate 标注 | RESEARCH A-5 / B-4 |
| 996 条历史 decision 均未声明新字段 | D4「显式声明才检查」作用域 | RESEARCH A-8 / B-2 |
| step-gate 只查八字段与 step 序 | D4 lint 与 step-gate 正交、恒 exit 0 | RESEARCH A-6 / B-3 |
| verify-anchor 只查存在性 | D3 support 不改变 verify-anchor | RESEARCH A-7 |

## 3. 设计决策

### D1 版本策略：v1.2 + 文档内 draft-candidate（`status: active`）

- 版本号 = `1.2`；`status` 保持 `active`（不私扩 DC2 词表）；
- 文档头与修订历史标注 **draft-candidate**；字段为**可选扩展**，观察期内不构成强制；
- 转正触发（预声明）：用户裁决，或观察样本 ≥3 个「显式声明 C-1」的真实批次后重审。**本批不转正**。

### D2 C-1 三键：顶层、可选声明、声明即整组校验

- 位置：记录**顶层**（与 `category` 同级；session 事件即 `input.options` 等）；
- `options` ≥2、元素非空且 ≤200 字符、无重复、须含 `status_quo` 或 `abstain`（允许括注）；
- `chosen` ∈ `options`；
- `reject_reason`：每个未选项一条非空理由，禁止「无」/ 同义反复；
- **未声明 = 不适用**；声明任一键即按整组校验（警告级）。

### D3 C-2 support 四态：缺省 `insufficient_evidence`，不改变存在性判定

- `metadata.evidence[].support` 枚举：`supported` / `contradicted` / `mixed` / `insufficient_evidence`；
- 缺省 = `insufficient_evidence`（不告警）；
- `verify-anchor` **零改动**（仍只查存在性）；`support` 不触发自动改判。

### D4 lint 作用域与机械消费面（预注册）

| 项 | 预注册值 |
|---|---|
| 作用域 | `tools/spec_runner/sessions/*.jsonl` 中 `event=decision` 且**显式声明** C-1 键或 `evidence[].support` 的事件；未声明不检查 |
| 检查项 | C1a / C1b / C1c / C1d / C2（见 RESEARCH C-2 与脚本 docstring） |
| 输出 | `[WARN] <file>:seq<seq> <code> <detail>` + 汇总行；`--json` 机读 |
| 退出码 | **恒 0**（I-5；输入异常亦 0） |
| 消费面 | 人工调用 / CI 可选调用；**不接** pre-commit、不改 `step-gate`、不改 `dc_validator` / `repo_stats` / `console_gen` |
| 参数 | `--session` / `--sessions-dir`（测试用）/ `--json` |

### D5 向后兼容

- v1.1 八字段、两时点、§2 映射表、I-1~I-4 **零改动**；
- 新增 I-5（lint 非阻断）；
- 旧记录（未声明新字段）与旧工具（step-gate / verify-anchor）行为不变。

## 4. 替代方案（否决）

| 方案 | 描述 | 否决理由 |
|---|---|---|
| A 扩 DC2 词表加 `draft` | 让 framework 可 `status: draft` | 修改 DC2 契约定义（T1 强制升级面）+ 需要独立裁决；为一次 draft 表达扩大变更面 |
| B 新建第二套 schema | 另立 C-1/C-2 专用 schema | 直接违反 C-8（单一 schema 纪律），重演 DIS-009 指代漂移风险 |
| C lint 接入 step-gate | 让 C-1/C-2 参与 pass/fail | 违反 P-171 预声明边界（「不改 pass/fail、不加阻断 hook」）；且会把「建议字段」变成阻断面 |

## 5. 接口

```bash
python scripts/decision_record_lint.py                    # 全量 sessions（警告级）
python scripts/decision_record_lint.py --session <SID>    # 单 session
python scripts/decision_record_lint.py --sessions-dir DIR --json
```

输出（非 JSON 模式）：

```text
[WARN] <sid>.jsonl:seq1 C1c chosen 不在 options 中：'C'
decision_record_lint: 1 警告 / 决策事件 996（作用域内 1）
```

## 6. 不变式

1. **I-D1**：lint 恒 `exit 0`——任何输入（含目录缺失 / 坏行）都不阻断。
2. **I-D2**：未声明 C-1/C-2 字段的事件**不产生告警**（零历史噪声）。
3. **I-D3**：契约 v1.1 的八字段与 I-1~I-4 语义零变化；`step-gate` / `verify-anchor` 零改动。

## 7. 风险与缓解

| 风险 | 缓解 |
|---|---|
| 「同义反复」判定是启发式，可能漏判 | 明确登记为启发式（[H3]）；小词表 + 等值判定，宁可漏报不误伤 |
| draft-candidate 被误读为已强制 | 文档头 + §1.1/§1.2 标「可选扩展」+ I-5 + PROGRESS 行预声明 |
| lint 被误接入阻断链 | I-5 明文 + DESIGN D4 消费面预注册 + 无 hook 改动 |

## 8. 回退

- **R-P171-1（本批整体）**：契约还原 v1.1（删 §1.1/§1.2/I-5/修订行）+ 删 `scripts/decision_record_lint.py` + 删 `tests/test_decision_record_lint.py` + 删本 feature 四文档 + PROGRESS P-171 行回 pending + 视图回写 + 删 session。
- **R-P171-2（仅 lint）**：删脚本与测试，契约保留 v1.2（lint 缺失时段内 I-5 无实现载体，需同时回退 I-5 或标注「未实现」）。

## 9. ADR-0010 三问

- **Q1 Layer** = **Layer-1**（改 `scripts/` + `tests/` + 契约真值源）。
- **Q2 授权来源** = 用户指令「执行 P-171 契约 v1.2-draft + lint」。
- **Q3 副作用** = 契约 v1.1 → v1.2（可逆）+ 新脚本 + 新测试 + 四文档 + 视图；零 hook、零 pass/fail 变更、零依赖。
