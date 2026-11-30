# 实施文档：spec_runner 编码加固（SW-2 / P-170）

---

id: spec-runner-review-remediation-IMPLEMENTATION
type: design
version: 1.1
status: draft
date: 2026-11-30
depends: [spec-runner-review-remediation-DESIGN, spec-runner-review-remediation-RESEARCH]
upstream: null

---

> **Feature**: spec-runner-review-remediation（P-170 / SW-2 · Layer-1 / T1）
> **创建日期**: 2026-11-30
> **修订**: v1.1（2026-11-30，异基座轮 E′：§3 复核行补 E′ 读数；记录见 [CHECKLIST §6](CHECKLIST.md)）
> **设计**: [DESIGN.md](DESIGN.md)（D1~D4 / I-P170-1~4）

## 1. 改动清单

| # | 文件 | 位置 | 改动 |
|---|---|---|---|
| 1 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L27) | L27 | `VERSION` 1.11.0 → **1.11.1** |
| 2 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L945-L955) | L945-955 | 新增 `_harden_console_streams()`（仅 `reconfigure(errors="replace")`，异常降级） |
| 3 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L959) | L959 | `main()` 首行调用入口加固 |
| 4 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L1029) | L1029 | selftest 子进程 `env["PYTHONIOENCODING"]="utf-8"` |
| 5 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L1032-L1035) | L1032-1035 | `run_cli` 增 `encoding="utf-8", errors="replace"` |
| 6 | [spec_runner.py](../../tools/spec_runner/spec_runner.py#L1558-L1568) | L1558-1568 | 新增 **F82**（cp936 探针：`⊆` + exit 0 + 无 UnicodeEncodeError） |
| 7 | [spec_runner_adapter.py](../../tools/spec_runner/templates/spec_runner_adapter.py#L199-L208) | L4 / L38-40 / L199-208 | 模板 v1.0 → **v1.1**；编码说明；`_exec` 注入 `PYTHONIOENCODING="utf-8"` |
| 8 | [spec_workflow_adapter.py](../../tools/spec_runner/templates/examples/spec_workflow_adapter.py#L227-L236) | L4 / L227-236 | 自举成品 v1.1 → **v1.2**；`_exec` 同上 |
| 9 | [README.md](../../tools/spec_runner/README.md#L59) | L59 / L89-91 | selftest 计数 83 → **84**；约束节增编码加固条目 |

## 2. 关键片段

入口（L945-959）：

```python
def _harden_console_streams() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")
        except (AttributeError, ValueError):
            pass


def main(argv=None) -> int:
    _harden_console_streams()
```

selftest 双端一致（L1029 / L1032-1035）：

```python
    env["PYTHONIOENCODING"] = "utf-8"

    def run_cli(*argv):
        return subprocess.run([sys.executable, me, *argv],
                              capture_output=True, text=True,
                              encoding="utf-8", errors="replace", env=env)
```

适配器（模板 L204 / 成品 L232）：

```python
        proc = subprocess.run(cmd, cwd=DEFAULT_CWD, text=True,
                              encoding="utf-8", errors="replace",
                              env=dict(os.environ, PYTHONIOENCODING="utf-8"))
```

回归 F82（L1558-1568）：子进程 `PYTHONIOENCODING=cp936` → 导入 `_harden_console_streams()` → `print('⊆')` → 断言 exit 0 且无 `UnicodeEncodeError`（I-P170-4：移除守卫即红）。

## 3. 验证状态（F5，2026-11-30 实跑）

**红（首轮校验，修复前）**：

- `python scripts/dc_validator.py --check-all` → **exit 1 / 44 违规**（P1=3：CHECKLIST `status: draft` 非法 + RESEARCH §0 B/H 计数为 0；P2=41：`file:///` 链接不可解析）。
- `python scripts/console_gen.py --check` → **exit 1**（「CONSOLE.md 已过期（源已变）」）。

**绿（订正后复跑）**：

- `python tools/spec_runner/spec_runner.py selftest` → **84/84 passed**（F82 PASS：cp936 探针 exit 0）。
- `python scripts/dc_validator.py --check-all` → **183 文件 / 48 结果 / 0 违规**。
- `python scripts/m7_stats.py` → **0 违规**（P3 提示 1，非阻断）。
- `python scripts/repo_stats.py` → **0 违规**。
- `python scripts/console_gen.py --check` → **与源一致**。
- `step-gate --session specwf-p170-20261130 --expect research design implement verify finalize` → **exit 0**；`verify-anchor` → **10 真实 / 0 硬性 / 0 软性**。
- 同链复跑：P-169 与 P-168（两轮）的 `step-gate` / `verify-anchor` 均 **exit 0**。
- 两份适配器所在脚本 `dry-run gate probe` → **exit 0**（命令装配正常）。

**独立复核（子代理，独立上下文）**：D1~D4 逐项核对均符合设计，未提出反例（非人类签字）。**异基座轮 E′（2026-11-30，生成端 DeepSeek ≠ 复核端 GLM）**：先判后对账逐项实测 + selftest 复跑 84/84，未发现新问题 + 观察 1 条（F82 直调 helper 而非 main 全路径，机制同一）——见 [CHECKLIST §6](CHECKLIST.md)。

**结论 = 通过（实跑口径）**；`step_enforce` 的 digest 重绑见 §6。

## 4. 回退

**R-P170-1**：还原 `spec_runner.py` 五处（VERSION / helper+调用 / env / run_cli / F82）+ 两份适配器 `_exec` 与版本行 + README 两处；回退后 selftest 应为 83/83。

## 5. 边界（诚实）

- 运行时行为已由 `selftest 84/84`（含 F82）覆盖；评审的「三种控制台组合」未逐一独立复现（H-1 保留为外部读数口径）。
- 外仓 `F:\Spec_Runner` 零写入；SW-1 的模板默认值 / 外仓冻结未动（U-5 承接）。
- 本批不改变任何公开接口与事件 schema；不新增门禁。
- 独立复核为 AI 子代理（独立上下文），非人类签字。

## 6. P-168 遗留 DC 违规就地订正（验证轮发现）

`dc_validator --check-all` 首轮报 **44 违规**，全部位于本 feature；其中 41 条为 P-168/P-169 制品遗留（`file:///` 绝对链接 + §0 B/H 机读计数为 0），3 条为 P-170 新文档（链接同口径 + CHECKLIST status）。处置：

- RESEARCH：`file:///` 链接改相对路径（仓内）或 `外部·` 前缀标注（外仓 README 两处）；附录 B 增 12 条机读 `{"id": "B<n>"}`；附录 C 增 7 条 `[H<n>]` 条目（R7 同构）。
- DESIGN / IMPLEMENTATION：`file:///` 链接改相对路径。
- CHECKLIST：`status: draft → pending`（DC2 CHECKLIST 词表）。
- 订正后 `--check-all` = **0 违规**。
- **digest 重绑**：本 feature 的四文档作用域在 P-170 由 1 份扩为 4 份；P-168（末轮 b）/ P-169 / P-170 的 finalize `evidence_digest` 按 P-137 机制重绑为四文档，metadata 记 `rebind_reason`（P-168/P-169 = 作用域扩展；P-170 = 验证轮订正 + 作用域）。
