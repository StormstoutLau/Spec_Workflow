# 设计文档：P1-6 渐进式 ① 受约束拆行 + ② 归档分片

---

id: progress-compaction-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-06
depends: [progress-compaction-RESEARCH, SPEC-PROCESS, ADR-0007]
upstream: null

---

> **Feature**: progress-compaction（P-178 / T1）
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **判档**: **T1**——改动路径含 `scripts/repo_stats.py`（Layer-1 路径集）⇒ 默认 T1（[SPEC_PROCESS §批次档位](../../SPEC_PROCESS.md#L561)）；未触 RULE-1~6 / DC1-DC5 / 真值源写入；新增分片属数据载体迁移，非破坏性契约变更。

## 1. 设计目标

在**不改 `console_gen` / `spec_map` / `step_enforce` 代码**的前提下，把两载体压到 SPEC_PROCESS v1.7.5 阈值内：

1. **① 受约束拆行**：主表保留行的第 6 列长文本外移至 `docs/progress-details/P-XXX.md`，主行压到 ≤ 500 字符。
2. **② 归档分片**：主表只保留最近 10 批 + pending；其余 done 行逐字迁入季度分片；CODE_WIKI 旧 banner 与超长正文行迁入 `docs/wiki-history/`。
3. `repo_stats` T4 改为合并扫描主文件 + 分片，使 `progress_tasks` 保持 178（声明 = 重数不变）。

## 2. 文件布局

| 路径 | 角色 | 是否入库 | front-matter |
|---|---|---|---|
| `docs/PROGRESS.md` | 主表（活跃 + 最近 10 批） | 是 | 无（现状） |
| `docs/PROGRESS-ARCHIVE-2026Q3.md` | 冷分片（行内首个日期落入 2026Q3 的 done 行，60 行） | 是 | **无**（dc skip，见 I-6） |
| `docs/PROGRESS-ARCHIVE-2026Q4.md` | 冷分片（行内首个日期落入 2026Q4 的 done 行，107 行） | 是 | **无** |
| `docs/progress-details/P-XXX.md` | per-P 验收标准附录（10 条保留行：P-157 + P-169~P-177） | 是 | **无** |
| `docs/wiki-history/CODE_WIKI-banners-v1.084-v1.250.md` | 历史 banner 冷分片（142 条） | 是 | **无** |
| `docs/wiki-history/CODE_WIKI-index-details.md` | §9 索引 / §2.1 树长文本冷分片 | 是 | **无** |

## 3. ① 受约束拆行设计

- **适用范围**：主表保留的 11 行（P-157 + P-169~P-178）；其中 P-178 为本批新增行、第 6 列内联（283 字符），实际外移 10 行。
- **操作**：取第 6 列（验收标准）全文写入附录；主行第 6 列替换为 `详见 [P-XXX 详情](progress-details/P-XXX.md)`。
- **硬约束（预先注册，违反即静默错误）**：
  - **I-1 列数恒 6**：`console_gen.parse_progress` 以 `len(cells) < 6` 才跳过，增列不报错会静默错位。
  - **I-2 列序不变 + 依据列链接留存**：`spec_map.parse_progress_rows` 从整行抓 `spec/<feature>/`；依据列不得搬移。
  - **I-3 主行长度 ≤ 500 字符**（含指针），满足「单行不失控」的可读性目标。
- **不做**：不改表头、不改状态词表、不新增列、不新增行内 HTML。

## 4. ② 归档分片设计

### 4.1 PROGRESS 分片

- **准入**：仅 `done` 态；`pending / in-progress / blocked` 一律留主文件（本批唯一 pending = P-157）。
- **窗口**：主文件保留 = 非 done 行（P-157）+ 最近 9 个已归档批次（P-169~P-177）+ 本批 P-178。
- **分片键**：行内首个 `YYYY-MM-DD` 的季度（非 P 号区间）；无日期行继承前一行季度（本批 5 行：4 行入 Q3，第 5 行为保留行 P-157）。
- **分片形态**：标题 + 只读声明 + 标准 6 列表头 + 行原文逐字（不改写内容）。
- **冷存储豁免（D-4）**：分片不适用 250 KB / 8,000 字符阈值——读取形态 = `repo_stats` 机械扫描 + 按 P 号定点检索，不整文件读入。

### 4.2 CODE_WIKI 分片

- **banner**：保留最近 2 条（本批新增 v1.252 + v1.251）；v1.084~v1.250（142 条，L4-L146）逐字迁入 `CODE_WIKI-banners-v1.084-v1.250.md`；原位置保留一行指针。
- **正文超长行**：11 条 > 3,000 字符的行（§9 索引 8 条 + §2.1 树 3 条）外移详情文件；主文件保留「链接 + 首个 P + 一句话摘要 + 详情指针」。
- **不改**：stats 机读块、§9 行集合（rs-list）、树中的 spec 目录名（rs-list）、模板/资产路径。
- **PT-I 端点保留**：PROGRESS 相关树行与 §9 行摘要必须保留 `P-001~P-178`。

### 4.3 只读与可逆

- 分片头部声明「只读；订正走追加注」；后续批不回写分片内容。
- 回退 **R-P178-1**：把分片行并回主表 + 删除分片与附录 + `repo_stats` T4 恢复单文件 + 视图回写 + 删 P-178 行 + 删 session。

## 5. 工具适配

| 工具 | 改动 | 理由 |
|---|---|---|
| `scripts/repo_stats.py` | **T4 合并扫描** `docs/PROGRESS.md` + `docs/PROGRESS-ARCHIVE-*.md` | 保持 `progress_tasks = 178`；否则 P1 失配 |
| `scripts/console_gen.py` | 零改动 | 只读 PROGRESS 主表；窗口式展示活跃态可接受（H1） |
| `scripts/spec_map.py` | 零改动 | §9 优先 + PROGRESS 兜底；损失仅幻影 `plan` / 非 feature `templates`（H2） |
| `scripts/step_enforce.py` | 零改动 | 新 P-178 行进 batch 模式；分片不在受判路径 |
| `scripts/m7_stats.py` | 零改动 | M7 样本 #50 走既有分桶/hits 流程 |

## 6. 不变式

- **I-1** 保留行列数恒 6、列序 `ID | 事项 | 依据 | 状态 | 优先级 | 验收标准` 不变。
- **I-2** 依据列 `spec/<feature>/` 链接留在行内。
- **I-3** 保留行 ≤ 500 字符；附录承载原文。
- **I-4** PROGRESS 相关树行 / §9 行保留 `P-001~P-178`。
- **I-5** 分片只读、可回并；归档只迁 done。
- **I-6** 分片与附录**无 front-matter**（dc_validator 对无 front-matter 文件 skip；有 front-matter 则受 DC1/DC2 词表约束——不引入）。
- **I-7** 门禁读数不变：`progress_tasks = 178`、SOLVED 计数与 PT-I 端点一致。

## 7. 替代方案与拒绝理由

| 方案 | 拒绝理由 |
|---|---|
| 侧车结构化源（YAML/SQLite）+ 生成视图 | 触 `console_gen` + 全量 P 行格式迁移，风险集中；DEEP_REVIEW 已将其降为 ③ 候选 |
| 只归档不拆行 | 主表保留行仍含 33,817 字符级长行，单行阈值失守 |
| 只拆行不归档 | PROGRESS 仍有 178 行、约 200 KB+，距阈值余量过小；且无法解决历史体量 |
| 按 P 号全量拆附录（含归档行） | 新增 178 个附录文件，文件数膨胀；归档行原文进分片已足够 |
| 分片加 front-matter 并受 DC 契约 | 无对应 type/status 词表，强行扩词表触 DC2 定义 ⇒ 额外 T1 面；无 front-matter 已被 dc skip |

## 8. 边界（诚实）

- **无机械触发**：本批是「一次性压缩 + 机制成文」，不是自动归档器；后续批次仍按 v1.7.5 纪律人工/批前判定。
- **不追溯**：不改写历史 P 行内容、不重判历史批档位、不改 P-176 ⑧/⑨ 的「判档待裁决」记录。
- **冷存储例外**：分片 > 250 KB 是设计选择（D-4），依赖「不整文件读入」的使用方式；若未来需要整文件加载分片，须重新评估。
- **映射损失**：`plan` / `templates` 两项为幻影/非 feature，不做 §9 补登；若未来 §9 映射规则变化，需重核。
