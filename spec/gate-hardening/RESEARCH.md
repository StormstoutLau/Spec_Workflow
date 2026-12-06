# 调研文档：批1 门禁完备性加固（9 条）

---

id: gate-hardening-RESEARCH
type: design
version: 1.0
status: verified
date: 2026-12-06
depends: [framework-deep-review-DEEP-REVIEW-20261206, framework-deep-review-BLIND-REVIEW-RECONCILIATION]
upstream: null

---

> **Feature**: gate-hardening（P-179 / 批1 · T1）
> **任务来源**: 用户指令「继续批 1（T1 门禁加固 9 条）」+ [DEEP_REVIEW §2 / §5.1](../../spec/framework-deep-review/DEEP_REVIEW_20261206.md) + [RECONCILIATION §4.1 三批组织](../../spec/framework-deep-review/BLIND_REVIEW_RECONCILIATION.md)
> **范围边界**: 只做批1 九条（P1-2 / P1-3 / P1-7 / P0-1 / P2-9 / P2-11 / P2-12 / P2-13 / P2-14）；不改 RULE-1~6 语义、不改 DC1-DC5 契约、不弱化既有门禁、不启动 Phase 2。

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 14 | 仓内代码 / 配置 / 账本直读（E1） |
| B 推断类 | 5 | 由 A 类推出的判定（§3） |
| C 类（决策） | 5 | 设计选择（§4） |
| 假设区 | 3 | 未实测项（§6 H1~H3） |

## 1. 目标与九条范围

| # | 条目 | 原判定 | 本批目标 |
|---|---|---|---|
| 1 | P1-2 非四文档产物完整性 | P1 | digest 作用域从四文档扩到 `spec/<feature>/*.md` 全量；`session-progress` 须显式 `digest_exempt_reason` |
| 2 | P1-3 `--base` 空文件静默 0 | P1 | `--base` 且无文件参数 ⇒ exit 2 + 用法 |
| 3 | P1-7 本地模式 INDEX 陷阱 | P1 | 本地模式 PROGRESS 改读 WORKTREE（与变更集同源） |
| 4 | P0-1 档位无机械门禁 | P2（防御） | 变更 P 行声明 T3 且触碰门禁路径 ⇒ exit 1（只前向生效） |
| 5 | P2-9 gate 名与新鲜度 | P2 | gate 名格式校验 + 会话内可用名诊断 + gate 事件 `head` 新鲜度 |
| 6 | P2-11 RULE 拦截记录空转 | P2 | 诚实降级 + `m7_stats` 结构校验（P3 提示 / 结构违规 P2） |
| 7 | P2-12 事件流 gate 0 fail | P2 | hook 失败路径经 wrapper 写入 fail verdict gate 事件 |
| 8 | P2-13 hook 触发面缺口 | P2 | `blackbox-tests.files` 扩为 `scripts/.*\.py` |
| 9 | P2-14 账本中断无触发器 | P2 | `m7_stats` 增加「>30 天或 >10 批次」P3 提示 |

## 2. 取证（A 类）

【A】A-1 `step_enforce._digest_scope`（L153-L164）只收 `FEATURE_RE` 命中的四文档命名；`MIGRATION.md` / `DEEP_REVIEW_*.md` / `P1_TRIAL_SHEET.md` 等非四文档产物不进入 digest。

【A】A-2 `step_enforce.verify_digests`（L204-L255）仅对 `batch / session / branch` 三模式校验 digest；`session-progress` 无任何豁免声明字段，沉默通过。

【A】A-3 `step_enforce.main`（L511-L530）：本地模式 `files` 为空且无 docs/sessions/progress ⇒ `return 0`；`--base` 模式沿用 `args.files`，人工调用不带文件参数时同样静默 0。

【A】A-4 `step_enforce._local_changed`（L284-L300）= 暂存 ∪ 工作树 ∪ 未跟踪；但本地模式 `new = _read_progress("INDEX")`（L533-L534）只读暂存 ⇒ 改了 PROGRESS 未 `git add` 时，变更集含该文件而解析到 HEAD 旧内容。

【A】A-5 `scripts/` 全目录检索 `档位|T1|T3` 仅命中 `console_gen` 的「行动档」；`spec_map.parse_progress_rows`（L112-L123）只返回 status/features，不保留 P 行事项文本与档位 token ⇒ 无「档位 × 路径」机械校验。

