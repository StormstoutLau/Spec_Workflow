# 设计文档：批1 门禁完备性加固（9 条）

---

id: gate-hardening-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-06
depends: [gate-hardening-RESEARCH, SPEC-PROCESS]
upstream: null

---

> **Feature**: gate-hardening（P-179 / 批1 · T1）
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **判档**: **T1**——触碰 `scripts/**` / `tools/spec_runner/spec_runner.py` / `.pre-commit-config.yaml`（Layer-1 路径集）；且新增 / 强化门禁判据（命中强制升级条款 3）。

## 1. 设计目标

把批1 九条落为**可机械执行、可回归、可回退**的最小改动；不新增 RULE 编号、不改 DC1-DC5 契约、不弱化既有门禁。

## 2. 逐条设计

### D1 P1-2 非四文档产物完整性

- `step_enforce._digest_scope(features)`：原「仅 `FEATURE_RE` 四文档」改为「`spec/<feature>/*.md` 全部」，覆盖 `MIGRATION.md` / `DEEP_REVIEW_*.md` / `P1_TRIAL_SHEET.md` 等。
- `--doc-digest` 帮助文本改「feature 目录 sha256 文件表」。
- 新增 `_check_session_progress_exempt(d)`：`mode == session-progress` 且 P≥137 时，该 P 最新 session 的**末次** finalize 须含非空 `metadata.digest_exempt_reason`；缺失 ⇒ exit 1。字段语义 = 「本次无四文档改动，不入 digest 的显式理由」。
- 边界：历史 session 永不重验（per-batch 作用域不变）。

### D2 P1-3 `--base` 空输入 fail-closed

- `main` 入口：`args.base and not args.files` ⇒ stderr 打印「--base 模式必须显式提供变更文件列表（空输入不等于通过）」+ 用法提示，返回 **2**。
- CI 不受影响：`ci.yml` 在 `FILES` 为空时已 `continue`，不会调用。

### D3 P1-7 本地模式 PROGRESS 读取源统一

- `new = _read_progress("WORKTREE")`（CI / 本地统一）；CI 的 worktree = 该提交 checkout 内容。
- `old` 不变（`--base` 或 HEAD）。
- 结果：改了 PROGRESS 未 `git add` 也能被本地门禁看到；digest 仍读 index（即将提交内容），未 stage 的文档改动会被 digest 拦下（与「提交内容一致」纪律同向）。

### D4 P0-1 档位 × 路径一致性

- `spec_map.parse_progress_rows` 增两键：`item`（事项列原文，去 `*`）与 `tier`（事项列含独立 token `T3` ⇒ `"T3"`；否则含 `T1` ⇒ `"T1"`；否则 `""`）。T3 优先 = fail-closed。
- `step_enforce` 新增：
  - `GATE_PATHS = ("scripts/**", "SPEC_PROCESS.md", "spec/doc-contract/PLAN.md", ".pre-commit-config.yaml", ".github/workflows/**")`；用 `fnmatch` 求交。
  - 变更集 `all_changed`：本地 = `_local_changed()`；CI = `git diff --name-only <base> HEAD`（失败 exit 2）。
  - `_verify_tier(d, rows, all_changed)`：对 `batch / session / branch / batch-registration` 的声明 P，若 `tier == "T3"` 且 `all_changed ∩ GATE_PATHS` 非空 ⇒ exit 1，消息含 P 号与命中路径。
- **只前向生效**：仅检查本次变更 P 行（`changed_pids`）或本次显式声明的 P；历史批次不重判。

### D5 P2-9 gate 名注册与新鲜度

