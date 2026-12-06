# 实施文档：P1-6 渐进式 ① 受约束拆行 + ② 归档分片

---

id: progress-compaction-IMPLEMENTATION
type: design
version: 1.0
status: verified
date: 2026-12-06
depends: [progress-compaction-DESIGN, progress-compaction-RESEARCH]
upstream: null

---

> **Feature**: progress-compaction（P-178 / T1）
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **Spec 步骤**: Step 5-6

## 1. 实施概述

三步机械迁移（一次性，迁移脚本不入库）+ 一处工具改动（`repo_stats` T4）：

1. **拆行**：10 条保留行（P-157 + P-169~P-177）的第 6 列外移 `docs/progress-details/P-XXX.md`，主行替换为指针；P-178 为本批新增行，第 6 列内联。
2. **归档**：167 条 done 行按季度迁入 `docs/PROGRESS-ARCHIVE-2026Q3.md`（60 行）/ `-2026Q4.md`（107 行）；CODE_WIKI banner（v1.084~v1.250，142 条）与 11 条正文超长行外移。
3. **计数适配**：`repo_stats` T4 合并扫描主文件 + `PROGRESS-ARCHIVE-*.md`，`progress_tasks` 保持 178。

## 2. 文件清单

| 类型 | 路径 | 说明 |
|---|---|---|
| 新增 | `docs/progress-details/P-157.md` / `P-169.md`~`P-177.md` | 10 个 per-P 附录（验收标准原文） |
| 新增 | `docs/PROGRESS-ARCHIVE-2026Q3.md` / `-2026Q4.md` | 167 行 done 原文分片（60 + 107） |
| 新增 | `docs/wiki-history/CODE_WIKI-banners-v1.084-v1.250.md` | 142 条历史 banner（逐字） |
| 新增 | `docs/wiki-history/CODE_WIKI-index-details.md` | §9 索引 8 条 + §2.1 树 3 条长文本 |
| 修改 | `docs/PROGRESS.md` | 主表仅保留 11 行 + 指针；表头与后续章节不变 |
| 修改 | `CODE_WIKI.md` | 保留 v1.252/v1.251 banner + 长行摘要 + 历史指针 |
| 修改 | `scripts/repo_stats.py` | T4 合并扫描分片（唯一代码改动） |
| 修改 | `SPEC_PROCESS.md` | 状态载体表/实施约束标注「已由 P-178 实现」 |
| 修改 | `spec/framework-deep-review/DEEP_REVIEW_20261206.md` | P1-6 改进栏标 ①② 已实施 |
| 修改 | `docs/M7_EVIDENCE_LOG.md` | 样本 #50 + hits 重生成 |
| 修改 | `docs/PROGRESS.md` / `CODE_WIKI.md` | P-178 登记行 + 版本 banner |

## 3. 迁移脚本（一次性，不入库）

- 位置：工作树临时文件，完成后删除；**不提交**、不改任何既有脚本语义。
- 步骤：
  1. 解析主表行（`^\|\s*P-\d{3}\s*\|`），保留集合 = `{P-157} ∪ [P-169, P-177]`（外加新增 P-178）；
  2. 对保留行：`cells = line.split("|")`，`cells[6]` 写入 `docs/progress-details/<pid>.md`，`cells[6] = " 详见 [<pid> 详情](progress-details/<pid>.md) "`，`"|".join(cells)`；
  3. 对归档行：按首个日期季度分组，写分片（标题 + 只读声明 + 6 列表头 + 行原文）；
  4. 重建 `docs/PROGRESS.md`：L1-L13 原样 + 保留行（行间空行分隔）+ 原 L234 之后内容；
  5. CODE_WIKI：L4-L146 → banner 分片；按前缀匹配 11 条长行 → 详情分片 + 摘要；
  6. 断言：保留行 ≤ 500 字符、列数 = 6、依据列含原 `spec/` 链接（若有）。

## 4. 关键命令与实测（E1）

```
# 体量（阈值：> 250 KB 或单行 > 8,000 字符）
python -c "import io,os;p='docs/PROGRESS.md';t=io.open(p,encoding='utf-8').read();print(os.path.getsize(p),len(t),max(map(len,t.splitlines())))"
python -c "import io,os;p='CODE_WIKI.md';t=io.open(p,encoding='utf-8').read();print(os.path.getsize(p),len(t),max(map(len,t.splitlines())))"

# 计数与门禁
python scripts/repo_stats.py
python scripts/dc_validator.py --check-all
python scripts/m7_stats.py
python scripts/console_gen.py --check
python tools/spec_runner/spec_runner.py step-gate --session specwf-p178-20261206 --expect research design implement verify finalize
python tools/spec_runner/spec_runner.py verify-anchor --session specwf-p178-20261206
python scripts/step_enforce.py
```

## 5. 验证矩阵

| # | 验证项 | 判据 | 预期 |
|---|---|---|---|
| V1 | PROGRESS 体量 | 字节 < 250 KB 且最长行 < 8,000 | 见 §4 实测 |
| V2 | CODE_WIKI 体量 | 同上 | 见 §4 实测 |
| V3 | 计数不变 | `progress_tasks` = 178，PT-I 端点 178 | repo_stats 0 违规 |
| V4 | 列契约 | 保留行列数 6 / 列序不变 / 依据列含链接 | 迁移脚本断言 + console 视图 |
| V5 | 映射兜底 | 损失仅 `plan` / `templates` | `spec_map` 模拟复算 |
| V6 | 门禁链 | dc / repo / m7 / console / step-gate / verify-anchor / step_enforce 全 0 | 见 §4 |
| V7 | 分片只读 | 分片含只读声明、无 front-matter | 目检 + dc skip |
| V8 | 回退可用 | R-P178-1 步骤可执行 | 文档核对 |

## 6. 回退 R-P178-1

1. 把两份分片中的 P 行按原顺序并回 `docs/PROGRESS.md`；
2. 把 10 个附录内容写回对应行第 6 列，删除附录文件；
3. 删除 `docs/wiki-history/` 两份分片；把 banner 与长行原文并回 `CODE_WIKI.md`；
4. `repo_stats` T4 恢复只读主文件；
5. 还原 `SPEC_PROCESS.md` / `DEEP_REVIEW` 标注；删除 P-178 行、CODE_WIKI banner、session、M7 样本 #50；
6. 重新生成 CONSOLE，复跑门禁链。

## 7. 边界

- 迁移脚本不入库（一次性），避免为一次性操作新增工具面；
- 分片与附录无 front-matter（I-6），不受 DC1/DC2 约束；
- 归档不追溯历史 P 行内容与历史档位判定。