【A】A-6 `spec_runner.cmd_gate`（L169-L183）gate 事件字段 = name/cmd/exit/verdict/stdout_tail，无 `head`；`gate_passed`（L186-L189）用全流 `any()` 查找 pass，不校验该 pass 是否对应当前 HEAD。

【A】A-7 `cmd_run`（L709-L712）对 `--require-gate` 只做存在性查询；`--require-gate` 参数（L892-L893）无名称格式校验，拼写错误永久 `EXIT_GATE_MISSING`。历史 gate 名实测 15 种且高度领域化（`tests-e1`~`tests-e5` / `probe` / `stata-e5` / `import-smoke` 等），静态全局白名单不可行。

【A】A-8 `SPEC_PROCESS.md` L534-L543 六条规则 `拦截记录: []`（6/6 空）；L545 声称该字段「作为规则有效性（非僵尸规则）的证据」；`scripts/` 检索无任何 `RULE-` / rules 块消费者。

【A】A-9 M7 样本 #49 / #50 与 DEEP_REVIEW §2 P2-12 记录：`sessions/*.jsonl` 中 `"verdict": "fail"` 长期 0 命中；`cmd_gate` 本身 fail 时会写入流（L175-L180），说明 0 fail 是红灯被前置 hook/CI 吸收的实践结果，而非工具限制。

【A】A-10 `.pre-commit-config.yaml` 六道 hook 各自独立 `entry`（L11/L21/L27/L36/L46/L58）；任一 hook 非零退出后 pre-commit 默认停止，后续 hook 不执行，单靠「末尾加一个 hook」无法捕获前序失败。

【A】A-11 `.pre-commit-config.yaml` L61：`blackbox-tests.files = ^(tests/.*\.py|scripts/(step_enforce|spec_map)\.py|tools/spec_runner/spec_runner\.py)$`；`dc_validator` / `m7_stats` / `repo_stats` / `console_gen` 四脚本不在触发面。

【A】A-12 M7 账本 `## 1` 样本登记表中最近样本 #50 = 2026-12-06；DEEP_REVIEW P2-14 记录的中断为 2026-10-24 → 2026-12-06（43 天、约 25 个批次），且「连续两轮」无定义、无机械触发器。

【A】A-13 `m7_stats` 头部不变式 I-2 明写「确定性（无时间态字段）」（L9-L10）；新增任何 wall-clock 判据须与核心统计隔离，避免破坏 `--write` 与 selftest 的确定性。

【A】A-14 `tests/` 现有 6 个测试文件；`test_batch_binding.py` 已具备临时 git 仓 + 真实 `spec_runner` fixture（`_append_p_row` / `_session` / `_run`），可扩展承载 P0-1 / P1-2 / P1-3 / P1-7 回归。

## 3. 判断（B 类）

- **B-1**: P1-2 的正确修法不是新增侧车清单，而是把 digest 作用域从「四文档命名」扩到「feature 目录下全部 `.md`」——与现有 per-file digest 机制同构，覆盖 `MIGRATION.md` 等产物且不新增声明面。
- **B-2**: P0-1 的「变更集」必须由 `step_enforce` 自行计算（本地 `_local_changed` / CI `git diff base HEAD`），因为 CI 当前只把三条受判路径传给 step_enforce；改 CI 传参面会扩大门禁耦合。
- **B-3**: P2-9 的「注册表」只能是「格式 + 会话内已有名 + head 新鲜度」三层，不能是静态全局白名单（A-7：历史 gate 名为领域自由词）。
- **B-4**: P2-11 无真实拦截记录可登记（A-8），机械强制会迫使伪造记录；正确处置 = 诚实降级声明 + 结构校验（P2）+ 「0/6 空转」P3 提示。
- **B-5**: P2-12 必须逐 hook 包装（A-10），不能靠 `fail_fast: false` + 末尾 hook（末尾 hook 无法读取前序 hook 结果）。

## 4. 建议（C 类）

