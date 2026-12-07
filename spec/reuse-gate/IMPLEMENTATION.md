# 实施文档：批8 实施复用门禁（P-187）

---

id: reuse-gate-IMPLEMENTATION
type: design
version: 1.0
status: draft
date: 2026-12-08
depends: [reuse-gate-DESIGN, reuse-gate-RESEARCH]
upstream: null

---

> **Feature**: reuse-gate（P-187 / 批8 · T1）
> **设计**: [DESIGN.md](./DESIGN.md)（D1~D5 / V1~V14 / R-P187-1）
> **判档**: **T1**——改动路径含 `scripts/dc_validator.py`（Layer-1）；另改 DC 契约定义（PLAN.md 增 DC6）与 SPEC_PROCESS Step 5/6。

## 1. 改动清单

### 1.1 代码

| # | 文件 | 位置 | 改动 |
|---|---|---|---|
| 1 | [dc_validator.py](../../scripts/dc_validator.py) | 常量区 | 新增 `REUSE_MIN_P = 187` / `REUSE_SUBS` / `REUSE_DECISION_RE` / `REUSE_ANCHOR_RE` / `REUSE_NA_RE` |
| 2 | 同上 | `_md_sections` / `_strip_fences` | 通用节切分（level ≤ 自身边界）+ 围栏剔除 |
| 3 | 同上 | `_reuse_enforced_features` | 只取 P≥187 行**第 6 列**的 `spec/<feature>/`；PROGRESS 不可读返回 None |
| 4 | 同上 | `_check_reuse_text` | §11 二形态（N/A + 理由 / 五节）；空节 / 围栏注释 / 形态并存 / Build 代价 / 表头 |
| 5 | 同上 | `check_reuse` / `run_checks` / `ALL_CHECKS` / `main` | 新增 `reuse` 检查与 `--check-reuse` |
| 6 | 同上 | selftest | F34-F50（17 条 expect；R8 订正 6 条 + R9 订正 1 条） |

### 1.2 模板与规则

| # | 文件 | 改动 |
|---|---|---|
| 5 | [IMPLEMENTATION_TEMPLATE.md](../templates/IMPLEMENTATION_TEMPLATE.md) | 追加 §11 外部复用证据（N/A + 完整五节占位） |
| 6 | [DECISION_MATRIX_TEMPLATE.md](../templates/DECISION_MATRIX_TEMPLATE.md) | 增「复用决策」指针（不复制表） |
| 7 | [SPEC_PROCESS.md](../../SPEC_PROCESS.md) | Step 5 五节条款 + Step 6 七条 + 映射表 DC6 行；版本 1.7.9 → 1.8.0 |
| 8 | [PLAN.md](../doc-contract/PLAN.md) | §1 增 DC6；§0 增 v2.0 行；版本 1.9.2 → 2.0 |

### 1.3 视图与登记

| # | 文件 | 改动 |
|---|---|---|
| 9 | [DEEP_REVIEW_20261206.md](../framework-deep-review/DEEP_REVIEW_20261206.md) | §5.1 增批8 行 |
| 10 | [PROGRESS.md](../../docs/PROGRESS.md) | P-187 行（T1，回退 R-P187-1） |
| 11 | [CODE_WIKI.md](../../CODE_WIKI.md) | v1.261 banner；树 + §9 补 `reuse-gate`；stats `spec_feature_dirs` 54 / `progress_tasks` 187 |
| 12 | `README.md` / `README.en.md` / `docs/assets/readme/evidence.svg` | 样本 1-56 / 形态 II 总量随 M7 #56 回写 |
| 13 | [M7_EVIDENCE_LOG.md](../../docs/M7_EVIDENCE_LOG.md) | 样本 #56（本批 R8 输入面隔离复核）+ §2 分桶行；`m7_stats --write` |
| 14 | `docs/CONSOLE.md` | `console_gen --stage` 重生成 |
| 15 | `tools/spec_runner/sessions/specwf-p187-20261208.jsonl` | 5 步决策流 + finalize `evidence_digest` |

## 2. 关键片段

```python
REUSE_MIN_P = 187
REUSE_SUBS = ("外部方案扫描", "源码级锚点", "复用决策", "集成与回退", "验证锚点")
REUSE_DECISION_RE = re.compile(r"\b(Adopt|Adapter|Fork|Build)\b")
REUSE_DECISION_LINE_RE = re.compile(r"决策\s*[:：]\s*(Adopt|Adapter|Fork|Build)")
REUSE_ANCHOR_RE = re.compile(r"@[0-9a-fA-F]{7,40}|#L\d+")
REUSE_NA_RE = re.compile(r"外部复用\s*[:：]\s*N/A")

def _reuse_enforced_features(root=ROOT):
    """只取 P>=187 行第 6 列（验收标准）的 spec/<feature>/；不可读返回 None。"""
    try:
        text = _read(os.path.join(root, "docs", "PROGRESS.md"))
    except OSError:
        return None
    feats = set()
    for ln in text.splitlines():
        m = re.match(r"^\|\s*P-(\d{3})\s*\|", ln)
        if not m or int(m.group(1)) < REUSE_MIN_P:
            continue
        cells = ln.split("|")
        if len(cells) > 6:
            feats.update(re.findall(r"spec/([a-z0-9-]+)/", cells[6]))
    return feats
```

