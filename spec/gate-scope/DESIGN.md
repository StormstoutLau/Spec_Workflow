# 设计文档：批3 门禁范围收窄与体积阈值机械化（3 项）

---

id: gate-scope-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-06
depends: [gate-scope-RESEARCH, SPEC-PROCESS]
upstream: null

---

> **Feature**: gate-scope（P-182 / 批3 · T1）
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **判档**: **T1**——改动路径含 `scripts/repo_stats.py` / `scripts/step_enforce.py`（Layer-1 路径集）⇒ 按判档规则第 1 条即 T1；另同步 `SPEC_PROCESS.md` 说明性文本（该文件本身不在 Layer-1 路径集，见 P2-17 选项 A）。新增门禁判据（命中强制升级条款第 3 条）。

## 1. 设计目标

把三项落为**可机械执行、可回归、可回退**的最小改动：① 体积阈值从「纪律」变门禁；② P2-17 按选项 A 收窄；③ P1-4 只补实证。不新增 RULE 编号、不改 DC1-DC5、不弱化既有门禁。

## 2. 逐条设计

### D1 体积 / 最长行阈值机械化（`repo_stats`）

- `CODE_WIKI §10 stats` 块新增 `size_policy`：`max_bytes`（256000）、`max_line_chars`（8000）、`carriers`（`docs/PROGRESS.md` / `CODE_WIKI.md` / `SPEC_PROCESS.md`）、`baseline`（当前 `[]`）。
- `repo_stats.parse_stats_block` 校验形态：正整数阈值、非空字符串载体数组、数组型 `baseline`；违规 = **P1**（`rs-stats`）。
- `reconcile` 增加第四路 `_check_sizes`：
  - `os.path.getsize` > `max_bytes` ⇒ **P2**（`rs-size`），消息含实测 / 阈值 / 超量；
  - 最长行 `len(line)` > `max_line_chars` ⇒ **P2**；
  - 载体在 `baseline` 内 ⇒ 同条件降级 **P3**（不阻断）；
  - 载体缺失 ⇒ **P1**。
- **冷存储豁免**：归档分片 / 拆行详情 / `wiki-history` 不在 `carriers` 枚举内，天然不检查（不引入 glob 解析）。
- 阈值调整只改 stats 块 + SPEC_PROCESS 同段文字（同批），不在代码内硬编码。

### D2 P2-17 选项 A（收窄 `GATE_PATHS`）

- `step_enforce.GATE_PATHS` 移除 `"SPEC_PROCESS.md"`，保留 `scripts/**` / `spec/doc-contract/PLAN.md` / `.pre-commit-config.yaml` / `.github/workflows/**`。
- `SPEC_PROCESS.md` 判档规则第 1 条补一句：`SPEC_PROCESS.md` 不在 Layer-1 路径集内，散文订正 = Layer-0 / T3；触 RULE-1~6 或 DC4 `rules` 块仍由强制升级条款判 T1。
- **只前向生效**：`_verify_tier` 只检查本次声明的 P 行；历史批次不重判。

### D3 P1-4 只补实证、不实施锁

- 不改 `tools/spec_runner/**`。
- 实证读数写入 [DEEP_REVIEW §5](../framework-deep-review/DEEP_REVIEW_20261206.md)：232 文件 / 1,138 行 / 0 重复 seq / 0 坏 JSON；`spec_runner` 无锁实现。
- 结论 = 零实例不实施（DEEP_REVIEW §7.2）；真实并发 / 长时任务出现时再立 T1 批。

## 3. 退出码与严重度

| 场景 | 退出码 / 级别 |
|---|---|
| 活跃载体体积 / 最长行超阈 | repo_stats **P2**（exit 1） |
| 基线载体超阈 | repo_stats **P3**（exit 0，提示） |
| `size_policy` 形态违规 / 载体缺失 | repo_stats **P1**（exit 1） |
| T3 声明触碰收窄后的 `GATE_PATHS` | step_enforce exit 1（不变） |
| 只改 `SPEC_PROCESS.md` 散文的 T3 批 | step_enforce **不再拦截**（选项 A 预期行为） |

## 4. 测试设计

| # | 用例 | 承载 |
|---|---|---|
| V1 | 体积超阈 → P2 / exit 1 | `repo_stats.py --selftest` F25 |
| V2 | 最长行超阈 → P2 / exit 1 | F26 |
| V3 | 基线豁免 → P3 / exit 0 | F27 |
| V4 | `size_policy` 缺失 / 形态违规 → P1 | `repo_stats.py --selftest` F28 |
| V5 | `GATE_PATHS` 不含 `SPEC_PROCESS.md`（静态断言） | `grep` / 本 CHECKLIST §1 |
| V6 | 全门禁链 0 + 双跑幂等 | 提交前 |

## 5. 不变式

- **I-1 只读**：`repo_stats` 仍无写通道（`--selftest` 只在 tempdir 构造）。
- **I-2 确定性**：体积 / 行长读数与 cwd 无关（`ROOT` 锚定）。
- **I-3 零新规则编号**：只新增判据，不改 RULE-1~6 / DC1-DC5。
- **I-4 单一真值源**：阈值与载体清单只在 stats 块；代码零常量。
- **I-5 不弱化**：`_verify_tier` / digest / 三校验器既有判据全部保留。
- **I-6 只前向**：P2-17 不追溯历史批次。

## 6. 回退

**R-P182-1**：① `git revert` 本批提交；② 回退后 `repo_stats --selftest` 应为 **27/27**；③ `step_enforce.GATE_PATHS` 恢复五项（含 `SPEC_PROCESS.md`）；④ SPEC_PROCESS 版本回 1.7.6，判档规则第 1 条新增句与两处「已机械化」措辞回退；⑤ DEEP_REVIEW 回 1.6、P2-17 回「待裁决」、P1-4 回欠账状态、§5.1 移除批3 行；⑥ PROGRESS P-182 行、CODE_WIKI v1.256 banner / 树 / §9 / stats、CONSOLE、M7 #52、README / README.en / evidence.svg 样本回写随提交回退；⑦ `spec/gate-scope/` 目录与 `specwf-p182-20261206.jsonl` 随提交删除。

## 7. 边界（诚实）

- 阈值仍为经验常量，本批不校准。
- `rs-size` 只看 `carriers` 枚举面；新增载体须同批登记。
- 基线白名单是人工声明，滥用可静默豁免，靠 P3 提示 + Review 兜底。
- 选项 A 后，SPEC_PROCESS 散文改动不再有路径门禁，强制升级仍靠条款 + 人审。
