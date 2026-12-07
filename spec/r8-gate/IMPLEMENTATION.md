# 实施文档：批7 RULE-5 复核机械化（弱判据）

---

id: r8-gate-IMPLEMENTATION
type: design
version: 1.0
status: draft
date: 2026-12-08
depends: [r8-gate-DESIGN, r8-gate-RESEARCH]
upstream: null

---

> **Feature**: r8-gate（P-186 / 批7 · T1）
> **设计**: [DESIGN.md](./DESIGN.md)（D1~D4 / V1~V5 / R-P186-1）
> **判档**: **T1**——改动路径含 `scripts/step_enforce.py`（Layer-1）；另改 DC4 `rules` 块 RULE-5 承载字段

## 1. 改动清单

### 1.1 代码

| # | 文件 | 位置 | 改动 |
|---|---|---|---|
| 1 | [step_enforce.py](../../scripts/step_enforce.py) | 常量区（L66-L71） | 新增 `R8_GATE_MIN_P = 186` / `R8_KEYWORD` / `M7` |
| 2 | 同上 | L339-L344 | `_read_m7_text(base)`：本地模式读 index（`git show :docs/M7_EVIDENCE_LOG.md`，与 digest 同源）；CI 模式读工作树 |
| 3 | 同上 | L347-L363 | `_m7_input_review_lines(base)`：只读 M7 §1 表行（节缺失 = 空表 ⇒ fail-closed） |
| 4 | 同上 | L366-L385 | `_verify_independent_review(d, rows, base)`：T1 + P≥186 + 样本判据 |
| 5 | 同上 | L694 | `main` 调用（`_check_session_progress_exempt` 之后、digest 之前） |
| 6 | [test_batch_binding.py](../../tests/test_batch_binding.py) | L500-L547 | 5 个用例（无样本红 / 有样本绿 / T3 skip / 只前向 / P-1860 精确匹配） |
| 7 | 同上 | `_run`（L168） | 子进程 `PYTHONDONTWRITEBYTECODE=1`（防 `scripts/__pycache__` 污染变更集） |

### 1.2 规则文本

| # | 文件 | 改动 |
|---|---|---|
| 7 | [SPEC_PROCESS.md](../../SPEC_PROCESS.md) | version v1.7.8 → **v1.7.9** + 修订（续）；`rules` RULE-5 承载门禁 `无` → `step-enforce`、替代纪律收敛；§规则登记第 5 行承载门禁 / 替代纪律同步（状态保持部分） |

### 1.3 视图与登记

| # | 文件 | 改动 |
|---|---|---|
| 8 | [DEEP_REVIEW_20261206.md](../framework-deep-review/DEEP_REVIEW_20261206.md) | §5 P1-5 行补「RULE-5 弱机械判据已落地（P-186）」；§5.1 新增批7 行 |
| 9 | [PROGRESS.md](../../docs/PROGRESS.md) | 新增 P-186 行（T1，回退 R-P186-1） |
| 10 | [CODE_WIKI.md](../../CODE_WIKI.md) | v1.260 banner；树 + §9 补 `r8-gate`；`spec_feature_dirs` 53 / `progress_tasks` 186 |
| 11 | `README.md` / `README.en.md` / `docs/assets/readme/evidence.svg` | 样本 1-54 / 形态 II 总量随 M7 #54 回写 |
| 12 | [M7_EVIDENCE_LOG.md](../../docs/M7_EVIDENCE_LOG.md) | 样本 #54（本批 R8 输入面隔离复核）+ §2 分桶行；`m7_stats --write` |
| 13 | `docs/CONSOLE.md` | `console_gen --stage` 重生成 |
| 14 | `tools/spec_runner/sessions/specwf-p186-20261208.jsonl` | 5 步决策流 + finalize `evidence_digest` |

## 2. 关键片段