- `GATE_NAME_RE = ^[a-z0-9][a-z0-9._-]{0,63}$`；`cmd_gate` 名称不合法 ⇒ exit 2。
- `cmd_gate` 事件新增 `gate.head`（`git rev-parse HEAD`，失败为空串）。
- `cmd_run` 的 `--require-gate`：取该名**最新 pass** 事件；无 ⇒ exit 3 并列出会话内已有 gate 名（拼写诊断）；有 `head` 且当前 HEAD 非空且不等 ⇒ exit 3（stale gate）；无 `head`（遗留事件）⇒ stderr 警告后放行。
- 新增 `gate-record` 子命令（供 hook wrapper）：`--session --name --exit --cmd --stdout-tail`，不执行命令，只写 gate 事件（verdict 由 exit 派生），含 `head`。
- 诚实边界：这不是静态全局白名单（A-7 证明不可行）；「注册」= 格式 + 会话内可见名诊断 + head 新鲜度。

### D6 P2-11 RULE 拦截记录

- `SPEC_PROCESS.md` L545 改为：「拦截记录为**可选**的真实拦截登记；`[]` 表示尚无登记，**不等于**规则无效；不得以空记录声称非僵尸证据（P2-11 诚实降级）」。
- `m7_stats` 新增 `check_rules(SPEC_PROCESS.md)`：
  - 解析 `rules` 围栏内 `RULE-1~6`；缺号 / 重号 / 越界 id ⇒ **P2**。
  - `拦截记录` 非数组或非空条目不满足 `{日期, feature, 事故摘要}` ⇒ **P2**。
  - 6/6 为空 ⇒ **P3**「拦截记录 0/6（已诚实降级）」。
- 不伪造任何拦截记录。

### D7 P2-14 账本中断触发器

- `m7_stats` 新增 `check_staleness(srows, today, progress_text)`：
  - 最后样本日期距今 > 30 天，或当前最大 P 号 − 最后样本引用的最大 P 号 > 10 ⇒ **P3**。
  - 提示语含两项读数与「登记零发现样本或更新失效重审」。
- 与核心统计隔离：只在 CLI 校验路径调用，不进入 `--write` 的序列化；selftest 以固定日期调用。

### D8 P2-12 hook 失败入流

- 新增 `scripts/hook_gate.py`：
  - `hook_gate.py --name <name> [--session <sid>] -- <cmd...>`；执行命令并透传 stdout/stderr。
  - 成功 ⇒ 不写流；失败 ⇒ 解析 session（`SPECWF_SESSION` > 分支 `pNNN` 最新 `specwf-pNNN-*` > `hooklog-local`），调用 `spec_runner.py gate-record` 写 fail verdict，再以原退出码退出。
  - 记录失败只警告，**不改变**原退出码（不得掩盖红灯）。
- `.pre-commit-config.yaml` 六道 hook 的 `entry` 均改为 wrapper 形式（原命令不动）。
- `hooklog-local` 不含 `specwf-p` 前缀 ⇒ `console_gen` / `step_enforce` 均不视其为批次 session（H2）。

### D9 P2-13 hook 触发面

- `blackbox-tests.files` → `^(tests/.*\.py|scripts/.*\.py|tools/spec_runner/spec_runner\.py)$`。

## 3. 退出码与严重度

| 场景 | 退出码 / 级别 |
|---|---|
| digest 文件集缺失 / 不匹配 / 验后改文档 | 1 |
| session-progress 缺豁免理由 | 1 |
| `--base` 空文件输入 | 2 |
| T3 声明触碰门禁路径 | 1 |
| gate 名非法（`gate` / `gate-record`） | 2 |
| require-gate 缺失 / stale | 3 |
| rules 结构违规 | m7_stats P2（exit 1） |
| rules 0/6 空转 / 账本中断 | m7_stats P3（exit 0） |

## 4. 测试设计

| # | 用例 | 承载 |
|---|---|---|
| V1 | `--base` 无文件 → exit 2 | `tests/test_batch_binding.py` |
| V2 | PROGRESS 未 stage 仍按 WORKTREE 解析 | 同上 |
| V3 | T3 + `scripts/**` → exit 1；T1 + 同路径 → pass | 同上 |
| V4 | 非四文档 `.md` 进入 digest；验后改该文件 → exit 1 | 同上 |
| V5 | session-progress 缺 / 带 `digest_exempt_reason` | 同上 |
| V6 | gate 事件含 head；stale → exit 3；非法名 → exit 2 | `spec_runner.py selftest` |
| V7 | rules 结构 fixture（缺号 P2 / 6/6 空 P3） | `m7_stats.py --selftest` |
| V8 | staleness 固定日期 fixture（>30 天 / >10 批次） | 同上 |
| V9 | wrapper 失败写 fail 事件 + 透传退出码；成功不写 | `tests/test_hook_gate.py` |
| V10 | blackbox hook 对 `scripts/*.py` 触发 | pre-commit 实跑 |
| V11 | 全门禁链 0 | 提交前 |
| V12 | 双跑幂等（`console_gen --check` / `m7_stats`） | 提交前 |

