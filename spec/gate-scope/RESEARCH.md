# 调研文档：批3 门禁范围收窄与体积阈值机械化（3 项）

---

id: gate-scope-RESEARCH
type: design
version: 1.0
status: verified
date: 2026-12-06
depends: [framework-deep-review-DEEP-REVIEW-20261206]
upstream: null

---

> **Feature**: gate-scope（P-182 / 批3 · T1）
> **任务来源**: 用户指令「按照建议顺序执行」+ [DEEP_REVIEW §2 P2-17 / §5 P1-4](../framework-deep-review/DEEP_REVIEW_20261206.md) + [SPEC_PROCESS「状态载体体积与归档触发」](../../SPEC_PROCESS.md)
> **范围边界**: 只做三项——① `repo_stats` 体积 / 最长行阈值机械化；② `GATE_PATHS` 移除 `SPEC_PROCESS.md`（P2-17 选项 A）；③ P1-4 补实证读数（**不实施锁**）。不改 RULE-1~6、不改 DC1-DC5、不弱化既有门禁、不启动 Phase 2。

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 12 | 仓内代码 / 规则文本 / 账本直读（E1） |
| B 推断类 | 2 | 由 A 类推出的判定（附录 B） |
| C 类（决策） | 3 | 设计选择（§4） |
| 假设区 | 2 | 未实测项（附录 C） |

## 1. 目标

批1.6 把 P2-17 登记为「待裁决（A / B）」，批3 采纳 **选项 A** 并同时兑现 SPEC_PROCESS 两处「归批1 / 批2」的机械化承诺；P1-4 只补实证、不实施锁（§7.2「零实例不实施」）。三项均为**只前向生效**，不追溯历史批次。

## 2. 取证（E1）

【A】`scripts/step_enforce.py` 的 `GATE_PATHS` 在 P-179 实施时含 `SPEC_PROCESS.md`（L62-63），P-182 改动前为五项。

【A】`SPEC_PROCESS.md` 判档规则第 1 条（L561）的 Layer-1 路径集为 `{scripts/, tests/, tools/, .pre-commit-config.yaml, .github/workflows/}`，**不含** `SPEC_PROCESS.md`——散文订正按字面属 Layer-0 → T3。

【A】P-179 的 `_verify_tier` 仅在 P 行事项声明 `T3` 且 `changed ∩ GATE_PATHS` 非空时 exit 1（`scripts/step_enforce.py#L311-L328`），故「只改 SPEC_PROCESS 散文」的 T3 批会被自家门禁判红。

【A】`SPEC_PROCESS.md` L610（背景）与 L662（边界）原文均承诺「机械化归批1 / 批2」「归批1 / 批2」，截至 P-181 未兑现。

【A】`scripts/repo_stats.py` 在 P-182 改动前只做 stats 块解析、模式对账、清单比对与版本对账，**无任何体积 / 最长行检查**（`reconcile` 仅有 rs-decl / rs-pattern / rs-list 三路）。

【A】SPEC_PROCESS v1.7.4 阈值 = 单文件 **> 250 KB**（256,000 B）或单行 **> 8,000 字符**；v1.7.5 降级为「经验常量（待校准）」，数值不变（L624-L625）。

【A】P-182 改动前现场读数：`docs/PROGRESS.md` 64,904 B / 292 行 / 最长行 1,031；`CODE_WIKI.md` 166,011 B / 904 行 / 最长行 2,773；`SPEC_PROCESS.md` 67,614 B / 664 行 / 最长行 3,795——三载体均低于阈值（余量分别约 74% / 35% / 74%）。

【A】冷存储豁免已由 SPEC_PROCESS L654 成文：归档分片与拆行详情 / 附录不适用 250 KB / 8,000 字符阈值，读取形态 = 机械扫描 + 定点检索。

【A】生效时点基线豁免已由 SPEC_PROCESS L662 成文：基线读数指向 PROGRESS P-176 ⑧、规则层不硬编码；P-178 归档后主载体已回落阈值内，当前无基线超阈载体。

