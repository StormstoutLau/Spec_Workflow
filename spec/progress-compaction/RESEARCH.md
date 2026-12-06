# 调研文档：P1-6 渐进式 ① 受约束拆行 + ② 归档分片（状态载体压缩）

---

id: progress-compaction-RESEARCH
type: design
version: 1.0
status: verified
date: 2026-12-06
depends: [SPEC-PROCESS, framework-deep-review-DEEP-REVIEW-20261206, ADR-0007]
upstream: null

---

> **Feature**: progress-compaction（P-178 / 批2 · T1）
> **任务来源**: 用户指令「立批 2（T1）：执行 P1-6 渐进式拆行与归档分片」+ [DEEP_REVIEW §2 P1-6](../../spec/framework-deep-review/DEEP_REVIEW_20261206.md) + [§5.1 裁定](../../spec/framework-deep-review/DEEP_REVIEW_20261206.md) 「P1-6 = 渐进式 ①②」+ [SPEC_PROCESS v1.7.5 状态载体体积与归档触发](../../SPEC_PROCESS.md)
> **范围边界**: 只做 ① 受约束拆行与 ② 归档分片；**不做 ③ 执行态派生**（留后续批）；不改 RULE-1~6 / DC1-DC5 / 弱化任何既有门禁；归档分片为冷存储只读。

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 8 | 仓内文件 / 代码行 / 机械读数直读（E1） |
| B 推断类 | 4 | 由 A 类推出的判定（§7） |
| C 类（决策） | 2 | 本批建议（C-1 / C-2） |
| 假设区 | 3 | 未实测项（§6 H1~H3） |

## 1. 目标

把两大状态载体从「整文件读入方可定位」的体量压到单窗口可承载范围，同时**不破坏任何既有机械消费面**：

- `docs/PROGRESS.md`：720,730 B / 177 行（P 行字节占 662,258 B = 91.9%）；
- `CODE_WIKI.md`：770,664 B / 1,039 行（banner 起首行 440,990 B + 正文 329,674 B）。

目标读数（按 SPEC_PROCESS v1.7.5「单文件 > 250 KB 或单行 > 8,000 字符」）：两载体均降至阈值内；归档分片为冷存储，不适用该阈值（见 D-4）。

## 2. 方法

### 2.1 来源清单（F1 日期 / F2 版本）

| # | 来源 | 版本 / 标识 | 读取方式 | 日期 | 等级 |
|---|---|---|---|---|---|
| S1 | `docs/PROGRESS.md` | 486→489 行，P-001~P-177 | 逐行解析 + 字节重数 | 2026-12-06 | E1 |
| S2 | `CODE_WIKI.md` | v1.251，1,039 行 | 逐行重数 + banner 区段定位（L3-L148） | 2026-12-06 | E1 |
| S3 | `scripts/repo_stats.py` | L52 `RE_P_TASK` / L387-L394 T4 | 直读 | 2026-12-06 | E1 |
| S4 | `scripts/console_gen.py` | L59 `P_ROW_RE` / L164-L174 `parse_progress` | 直读 | 2026-12-06 | E1 |
| S5 | `scripts/spec_map.py` | L8-L11 语义优先级 / L104-L122 `parse_progress_rows` | 直读 | 2026-12-06 | E1 |
| S6 | `scripts/step_enforce.py` | L511-L534 三态读 / L269-L281 `_check_sessions` | 直读 | 2026-12-06 | E1 |
| S7 | `SPEC_PROCESS.md` | v1.7.5 L528 / L556 / L561 / L620-L662 | 直读 | 2026-12-06 | E1 |
| S8 | `DEEP_REVIEW_20261206.md` | v1.4 §2 P1-6 / §5.1 / §5.2 | 直读 | 2026-12-06 | E1 |
| S9 | `EXTERNAL_BENCHMARK_20261206.md` | v1.0 §5 B-1（阶段产物分文件） | 直读 | 2026-12-06 | E2（一手转载） |
| S10 | `scripts/m7_stats.py` | §2 分桶表 / §5 hits / `--write` | 直读 | 2026-12-06 | E1 |

### 2.2 机械实测（E1）

| 断言 | 指标 | 读数 | 命令 / 依据 |
|---|---|---|---|
| 【A】A-1 | PROGRESS 总字节 / 行数 / P 行 | 720,730 B / 489 行 / 177 行 | `IO.File` + `^\|\s*P-\d{3}\s*\|` |
| 【A】A-2 | P 行字节合计 / 最长行 | 662,258 B（91.9%）/ 33,817 字符 | 同上 |
| 【A】A-3 | PROGRESS 按首日期分季 | 2026Q3 56 行 / 251,683 B；2026Q4 116 行 / 406,819 B；无日期 5 行 / 3,756 B | 正则取首个 `YYYY-MM-DD` |
| 【A】A-4 | 迁移前 CODE_WIKI 总字节 / 行数 / banner 区 / 正文超长行 / 映射损失 | 770,664 B / 1,039 行；banner L3-L148 起首行合计 440,990 B（143 条，含现行 v1.251）；11 行 > 3,000 字符（93,403 字符）；`plan`（幻影）/ `templates`（非 feature） | `os.path.getsize` + 逐行 `len` + `spec_map.build_pid_map` 模拟截断 |

## 3. 既有消费面（四项实施硬约束的实证）