- **C-1**: `_digest_scope` 改为 feature 目录下全部 `*.md`；`--doc-digest` 帮助文本同步；`session-progress` 的末次 finalize 缺 `metadata.digest_exempt_reason` 且 P≥137 ⇒ exit 1。
- **C-2**: `step_enforce` 新增 `GATE_PATHS` 与档位校验：仅对本次变更 P 行（`changed_pids`）读取事项列中的 `T3` token；与 `GATE_PATHS` 交集非空 ⇒ exit 1。P0-1 只前向生效（历史批次不重判）。
- **C-3**: `spec_runner`：gate 名须匹配 `^[a-z0-9][a-z0-9._-]{0,63}$`；`cmd_gate` 写入 `head`（git HEAD，失败为空串）；`--require-gate` 在存在 head 且不等于当前 HEAD 时判 `EXIT_GATE_MISSING`（stale），无 head 的遗留事件给 stderr 警告并放行。
- **C-4**: `m7_stats` 新增 rules 结构校验：RULE-1~6 恰六条、`拦截记录` 为数组、非空条目须含 `日期/feature/事故摘要`（违规 P2）；6/6 空 ⇒ P3「已诚实降级」提示。`SPEC_PROCESS` L545 同步改为「空记录 ≠ 规则无效；如实登记为准」。
- **C-5**: `.pre-commit-config.yaml` 六道 hook 改为 `python scripts/hook_gate.py --name <hook> -- <原命令>`；wrapper 失败时调用新增 `spec_runner gate-record` 写 fail verdict（session 解析 = `SPECWF_SESSION` > 分支 `pNNN` 最新 session > `hooklog-local`），再透传原退出码。`blackbox-tests.files` 扩为 `scripts/.*\.py`。

## 5. 风险面

| # | 风险 | 触发条件 | 防护 |
|---|---|---|---|
| R1 | 扩域后 digest 文件集过大 | feature 目录历史 md 多 | 仅声明 P 的 feature；CI 只校验最新 session |
| R2 | P0-1 误伤含「T3」字样的 T1 行 | 事项列同时描述两档 | 只读事项列；新行写法约定单一 token；误报即修 |
| R3 | gate 新鲜度破坏既有流程 | 旧 gate 事件有 head 且 HEAD 已变 | 仅新事件带 head；旧事件警告放行 |
| R4 | hook wrapper 掩盖原退出码 | wrapper 异常 | wrapper 只在记录成功后透传；记录失败仅警告，绝不改写原码 |
| R5 | staleness P3 随日期变化 | 时钟漂移 | P3 非阻断；selftest 用固定日期 |
| R6 | session-progress 豁免字段成为新形式 | 一律填「无」 | 字段非空即受理（机械边界），语义审查归 R8 |

## 6. 假设区

- **[H1]**: 历史 gate 事件（无 head）在现有 session 中占比高；若强制 head 会大面积阻断，故采用「有 head 才校验」的过渡语义。
- **[H2]**: `hooklog-local` 不被 `console_gen` / `step_enforce` 当作批次 session（两者分别只扫 `specwf-p*.jsonl` 与 `specwf-pNNN-*`）。
- **[H3]**: 扩域后当前 P-179 feature 目录仅四文档；`framework-deep-review` 目录 md 较多但均稳定，digest 生成成本可接受。

## 7. 边界（诚实）

- 不新增 RULE 编号；不修改 DC1-DC5；不把 P2-11 的 P3 提示升级为阻断。
- P0-1 只是「防未来降档」的保险，历史零越档结论不变。
- P2-12 的 wrapper 只记录 **fail** verdict；pass 不写流，避免事件膨胀。
- ③ 执行态派生与本批无关，仍留后续批。

## 附录 B. B 推断类断言清单（机读登记）

```json
{
  "assertions": [
    {"id": "B1", "claim": "digest 扩到 feature 目录全部 md 可覆盖非四文档产物", "basis": ["A-1", "A-2"]},
    {"id": "B2", "claim": "P0-1 变更集须由 step_enforce 自算而非改 CI 传参", "basis": ["A-3", "A-5"]},
    {"id": "B3", "claim": "gate 名注册表只能是格式+会话内名+head 三层", "basis": ["A-6", "A-7"]},
    {"id": "B4", "claim": "P2-11 应诚实降级而非伪造拦截记录", "basis": ["A-8"]},
    {"id": "B5", "claim": "P2-12 必须逐 hook 包装", "basis": ["A-10"]}
  ]
}
```
