# 实施文档：批3 门禁范围收窄与体积阈值机械化（3 项）

---

id: gate-scope-IMPLEMENTATION
type: design
version: 1.0
status: draft
date: 2026-12-06
depends: [gate-scope-DESIGN, gate-scope-RESEARCH]
upstream: null

---

> **Feature**: gate-scope（P-182 / 批3 · T1）
> **设计**: [DESIGN.md](./DESIGN.md)（D1~D3 / V1~V6 / R-P182-1）
> **判档**: **T1**——改动路径含 `scripts/**`（Layer-1 ⇒ 按判档规则第 1 条即 T1）；`SPEC_PROCESS.md` 仅为说明性同步（本身不在 Layer-1 路径集）；新增门禁判据

## 1. 改动清单

### 1.1 代码

| # | 文件 | 位置 | 改动 |
|---|---|---|---|
| 1 | [repo_stats.py](../../scripts/repo_stats.py) | `StatsSpec` | 新增 `size_policy` 字段 |
| 2 | 同上 | `parse_stats_block` | 校验 `size_policy` 形态（正整数阈值 / 非空字符串 carriers / 数组 baseline），违规 P1 |
| 3 | 同上 | `reconcile` | 第四路 `_check_sizes`（rs-size） |
| 4 | 同上 | `_check_sizes`（新增） | 体积 / 最长行检查；活跃超阈 P2、baseline 超阈 P3、载体缺失 P1 |
| 5 | 同上 | `_mini_stats_json` / `run_selftest` | 迷你 stats 增 `size_policy`；新增 F25~F28；fixture 计数 31 |
| 6 | [step_enforce.py](../../scripts/step_enforce.py) | `GATE_PATHS` | 移除 `"SPEC_PROCESS.md"`（P2-17 选项 A） |

### 1.2 规则文本

| # | 文件 | 改动 |
|---|---|---|
| 7 | [SPEC_PROCESS.md](../../SPEC_PROCESS.md) | 版本 1.7.6 → 1.7.7 + 修订（续）；判档规则第 1 条补「SPEC_PROCESS 不在 Layer-1 路径集」；体积节背景 / 边界两处「归批1 / 批2」→「已机械化（P-182）」并写明 `size_policy` 语义 |

### 1.3 视图与登记

| # | 文件 | 改动 |
|---|---|---|
| 8 | [DEEP_REVIEW_20261206.md](../framework-deep-review/DEEP_REVIEW_20261206.md) | v1.6 → v1.7；P2-17 标题 / 改进栏 / §5 行标「已实施（P-182，选项 A）」；P1-4 行补实证；§5.1 新增批3 行 |
| 9 | [PROGRESS.md](../../docs/PROGRESS.md) | 新增 P-182 行（T1，三项，回退 R-P182-1） |
| 10 | [CODE_WIKI.md](../../CODE_WIKI.md) | v1.256 banner；§2.1 树 + §9 索引补 `gate-scope`；P 计数 182 / feature 51；stats `size_policy` + declared 回写 |
| 11 | `README.md` / `README.en.md` / `docs/assets/readme/evidence.svg` | 样本 1-52 / 形态 II 总量随 M7 #52 回写 |
| 12 | [M7_EVIDENCE_LOG.md](../../docs/M7_EVIDENCE_LOG.md) | 样本 #52（R8 输入面隔离复核）+ §2 分桶行；`m7_stats --write` 重生成 hits |
| 13 | `CONSOLE.md` | `console_gen --stage` 重生成 |
| 14 | `tools/spec_runner/sessions/specwf-p182-20261206.jsonl` | 5 步决策流 + finalize `evidence_digest` |

## 2. 关键片段

体积 / 最长行（`_check_sizes`）：

```python
for carrier in sp["carriers"]:
    path = os.path.join(root, carrier)
    size = os.path.getsize(path)
    text = _read(path) or ""
    longest = max((len(line) for line in text.splitlines()), default=0)
    sev = "P3" if carrier in set(sp.get("baseline", ())) else "P2"
    if size > int(sp["max_bytes"]):
        results.append(CheckResult("rs-size", carrier, sev, "文件体积超阈…"))
    if longest > int(sp["max_line_chars"]):
        results.append(CheckResult("rs-size", carrier, sev, "最长行超阈…"))
```

收窄后的门禁路径集：

```python
GATE_PATHS = ("scripts/**", "spec/doc-contract/PLAN.md",
              ".pre-commit-config.yaml", ".github/workflows/**")
```

## 3. 测试与读数（F5 先红后绿）

- **红（改动前）**：`repo_stats` 无体积 / 最长行判据（全仓超阈也不报）；`GATE_PATHS` 含 `SPEC_PROCESS.md`，T3 散文批会被 `_verify_tier` 判红。
- **绿（2026-12-06 实跑）**：
  - `python scripts/repo_stats.py --selftest` → **31/31 PASS**（F25 体积 P2 / F26 最长行 P2 / F27 基线 P3 / F28 形态 P1）；
  - 现场读数：PROGRESS 64,904 B / 最长行 1,031；CODE_WIKI 166,011 B / 2,773；SPEC_PROCESS 67,614 B / 3,795——均低于 256,000 B / 8,000 字符；
  - 完整门禁链读数见 [CHECKLIST §3.1](./CHECKLIST.md)。

## 4. 回退

见 [DESIGN §6](./DESIGN.md) **R-P182-1**。要点：`git revert` 本批提交后 `repo_stats --selftest` 应回 **27/27**，`GATE_PATHS` 回五项，SPEC_PROCESS 回 v1.7.6，DEEP_REVIEW 回 v1.6。

## 5. R8 订正（2026-12-06，输入面隔离复核 11 项）

| # | 级别 | 发现 | 处置 |
|---|---|---|---|
| ① | P1 | `docs/CONSOLE.md` 仍停 P-181 / feature 50 / session 161 | `console_gen --stage` 重生成 |
| ② | P1 | M7 未登记 #52（samples 51 / form2_total 136） | 已补 #52 + `m7_stats --write` |
| ③ | P1 | README / README.en / evidence.svg 仍 1-51 / 136 | 回写 1-52 / 144 |
| ④ | P1 | CHECKLIST §10 提前判 22/22、§12 待复核 | 门禁链实跑后回填；R8 结论改为「有发现，已订正」 |
| ⑤ | P2 | R7 称已跑但 §3.1 无读数 | §3.1 填实跑读数 |
| ⑥ | P2 | §2 统计 7+3+1≠10；§10.1 漏计 C10 | §2 改 5 / 5 / 1；§10.1 增「文档」行、总计 23 |
| ⑦ | P2 | C4 无对应自测 | 新增 F28（`size_policy` 缺失 → P1），selftest 31/31 |
| ⑧ | P2 | IMPLEMENTATION 声称 session 已产出但实物缺失 | 已创建 `specwf-p182-20261206.jsonl` |
| ⑨ | P3 | 判档栏把 `SPEC_PROCESS.md` 列为 T1 触发因，与规则第 1 条矛盾 | 改为「`scripts/**` 触发；SPEC_PROCESS 为说明性同步」 |
| ⑩ | P3 | R-P182-1 漏 README / evidence / session / 判档新增句 | DESIGN §6 回退项补全 ⑦ |
| ⑪ | P3 | RESEARCH 附录 B basis 引 A1~A9，但正文【A】未编号不可定位 | 改为「§2 第 N~M 条」描述 |
