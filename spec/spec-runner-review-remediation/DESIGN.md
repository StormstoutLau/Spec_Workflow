# 设计文档：spec_runner 编码加固（SW-2 / P-170）

---

id: spec-runner-review-remediation-DESIGN
type: design
version: 1.0
status: draft
date: 2026-11-30
depends: [spec-runner-review-remediation-RESEARCH]
upstream: null

---

> **Feature**: spec-runner-review-remediation（P-170 / SW-2 · Layer-1 / T1）
> **创建日期**: 2026-11-30
> **上游**: [RESEARCH.md](RESEARCH.md) §3.2（A-11~A-13）+ §5 C-4 + §10.3（P-169 执行分解）
> **状态**: draft（实施完成；动态验证受阻于工作区未信任——见 [IMPLEMENTATION.md](IMPLEMENTATION.md) §3）

## 1. 目标与范围

修复 SW-2：`run_selftest` 的 `check()` 在非 UTF-8 控制台（如 Windows cp936）打印不可编码字符（`⊆`）时抛 `UnicodeEncodeError`；同时封堵「父端按 UTF-8 解码、子端按 locale 输出」的反向乱码面（C-4 ③）。

**范围**（仅 `tools/spec_runner/`，外仓零写入）：

- `spec_runner.py`：入口错误策略 + selftest 子进程编码 + 解码参数 + 回归用例 F82；
- `templates/spec_runner_adapter.py`：`_exec` 子进程 env；
- `templates/examples/spec_workflow_adapter.py`：同上（自举成品副本）。

**不在范围**：C-2 / C-3 / C-7 / C-8（SW-1 批）、C-5（H12 批）——按 C-6 顺序另行登记。

## 2. 通过判据（预注册）

1. 三处加固同批落地（入口 / selftest 子进程 / 适配器），缺一即回归；
2. 新增非 UTF-8 控制台回归用例（cp936 + 不可编码字符）；
3. 既有 selftest 零回归（83 → 84 项）；
4. 零新依赖、零新命令、零 schema 变更。

## 3. 决策（D1~D4）

### D1 入口错误策略：`reconfigure(errors="replace")`，不改 encoding

- 保留控制台编码（cp936 用户仍见本地编码输出），只把不可编码字符降级为 `?`。
- **否决「全局强制 UTF-8」**（`PYTHONUTF8=1` / 重配置 encoding）：会改变既有输出字节序，影响 gate `stdout_tail` 与下游比对。
- **否决「不改，只要求 UTF-8 环境」**：评审给出 cp936 真实崩溃读数（E2 转引，H-1 未本机复现），不能假设所有运行环境均为 UTF-8。

### D2 selftest 子进程：`encoding="utf-8", errors="replace"` + `PYTHONIOENCODING=utf-8`

- 父端解码与子端输出**成对**（双端一致），与 [spec_runner.py:172](../../tools/spec_runner/spec_runner.py#L172) 的 gate 先例同口径。
- **否决「只改父端」**：子端仍按 locale 输出，父端 UTF-8 解码会产生乱码（C-4 ③ 同型缺陷）。
- **否决「只改子端」**：父端 `text=True` 仍按 locale 解码，可能 `UnicodeDecodeError`。

### D3 适配器 `_exec`：子进程注入 `PYTHONIOENCODING=utf-8`

- 适配器已按 UTF-8 解码 runner 输出，补子端一致即闭环；两份在仓适配器（通用模板 + 自举成品）同改。

### D4 回归用例：F82（子进程 cp936 探针）

- 以 `PYTHONIOENCODING=cp936` 启动子进程，导入 `_harden_console_streams()` 后打印 `⊆`；断言 exit 0 且 stderr 无 `UnicodeEncodeError`。
- **否决「在 selftest 内递归跑 selftest」**：成本高且存在递归面。
- **否决「仅 fake stream 单测」**：只验参数传递，验不到真实 crash 路径。
- **否决「删掉 F71 名称中的 `⊆`」**：掩盖症状不修机制，其它非 ASCII 输出仍会崩。

## 4. 不变式

- **I-P170-1 双端一致**：父端解码编码 = 子端输出编码（utf-8）。
- **I-P170-2 只改错误策略**：入口不改变控制台 encoding。
- **I-P170-3 零新依赖 / 零新命令 / 零 schema 变更**。
- **I-P170-4 回归可失败**：移除守卫时 F82 必须 exit 1（反向可证）。

## 5. 风险与回退

- **风险**：`errors="replace"` 把不匹配吞成 `?`（静默降级）。接受——只影响不可编码字符，结构性输出不受影响；selftest 断言不依赖 `⊆` 字面。
- **回退 R-P170-1**：还原三处代码 + 删 F82 + README 计数回 83。

## 6. 边界（诚实）

- 评审给出的三种组合读数（cp936 崩 / UTF-8 通过 / `PYTHONUTF8=1` 通过）**未本机复现**（工作区未信任，H-1 仍开放）。
- F82 自身**未执行**；运行时行为与零回归均未实测（见 IMPLEMENTATION §3）。
- 本设计不覆盖 SW-1（模板默认值 / 外仓冻结）与 H12。