【A】A-5 **`repo_stats` T4 只扫主文件**：L388-L394 仅 `_read(PROGRESS_PATH)` ⇒ 归档会减少 `progress_tasks` 机械重数（`declared` 失配）。**必须同批改为合并扫描 `docs/PROGRESS-ARCHIVE-*.md`**。
【A】A-6 **`console_gen` / `spec_map` 同源只读 PROGRESS**：`parse_progress` 只取 `cells[4]/[5]` 且仅 `len(cells) < 6` 跳过 ⇒ 列数恒 6、列序不变是被拆行的**硬约束**；`spec_map` 从整行抓 `spec/<feature>/` ⇒ **依据列链接必须留在行内**（A-33）。
【A】A-7 **`step_enforce` 三态读**：CI 逐提交 checkout 自身版本；本地 mode 读 HEAD/INDEX/WORKTREE ⇒ 归档不改其语义；但**归档批若删行，`changed_pids` 不检测删除**，故本批靠新增 P-178 行进入 `batch` 模式。
【A】A-8 **`CODE_WIKI` 消费面**：`repo_stats` rs-list 只核 §9 链接集 / 版本 token / 树 spec 目录集；PT-I 在全文件扫描 `P-(\d{3})~P-(\d{3})` ⇒ 拆行摘要必须保留 `P-001~P-178` 端点。

## 4. 外部锚点（S2，不新增外部事实）

- GitHub Spec Kit / Kiro 的阶段产物**分文件存放**（每次 `/speckit.specify` 生成独立 `spec.md`、`plan.md`、`tasks.md`）——与本批「长文本外移、主索引保留指针」同构（[EXTERNAL_BENCHMARK §5 B-1](../../spec/framework-deep-review/EXTERNAL_BENCHMARK_20261206.md)）。
- Aider 的 **per-edit 验证 + git 自动提交**表明「主文件小、证据外置」是可持续默认；反之本仓当前 720 KB 主表已越过单窗口。
- 本批**不引入**外部工具或依赖；外部锚点只用于确认方向，不作为判据（S2）。

## 5. 风险面（拆行/归档的静默失败模式）

| # | 风险 | 触发条件 | 防护 |
|---|---|---|---|
| R1 | `console_gen` 静默错位 | 增列 / 换列序 | 列数恒 6、列序不变（I-1） |
| R2 | `spec_map` 映射丢失 | 依据列 `spec/` 链接被移走 | 依据列原样保留（I-2） |
| R3 | `repo_stats` 计数骤降 | 归档后未合并扫描 | 同批改 T4（I-3） |
| R4 | 归档分片被二次回写 | 后续批改历史 | 分片只读 + 订正注（I-5） |
| R5 | 视图/索引版本失配 | CODE_WIKI 版本 token 未同步 | rs-list 门禁 + 手工核 |
| R6 | 拆行摘要丢失 PT-I 端点 | 摘要未保留 `P-001~P-178` | 摘要模板固定含端点（I-4） |

## 6. 假设区

- **[H1]**: 归档后 `console_gen` 仅展示活跃态是**可接受**的产品行为（P-176 ⑧ O9 已验证窗口式渲染；本批沿用）。
- **[H2]**: `spec/templates/` 非 feature，丢失其 PROGRESS 兜底映射无实际影响（§2.2 实测仅此一项 + 幻影 `plan`）。
- **[H3]**: 归档分片作为冷存储不适用 250 KB 阈值——其读取形态为机械扫描（`repo_stats`）与按 P 号定点检索，不作整文件读入（D-4）。

## 7. 结论（B 类推断）

- **B-1**: 拆行 + 归档可在**不改 `console_gen` / `spec_map` 代码**的前提下完成（只改 `repo_stats` T4），因两者对列数/列序/依据列有硬约束，而拆行只动第 6 列。
- **B-2**: PROGRESS 归档按季度分片（2026Q3 / 2026Q4）足以覆盖 167 行，且分片总量 658 KB 仍属冷存储可接受。
- **B-3**: CODE_WIKI 必须同时处理 banner 与正文长行——只归档 banner 后正文仍 330 KB > 250 KB（§2.2）。
- **B-4**: 归档不追溯已判批次；现存「判档待裁决」记录（P-176 ⑧/⑨）不改写（与 v1.7.5 不追溯口径一致）。

## 8. 建议（C 类）

- **C-1**: 保留行 = P-157（`pending`）+ P-169~P-178（10 批 + 本批，共 11 行）；其余 167 行按季度迁入 `docs/PROGRESS-ARCHIVE-2026Q3.md` / `-2026Q4.md`。
- **C-2**: CODE_WIKI 保留最近 2 条 banner（v1.252 / v1.251）；v1.084~v1.250（142 条）迁 `docs/wiki-history/CODE_WIKI-banners-v1.084-v1.250.md`；正文 11 条 > 3,000 字符的行外移 `docs/wiki-history/CODE_WIKI-index-details.md`，主文件保留摘要。

## 附录 B. B 推断类断言清单（机读登记）

```json
{
  "assertions": [
    {"id": "B1", "claim": "拆行 + 归档只改 repo_stats T4，console_gen / spec_map 零代码改动", "basis": ["A-6"]},
    {"id": "B2", "claim": "按季度分片覆盖 167 行且分片总量属冷存储可接受", "basis": ["A-3"]},
    {"id": "B3", "claim": "CODE_WIKI 必须同时处理 banner 与正文长行", "basis": ["A-4"]},
    {"id": "B4", "claim": "归档不追溯已判批次，与 v1.7.5 不追溯口径一致", "basis": ["A-1", "A-4"]}
  ]
}
```
