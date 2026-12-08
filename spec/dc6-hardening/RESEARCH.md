# 调研文档：批9 DC6 加固（P-188）

---

id: dc6-hardening-RESEARCH
type: design
version: 1.0
status: verified
date: 2026-12-08
depends: [reuse-gate-CHECKLIST, doc-contract-refactor]
upstream: null

---

> **Feature**: dc6-hardening（P-188 / 批9 · T1）
> **任务来源**: 用户指令「按照建议执行」+ [R9 复审登记](../reuse-gate/CHECKLIST.md)（§11 后续行动 R9-2 / §13 R9-6）
> **范围边界**: 只修 DC6 的两条判据缺陷（决策词判定面、作用域列位解析），同步四处规范文本。不新增 DC 条目、不改 DC1-DC5、不改 RULE-1~6、不改 session 契约。

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 6 | 仓内代码 / 模板 / 登记 / 门禁基线（E1） |
| B 推断类 | 2 | 由 A 类推出的判定（附录 B） |
| C 类（决策） | 3 | 修法选择（§4） |
| 假设区 | 2 | 未实测项（附录 C） |

## 1. 目标

P-187 交付的 DC6 有两条已在 R9 异基座复审中登记、但未在本批前修复的判据缺陷：

1. **R9-2（决策判定面过宽）**：`REUSE_DECISION_RE`（任意位置匹配 `Adopt|Adapter|Fork|Build`）作为兜底，会把模板自带的「默认顺序 Adopt → Adapter → Fork → Build」样板句当作决策；占位符未填也通过 DC6-5。
2. **R9-6（作用域解析脆性）**：`_reuse_enforced_features` 用 `cells[6]` 硬编码列位且无表头校验；行首正则 `^\|\s*P-(\d{3})\s*\|` 对 P≥1000 与加粗 / 链接化 ID 失配，导致作用域**静默为空**（无任何降级信号）。

目标：在不扩大规则面的前提下，把这两处改成**可解释、可测、失败可见**的判据，并从 P-188 起生效（P-188 是 DC6 首个真实约束批次，本批自身即第一个样本）。

## 2. 取证（E1）

【A】[reuse-gate CHECKLIST §11](../reuse-gate/CHECKLIST.md) 已把 R9-2 / R9-6 登记为「待立批」，§13 记录两条的原始发现与「当前未触发、不阻断 P-187」的处置。

【A】[dc_validator.py](../../scripts/dc_validator.py) 本批前：`REUSE_DECISION_RE` 与 `REUSE_DECISION_LINE_RE` 并存，`_check_reuse_text` 用 `LINE_RE or DECISION_RE` 取决策词；`_reuse_enforced_features` 用 `ln.split("|")` 后取 `cells[6]`，行正则仅接受 `P-\d{3}`。

【A】[IMPLEMENTATION_TEMPLATE.md §11.3](../templates/IMPLEMENTATION_TEMPLATE.md) 自带 `决策: <Adopt / Adapter / Fork / Build>（默认顺序 Adopt → Adapter → Fork → Build）`——占位与样板句同处一行，是 R9-2 的直接触发面。

【A】DC6 自 `REUSE_MIN_P = 187` 起生效（[PLAN §1 DC6-1](../doc-contract/PLAN.md)）；P-188 是本门禁生效后的**首个真实约束批次**，其 `IMPLEMENTATION.md` 必须带 §11。

【A】P-187 已合并入 main（`7229558`，PR #94）；批9 从该点开出分支，历史 21 份实施文档不追溯。

【A】基线读数（本批改动前）：`dc_validator --selftest` **56/56**；`--check-all` **238 文件 / 64 结果 / 0 违规**；`--check-reuse` **0 违规**。

## 3. 缺口

| # | 缺口 | 现状 | 影响 |
|---|---|---|---|
| G1 | 决策判定无「陈述行」约束 | 任意位置词表兜底 | 占位未填 / 样板句即通过 DC6-5，门禁形同虚设 |
| G2 | 作用域列位与 ID 形态硬编码 | `cells[6]` + `P-\d{3}` | 列序变化或 ID 写法变化 ⇒ 静默空集（无 P3 信号） |

## 4. 候选方案（C 类决策）

| 方案 | 内容 | 判档 | 结论 |
|---|---|---|---|
| **A 只改文档** | 在模板 / SPEC_PROCESS 说明「须写决策行」，代码不动 | T3 | 否决：R9 已证机械面误放行，纯文本无法阻断 |
| **B 判据收窄 + 表头定位** | 决策只认陈述行；作用域按 PROGRESS 表头取列 + ID 宽容 + 不可解析 P3 | T1 | **采纳**（最小修复，零新规则、零配置） |
| **C 重写作用域为通用表格解析器** | 引入 YAML/CSV 式配置与多表合并 | T1（更大） | 否决：过度工程；当前只有一张任务表，表头定位已足够 |

## 5. 诚实边界

- 本批只修**判据的识别面**，不提高论证质量门槛：五节内容仍只验形态，真实性靠 Step 6 + R8/R9。
- 删除词表兜底会提高**误报**概率（写成「采纳 Adopt」等非标准措辞将被判 P2）；这是有意的 fail-closed，规范文本同步给出唯一合法写法。
- 表头定位以列名「验收标准」为锚：若未来列名被改名，DC6 降级 P3 而非静默通过——失败可见是本次修复的目标属性。

## 6. 结论

采纳方案 B：`REUSE_DECISION_LINE_RE` 唯一判定 + 作用域表头定位 / ID 宽容 / 不可解析 P3 降级；同步 PLAN、SPEC_PROCESS、reuse-gate DESIGN / IMPLEMENTATION / CHECKLIST 与模板提示；补 7 条 fixture。

## 附录 B：推断（B 类）

```json
[
  {"id": "B1", "claim": "P-188 是 DC6 首个真实约束批次；若不先修 R9-2，本批 §11 会被自身样板句放行，门禁首个样本即失真"},
  {"id": "B2", "claim": "表头定位与 ID 宽容可在零配置下消除静默空集；代价是列名改名时降级 P3（可观测），优于静默通过"}
]
```

## 附录 C：假设（H 类）

[H1] 未实测：真实批次作者在无词表兜底后是否仍会写非标准决策措辞（可能带来误报，需下一批观测）。

[H2] 未实测：PROGRESS 表列序未来调整时，表头定位的维护成本（预计低于硬编码修复）。
