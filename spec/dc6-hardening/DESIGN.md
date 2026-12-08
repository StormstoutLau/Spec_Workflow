# 设计文档：批9 DC6 加固（P-188）

---

id: dc6-hardening-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-08
depends: [dc6-hardening-RESEARCH, reuse-gate-DESIGN, doc-contract-refactor]
upstream: null

---

> **Feature**: dc6-hardening（P-188 / 批9 · T1）
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **判档**: **T1**——改动路径含 `scripts/dc_validator.py`（Layer-1 路径集），并同步 DC6 契约文本（PLAN §1 / SPEC_PROCESS §实施阶段）。不新增 DC 条目、不改 DC1-DC5、不改 RULE-1~6、不改 session 契约。

## 1. 设计目标

把 DC6 的两处脆性判据改成**识别面明确 + 失败可见**：

- D1（R9-2）：决策只认「决策: <词>」陈述行，删除任意位置词表兜底。
- D2（R9-6）：作用域按 PROGRESS 表头定位列位，ID 接受 `P-\d{3,}` 与加粗 / 链接包裹；表头不可解析 ⇒ P3 诚实降级。
- D3：四处规范文本与 P-187 实施 / 验收记录同步，消除「代码已改、文档仍描述兜底」的漂移。

## 2. 判据变更（D1 / D2）

### D1 决策陈述行（DC6-5）

| 项 | 变更前 | 变更后 |
|---|---|---|
| 常量 | `REUSE_DECISION_RE`（任意位置）+ `REUSE_DECISION_LINE_RE` | 只保留 `REUSE_DECISION_LINE_RE = 决策\s*[:：]\s*\**\s*(Adopt\|Adapter\|Fork\|Build)\b` |
| 判定 | `LINE_RE.search(...) or DECISION_RE.search(...)` | `LINE_RE.search(...)`；不命中 ⇒ P2「缺决策陈述行」 |
| 容忍写法 | — | `决策: Adopt` / `决策：**Adopt**` |
| 不放行面 | — | 模板占位 `<Adopt …>`、样板句「默认顺序 Adopt → … → Build」 |

Build 分支（决策词 = Build ⇒ 须含「为何不用成熟方案」+「代价」）与拒绝候选检查不变。

### D2 作用域解析（DC6-1）

| 项 | 变更前 | 变更后 |
|---|---|---|
| 列位 | 硬编码 `cells[6]` | 定位同时含「ID」「验收标准」的表头行，按列名取索引 |
| 行 ID | `^\|\s*P-(\d{3})\s*\|` | 取 ID 列单元格后 `P-(\d{3,})` 搜索（容忍 `**P-188**` / `[P-188](…)`） |
| 表区间 | 全文逐行 | 表头之后至下一个标题行为界（避免串读后续表格） |
| 不可解析 | 返回 `None` ⇒ 泛化 P3「PROGRESS 不可读」 | 返回 `(None, 原因)` ⇒ P3「PROGRESS 表头不可解析（…）」 |
| 只前向 | `≥ REUSE_MIN_P` | 不变 |

**边界**：列名本身被改名 ⇒ 降级 P3（可观测，不伪装通过）；ID 列出现多个 `P-` 数字 ⇒ 取首个（当前格式不会出现）；表头可解析但零命中（尚无 P≥187 行）⇒ 空作用域为**合法状态**，不设 P3（否则在 P<187 的仓库 / 分支产生噪声；该面无变更时由 PROGRESS 主表与 `repo_stats` 计数看护）。

## 3. 文本同步（D3）

| 落点 | 改动 |
|---|---|
| `spec/doc-contract/PLAN.md` §1 DC6-5 | 判据改为「决策陈述行 ∈ 四词」；DC6-1 注明列位以表头为准；版本 2.0 → 2.1 |
| `SPEC_PROCESS.md` §实施阶段 §11.3 / §机械面 | 同步「只认决策陈述行」「列位表头定位 + 不可解析 P3」；版本 1.8.0 → 1.8.1 |
| `spec/reuse-gate/DESIGN.md` §3 DC6-5 / §5 | 同步判据与列位说明（不改历史 D1~D5 编号） |
| `spec/reuse-gate/IMPLEMENTATION.md` §1 / §2 | 常量与作用域片段更新为当前代码（避免验证文档引用已删常量） |
| `spec/reuse-gate/CHECKLIST.md` §11 | R9-2 / R9-6 状态「待立批」→「已实施（P-188）」 |
| `spec/templates/IMPLEMENTATION_TEMPLATE.md` §11.3 | 增一行提示：只识别「决策: 词」行，保留占位不构成决策 |

## 4. 测试设计

| # | 用例 | 期望 | fixture |
|---|---|---|---|
| V1 | §11.3 只有「默认顺序」样板句、无决策行 | P2（缺决策陈述行） | F51 |
| V2 | 加粗决策行 `决策：**Adopt**` | 0 违规 | F52 |
| V3 | 标准表头，P-150 旧行 + P-188 新行 | 作用域仅 `{feat}` | F53 |
| V4 | `**[P-1000](#p-1000)**` 加粗 + 链接 + 四位号 | 作用域含 `new` | F54 |
| V5 | 表头列序改变（验收标准在第 2 列） | 按表头取列，仍得 `{feat}` | F55 |
| V6 | PROGRESS 无表头（仅裸行） | P3「表头不可解析」 | F56 |
| V7 | 既有 F34~F50 全部 DC6 用例 | 零回归 | 既有 |
| V8 | 模板未填占位 `决策: <Adopt …>` | P2（缺决策陈述行） | F57 |

## 5. 不变式

- **I-1 只读**：DC6 仍只读文件与 PROGRESS。
- **I-2 确定性**：无时间态、无网络；同日重跑同结果。
- **I-3 零新规则**：不新增 DC 条目 / RULE 编号；只收窄既有判据的识别面。
- **I-4 单一真值源**：判据定义以 PLAN §1 + 本 DESIGN 为准；代码常量与文档逐字一致。
- **I-5 只前向**：`REUSE_MIN_P = 187` 不变；P-187 及更早文档零迁移。
- **I-6 不弱化**：DC1-DC5 / R7 / R8 / DC6 其余子判据零改动。

## 6. 回退

**R-P188-1**：`git revert` 本批后应回到——① `dc_validator` 恢复 `REUSE_DECISION_RE` 兜底与 `cells[6]` 硬编码、selftest 回 56/56；② PLAN 回 v2.0（DC6-1 / DC6-5 旧文本）、SPEC_PROCESS 回 v1.8.0；③ reuse-gate DESIGN / IMPLEMENTATION / CHECKLIST 的同步句回退、模板 §11.3 提示删除；④ 删除 `spec/dc6-hardening/` 与 `specwf-p188-20261208.jsonl`；⑤ PROGRESS P-188 行删除、CODE_WIKI 回 v1.261、CONSOLE 重生成；⑥ M7 样本 #58 删除并 `m7_stats --write`；⑦ README 三载体回 1-57 / 162。
