# 实施文档：批1 门禁完备性加固（9 条）

---

id: gate-hardening-IMPLEMENTATION
type: design
version: 1.0
status: draft
date: 2026-12-06
depends: [gate-hardening-DESIGN, gate-hardening-RESEARCH]
upstream: null

---

> **Feature**: gate-hardening（P-179 / 批1 · T1）
> **设计**: [DESIGN.md](./DESIGN.md)（D1~D9 / I-1~I-10 / V1~V12）
> **判档**: **T1**——触碰 `scripts/**` / `tools/spec_runner/spec_runner.py` / `.pre-commit-config.yaml`

## 1. 改动清单

### 1.1 代码

| # | 文件 | 位置 | 改动 |
|---|---|---|---|
| 1 | [spec_map.py](../../scripts/spec_map.py#L112-L137) | L112-137 | 新增 `TIER_RE`；`parse_progress_rows` 返回值增 `item` / `tier`（T3 优先 fail-closed） |
| 2 | [step_enforce.py](../../scripts/step_enforce.py#L61-L63) | L61-63 | 新增 `GATE_PATHS`（门禁路径集） |
| 3 | [step_enforce.py](../../scripts/step_enforce.py#L157-L171) | L157-171 | `_digest_scope` 从四文档扩为 feature 目录全部 `*.md`（P1-2） |
| 4 | [step_enforce.py](../../scripts/step_enforce.py#L265-L291) | L265-291 | 新增 `_check_session_progress_exempt`（P1-2：`digest_exempt_reason`） |
| 5 | [step_enforce.py](../../scripts/step_enforce.py#L294-L319) | L294-319 | 新增 `_changed_base` / `_verify_tier`（P0-1 档位 × 路径） |
| 6 | [step_enforce.py](../../scripts/step_enforce.py#L575-L600) | L575-600 | `--base` 空文件 ⇒ exit 2（P1-3）；CI 全量变更集自算 |
| 7 | [step_enforce.py](../../scripts/step_enforce.py#L613-L627) | L613-627 | 本地 `new` 改读 WORKTREE（P1-7）；挂接 tier / exempt 校验 |
| 8 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L37-L70) | L37-70 | `GATE_NAME_RE` + `_git_head`（P2-9） |
| 9 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L182-L241) | L182-241 | `cmd_gate` 名校验 + head；新增 `cmd_gate_record` / `_latest_gate` / `_gate_names` |
| 10 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L762-L778) | L762-778 | `--require-gate` 取最新 pass + stale 阻断 + 可用名诊断 |
| 11 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L968-L975) | L968-975 | argparse 新增 `gate-record` 子命令 |
| 12 | [m7_stats.py](../../scripts/m7_stats.py#L35-L40) | L35-40 | 新增 `SPEC_PATH` 与 rules / 拦截记录正则（P2-11） |
| 13 | [m7_stats.py](../../scripts/m7_stats.py#L487-L564) | L487-564 | 新增 `check_rules` / `check_staleness`（P2-11 / P2-14） |
| 14 | [m7_stats.py](../../scripts/m7_stats.py#L599-L631) | L599-631 | `run_targets` 对 M7 / SPEC_PROCESS 目标执行 rules 校验（R8 订正触发面）、对 M7 执行 staleness |
| 15 | [hook_gate.py](../../scripts/hook_gate.py) | 全文 | **新建**：pre-commit hook 失败入流 wrapper（P2-12） |
| 16 | [.pre-commit-config.yaml](../../.pre-commit-config.yaml#L9-L65) | L9-65 | 六道 hook entry 加 wrapper；`blackbox-tests.files` 扩到 `scripts/.*\.py`（P2-13） |
| 17 | [SPEC_PROCESS.md](../../SPEC_PROCESS.md#L545) | L545 | RULE 拦截记录声明改诚实降级（P2-11） |

### 1.2 测试

| # | 文件 | 用例 | 覆盖 |
|---|---|---|---|
| 18 | [test_batch_binding.py](../../tests/test_batch_binding.py#L431-L497) | `test_base_without_files_exit_2` | V1（P1-3） |
| 19 | 同上 | `test_unstaged_progress_resolved_from_worktree` | V2（P1-7） |
| 20 | 同上 | `test_t3_touching_gate_path_fails` / `test_t1_touching_gate_path_passes` | V3（P0-1） |
| 21 | 同上 | `test_digest_includes_extra_md_p137` | V4（P1-2） |
| 22 | 同上 | `test_session_progress_exempt_reason_p137` | V5（P1-2） |
| 23 | [test_hook_gate.py](../../tests/test_hook_gate.py) | 4 用例 | V9（P2-12） |
| 24 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L1678-L1731) | F83~F87 | V6（P2-9） |
| 25 | [m7_stats.py](../../scripts/m7_stats.py#L949-L981) | F17 / F18 | V7 / V8（P2-11 / P2-14） |

### 1.3 R8 订正（2026-12-06，输入面隔离复核 15 项）

| # | 位置 | 订正 |
|---|---|---|
| a | `docs/PROGRESS.md` P-179 事项列 | 移除字面 `T3×` token（否则 TIER_RE 命中 ⇒ 本批触 `scripts/**` 自锁；详见 [CHECKLIST §12](./CHECKLIST.md) ①） |
| b | `m7_stats.py` 触发面 | 目标含 `SPEC_PROCESS.md` 也运行 `check_rules`（单改 rules 块不再无门禁）；hook `files` 同步扩 |
| c | `m7_stats.py` selftest | 文档串 16 → 18 fixture；F17 增「缺号 P2」用例（V7 声明补齐） |
| d | `step_enforce.py` | `_sessions_for_pid` 改自然序（v10 晚于 v9）；exempt 注释如实化（无 finalize 的补录型 session 不适用，保持既有语义） |
| e | `hook_gate.py` | 分支最新 session 改自然序（同 d） |
| f | `spec_runner.py` F84 | 断言 `head` 为 40 位且等于当前 HEAD（非空） |
| g | `DESIGN.md` I-4 / §6 / §7 | status 变更声明旧 P 的重验语义写明（前向例外）；回退补 `test_batch_binding` 与 `SPEC_PROCESS` |

## 2. 关键片段

digest 作用域扩域（`_digest_scope`）：

```python
for feat in sorted(set(features)):
    d = ROOT / "spec" / feat
    if not d.is_dir():
        continue
    for p in sorted(d.glob("*.md")):
        out.append(p.relative_to(ROOT).as_posix())
```

档位 × 路径（`_verify_tier`）：

```python
for f in sorted(changed):
    if any(fnmatch.fnmatch(f, pat) for pat in GATE_PATHS):
        hits.append(f)
...
if row.get("tier") == "T3":
    errors.append(f"{pid} 声明 T3 但触碰门禁路径: {shown}（档位与路径不一致 ⇒ 须按 T1 立批或移除门禁改动）")
```

stale gate（`cmd_run`）：

```python
ev = _latest_gate(w, sid, g, "pass")
if ev is None:
    ... return EXIT_GATE_MISSING
gh = str(ev.get("head") or "")
if gh and head and gh != head:
    print(f"run: required gate '{g}' is stale ...")
    return EXIT_GATE_MISSING
if not gh:
    print(f"run: warning: gate '{g}' has no head (legacy event); ...")
```

hook wrapper 失败入流（`hook_gate.main`）：

```python
if proc.returncode == 0:
    return 0
sid = args.session or _session()
rec = subprocess.run([sys.executable, str(RUNNER), "gate-record",
                      "--session", sid, "--name", args.name,
                      "--exit", str(proc.returncode), ...])
return proc.returncode       # 始终透传原退出码
```

## 3. 验证状态（实跑）

| # | 命令 | 读数 |
|---|---|---|
| 1 | `python tools/spec_runner/spec_runner.py selftest` | **90/90 passed**（新增 F83~F87） |
| 2 | `python scripts/m7_stats.py --selftest` | **53/53 PASS**（F17/F18 + 缺号用例） |
| 3 | `python -m unittest discover -s tests -p "test_batch_binding.py"` | **34 tests OK**（新增 V1~V5） |
| 4 | `python -m unittest discover -s tests -p "test_hook_gate.py"` | **4 tests OK**（V9） |
| 5 | `python -m unittest discover -s tests` | **74 tests OK**（全量） |
| 6 | 全门禁链 / pre-commit / step_enforce | 见 [CHECKLIST §3](./CHECKLIST.md) 读数表 |

## 4. 回退

**R-P179-1**（同 DESIGN §7）：① 四脚本 + `tests/test_batch_binding.py` 还原到 `3c3e529`；② 删除 `scripts/hook_gate.py` / `tests/test_hook_gate.py`；③ `.pre-commit-config.yaml`（六 hook entry / `m7-stats.files` / blackbox files）与 `SPEC_PROCESS.md` L545 还原；④ 删除 P-179 行 / CODE_WIKI v1.253 / session `specwf-p179-20261206` / M7 样本 #51；⑤ `m7_stats --write` 重生成 hits + `console_gen --stage` 重生成 CONSOLE。单点可逆，无数据迁移。

## 5. 边界（诚实）

- P2-9 的「注册」不是静态全局白名单（历史 gate 名 15 种领域自由词，A-7 已证伪白名单）；= 格式 + 会话内可用名诊断 + head 新鲜度。
- P2-11 不伪造拦截记录：0/6 只作 P3 提示，结构缺号 / 条目缺键才 P2。
- P2-12 只记录“失败”，不记录“成功”；成功路径零写入（避免每提交写 6 条噪声事件）。
- P2-14 的「>10 个 P 批次」依赖样本来源列引用 `P-NNN`；无引用时退化为纯日期判据（`gap=0`）。
- CI 的 P0-1 依赖 `_changed_base` 自算 `git diff base HEAD`；CI 传入的 FILES 只含受判路径，不能用于门禁路径求交。