## 5. 不变式

- **I-1** 不新增 RULE 编号；不修改 DC1-DC5 契约文本。
- **I-2** 不弱化任何既有门禁判据；新增判据只加不减。
- **I-3** 所有新增阻断均可由「修文档 / 改声明 / 补字段」解除，无人工豁免开关。
- **I-4** 历史 session / 历史批次**不被主动重验**（per-batch 作用域）；例外 = 某批通过 status 变更**显式声明**旧 P 时，该 P 的最新 session 按当前作用域校验（前向生效，不追溯未声明的历史）。
- **I-5** `gate_passed` 旧语义保留（供既有调用）；新鲜度只在 `--require-gate` 入口追加。
- **I-6** hook wrapper 记录失败不得改变原退出码。
- **I-7** `hooklog-local` 不进入批次映射（无 `specwf-p` 前缀）。
- **I-8** P2-11 / P2-14 只产生 P3 提示；结构违规才 P2。
- **I-9** digest 扩域只对声明 P 的 feature 目录生效。
- **I-10** 回退 R-P179-1 单点可用（见 §7）。

## 6. 兼容性与边界

- 旧 gate 事件无 `head`：警告放行；旧 session digest 只绑定四文档：**不被主动重验**——但若旧 P 行被本批 status 变更显式声明，其最新 session 按扩域作用域校验（可能要求补 digest 或改回待办；属前向生效，I-4 例外）。
- `--base` 空文件行为从 0 改 2：属有意 fail-closed；CI 调用面不受影响。
- P0-1 只前向生效；历史「零越档」结论不变。
- wrapper 增加一次子进程调用开销；仅失败时写流。
- 不改 `console_gen` / `spec_map` 的其它行为（`parse_progress_rows` 仅增键）。

## 7. 回退 R-P179-1

1. 还原 `scripts/step_enforce.py` / `scripts/spec_map.py` / `scripts/m7_stats.py` / `tools/spec_runner/spec_runner.py` 到 `3c3e529`；
2. 还原 `tests/test_batch_binding.py` 到 `3c3e529`（撤回 V1~V5 与 `item` / `exempt` 夹具；否则旧代码跑新用例必红，违背单点回退）；
3. 删除 `scripts/hook_gate.py` 与 `tests/test_hook_gate.py`；
4. 还原 `.pre-commit-config.yaml` 六道 hook entry、`m7-stats.files` 与 blackbox files 正则；
5. 还原 `SPEC_PROCESS.md` L545 文本；
6. 删除 P-179 行 / CODE_WIKI v1.253 / session / M7 样本 #51，重生成 CONSOLE；
7. 复跑门禁链（预期回到 P-178 基线全绿）。

## 8. 替代方案与拒绝理由

| 方案 | 拒绝理由 |
|---|---|
| P1-2 新建 `spec/**` sha256 侧车清单 | 新增声明面与同步负担；与现有 per-file digest 重复 |
| P0-1 改 ci.yml 扩大 FILES 传参 | 扩大 CI 与门禁耦合；step_enforce 自算 diff 更内聚 |
| P2-9 静态 gate 名白名单 | 历史 15 种领域自由词，白名单必然误伤新 gate |
| P2-11 为 RULE-1~6 补写拦截记录 | 无真实拦截事件 ⇒ 伪造证据，违反本仓核心纪律 |
| P2-12 `fail_fast: false` + 末尾 hook | 末尾 hook 读不到前序结果，结构上不可行 |
