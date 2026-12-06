# 实施文档：批6 RULE 三字段机读化（P2-6 选项 A）

---

id: rule-registry-IMPLEMENTATION
type: design
version: 1.0
status: draft
date: 2026-12-07
depends: [rule-registry-DESIGN, rule-registry-RESEARCH]
upstream: null

---

> **Feature**: rule-registry（P-185 / 批6 · T1）
> **设计**: [DESIGN.md](./DESIGN.md)（D1~D3 / V1~V4 / R-P185-1）
> **判档**: **T1**——改动路径含 `scripts/m7_stats.py`（Layer-1 路径集）；另改 DC4 `rules` 机读块（强制升级条款「RULE 块变更」）

## 1. 改动清单

### 1.1 代码

| # | 文件 | 位置 | 改动 |
|---|---|---|---|
| 1 | [m7_stats.py](../../scripts/m7_stats.py) | 常量区（L38-L41） | 新增 `RE_HOOK_ID` / `RULES_KEYS` |
| 2 | 同上 | `_hook_ids` / `_rule_field`（新增，L490-L505） | hook id 动态读取 + rules 行字段取值 |
| 3 | 同上 | `check_rules` 行收集（L535） | `rows` 元组增 `rest` |
| 4 | 同上 | `check_rules` 校验（L549-L563） | 三字段缺 / 空 = P2；承载门禁未知 = P2 |
| 5 | 同上 | `run_selftest` F17（L991-L1015） | fixture 补三字段；新增 3 断言（缺 `判据` / 未知承载门禁 / 空 `替代纪律`）→ **56/56** |

### 1.2 规则文本

| # | 文件 | 改动 |
|---|---|---|
| 6 | [SPEC_PROCESS.md](../../SPEC_PROCESS.md) | version 1.7.7 → 1.7.8 + 修订（续）；`rules` 块 6 条各增 `判据` / `承载门禁` / `替代纪律`；§规则登记 intro / 拦截记录注 / 维护注三处同步「已机读化」 |

### 1.3 视图与登记

| # | 文件 | 改动 |
|---|---|---|
| 7 | [DEEP_REVIEW_20261206.md](../framework-deep-review/DEEP_REVIEW_20261206.md) | §2 P2-6 改进栏标「选项 A 已实施（P-185）」；§5 行改「P2-6 已实施（P-185）」；§5.1 新增批6 行；优先级序列同步 |
| 8 | [PROGRESS.md](../../docs/PROGRESS.md) | 新增 P-185 行（T1，回退 R-P185-1） |
| 9 | [CODE_WIKI.md](../../CODE_WIKI.md) | v1.259 banner；树 + §9 索引补 `rule-registry`；P 计数 185 / feature 52 |
| 10 | `README.md` / `README.en.md` / `docs/assets/readme/evidence.svg` | 样本 1-53 / 形态 II 总量随 M7 #53 回写 |
| 11 | [M7_EVIDENCE_LOG.md](../../docs/M7_EVIDENCE_LOG.md) | 样本 #53（R8 输入面隔离复核）+ §2 分桶行；`m7_stats --write` 重生成 hits |
| 12 | `CONSOLE.md` | `console_gen --stage` 重生成 |
| 13 | `tools/spec_runner/sessions/specwf-p185-20261207.jsonl` | 5 步决策流 + finalize `evidence_digest` |

## 2. 关键片段

hook id 动态枚举与字段取值：

```python
RE_HOOK_ID = re.compile(r"^\s*-\s*id:\s*(\S+)\s*$", re.M)
RULES_KEYS = ("判据", "承载门禁", "替代纪律")

def _hook_ids():
    try:
        with open(os.path.join(ROOT, ".pre-commit-config.yaml"),
                  encoding="utf-8", errors="replace") as fh:
            return set(RE_HOOK_ID.findall(fh.read()))
    except OSError:
        return set()

def _rule_field(rest, key):
    m = re.search(r"(?:^|,)\s*" + re.escape(key) + r":\s*(\"[^\"]*\"|[^,}]*)", rest)
    if not m:
        return None
    return m.group(1).strip().strip('"').strip()
```

结构校验（`check_rules` 内）：

```python
hooks = _hook_ids()
for rid, rec, ln, rest in rows:
    for key in RULES_KEYS:
        if not _rule_field(rest, key):
            results.append(CheckResult("m7-rules", file, "P2",
                                       "%s 缺/空 %s 字段" % (rid, key), ln))
    gate = _rule_field(rest, "承载门禁")
    if gate and gate != "无" and gate not in hooks:
        results.append(CheckResult(
            "m7-rules", file, "P2",
            "%s 承载门禁 %r 无法识别（须为「无」或 .pre-commit-config.yaml 中的 hook id）"
            % (rid, gate), ln))
```

## 3. 测试与读数（F5 先红后绿）

- **红（改动前）**：`rules` 块 6 条只有 `id / 来源事故 / 失效条件 / 拦截记录`；`check_rules` 不读三字段，缺键 / 未知承载门禁不可检出；selftest **53/53**。
- **绿（2026-12-07 实跑）**：
  - `python scripts/m7_stats.py --selftest` → **56/56 PASS**（新增：缺 `判据` = P2 / 未知承载门禁 = P2 / 空 `替代纪律` = P2）；
  - `python scripts/m7_stats.py SPEC_PROCESS.md` → **0 违规**（P3 1 = 拦截记录 0/6 空转，诚实降级不变）；
  - 完整门禁链读数见 [CHECKLIST §3.1](./CHECKLIST.md)。

## 4. 回退

见 [DESIGN §6](./DESIGN.md) **R-P185-1**。要点：`git revert` 本批提交后 `m7_stats --selftest` 应回 **53/53**，`rules` 块回四键，SPEC_PROCESS 回 v1.7.7，DEEP_REVIEW §5 回「P2-6 待立批」，M7 样本 #53 删除并重生成 hits。

## 5. R8 订正（2026-12-07，输入面隔离复核 4 项）

| # | 级别 | 发现 | 处置 |
|---|---|---|---|
| ① | P2 | CHECKLIST §2/§10 在 R8 完成前已计「R8 通过 1 / 失败 0」并签验收，§7/§12 却称待回填 | §12 填 R8 实际记录；§2 R8 行改「1（有发现，已订正）」；§10 结论按实际证据保留 |
| ② | P3 | R7 证据称「§3.1 实跑读数」，但 §3.1 多项仍标「待提交前实跑」 | 提交前跑全门禁并把 §3.1 全部填实 |
| ③ | P3 | `rules` 块 RULE-1「review checkbox」与映射表「Review checkbox」大小写不一致，「逐字一致」声明不成立 | `rules` 块与 DESIGN D1 统一为「Review checkbox」 |
| ④ | P3 | F17 未动态覆盖「空值 = P2」；`_rule_field` 未截断 `拦截记录:`，记录正文含键名字面量时可能误取 | 新增第 3 断言（空 `替代纪律`）；`_rule_field` 先截断 `拦截记录:` 段（selftest 56/56） |
