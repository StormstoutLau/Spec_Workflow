# 设计文档：批7 RULE-5 复核机械化（弱判据）

---

id: r8-gate-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-08
depends: [r8-gate-RESEARCH, SPEC-PROCESS]
upstream: null

---

> **Feature**: r8-gate（P-186 / 批7 · T1）
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **判档**: **T1**——改动路径含 `scripts/step_enforce.py`（Layer-1 路径集）；另改 DC4 `rules` 块 RULE-5 承载字段（强制升级条款「RULE 块变更」）。不新增 RULE 编号、不改 DC1-DC5、不改 session 契约。

## 1. 设计目标

把「T1 批 ≥1 次输入面隔离复核 + M7 登记」变成提交时可执行的弱判据：**声明 T1 的批次（P ≥ 186）若 M7 §1 没有一条同时含本批 P 号与「输入面隔离」的样本行 ⇒ `step_enforce` exit 1**。

## 2. 逐条设计

### D1 判据

| 维度 | 取值 |
|---|---|
| 适用模式 | `batch` / `session` / `branch` / `batch-registration` |
| 适用档位 | P 行事项列 `tier == "T1"`（T3 / 无档位不要求） |
| 只前向边界 | `R8_GATE_MIN_P = 186`；P < 186 不判 |
| 样本判据 | M7 §1 任一表行同时满足：① 匹配 `P-0*<num>(?!\d)`（大小写不敏感）；② 含常量 `R8_KEYWORD = "输入面隔离"` |
| 失败 | exit 1，错误消息含 P 号、关键词与修补指引 |

### D2 严重度与诚实边界

- 级别 = **P2 阻断**（用户裁决「弱判据 + P2」）。
- 只验**登记存在性**，不验「审查者真异构 / 真独立」；后者仍由 M7 账本纪律 + 人工复核承担。防止「伪独立」不在本判据能力内，文档明示。
- M7 节缺失 / 表行缺失 ⇒ 空样本集 ⇒ T1 判红（fail-closed）。

### D3 实现

- 常量（`GATE_PATHS` 之后）：`R8_GATE_MIN_P = 186`、`R8_KEYWORD = "输入面隔离"`、`M7 = ROOT / "docs" / "M7_EVIDENCE_LOG.md"`。
- `_m7_input_review_lines()`：读 M7，定位 `^##\s*1[\.、]?\s*样本登记表`，收集到下一 `##` 前的 `|` 行；节缺失返回空表。
- `_verify_independent_review(d, rows)`：遍历 `d.pids`，仅对 `tier == "T1"` 且 `num >= R8_GATE_MIN_P` 的 P 判样本；无匹配 ⇒ 追加错误。
- 调用点：`main` 中 `_verify_tier` / `_check_session_progress_exempt` 之后、`verify_digests` 之前（同一 `if not d.errors` 块内）。

### D4 规则文本同步

- `SPEC_PROCESS.md` DC4 `rules` RULE-5：`承载门禁` `无` → `step-enforce`；`替代纪律` → `M7 样本登记（人工核对：真独立性仍人工判）`。
- §规则登记表第 5 行：承载门禁 → `` `step_enforce`（弱判据：P 号 + 词表存在性）+ M7 样本登记（人工核对） ``；替代纪律 → `真独立性人工判`；状态保持 **部分**。
- 版本 v1.7.8 → v1.7.9。

## 3. 退出码与严重度

| 场景 | 结果 |
|---|---|
| T1 + 样本存在（P 号 + 词） | pass |
| T1 + 无样本 / M7 节缺失 | **exit 1**（P2） |
| T3 / 无档位 / P < 186 | skip |
| 非批次模式（maintenance） | skip |

> 排除面论证：maintenance / session-progress 两模式不承载 scripts / 门禁路径实改（`resolve()` 结构面），样本登记要求仅约束批次交付；「spec 文档 whitespace-only + scripts 实改」的逃逸形态为**既有门禁覆盖缺口**（非本批引入），在此登记备查、不收窄（如真实触发再立批）。

## 4. 测试设计

| # | 用例 | 承载 |
|---|---|---|
| V1 | T1 + 无 M7 样本 → exit 1（消息含「输入面隔离」） | `test_r8_t1_without_sample_fails` |
| V2 | T1 + 样本含 P-186 与词 → pass | `test_r8_t1_with_sample_passes` |
| V3 | T3 + 无样本 → pass（只拦 T1） | `test_r8_t3_skips` |
| V4 | P-185 T1 + 无样本 → pass（只前向） | `test_r8_forward_only_p185` |
| V4b | 样本只含 P-1860 → exit 1（P 号精确匹配） | `test_r8_pid_superstring_fails` |
| V5 | 既有 34 用例零回归（含 digest / 档位 / 维护模式） | `test_batch_binding` 全量 39 |

## 5. 不变式

- **I-1 只读**：只读 PROGRESS / M7 / git，不写任何文件。
- **I-2 确定性**：判据无时间态；同日重跑同结果。
- **I-3 零新规则编号**：只改 RULE-5 承载字段，不新增 RULE、不改 DC1-DC5。
- **I-4 单一真值源**：档位来自 P 行事项列（`spec_map`）；样本来自 M7 §1；代码零样本白名单。
- **I-5 不弱化**：既有档位 / digest / 完整性 / 覆盖检查全部保留。
- **I-6 只前向**：`R8_GATE_MIN_P=186`；历史批次不追溯；回退 = 常量置哨兵值。

## 6. 回退

**R-P186-1**：`git revert` 本批提交后应回到——① `step_enforce` 无 `_verify_independent_review` / `_m7_input_review_lines` / 三常量；② `tests/test_batch_binding.py` 无 5 个 R8 用例（V1/V2/V3/V4/V4b；`PYTHONDONTWRITEBYTECODE` 可保留）；③ `SPEC_PROCESS` RULE-5 承载门禁回 `无`、替代纪律回原文、版本回 v1.7.8；④ `DEEP_REVIEW` §5 P1-5 注 / §5.1 批7 行删除；⑤ PROGRESS P-186 行删除 / CODE_WIKI 回 v1.259 / CONSOLE 重生成；⑥ M7 样本 #54 删除并 `m7_stats --write`；⑦ README 三载体回 1-53 / 147；⑧ 删除 `spec/r8-gate/` 与 `specwf-p186-20261208.jsonl`。