`_check_reuse_text` 的分支（R8 订正后）：

1. 无 `## 外部复用证据` ⇒ P2「缺 §11」；
2. 整文先剔除围栏 / HTML 注释**再解析**（R9 F1：子节发现与内容检查和 N/A 判定同源剔除——注释内五节不满足任何判据）；N/A 与五节并存 ⇒ P2；
3. N/A 理由 < 4 字符 ⇒ P2；
4. 完整形态：五子节齐全且**非空**（空节 ⇒ P2）；§11.1 候选表头含「许可证」「适配度」且候选 ≥2 行（或「单候选」+「理由」）；§11.3 决策词 + Build/拒绝附加词；§11.2 锚点 + 复杂度；§11.4 回退 + 升级路径；§11.5 三词任一。

## 3. 测试与读数（F5 先红后绿）

- **红（改动前）**：`dc_validator` 无 `reuse` 检查；新 feature 缺 §11 零提示；selftest **39** 条 expect。
- **绿（2026-12-08 实跑）**：
  - `python scripts/dc_validator.py --selftest` → **56/56 PASS**（F34-F50）；
  - `python scripts/dc_validator.py --check-all` → **238 文件 / 64 结果 / 0 违规**；
  - 完整门禁链读数见 [CHECKLIST §3.1](./CHECKLIST.md)。

## 4. 回退

见 [DESIGN §9](./DESIGN.md) **R-P187-1**（十项）。

## 5. R8 订正（2026-12-08，输入面隔离复核）

> 独立子代理、全新上下文；输入 = 四文档 + 代码 / 模板 / 规则 / 回写工件 + DESIGN §2~§9 判据，未提供编排者结论。首轮 1 P1 + 4 P2 + 4 P3，全部处置；P1 = DC6 主通路 fail-open。

| # | 级别 | 发现 | 订正 | 落点 |
|---|---|---|---|---|
| F1 | P1 | 五节标题存在但正文为空 ⇒ 零违规 | 空节 fail-closed ⇒ P2 | `_check_reuse_text` + F44 |
| F2 | P2 | 围栏 / HTML 注释内 N/A 短路；N/A 与五节并存未判红 | 剔围栏 / 注释后判定；并存 ⇒ P2 | `_check_reuse_text` + F45 / F46 |
| F3 | P2 | 整行扫描追溯 P<187 旧 feature | 只取 PROGRESS 第 6 列 | `_reuse_enforced_features` + F42 |
| F4 | P2 | DEEP_REVIEW 批8 行提前称「已完成」 | 改「实施中」，验收后改「已完成」 | DEEP_REVIEW §5.1 |
| F5 | P2 | V10~V14 无 fixture | 补 F44~F49；selftest 49 → 55/55 | selftest |
| F6 | P3 | 引用不存在的 `REUSE_HEADING` / `REUSE_DECISIONS` | 改为实际常量 | 本文档 §1 / §2 |
| F7 | P3 | 表头校验实为全文匹配 | 候选表头行校验 | `_check_reuse_text` + F49 |
| F8 | P3 | CHECKLIST 归因 S6-4 层级错位 | 改归 DC6-5，S6-4 仅作复核出口 | CHECKLIST §8 / DESIGN §2 |
| F9 | P3 | M7 #56 / README / session 未回填 | 本轮补登、回写与建 session | §1.3 #12~#15 |

## 6. R9 异基座独立 pass 订正（2026-12-08，PR #94 提交后）

> GLM-5.3-Flash 全新上下文子代理（基座标识为代理环境自报），与实施端 DeepSeek-V4.1-Flash 异基座 ⇒ RULE-1 + RULE-5 双满足；输入面隔离 + 全程只读；门禁链 11 命令复现全绿、session digest 20 文件逐文件复算一致。结论 = 有条件通过（1 P2 + 5 P3）；详见 [CHECKLIST §13](./CHECKLIST.md)。

| # | 级别 | 发现 | 订正 | 落点 |
|---|---|---|---|---|
| R9-1 | P2 | 注释 / 围栏剔除只覆盖 N/A 判定，注释内五节可满足子节与锚点 / 词表检查 | 整文先剔除再解析；新增 F50；selftest 56/56 | `_check_reuse_text` |
| R9-2 | P3 | 决策词兜底把「默认顺序」样板句当决策（模板自带该句） | 登记后续行动（CHECKLIST §11） | — |
| R9-3 | P3 | 「社区不成熟」未落规范任一处 + CHECKLIST §5 锚点错位 | 落文 DESIGN §2 §11.3 / SPEC_PROCESS §11.3 / 模板 §11.3；锚点改指实落点 | 三处 |
| R9-4 | P3 | CODE_WIKI 树 selftest 49/49 停旧 | 改 56/56 | CODE_WIKI |
| R9-5 | P3 | pre-commit dc hook 标签停旧（实际无参调用已承载 DC6） | 头注 / name 改 DC1-DC6 | .pre-commit-config.yaml |
| R9-6 | P3 | 作用域映射 cells[6] 硬编码、P≥1000 失配静默空转 | 登记后续行动（CHECKLIST §11） | — |

## 11. 外部复用证据

> 外部复用: N/A（理由：本批只改仓内校验器、模板与规范文本，未引入外部依赖、上游代码、协议或第三方服务；所引外部规则为用户指令文本，不构成代码复用）
