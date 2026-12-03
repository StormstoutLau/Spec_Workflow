# 设计文档：补回流——`a003d98` 3 条仓治理惯例去项目化

---

id: backflow-governance-conventions-DESIGN
type: design
version: 1.0
status: verified
date: 2026-12-04
depends: [backflow-governance-conventions-RESEARCH, doc-contract-refactor, SPEC-PROCESS, ADR-0006]
upstream: [Cpp_Hub a003d98]

---

> **Feature**: backflow-governance-conventions（P-173 / T1）
> **任务来源**: 用户指令「开P 173 按照吃狗粮执行 先进行调研」→「好的，执行吧」
> **基于调研**: [RESEARCH.md](./RESEARCH.md)
> **判档**: **T1**（修改 DC1-DC5 契约定义，命中 [SPEC_PROCESS §批次档位](../../SPEC_PROCESS.md#L562) 强制升级条款）

## 1. 设计目标

把 3 条惯例**嵌入既有纪律条款**，不新建第二套规范、不新增门禁、不追溯存量：
1. DC1 补**适用范围**（仅新 feature 文档；存量不追溯）；
2. DC3 补**本地留存 / 仓库外引用**语义（允许 provenance、断链有意、正文给可独立理解结论）；
3. SPEC_PROCESS 补**第三方 fixture 来源标注**（来源 + 可获得性）。

## 2. 设计依据

| 调研发现 | 设计决策 | 引用 |
|---|---|---|
| DC1 有七字段与位置约定，但无适用范围声明 | D1 在 DC1 末尾加范围注 | RESEARCH A-5 / B-1 |
| DC3 四档含档 4，但缺断链/正文结论语义 | D2 在 DC3 表后加子注，不新增档位 | RESEARCH A-6 / B-2 |
| SPEC_PROCESS 有 F4/F5，但无 fixture 来源条款 | D3 在契约取证字段节末尾加 fixture 子节 | RESEARCH A-7 / B-3 |
| 触 DC1/DC3 定义 ⇒ 强制 T1 | D4 版本化 + 四文档 + 8 Review | RESEARCH B-4 / SPEC_PROCESS L562 |

## 3. 设计决策

### D1 DC1 适用范围注（PLAN，v1.9.2）

在 [PLAN.md](../doc-contract/PLAN.md) DC1 的「位置约定」注之后追加一段：

> **适用范围（P-173 补注，v1.9.2）**: 上表「每份文档」指**每份需要进入 DC 契约面的文档**；自本注起，DC1 七字段的**强制面**仅覆盖 `spec/<feature>/` 下的**新** feature 文档。存量 `docs/**`（含 `PROGRESS.md` / `CONSOLE.md` / `M7_EVIDENCE_LOG.md` 等无 front-matter 载体）为历史遗留，**不追溯回填**；`dc_validator` M2 对无 front-matter 文件保持 `skip`（不报违规）。新增文档若需进入 DC 契约面，须自行声明七字段；**本注不改字段、不改词表、不改校验器**。

**边界**：只解释「强制面」，不豁免已有 front-matter 文档的字段完整性（已有 front-matter 仍按七字段校验）。

### D2 DC3 本地留存 / 仓库外引用子注（PLAN，v1.9.2）

在 DC3 四档表之后追加一段：

> **本地留存 / 仓库外引用注（P-173 补注，v1.9.2）**: 受控文档**允许**以本地留存路径（仓库外 / `.gitignore` 排除的研究资产）作为 provenance。此类引用按上表四档标注，**优先档 4**（`[本地工具·仓库外]`）或档 2（`[源项目·<path>]`）；链接文本的档位前缀是 `dc_validator` M5 的**既有豁免面**（`TIER_PREFIXES`），故必须保留前缀。该链接在远端呈现**断链属有意取舍**（本地资产不入库优先于链接完整性），**前提是已按档标注**；引用方须在正文同时给出**可独立理解的关键结论**，不得只写「见某本地路径」。**适用范围仅新文档**，存量未标注引用不追溯。

**边界**：不新增第 5 档；不改 M5 链接检查；不使用 markdown 相对链接指向不存在的仓内路径（会被 M5 判 P2）——本地路径用档位标注或行内代码承载。

### D3 第三方 fixture 来源标注（SPEC_PROCESS，v1.7.3）

在 [SPEC_PROCESS.md](../../SPEC_PROCESS.md)「契约取证字段形态」节末尾（F5 边界之后）追加：

> ### fixture 来源标注（P-173 补注，v1.7.3）
>
> `tests/fixtures/` 引入**外部出版物副本**（论文 / 数据文件 / 标准文本等）时，须在 fixture 目录的 README 或测试文件头注明：① **来源**（出版机构 / 作者 / 标题 / 编号）；② **可获得性**（公开 URL / DOI / 访问条件）；③ 受版权或授权限制**不得入库**者，须显式写明排除原因与本地留存位置。**不得**把「来源不明」的第三方副本放进 fixtures。本注只约束**新引入**的 fixture；存量 fixture 不追溯，不新增门禁。

### D4 版本与视图

| 对象 | 变更 | 理由 |
|---|---|---|
| `spec/doc-contract/PLAN.md` | `1.9.1 → 1.9.2` + 修订历史行 | DC1/DC3 定义补充 |
| `SPEC_PROCESS.md` | `1.7.2 → 1.7.3` + 修订历史行 | 新增 fixture 来源注 |
| `CODE_WIKI.md` | PLAN / SPEC_PROCESS 当前态引用同步 + 本批 banner | 视图一致性 |
| `PROGRESS.md` | P-173 `in-progress → done` + 执行读数 | 批次收口 |

### D5 共同边界

- **3 条为上限**；不借机扩大范围（超范围另立批）。
- **仅新文档 / 新 fixture**；存量未标注引用、存量 fixture **不追溯**。
- **零代码、零新门禁**；`dc_validator` / `repo_stats` / `console_gen` / `step-gate` 判据零改动。
- **修复型回流**：不计正证据、不参与 J-4、不改 W1 读数（ADR-0006 §B8 ③-3）。

## 4. 替代方案（否决）

| 方案 | 描述 | 否决理由 |
|---|---|---|
| A 全部并入 SPEC_PROCESS（T3） | 三条都写成 SPEC_PROCESS 纪律，不碰 PLAN | DC1/DC3 的权威定义在 PLAN；只在 SPEC_PROCESS 写会形成「两处规则」，重演第二真值源问题；且 DC1 范围声明缺失仍在 |
| B 另建新规范文件 | 新建 `REPO_GOVERNANCE.md` 承载三条 | 违反「并入既有纪律条款」的预声明；新增第三套规范面 |
| C 增加校验器强制 | 让 dc_validator 检查 fixture 来源 / 本地路径标注 | 违反「不新增门禁」边界；且 fixture 当前零实例，强制无收益 |

## 5. 条款位置（接口面）

| 条款 | 文件 | 位置 | 形态 |
|---|---|---|---|
| DC1 范围注 | PLAN.md | DC1「位置约定」注之后 | 引用块一段 |
| DC3 子注 | PLAN.md | DC3 四档表之后 | 引用块一段 |
| fixture 来源注 | SPEC_PROCESS.md | 契约取证字段节末尾 | 三级标题 + 一段 |

## 6. 不变式

1. **I-D1**：DC1 七字段与词表**零改动**；已有 front-matter 文档仍按七字段校验。
2. **I-D2**：DC3 **仍为四档**，不新增第 5 档；M5 判据零改动。
3. **I-D3**：SPEC_PROCESS 不新增 RULE 编号、不新增门禁；fixture 注仅为形态要求。
4. **I-D4**：三条条款均只约束**新文档 / 新 fixture**；存量不追溯。

## 7. 风险与缓解

| 风险 | 缓解 |
|---|---|
| DC1 范围注被误读为「存量文档可任意缺字段」 | 明确「已有 front-matter 仍按七字段校验」，只解释强制面 |
| 本地路径用 markdown 相对链接触发 M5 P2 | 明确用档位前缀 / 行内代码；不新增第 5 档 |
| fixture 注零实例，无法验证执行 | 登记为 [H2]；首个 fixture 出现时按本注执行 |
| 版本号改动引发 DC5 引用漂移 | 同批更新 CODE_WIKI 当前态引用；DC5 只查头部声明行，历史表格不追溯 |

## 8. 回退

**R-P173-1（本批整体）**：删 PLAN DC1/DC3 两段注 + 删 SPEC_PROCESS fixture 子节 + PLAN 版本回 1.9.1 / SPEC_PROCESS 回 1.7.2（含修订历史行回退）+ 删本 feature 四文档 + PROGRESS P-173 回 pending + 视图回写 + 删 session。

## 9. ADR-0010 三问

- **Q1 Layer** = **Layer-1**（修改文档契约定义 PLAN DC1/DC3 + 流程宪法 SPEC_PROCESS）。
- **Q2 授权** = 用户指令「开P 173 按照吃狗粮执行」+「好的，执行吧」。
- **Q3 副作用** = 两处定义补充 + 一处流程注；纯文档、可逆；零代码、零门禁。

## 10. 幻觉抑制审查（Step 4 Review）

- [x] 每条设计决策可追溯到 RESEARCH A/B 编号（A-5/A-6/A-7/B-1~B-4）。
- [x] 3 条惯例原文逐字核对（S3 `git show`）。
- [x] 替代方案 ≥2 且有否决理由。
- [x] 职责边界清晰：只补 3 条，不扩到存量清理 / 新门禁 / 新规范。
- [x] 无「字段齐全 = 正确」类归因扭曲。

## 11. 未决项

（无）