```python
R8_GATE_MIN_P = 186
R8_KEYWORD = "输入面隔离"
M7 = ROOT / "docs" / "M7_EVIDENCE_LOG.md"

def _read_m7_text(base: str | None) -> str:
    """本地模式读 index（I-8 同 digest）；CI 模式读工作树（= checkout 提交）。"""
    if base:
        return _read_text(M7)
    r = _git(["show", ":docs/M7_EVIDENCE_LOG.md"])
    return r.stdout if r.returncode == 0 else ""

def _m7_input_review_lines(base: str | None) -> list[str]:
    lines = _read_m7_text(base).splitlines()
    start = None
    for i, ln in enumerate(lines):
        if re.match(r"^##\s*1[\.、]?\s*样本登记表", ln):
            start = i + 1
            break
    if start is None:
        return []
    out: list[str] = []
    for ln in lines[start:]:
        if re.match(r"^##\s", ln):
            break
        if ln.lstrip().startswith("|"):
            out.append(ln)
    return out

def _verify_independent_review(d: Decision, rows: dict, base: str | None) -> list[str]:
    if d.mode not in ("batch", "session", "branch", "batch-registration"):
        return []
    samples = _m7_input_review_lines(base)
    errors: list[str] = []
    for pid in d.pids:
        num = _pid_num(pid)
        if (rows.get(pid) or {}).get("tier") != "T1" or num < R8_GATE_MIN_P:
            continue
        pat = re.compile(r"P-0*%d(?!\d)" % num, re.I)
        if not any(pat.search(s) and R8_KEYWORD in s for s in samples):
            errors.append(
                f"{pid} 声明 T1 但 M7 未见「{R8_KEYWORD}」复核样本"
                f"（须在 docs/M7_EVIDENCE_LOG.md §1 登记一条同时含 {pid} 与该词的样本）")
    return errors
```

## 3. 测试与读数（F5 先红后绿）

- **红（改动前）**：`step_enforce` 不读 M7；T1 批缺「输入面隔离」样本仍 pass；`test_batch_binding` 34 用例。
- **绿（2026-12-08 实跑）**：
  - 新增 5 用例全绿（红 / 绿 / T3 skip / 只前向 / P-1860 精确匹配）；
  - `python -m unittest tests.test_batch_binding` → **39 tests OK**；
  - 完整门禁链读数见 [CHECKLIST §3.1](./CHECKLIST.md)。

## 4. 回退

见 [DESIGN §6](./DESIGN.md) **R-P186-1**。要点：`git revert` 后 `step_enforce` 无 R8 判据、RULE-5 承载门禁回 `无`、SPEC_PROCESS 回 v1.7.8、M7 #54 删除并重生成 hits、README 回 1-53 / 147。

## 5. R8 订正（2026-12-08，输入面隔离复核）

> 独立子代理、全新上下文；仅提供四文档 + 代码 / 规则 / 测试 / 回写工件 + 判据。5 项发现（1 P1 / 2 P2 / 2 P3）全部订正，逐项如下（样本 #54）。

| # | R8 发现 | 级别 | 处置 |
|---|---|---|---|
| 1 | CONSOLE 未重生成（仍 P 行 18 / feature 52） | P1 | `console_gen --stage` 重生成；§3.1 读数核对 |
| 2 | CHECKLIST §2/§10 在 R8 完成前已计「R8 通过」并签验收，§12 却称待回填 | P2 | §2 R8 行改「1（有发现，已订正）」；§3.1 填实跑读数；§12 填本记录 |
| 3 | CODE_WIKI 第 80/752 行仍写 M7 样本 1-52 / 形态 II 144（P-185 遗留） | P2 | 更新为 1-54 / 151；`facade_baseline` 同步 54 / 151（as_of 2026-12-08） |
| 4 | DEEP_REVIEW §5.1「不改 RULE-5」与新批7 行字面冲突 | P3 | 改为「已机械化（P-186）」+ 说明「只验登记存在性，真独立性仍人工」 |
| 5 | 测试缺 P-1860 边界；M7 读工作树与 digest 读 index 不一致 | P3 | 新增 `test_r8_pid_superstring_fails`（39/39）；`_read_m7_text` 本地模式改读 index（`git show :…`），测试 M7 先 stage |

**剩余边界（诚实）**：「有词无 P 号」「M7 §1 节缺失」无专用 fixture（前者构造上不匹配 P 正则；后者返回空表 ⇒ T1 批判红 = fail-closed，代码只读核对）；如后续需固定行为，可再补 2 用例。