【A】P1-4 实证读数（P-182 现场扫描 `tools/spec_runner/sessions/*.jsonl`）：**232 文件 / 1,138 行 / 0 重复 seq / 0 坏 JSON**；`spec_runner` 源码无 `flock` / `msvcrt` / `locking` / `lock` 引用。

【A】`repo_stats.py --selftest` 在新增 F25~F28 后读数为 **31/31 PASS**；四个 fixture 分别覆盖体积超阈 P2、最长行超阈 P2、基线豁免 P3、`size_policy` 缺失 P1。

【A】批1 四文档模板（[spec/gate-hardening](../gate-hardening/DESIGN.md)）约定：RESEARCH `status: verified`、CHECKLIST `accepting`、CHECKLIST §10.1 验收统计、§12 R8 输入面隔离复核；digest 绑定 `spec/<feature>/*.md` 全量（P-179 P1-2）。

## 3. 判定

- **B1**（由 A1~A4）：P2-17 是**规则层与执行层的层位不一致**，不是单点笔误。选项 A 消除执行层过宽（SPEC_PROCESS 散文不再触发 T1），同时保留规则层的强制升级（RULE-1~6 / DC4 rules 块）。
- **B2**（由 A5~A9）：把阈值做成 `stats` 数据驱动的 `rs-size` 与既有 I-4「代码零模式常量」一致；冷存储用「不进 carriers 枚举」实现豁免，基线用 `baseline` 白名单降级 P3，均不新增第二真值源。

## 4. 决策（C 类）

- **C1**：P2-17 采纳**选项 A**（收窄 `GATE_PATHS`）而非 B（SPEC_PROCESS 一律 T1）——理由 = B 会迫使后续一行散文订正走 T1 全套，与 P2-6 反漂移目标相反。
- **C2**：阈值配置放 `CODE_WIKI §10 stats` 块（`size_policy`），代码零阈值常量；`baseline` 当前为空数组（P-178 归档后无超阈载体）。
- **C3**：P1-4 **不实施锁**，只把实证读数写入 DEEP_REVIEW §5；零实例时加锁属过度工程（§7.2）。

## 5. 风险与边界（诚实）

- 阈值仍为经验常量；本批只机械化判定，不校准数值。
- `rs-size` 只检查 `carriers` 显式枚举的三个活跃载体；新增载体须同批改 stats 块，否则不在看护面内（与既有「模式库 = 数据」同构）。
- 基线白名单是**人工声明**，滥用可静默豁免超阈；约束 = 只能登记 P-176 ⑧ 一类生效时点基线，且命中时仍出 P3 提示。
- `GATE_PATHS` 移除 `SPEC_PROCESS.md` 后，「改 SPEC_PROCESS 散文」不再被路径门禁拦，但强制升级条款仍为人工判断（fail-closed 第 3 条）。

## 附录 A：引用

- [DEEP_REVIEW P2-17 / P1-4](../framework-deep-review/DEEP_REVIEW_20261206.md)
- [SPEC_PROCESS 判档规则 / 体积阈值 / 边界](../../SPEC_PROCESS.md)
- [gate-hardening IMPLEMENTATION（模板与 digest 约定）](../gate-hardening/IMPLEMENTATION.md)
- [CODE_WIKI §10 stats 块](../../CODE_WIKI.md)

## 附录 B：机读登记

```json
[
  {"id": "B1", "basis": ["§2 第 1~4 条（GATE_PATHS 五项 / L561 路径集 / _verify_tier / 两处承诺）"], "claim": "P2-17 = 层位不一致；选项 A 消除执行层过宽且保留强制升级"},
  {"id": "B2", "basis": ["§2 第 5~9 条（reconcile 三路 / 阈值常量 / 现场读数 / 冷存储豁免 / 基线豁免）"], "claim": "size_policy 与 I-4 同构；冷存储/基线分别用枚举排除与 P3 降级"}
]
```

## 附录 C：假设区

- [H1] `repo_stats` 的体积检查不会显著拖慢 pre-commit（三载体合计 < 300 KB）；未单独计时，按既有全量校验耗时量级推断。
- [H2] 当前无其他门禁依赖 `GATE_PATHS` 含 `SPEC_PROCESS.md` 的旧语义；只读检索 `scripts/` 未发现第二消费者。
