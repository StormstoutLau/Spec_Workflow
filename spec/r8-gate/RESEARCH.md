# 调研文档：批7 RULE-5 复核机械化（弱判据）

---

id: r8-gate-RESEARCH
type: design
version: 1.0
status: verified
date: 2026-12-08
depends: [framework-deep-review-DEEP-REVIEW-20261206, SPEC-PROCESS]
upstream: null

---

> **Feature**: r8-gate（P-186 / 批7 · T1）
> **任务来源**: 用户裁决「批7 RULE-5 复核机械化（推荐）」+「弱判据 + P2 阻断」+ [DEEP_REVIEW §5.1](../framework-deep-review/DEEP_REVIEW_20261206.md) 盲审制度化条款
> **范围边界**: 只把「T1 批 ≥1 次输入面隔离复核 + M7 登记」做成**弱机械判据**（登记存在性）。不改 RULE-1~4 / RULE-6、不改 DC1-DC5、不新增 RULE 编号、不改 session 契约。

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 8 | 仓内代码 / 规则文本 / 账本 / 实证读数（E1） |
| B 推断类 | 2 | 由 A 类推出的设计判定（附录 B） |
| C 类（决策） | 3 | 设计选择（§4） |
| 假设区 | 2 | 未实测项（附录 C） |

## 1. 目标

DEEP_REVIEW §5.1 的裁决原文是：「每 T1 批 ≥1 次输入面隔离复核 + 样本登记 M7；**不改 RULE-5**（待 ≥3 样本后再议机械化）」。现在样本门槛已达成，本批把该约定做成提交时判据：T1 批若没有「输入面隔离」复核样本，`step_enforce` 直接判红。

**诚实边界（先声明）**：机械判据只能验证「登记存在」，不能验证「审查者真异构 / 真独立」。后者仍由 M7 账本纪律 + 人工复核承担。

## 2. 取证（E1）

【A】DEEP_REVIEW §5.1「盲审制度化」行写明：先约定后机械、不改 RULE-5、待 **≥3 样本**后再议机械化；PROGRESS P-175 裁定同文。

【A】M7 §1 已有 4 个连续「输入面隔离」样本：#50（P-178）/ #51（P-179）/ #52（P-182）/ #53（P-185）——门槛（≥3）已满足。

【A】`SPEC_PROCESS.md` 现 RULE-5 机读值：判据「审查者基座 / 会话独立」、承载门禁「无」、替代纪律「M7 样本登记（人工核对）+ T1 批 ≥1 次输入面隔离复核」；§规则登记表第 5 行状态 = 部分。

【A】`scripts/step_enforce.py` 已具备：P 行解析（`spec_map.parse_progress_rows`，`tier` 取事项列独立 T1/T3 token）、变更集（`_local_changed`）、模式判定（batch/session/branch/batch-registration/maintenance）、`main` 中按序聚合 `_verify_tier` / `_check_session_progress_exempt` / `verify_digests`。

【A】`step_enforce` 当前不读 `docs/M7_EVIDENCE_LOG.md`；`m7_stats` 已有 §1 样本表结构契约（7 列，`## 1. 样本登记表`）。

【A】既有外置黑盒 `tests/test_batch_binding.py` 用临时 git 仓复制 `step_enforce` + `spec_map` + `runner`，夹具 P 号最大 P-137；无 P≥180 用例。

【A】`step_enforce` 本地模式变更集含 `git ls-files --others`，测试仓内 Python 字节码缓存会污染 `scripts/**`（实测：T3 用例误触门禁路径）；需在测试子进程禁用字节码。

【A】当前无 T1 批缺 R8 样本的真实实例（P-178 / P-179 / P-182 / P-185 均有）；门禁只前向，不会追溯判红历史批次。

## 3. 判定

- **B1**（由 §2 第 1~3 条）：机械化门槛已由裁决自身给出（≥3 样本），且 4 个样本的载体列均含 P 号 + 「输入面隔离」词——这构成一个**可机械检验的登记形态**，可作弱判据；真正的独立性验证没有机械方案，强行做会退化为伪精确。
- **B2**（由 §2 第 4~6 条）：`step_enforce` 已是「批次声明 × 档位 × 变更路径」的聚合点，新增检查只需读 P 行 `tier` 与 M7 §1 表行；放 `m7_stats` 则缺少批次上下文（不知道哪条 P 是 T1、哪个提交属于该批），故落点只能是 `step_enforce`。

## 4. 决策（C 类）

- **C1 判据强度 = 弱判据（存在性）**：M7 §1 存在一条表行同时含 `P-<本批号>` 与「输入面隔离」即通过。不做「审查者异构」判定（不可机械、易 Goodhart）。
- **C2 落点 = `step_enforce`**：在 `_verify_tier` 之后、digest 之前执行；只对声明 `T1` 的批次生效；`T3` 不要求。
- **C3 只前向 = `R8_GATE_MIN_P = 186`**：本批起生效；历史 T1 批不追溯（虽已有样本，仍显式限定边界，回退 = 常量置哨兵值）。

## 5. 风险与边界（诚实）

- 判据只证明「登记过」，不证明「真做过 / 真独立」；伪造一条 M7 行即可绕过——这已是既有 M7 账本纪律违规，不在本判据能力内。
- M7 节缺失或表行损坏时判红（fail-closed），可能因账本格式事故误伤 T1 提交；m7_stats hook 通常先拦住格式问题。
- 词表「输入面隔离」是约定词；若未来改称「独立复核」，需同批改常量与规则文本（单点常量，改动可控）。
- P 号匹配用 `P-0*186(?!\d)`，不会误配 P-1860；但样本行若只写批次名（「批7」）而不写 P 号，判据不识别——登记纪律要求同时写 P 号。

## 附录 A：引用

- [DEEP_REVIEW §5.1](../framework-deep-review/DEEP_REVIEW_20261206.md)
- [SPEC_PROCESS §规则登记](../../SPEC_PROCESS.md)
- [M7 样本登记表](../../docs/M7_EVIDENCE_LOG.md)
- [.pre-commit-config.yaml](../../.pre-commit-config.yaml)

## 附录 B：机读登记

```json
[
  {"id": "B1", "basis": ["§2 第 1~3 条（≥3 样本门槛 / 4 个样本形态 / RULE-5 现值）"], "claim": "弱判据 = 登记形态可机械检验；真独立性无机械方案"},
  {"id": "B2", "basis": ["§2 第 4~6 条（step_enforce 已有档位与变更集 / M7 表契约 / 测试夹具上限）"], "claim": "落点只能是 step_enforce；m7_stats 缺批次上下文"}
]
```

## 附录 C：假设区

- [H1] 「P 号 + 输入面隔离」双条件足以覆盖登记纪律；若未来出现只写批次名不写 P 号的登记习惯，需扩展匹配（未实测该类历史样本）。
- [H2] 读 M7 单文件对 pre-commit 耗时影响可忽略；未单独计时。
