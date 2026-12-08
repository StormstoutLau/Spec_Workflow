# 实施文档：批9 DC6 加固（P-188）

---

id: dc6-hardening-IMPLEMENTATION
type: design
version: 1.0
status: draft
date: 2026-12-08
depends: [dc6-hardening-DESIGN, dc6-hardening-RESEARCH]
upstream: null

---

> **Feature**: dc6-hardening（P-188 / 批9 · T1）
> **设计**: [DESIGN.md](./DESIGN.md)（D1~D3 / V1~V7 / R-P188-1）
> **判档**: **T1**——改动路径含 `scripts/dc_validator.py`（Layer-1）；同步 DC6 契约文本与 P-187 记录。

## 1. 改动清单

### 1.1 代码

| # | 文件 | 位置 | 改动 |
|---|---|---|---|
| 1 | [dc_validator.py](../../scripts/dc_validator.py) | 常量区 | 删除 `REUSE_DECISION_RE`；`REUSE_DECISION_LINE_RE` 增 `\**` 容忍加粗 |
| 2 | 同上 | `_check_reuse_text` §11.3 | 决策只认陈述行；消息改「缺决策陈述行」 |
| 3 | 同上 | `_reuse_enforced_features` | 表头定位（ID / 验收标准）+ 行 ID `P-\d{3,}` + 标题为表界；返回 `(features, None)` / `(None, 原因)` |
| 4 | 同上 | `check_reuse` | 承接二元返回值，P3 消息带具体原因 |
| 5 | 同上 | selftest | F51~F57（7 条 expect；F57 = R8 订正） |

### 1.2 规范文本

| # | 文件 | 改动 |
|---|---|---|
| 6 | [PLAN.md](../doc-contract/PLAN.md) | §1 DC6-1 / DC6-5 判据同步；版本 2.0 → 2.1 |
| 7 | [SPEC_PROCESS.md](../../SPEC_PROCESS.md) | §实施阶段 §11.3 与机械面同步；版本 1.8.0 → 1.8.1 |
| 8 | [reuse-gate DESIGN](../reuse-gate/DESIGN.md) | §3 DC6-5 / §5 列位说明同步 |
| 9 | [reuse-gate IMPLEMENTATION](../reuse-gate/IMPLEMENTATION.md) | §1 / §2 常量与作用域片段更新为当前代码 |
| 10 | [reuse-gate CHECKLIST](../reuse-gate/CHECKLIST.md) | §11 R9-2 / R9-6 状态 → 已实施（P-188） |
| 11 | [IMPLEMENTATION_TEMPLATE.md §11.3](../templates/IMPLEMENTATION_TEMPLATE.md) | 增「只识别决策陈述行」提示 |

### 1.3 视图与登记

| # | 文件 | 改动 |
|---|---|---|
| 12 | [PROGRESS.md](../../docs/PROGRESS.md) | P-188 行（T1，回退 R-P188-1） |
| 13 | [DEEP_REVIEW_20261206.md](../framework-deep-review/DEEP_REVIEW_20261206.md) | §5.1 增批9 行，更新 R9-2 / R9-6 状态 |
| 14 | [CODE_WIKI.md](../../CODE_WIKI.md) | v1.262 banner；树补 `dc6-hardening`；stats 55 / 188 |
| 15 | `README.md` / `README.en.md` / `docs/assets/readme/evidence.svg` | 样本 1-58 / 形态 II 总量随 M7 #58 回写 |
| 16 | [M7_EVIDENCE_LOG.md](../../docs/M7_EVIDENCE_LOG.md) | 样本 #58（本批 R8 输入面隔离复核）+ §2 分桶行；`m7_stats --write` |
| 17 | `docs/CONSOLE.md` | `console_gen --stage` 重生成 |
| 18 | `tools/spec_runner/sessions/specwf-p188-20261208.jsonl` | 5 步决策流 + finalize `evidence_digest` |

## 2. 关键片段

