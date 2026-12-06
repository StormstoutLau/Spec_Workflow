# AGENTS.md

> **本文件 = SPEC_PROCESS 的操作摘要桥**（CER C-01，spec/agents-md-bridge/）：让主流 agent 工具（Cursor / Copilot / Codex 等）进入本仓时拿到行为对齐指引。
> **权威源**：[SPEC_PROCESS.md](SPEC_PROCESS.md) —— 本文件保持"指针 + 最小摘要"，不复制规则全文；如有出入以 SPEC_PROCESS 为准。

## 仓库性质

纯文档方法论仓库：Spec 驱动开发规范（单人开发者 + LLM Agent）+ 反幻觉证据账本。核心目标 = **最大限度抑制 LLM 生成内容中的幻觉与形式化审查表演**（任何 agent 框架无法消除幻觉，只能某种程度地抑制）。

## 开发流程

本仓采用文档驱动开发：每个功能产出 `RESEARCH → DESIGN → IMPLEMENTATION → CHECKLIST` 四文档管道，偶数步为 Review 门禁。所有功能开发须遵守 [SPEC_PROCESS.md](SPEC_PROCESS.md) 的 10 步 Spec 流程与 Review 独立性规则（RULE-1~6）。

- **判档门禁生效范围（P-179 / P-180）**：`scripts/step_enforce.py` 的「声明 T3 且触碰门禁路径 ⇒ exit 1」检查（`GATE_PATHS`）**只前向生效**——历史批次不追溯重判；权威声明见 [spec/gate-hardening/DESIGN.md](spec/gate-hardening/DESIGN.md) §4 D4 / §6。

## 校验命令

修改任何文档后、提交前，运行以下校验器（pre-commit 已配置，提交时自动执行）：

- `python scripts/dc_validator.py` —— DC 契约校验 + 机械重数（R7）
- `python scripts/m7_stats.py` —— M7 证据账本 hits 块对账
- `python scripts/repo_stats.py` —— 视图层声明 = 机械重数对账

## 禁止事项

- 不得跳过 pre-commit 检查
- 不得手改 M7 账本的统计声明（由机械脚本重写）
- 破坏性文件操作（覆盖 / 截断 / 批量替换）前必须备份
- 文档中的计数声明必须与机械重数一致（声明 = 重数纪律）
- **同一文件的多个修改必须严格串行**（前一 Edit 结果返回确认后再发下一 Edit；DIS-008，并行 Edit 会以陈旧快照覆盖先发编辑产生静默回滚）；不同文件可并行
- **batch 编辑后必须对全部修改行做全覆盖终验 grep**（不得抽样），再运行三校验器
- **制品状态变更必须同步 front-matter**（`status` / `version` / `depends` 等），且与对外声称（`PROGRESS` 行 / `CODE_WIKI §9` 行 / ADR 索引行）保持一致；**并同批同步下游「视图汇总行」**（`PROGRESS` 优先级表 / 执行序表 / 依赖链条目 / 【三】三域表 的汇总行 + `CODE_WIKI` 索引行）——同族事故 = P-052 三份 CHECKLIST + P-053 ADR-0008 的「front-matter 回写欠账」**+ P-103 的「视图汇总行回写欠账」（P-101 U-9 已实施、P-102 P3 收敛未同步共 **10 处**（`PROGRESS` 9 + `rework CHECKLIST` 1），**无机械门禁可拦**）**（drift-gate §4.4 观察项**激活·方向 B**，Layer-0 弱纪律）
- **正文/表格中不得直接书写「`]` 紧跟 `(`」相邻的字面量**（正则字符类紧邻捕获组、示例链接形态）——必须**改写措辞**规避：`dc_validator` M5 的链接检查**不做 markdown 语义解析**，**代码跨度外**的该形态会被误判为「相对链接不可解析」并 **P2 阻断提交**。**行内代码跨度内**的该形态**已由工具兜底**（P-090 方向 B：M5 增第四排除上下文「行内代码跨度」，CommonMark 反引号游程配对标）。同族 2 例 = 2026-08-22 P-014 起草期 + 2026-10-01 P-060 首跑（登记 = [M7 §4](docs/M7_EVIDENCE_LOG.md) 候选③；**方向 A（本纪律）实施于 P-062 / 方向 B（工具兜底）实施于 P-090**）
- **文档正文的锚点引用优先章节锚 `§N`；`#L<n>` 行号锚仅用于代码 / 配置文件**——`.md` 正文行号随任何编辑失准，`verify-anchor` 对行号锚只查越界、不查语义（P-175 落档与 P-179 收口均被 `#L` 越界打回；P-180）

## 权威源指针

| 主题 | 权威源 |
|------|--------|
| 流程宪法（10 步 + Review 规则） | [SPEC_PROCESS.md](SPEC_PROCESS.md) |
| 规则 → 门禁承载映射（P-184） | [SPEC_PROCESS.md](SPEC_PROCESS.md) §规则登记 |
| 知识库 / 索引 / 版本 | [CODE_WIKI.md](CODE_WIKI.md) |
| 断言分级框架（A/B/C + E1-E5） | [docs/ASSERTION_EVIDENCE_FRAMEWORK.md](docs/ASSERTION_EVIDENCE_FRAMEWORK.md) |
| 证据账本 | [docs/M7_EVIDENCE_LOG.md](docs/M7_EVIDENCE_LOG.md) |
| 决策记录契约 | [docs/DECISION_RECORD_CONTRACT.md](docs/DECISION_RECORD_CONTRACT.md) |
| 待办登记 | [docs/PROGRESS.md](docs/PROGRESS.md) |