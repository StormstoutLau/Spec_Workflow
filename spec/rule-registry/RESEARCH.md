# 调研文档：批6 RULE 三字段机读化（P2-6 选项 A）

---

id: rule-registry-RESEARCH
type: design
version: 1.0
status: verified
date: 2026-12-07
depends: [framework-deep-review-DEEP-REVIEW-20261206, SPEC-PROCESS]
upstream: null

---

> **Feature**: rule-registry（P-185 / 批6 · T1）
> **任务来源**: 用户指令「先做 C（T3，立即可做）把映射关系写清楚，再做 A（T1）把它机械化」+ [DEEP_REVIEW §2 P2-6](../framework-deep-review/DEEP_REVIEW_20261206.md) + [SPEC_PROCESS §规则登记](../../SPEC_PROCESS.md)
> **范围边界**: 只把 RULE-1~6 的「判据 / 承载门禁 / 无门禁时的替代纪律」搬进 DC4 `rules` 机读块并加结构校验。不改 DC1-DC5、不新增 RULE 编号、不动 AGENTS 散文表、不启动 Phase 2。

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 8 | 仓内规则文本 / 校验器代码 / 配置 / 实跑读数（E1） |
| B 推断类 | 2 | 由 A 类推出的设计判定（附录 B） |
| C 类（决策） | 3 | 设计选择（§4） |
| 假设区 | 2 | 未实测项（附录 C） |

## 1. 目标

P-184（选项 C）已把 24 条规则 → 门禁承载映射写成散文表，但该表自陈「不接门禁」。本批（选项 A）只把 **RULE-1~6** 的三列字段搬进 `rules` 机读块，并让 `m7_stats.check_rules` 校验字段存在性与承载门禁枚举合法性——把「规则声称有门禁、实际没有」的漂移做成可检测的结构违规。

## 2. 取证（E1）

【A】`SPEC_PROCESS.md` L535-L544 的 `rules` 机读块现为 6 条（RULE-1~6），每条键 = `id` / `来源事故` / `失效条件` / `拦截记录`，**无** `判据` / `承载门禁` / `替代纪律`。

【A】`scripts/m7_stats.py::check_rules`（L487-L538）现校验：围栏存在、行可解析、`拦截记录` 数组存在、条目含 `{日期, feature, 事故摘要}`、id 齐 / 不重复 / 不越界、0/6 空转 P3；**不读**三字段。

【A】P-184 散文表（`SPEC_PROCESS.md` L548-L577）已定稿 RULE-1~6 的判据 / 承载门禁 / 替代纪律三列，并声明「机读化 = P-185 / 选项 A，仅扩 `rules` 块字段」。

【A】`.pre-commit-config.yaml` 当前 hook id 共 6 个：`dc-validator` / `m7-stats` / `repo-stats` / `step-enforce` / `console-gen` / `blackbox-tests`。

【A】P-184 表中 RULE-2 承载门禁 = `dc_validator` M4（部分），RULE-6 = `step_enforce` evidence_digest，RULE-5 = 「M7 样本登记（人工核对）」——后者不是 hook，机读值须记「无」并把人工形态移入替代纪律。

【A】`m7_stats.run_targets`（L599-L619）在 targets 含 `M7_EVIDENCE_LOG` 或 `SPEC_PROCESS.md` 时触发 `check_rules`——rules 结构校验已接入 pre-commit，无需新增 hook。

【A】`python scripts/m7_stats.py --selftest` 当前读数 **53/53 PASS**（2026-12-07 实跑），F17 覆盖 rules 结构（围栏 / 缺号 / 条目缺键 / 0/6 空转）。

【A】T1 批次契约（[spec/gate-scope](../gate-scope/IMPLEMENTATION.md) 四文档 + §1.3）要求：四文档 + 8 道 Review + R8 输入面隔离复核 + digest 绑定 `spec/<feature>/*.md` 全量 + session 5 决策。

## 3. 判定

- **B1**（由 §2 第 1~3 条）：P2-6 的可机械化面只在**结构化块**。RULE-1~6 有稳定 id 与三列定稿值，可直接入 `rules` 块；DC1-DC5 与 AGENTS 条目共用散文表且无命名空间 ADR，强行机读化 = 未立 ADR 的扩权，故本批只做 6 条。
- **B2**（由 §2 第 4~6 条）：只加字段不校验 = 把散文搬进围栏，漂移仍在。必须增加「承载门禁 ∈ {无} ∪ 配置内 hook id」判据（未知值 P2），并复用既有 `check_rules` 触发面，才能让「声称有门禁」与「实际门禁」的漂移在提交瞬间暴露。

## 4. 决策（C 类）

- **C1**：三字段写入现有 `rules` 块（不新建 `rules.yaml`、不拆分文件）——保持单一真值源与既有 `check_rules` 触发面，改动面最小。
- **C2**：承载门禁枚举从 `.pre-commit-config.yaml` **动态读取**（`- id: (\S+)`），代码不硬编码 hook 列表——新增 hook 只改配置即生效，符合「模式库 = 数据」。
- **C3**：DC1-DC5 与 AGENTS 条目**留散文表**，本批不机读化——避免未立 ADR 的命名空间扩权；P-184 表继续作为它们的快照。

## 5. 风险与边界（诚实）

- 机读只覆盖 RULE-1~6 的三字段；DC1-DC5 / AGENTS 条目仍不可机械强制（24 条中 18 条）。
- 校验只保证「键存在 + 承载门禁枚举合法」，不保证三字段语义与实现一致（例：声称 `dc-validator` 但该 hook 未覆盖该规则）。
- 未知承载门禁判 P2 依赖配置动态读取；配置不可读时会退化为「全部 hook 未知」，属 fail-closed（宁可误报）。
- 三字段文本与 P-184 散文表之间无双向对账，改一侧漏另一侧仍可能发生（假设 H1）。

## 附录 A：引用

- [DEEP_REVIEW §2 P2-6](../framework-deep-review/DEEP_REVIEW_20261206.md)
- [SPEC_PROCESS §规则登记](../../SPEC_PROCESS.md)
- [gate-scope 四文档（T1 契约模板）](../gate-scope/DESIGN.md)
- [.pre-commit-config.yaml](../../.pre-commit-config.yaml)

## 附录 B：机读登记

```json
[
  {"id": "B1", "basis": ["§2 第 1~3 条（rules 块四键 / check_rules 现状 / P-184 三列定稿）"], "claim": "可机械化面仅 RULE-1~6；DC 与 AGENTS 条目留散文表避免未立 ADR 扩权"},
  {"id": "B2", "basis": ["§2 第 4~6 条（hook id 六项 / RULE-5 门禁为人工 / run_targets 触发面）"], "claim": "承载门禁须枚举校验，否则字段只是散文搬家；触发面复用 m7_stats"}
]
```

## 附录 C：假设区

- [H1] 三字段与 P-184 散文表之间本批不做双向对账；漂移检测（字段 ↔ 表逐条比对）留后续批。
- [H2] `_hook_ids()` 读取仓内 `.pre-commit-config.yaml` 的耗时可忽略（单文件、pre-commit 每次仅调用一次）；未单独计时。
