# 设计文档：批6 RULE 三字段机读化（P2-6 选项 A）

---

id: rule-registry-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-07
depends: [rule-registry-RESEARCH, SPEC-PROCESS]
upstream: null

---

> **Feature**: rule-registry（P-185 / 批6 · T1）
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **判档**: **T1**——改动路径含 `scripts/m7_stats.py`（Layer-1 路径集）⇒ 按判档规则第 1 条即 T1；另改 DC4 `rules` 机读块（命中强制升级条款「RULE 块变更」）。不新增 RULE 编号、不改 DC1-DC5、不弱化既有门禁。

## 1. 设计目标

把 RULE-1~6 的「判据 / 承载门禁 / 替代纪律」从散文表搬进 `rules` 机读块，并让结构违规在提交瞬间可见：**字段缺失 / 为空 / 承载门禁不可识别 = P2**；既有 rules 校验（缺号 / 重复 / 越界 / 拦截记录 / 0/6 空转）全部保留。

## 2. 逐条设计

### D1 `rules` 块三字段

每条 RULE 行在 `失效条件` 之后、`拦截记录` 之前插入三键（与 P-184 散文表逐字一致）：

| id | 判据 | 承载门禁 | 替代纪律 |
|---|---|---|---|
| RULE-1 | Review checkbox 与正文不同次 Write | 无 | 独立 pass 取证清单（P-025） |
| RULE-2 | §10.1 类汇总 = 逐项核对表 | `dc-validator` | 人工逐项核对 |
| RULE-3 | 测试不得依赖工具链存在而条件 skip | 无 | 人工 Review + quarantine 四要素 |
| RULE-4 | review 结论标注同一 agent | 无 | 人工 Review |
| RULE-5 | 审查者基座 / 会话独立 | 无 | M7 样本登记（人工核对）+ T1 批 ≥1 次输入面隔离复核 |
| RULE-6 | 取证矩阵 + digest 文件表 | `step-enforce` | 无 |

- 承载门禁取值域 = **「无」∪ `.pre-commit-config.yaml` 的 hook id**。RULE-5 在 P-184 表中记「M7 样本登记（人工核对）」，非 hook，故机读值 = 「无」，人工形态移入替代纪律。
- 字段名与散文表列名一致（中文），避免第二套词汇。

### D2 校验规则（`m7_stats.check_rules` 扩展）

| 编号 | 判据 | 级别 |
|---|---|---|
| V1 | RULE 行缺 `判据` / `承载门禁` / `替代纪律` 任一键 | **P2** |
| V2 | 三键存在但值为空字符串 | **P2**（与 V1 同一分支 `not val`） |
| V3 | `承载门禁` ∉ {「无」} ∪ 配置 hook id | **P2** |
| V4 | 既有校验（围栏 / 行解析 / 拦截记录条目 / 缺号 / 重复 / 越界 / 0/6 空转） | **不弱化** |

严重度口径：结构缺失与不可识别枚举均属「规则文本自相矛盾」，按既有 rules 口径判 P2（阻断）；0/6 空转仍为 P3（诚实降级，不变）。

### D3 实现要点

- 常量：`RE_HOOK_ID = r"^\s*-\s*id:\s*(\S+)\s*$"`（多行）、`RULES_KEYS = ("判据", "承载门禁", "替代纪律")`。
- `_hook_ids()`：读 `ROOT/.pre-commit-config.yaml`，返回 id 集合；读取失败返回空集（fail-closed）。
- `_rule_field(rest, key)`：在去掉 `id` 的行内按 `(?:^|,)\s*<key>:\s*("[^"]*"|[^,}]*)` 取值，去引号 / 空白；未命中返回 `None`（区别于空串）。
- `rows` 元组增加 `rest`，原 `(rid, rec, ln)` 校验逻辑不变。

## 3. 退出码与严重度

| 场景 | 退出码 / 级别 |
|---|---|
| 三字段缺失 / 为空 | m7_stats **P2**（exit 1） |
| 承载门禁不可识别（非「无」且非配置 hook id） | m7_stats **P2**（exit 1） |
| 拦截记录 0/6 空转 | m7_stats **P3**（exit 0，提示，不变） |
| rules 块缺失 / 缺号 / 重复 / 越界 | m7_stats **P2**（不变） |

## 4. 测试设计

| # | 用例 | 承载 |
|---|---|---|
| V1 | 合规 6 条（含三字段）→ 零违规 | selftest F17 |
| V2 | 删除一条 `判据` → P2 | selftest F17 新增 |
| V3 | `承载门禁` 改为未知 hook 名 → P2 | selftest F17 新增 |
| V3b | `替代纪律` 置空串 → P2 | selftest F17 新增 |
| V4 | 缺 RULE-6 / 条目缺键 / 块缺失 / 0/6 空转 | selftest F17 原有（零回归） |
| V5 | 全门禁链 0 + 双跑幂等 | 提交前（CHECKLIST §3.1） |

## 5. 不变式

- **I-1 只读**：`m7_stats` 仍无 rules 写通道（`--write` 只重写 M7 hits 块）。
- **I-2 确定性**：hook id 集合来自仓内配置，与 cwd 无关（`ROOT` 锚定）。
- **I-3 零新规则编号**：只扩字段与判据，不新增 RULE / 不改 DC1-DC5。
- **I-4 单一真值源**：承载门禁枚举只在 `.pre-commit-config.yaml`；代码零 hook 白名单。
- **I-5 不弱化**：既有 rules 校验与 M7 全部判据保留。
- **I-6 只前向**：新判据对既有 6 条立即生效（本批同步补字段），不追溯已归档文档。

## 6. 回退

**R-P185-1**：`git revert` 本批提交后应回到——① `rules` 块 6 条仅四键；② `check_rules` 仅校验围栏 / 缺号 / 重复 / 越界 / 拦截记录 / 0/6 空转；③ `m7_stats --selftest` 回 **53/53**；④ `SPEC_PROCESS` 规则登记节回 P-184 形态（散文表不变）；⑤ DEEP_REVIEW §2 P2-6 改进栏回「建机读清单」待办、§5 行回「P2-6 待立批」；⑥ PROGRESS P-185 行删除 / CODE_WIKI 回 v1.258 / CONSOLE 重生成；⑦ M7 样本 #53 删除并 `m7_stats --write`；⑧ README 三载体回 1-52 / 144；⑨ 删除 `spec/rule-registry/` 与 `specwf-p185-20261207.jsonl`。