```python
# 常量区（R9-2）：只认决策陈述行
REUSE_DECISION_LINE_RE = re.compile(r"决策\s*[:：]\s*\**\s*(Adopt|Adapter|Fork|Build)\b")

def _reuse_enforced_features(root=ROOT):
    """作用域：P>=REUSE_MIN_P 行的「验收标准」列（表头定位）；返回 (features, None) / (None, 原因)。"""
    try:
        text = _read(os.path.join(root, "docs", "PROGRESS.md"))
    except OSError:
        return None, "PROGRESS 不可读"
    lines = text.splitlines()
    header = None
    for i, ln in enumerate(lines):
        s = ln.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if "ID" in cells and "验收标准" in cells:
            header = (i, cells.index("ID"), cells.index("验收标准"))
            break
    if header is None:
        return None, "PROGRESS 表头不可解析（未找到同时含「ID」「验收标准」的表头行）"
    start, col_id, col_acc = header
    feats = set()
    for ln in lines[start + 1:]:
        s = ln.strip()
        if re.match(r"^#{1,6}\s", s):
            break
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if len(cells) <= max(col_id, col_acc):
            continue
        m = re.search(r"P-(\d{3,})", cells[col_id])
        if not m or int(m.group(1)) < REUSE_MIN_P:
            continue
        feats.update(re.findall(r"spec/([a-z0-9-]+)/", cells[col_acc]))
    return feats, None
```

`_check_reuse_text` §11.3：

```python
dm = REUSE_DECISION_LINE_RE.search(b3)
if not dm:
    results.append(CheckResult("dc6", f, "P2",
                               "§11.3 缺决策陈述行（须写「决策: Adopt / Adapter / Fork / Build」；"
                               "样板句中出现的词不算）"))
```

## 3. 测试与读数（F5 先红后绿）

- **红（改动前）**：样板句 + 占位符 ⇒ DC6-5 零违规；`cells[6]` 失配 ⇒ 作用域静默空集；selftest **56** 条 expect。
- **绿（2026-12-08 实跑）**：
  - `python scripts/dc_validator.py --selftest` → **63/63 PASS**（F51~F57）；
  - `python scripts/dc_validator.py --check-all` → **242 文件 / 64 结果 / 0 违规**（新增四文档后总数 238 → 242）；
  - `python scripts/dc_validator.py --check-reuse` → **0 违规**；
  - 完整门禁链读数见 [CHECKLIST §3.1](./CHECKLIST.md)。

## 4. 回退

见 [DESIGN §6](./DESIGN.md) **R-P188-1**（七项）。

## 5. R8 输入面隔离复核（2026-12-08）

> 独立子代理、全新上下文；输入 = 四文档 + 代码 / 模板 / 规则 / 视图工件 + DESIGN §2~§6 判据，未提供编排者结论；只读 + 只读自测。**独立性（诚实）**：仅上下文隔离，非异基座。

**结论**：**有条件通过**（6×P3，0 P1/P2）；条件 = 视图回写完成后复跑门禁链，不涉及代码回改。

| # | 级别 | 发现 | 订正 | 落点 |
|---|---|---|---|---|
| F1 | P3 | CHECKLIST §10.1 记 19/19 通过，与 C10 / §6.7 / §11 的在途状态矛盾 | 文档一致性改 6 通过 / 1 待办，总计 19/18/0/1；§10.2 改「有条件通过」 | CHECKLIST §2 / §10 |
| F2 | P3 | CONSOLE 已过期（`console_gen --check` exit 1），门禁红 | 视图回写阶段重生成 | CONSOLE §1.3 #17 |
| F3 | P3 | reuse-gate IMPLEMENTATION §5 F3 与 §6 R9-2 / R9-6 仍写旧判据 /「登记后续行动」，与 §1 / §2 新描述并列 | 加「P-188 起表头定位」「已实施（P-188）」交叉注 | reuse-gate IMPLEMENTATION |
| F4 | P3 | 表头可解析但零命中 ⇒ 静默空作用域（无 P3） | 落**边界声明**：零命中为合法状态，不设 P3（避免 P<187 仓库噪声）；由 PROGRESS / repo_stats 看护 | DESIGN §2 D2 边界 |
| F5 | P3 | `<Adopt …>` 占位无直接 fixture；去掉尖括号的「决策: Adopt / Adapter / Fork / Build」会被接受 | 补 F57（占位 ⇒ P2）；首词即真实决策的写法保留接受（D1「容忍写法」明示） | selftest / DESIGN §2 |
| F6 | P3 | CODE_WIKI 两处 selftest 读数停旧（49 fixture / 16 fixture，44 断言） | 改 63 fixture / 56 断言 | CODE_WIKI |

> 形态 II 如实登记：F1（计数）、F2（计数）、F6（计数）、F3（映射闭合）= **4**；F4 为机制边界、F5 为覆盖缺口，不计（同 P-187 §12 处置）。

## 11. 外部复用证据

> 外部复用: N/A（理由：本批只改仓内校验器、模板与规范文本，未引入外部依赖、上游代码、协议或第三方服务；所依据的 R9 复审记录与用户指令均为仓内 / 指令文本，不构成代码复用）
