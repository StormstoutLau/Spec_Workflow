---
id: doc-contract-refactor
type: design
version: 2.1
status: verified
date: 2026-12-08
depends: [SPEC-PROCESS, ADR-0004, ADR-0005, ADR-0006, ADR-0007, DIS-007, FWK-ASSERTION]
upstream: null
---

# 文档规范改造执行方案（v1.2 定稿）

> **性质**: 本文档规范改造的设计+执行方案。type 词表中 `design` ~~为待定第六类（G2 词表缺口，ADR-0007 定稿时裁决）~~ 已裁决入词表（[ADR-0007](../../adr/ADR-0007-unified-document-contract.md) D4；状态词表二档——一般设计文档 `draft/in-review/verified`，CHECKLIST 实例 `pending/accepting/accepted`，v1.6 §1 DC2 消歧）。
> **审计状态**: 同基座自查 10 项发现（2P1+5P2+3P3，`自查·单视角`）→ 异构复审（DeepSeek V4 Pro，双盲）12 项发现（7P2+5P3，`[已复核·异构]`）→ 本版含全部 P1/P2 修正。
> **执行裁决**: P1=0 / P2=0（已全部融入本版）/ P3=5（见 §8，不阻断）。

---

## 0. 修订历史

| 版本 | 日期 | 变更 | 依据 |
|------|------|------|------|
| v1.0 | 2026-08-16 | 初版方案（27 处修改点） | 本会话 |
| v1.1 | 2026-08-16 | P1×2 修正：DIS-001~006 改"拆分迁移"登记（探针实证）；P0 改名撤销、消歧入 ADR-0007 | 同基座自查 |
| v1.2 | 2026-08-16 | P2×7 修正融入（见 §7 修正记录）；E1 复核修正复审漏计 1 处（DIS-007 L68） | 异构复审 + E1 亲验 |
| v1.3 | 2026-08-16 | 双份并存差异实证（v1.0 vs v1.1 成对漂移）→ 新增 [ADR-0006](../../adr/ADR-0006-assertion-framework-dual-copy-authority.md)（proposed，方案 B 待确认）；doc-contract 让位为 ADR-0007；P3-9 闭环入 ADR-0006，P3-10 部分缓解 | fc+Read 双侧取证 |
| v1.4 | 2026-08-16 | G1 增文件命名规则 `<FEATURE>_<DOCTYPE>.md`；两份调研文档按此重命名（RESEARCH.md → CPP_HUB_GAP_ANALYSIS_RESEARCH.md / ADR0006_POINTER_RESEARCH.md），id 同步 | 用户指令 + 模板 T1/Cpp_Hub 先例 |
| v1.5 | 2026-08-18 | ① G1-G4 全文改名 DC1-DC4（[ADR-0007](../../adr/ADR-0007-unified-document-contract.md) D2，防 Cpp_Hub 基准门禁 G1-G4 跨仓撞车）；② §6 M7 数据降为指针（D1：账本 `docs/M7_EVIDENCE_LOG.md` 为唯一活载体，两轮样本已迁入）；③ §3 配套新增四份实体全部落盘，条目状态改判；④ §8 P3-1/P3-2 按 ADR-0007 D4/D5 裁决闭环 | ADR-0007 accepted（2026-08-17） |
| v1.6 | 2026-08-18 | §1 DC2 状态词表消歧（P-007 复验 P2-1 触发）：① 增 `design` 两行（一般设计文档 `draft/in-review/verified`；CHECKLIST 实例 `pending/accepting/accepted`，判别规则 = id 后缀 `-CHECKLIST`）；② 原"template 实例"行改判 `template` type 行（当前全仓零使用，词表保留）；③ DC2 表 v1.5 前一直缺 design 行（词表仅载于头部注 + ADR-0007 D4）一并修复；E1 全仓实证 14 份 design 文档零违规，纯澄清无迁移 | [DESIGN §6.3](../precommit-dc-validator/DESIGN.md) P2-1 + [ADR-0007 D4](../../adr/ADR-0007-unified-document-contract.md) 澄清追记 |
| v1.7 | 2026-09-29 | §1 DC2 判别规则扩宽：id **后缀** `-CHECKLIST` → id **含 `CHECKLIST` 段**（覆盖 `-CHECKLIST-<变体>`，如 `step-gate-CHECKLIST-FUNC`）；修复两份 `-CHECKLIST-FUNC` 被误判「一般设计文档」致其 `accepting` 状态**机械不可表达**；机械承载 `dc_validator` M2 + selftest F19-F21；E1 全仓仅 2 份受影响，零迁移 | P-052（用户裁决「扩宽 DC2 判别规则」）+ drift-gate 观察项 |
| v1.8 | 2026-09-29 | §1 新增 **DC2.1 任务状态词表（+「来源」列）**——把**任务粒度状态**词表从 `PROGRESS` L3 载体声明上提到契约面（与 DC2 **type 主轴轴正交**的独立子块）；重申词表四取值**零改动**（`pending / in-progress / blocked / done`），仅**新增「来源」列**（执行态可派生 → 「机器派生」；决策态不可派生 → 「人工」）；§1 增设轴正交消歧注；`docs/PROGRESS.md` L3 声明**改指向 DC2.1**（单一权威）。**零代码、零词表取值变更**（DC1 零改动） | [P-042 v1.8 状态归属契约 Layer-0](../project-console/DESIGN.md) D16（C-20）+ [RESEARCH §7.13](../project-console/RESEARCH.md) |
| v1.9 | 2026-10-20 | §1 新增 **DC5 版本引用一致性**（六条判据：收窄判据面 / 两种版本写法 / front-matter 为真值源 / 不判定面 / 全仓扫描面 / P2 等级）；§1 标题改口径 `DC1-DC4` → `DC1-DC5`；**边界显式声明** = `CODE_WIKI` §2.1 树 / §9 索引 / `PROGRESS` 汇总行仍属 Layer-0。机械承载 = `dc_validator` **M6** + selftest **F27-F33**；存量全仓 **0 违规** | P-105 全量回写审计（18 处中 9 处属本类）+ 用户指令「按方案 B 执行，开启最小门禁」 |
| v1.9.1 | 2026-10-21 | §1 DC1 补「**位置约定**」注：front-matter 围栏**允许位于前 10 行**（存量多为 H1 标题后置形态），`dc_validator` M2 以 `FM_WINDOW = 10` 识别；**显式声明其非标准性与代价**（Jekyll / Hugo / Obsidian 等通用工具要求围栏位于第 1 行；本仓元数据仅由 `dc_validator` 消费）。**DC1 七字段零改动、零代码** | P-109（外部评审 LOW-2 处置）+ P-105 实证「本仓 front-matter 多在 H1 之后」 |
| v1.9.2 | 2026-12-04 | **P-173 补回流**：① DC1 增**适用范围注**——七字段强制面仅覆盖 `spec/<feature>/` 新文档，存量 `docs/**` 不追溯，`dc_validator` M2 对无 front-matter 文件保持 `skip`；② DC3 增**本地留存 / 仓库外引用注**——允许本地路径作 provenance，按现有四档标注（优先档 4），断链属有意取舍，正文须给可独立理解结论。**零字段改动、零新增档位、零代码** | Cpp_Hub `a003d98`（2026-10-17）3 条惯例中的 #6/#7 + P-173 RESEARCH |
| v2.0 | 2026-12-08 | **P-187 批8 实施复用门禁**：§1 新增 **DC6 实施复用证据结构**（九条判据：作用域只前向 P≥187 / §11 二形态 / N/A 理由 / 五节齐全 / 候选 ≥2 或单候选理由 / 决策词 + Build 证据 / 源码锚点 + 复杂度 / 回退 + 升级路径 / 验证锚点）；§1 标题口径 `DC1-DC5` → `DC1-DC6`；机械承载 = `dc_validator` **`--check-reuse`** + selftest **F34-F43**；**只验形态不验论证为真**，存量 21 份实施文档零迁移 | P-187（用户指令「Step 5 实施文档的附加强制门禁，从下一个升级批次开始执行」+「T1 连机械校验一起」）+ [reuse-gate RESEARCH](../reuse-gate/RESEARCH.md) |
| v2.1 | 2026-12-08 | **P-188 批9 DC6 判据加固**：① DC6-5 决策判定收窄为**决策陈述行** `决策: <词>`（删除任意位置词表兜底——模板「默认顺序」样板句 / 未填占位不再放行）；② DC6-1 作用域列位改为 **PROGRESS 表头定位**「验收标准」列、行 ID 接受 `P-\d{3,}` 与加粗 / 链接包裹、表头不可解析 ⇒ P3 诚实降级。机械承载 = `dc_validator` selftest **F51-F56**；判据面零扩张、只前向不变 | P-188（用户指令「按照建议执行」）+ [reuse-gate CHECKLIST §13 R9-2 / R9-6](../reuse-gate/CHECKLIST.md) + [dc6-hardening DESIGN](../dc6-hardening/DESIGN.md) |

---

## 1. 全局统一动作（DC1-DC6，原 G1-G4，含 P2-3/P2-4 修正；DC5 = v1.9 新增；DC6 = v2.0 新增）

> **改名说明（v1.5）**: G1-G4 → DC1-DC4（[ADR-0007](../../adr/ADR-0007-unified-document-contract.md) D2）——G1-G4 与 Cpp_Hub DEVELOPMENT_WORKFLOW §4.1 基准对齐门禁跨仓撞车；DC = Document Contract（本仓库作用域），Cpp_Hub 侧 G 系列不动。映射：G1→DC1（front-matter）/ G2→DC2（状态词表）/ G3→DC3（引用四档）/ G4→DC4（命名空间登记）。

### DC1. 统一 front-matter（七字段，P2-4 修正：六→七）

**文件命名规则（v1.4 新增）**: spec 产出文件名 = `<FEATURE>_<DOCTYPE>.md`（大写下划线，如 `CPP_HUB_GAP_ANALYSIS_RESEARCH.md`），front-matter id = `<feature-kebab>-<doctype>`（如 `cpp-hub-gap-analysis-RESEARCH`）。依据：模板 T1 id 约定 + Cpp_Hub 先例（`SLSQP_EXTENSION_RESEARCH.md`）；文件跨目录/跨仓库引用时保持全局唯一可 grep。存量 `PLAN.md` 为方案文档非四件套，保留原名。

每份文档顶部 YAML 块：

| 字段 | 语义 | 说明 |
|------|------|------|
| `id` | 稳定标识 | 如 SPEC-PROCESS / ADR-0004 / DIS-007 / FWK-ASSERTION |
| `type` | 文档类别 | 词表：`process-spec / adr / discovery / framework / template / design`（design 已裁决入词表，ADR-0007 D4） |
| `version` | 语义版本 | 存量文档首登取当前版（如 SPEC-PROCESS v1.3） |
| `status` | 状态 | 按 type 查 DC2 词表 |
| `date` | 最近修订日期 | |
| `depends` | 依赖文档 id 列表 | 替代散落的"相关文档"链接 |
| `upstream`（P2-4 新增） | **上游权威源声明** | 解决 Cpp_Hub 双份框架并存：本仓库份为权威源时置 `null`；为迁移副本时置源路径。DIS-007 与 FWK-ASSERTION 因源项目有同名文件，**必须**显式声明 |

> **位置约定（P-109 补注，v1.9.1）**: front-matter 围栏**允许位于文件前 10 行内**（本仓存量多为 `# H1` 标题后置形态，围栏自第 3 行起），`dc_validator` M2 以 `FM_WINDOW = 10` 扫描前 10 行识别。**这是非标准 YAML front-matter 形态**——Jekyll / Hugo / Obsidian 等通用工具要求围栏位于文件第 1 行；本仓保留标题后置的原因 = 存量文档均以 H1 开头，批量前移会改动全仓文档且无功能收益。**代价** = 通用工具不识别本仓 front-matter，元数据仅由 `dc_validator` 消费；新建文档沿用标题后置形态以保持全仓一致。

> **适用范围（P-173 补注，v1.9.2）**: 上表「每份文档」指**每份需要进入 DC 契约面的文档**；自本注起，DC1 七字段的**强制面**仅覆盖 `spec/<feature>/` 下的**新** feature 文档。存量 `docs/**`（含 `PROGRESS.md` / `CONSOLE.md` / `M7_EVIDENCE_LOG.md` 等无 front-matter 载体）为历史遗留，**不追溯回填**；`dc_validator` M2 对无 front-matter 文件保持 `skip`（不报违规）。新增文档若需进入 DC 契约面，须自行声明七字段；**本注不改字段、不改词表、不改校验器**。已有 front-matter 的文档仍按七字段校验。

### DC2. 状态词表（type 主轴；`design` 内按文档类别二档——v1.6 消歧）

| type | 文档类别 | 词表 |
|------|---------|------|
| adr | — | `proposed / accepted / superseded / deferred` |
| discovery | — | `open / resolved / toolized` |
| process-spec / framework | — | `active / deprecated` |
| template | — | `draft / in-review / verified`（当前全仓零使用，词表保留） |
| design | 一般设计文档（id **不含 `CHECKLIST` 段**：RESEARCH / DESIGN / IMPLEMENTATION / AUDIT / 方案文档） | `draft / in-review / verified / superseded` |
| design | CHECKLIST 实例（id **含 `CHECKLIST` 段**——`-` 分隔；覆盖 `-CHECKLIST` 后缀与 `-CHECKLIST-<变体>`（如 `step-gate-CHECKLIST-FUNC`），P-052 扩宽） | `pending / accepting / accepted` |

> **消歧裁决（v1.6，2026-08-18）**: ① v1.5 及此前该表混轴——"template 实例 / CHECKLIST 实例"两行首列是**文档类别**而非 type 值，且 design 入词表（ADR-0007 D4）后 DC2 表一直缺 design 行（词表仅载于本文件头部注与 ADR）；② 判别规则机械化为 **id 后缀 `-CHECKLIST`**（id 是 front-matter 规范键，判别不依赖文件名，DC 校验器 M2 可直接 grep）；③ E1 全仓实证（2026-08-18）：14 份 `type: design` 文档中 2 份 id 以 `-CHECKLIST` 结尾（status = pending / accepting，均在 CHECKLIST 词表内），其余 12 份 status ∈ {draft, in-review, verified}——**零存量违规**，纯澄清无迁移成本。触发：[P-007 复验 P2-1](../precommit-dc-validator/DESIGN.md)；决策澄清追记：[ADR-0007 D4](../../adr/ADR-0007-unified-document-contract.md)。

> **词表增补追记（2026-09-27，P-050 交付 B，用户裁决「两项都做」）**: design **一般档**增 `superseded`（作废态）——用于「上游 RESEARCH/DESIGN 被后继者取代」时**标记旧文档失效**；依据 = [ADR-0007 D4](../../adr/ADR-0007-unified-document-contract.md) 追记 + [P-050 DESIGN §7.2](../rework-and-decision-paths/DESIGN.md) **D-B2**（**只增一词、不增字段**，DC1 零改动）。**CHECKLIST 档与 `template` 类不增**（R2 判不可裁 ⇒ 回归触发驱动，等真实事例）；**不设** `superseded_by` 反向字段（R3 经 FTA **倾向否决**——反向字段引入「同一事实两处表达」的一致性割集）。

> **判别规则扩宽追记（2026-09-29，P-052，用户裁决「扩宽 DC2 判别规则」）**: v1.6 的判别规则（**id 后缀 `-CHECKLIST`**）**过窄**——`step-gate-CHECKLIST-FUNC` / `defect-fixes-CHECKLIST-FUNC` 两类「实施批验收清单」的 id 以 `-FUNC` 结尾，**逃出 CHECKLIST 档**被误判为「一般设计文档」，其词表（draft/in-review/verified/superseded）**无 `accepting`** ⇒ 独立 pass 后的状态回写**机械不可表达**（写入即 `dc_validator` M2 报 P1），故二者长期停 `draft` 而 PROGRESS/CODE_WIKI 声称 `accepting`（**声明 ≠ 制品状态**，与本批观察项同族）。**修正** = DC2 判别由「id **后缀** `-CHECKLIST`」扩宽为「id **含 `CHECKLIST` 段**（`-` 分隔）」——覆盖 `-CHECKLIST` 后缀与 `-CHECKLIST-<变体>`；**E1 全仓影响面** = 全仓仅这两份 id 含 `CHECKLIST` 段但非后缀（其余 12 份 CHECKLIST 文档均已是 `-CHECKLIST` 后缀）⇒ **零迁移、零误伤**。机械承载 = `dc_validator` M2（`"CHECKLIST" in id.split("-")`）+ selftest **F19**（段判别 `accepting` 合法）/ **F20**（段判别 `draft` 非法）/ **F21**（**段非子串**：`x-FOOCHECKLIST` 走一般档，防子串过宽）。**不改** DC1（七字段）与词表本身（只改判别边界）。

> **双语取舍（P3-8 遗留，已裁决）**: ~~三选一悬置~~ 终态 = **英文 token 为准**（ADR-0007 D5）；不建双语映射表。

### DC2.1 任务状态词表（+「来源」列，v1.8 新增）

> **轴正交声明（v1.8）**: DC2 是 **`type` 主轴**（文档类别 → 文档状态词表，机器可校验）；DC2.1 是**任务粒度状态**词表（`PROGRESS` 事项 / 批次状态），**与 DC2 不同轴**，故**独立成子块、不合表**——避免两类维度合表后污染按轴分派的校验分支（DC2 表首列是 type 值；本表首列是任务态取值，二者值域与消费方均不同）。编号 `DC2.1` 表示「DC2 轴的正交补充」，非 DC2 表内一行。

**词表（四取值零改动，仅增「来源」列）**：

| 任务态取值 | 来源（归属） | 语义 / 判据 |
|------------|--------------|-------------|
| `done` | **机器派生**（可派生） | **执行态**——由证据机械判定：事件流 step 序表走完 + feature 四文档管道齐备（`四文档 front-matter`）|
| `in-progress` | **机器派生**（可派生） | **执行态**——事件流已开始（有 step 事件）但未走完 / 制品链未齐 |
| `blocked` | **人工**（不可派生） | **决策态**——需外部输入 / 裁决 / 依赖未就绪，仅人能声明 |
| `pending` | **人工**（不可派生） | **决策态**——已登记未启动，仅人能声明 |

> **「来源」列的效力（v1.8）**: 本列**仅在契约面声明归属**——`done` / `in-progress` 的**真值源**为派生面（「事件流 step 序表 ∪ feature 四文档 front-matter」），`blocked` / `pending` 的**真值源**为人工裁决面；**同一位点单来源（禁双写）**：同一任务态位点不得同时由机器与本人生成（否则一致性割集）。**本批只定义契约，不接机械强制**（无校验器读本表 ⇒ 属 Layer-0 契约层；派生 `done` / `in-progress` 的生成端实现 = Layer-1）。

**位点单来源与分布**：`PROGRESS.md` 状态列**当前为唯一人工位点**（`done` 与 `pending` 同表手写，v1.8 前的形态）；Layer-1 拟将其**执行态位点迁往派生面**（事件流 + front-matter），决策态位点留在人工面——**该迁移不在本批**（属 P2 / Layer-1 高风险，须先修订 `console_gen` 不变式 **I-7** 并经 ADR-0010 三问）。

**轴正交消歧注（v1.8）**: ① 本表**不改** DC2 表任何行、**不改** DC1 七字段（零 schema 改动）；② 本表**无机械校验器**（不新增 `dc_validator` 规则；`PROGRESS` L3 原声明行改为**指向本表**的指针，原四取值字符串**逐字保留**——守 `console_gen` **I-7 词表对齐**）；③ 本表**不是** `PROGRESS` 的替代真值源——它只声明「任务态取值 → 归属方」，真值仍随位点（人工列 / 派生面）。
> **v1.8 依据**: [P-042 v1.8 RESEARCH §7.13](../project-console/RESEARCH.md) S-1~S-3 契约条款 + [DESIGN §5.1 D16](../project-console/DESIGN.md)（C-20）；§8 否决替代 = DESIGN §8 方案 G（并入 DC2 主轴）/ 方案 H（只改 `PROGRESS` 不上提）。

### DC3. 引用标注四档（P2-3 修正：三→四档）

| 档 | 格式 | 适用 |
|----|------|------|
| 1 仓库内有效 | 原样相对链接 | 如 `../../SPEC_PROCESS.md` |
| 2 源项目可解析 | `[源项目·<path>]` | 探针已实证存在者（如 Cpp_Hub/docs/research/PHASE7C_RESEARCH.md、DIS-001~006） |
| 3 真悬空 | `[外部·未随迁]` | 三处零命中实证者（ADR-0001~0003、META_AUDIT_*.md） |
| 4 **本地工具**（P2-3 新增） | `[本地工具·仓库外]` | `scripts/assertion_audit.py`（本地 scripts/ 惯例，不进库） |

> **本地留存 / 仓库外引用注（P-173 补注，v1.9.2）**: 受控文档**允许**以本地留存路径（仓库外 / `.gitignore` 排除的研究资产）作为 provenance。此类引用按上表四档标注，**优先档 4**（`[本地工具·仓库外]`）或档 2（`[源项目·<path>]`）；链接文本的档位前缀是 `dc_validator` M5 的**既有豁免面**（`TIER_PREFIXES`），故必须保留前缀。该链接在远端呈现**断链属有意取舍**（本地资产不入库优先于链接完整性），**前提是已按档标注**；引用方须在正文同时给出**可独立理解的关键结论**，不得只写「见某本地路径」。**适用范围仅新文档**，存量未标注引用不追溯；**不新增第 5 档、不改 M5 判据**。本地路径优先用档位标注或行内代码承载，避免以 markdown 相对链接指向不存在的仓内路径。

### DC4. 编号命名空间登记（ADR-0007 附录承载）

| 命名空间 | 状态 | 备注 |
|---------|------|------|
| ADR-0001~0003 | 源项目·未随迁 | f:\ 根 + Cpp_Hub + Crucix 三处零命中实证；断档显式登记，不补写 |
| ADR-0004/0005 | 本仓库 | |
| DIS-001~006 | 源项目·拆分迁移留存 | `Cpp_Hub/docs/discoveries/`（001_bh_fdr ~ 006_fp_determinism 全枚举实证） |
| DIS-007 | 本仓库 | 文件名不改，id↔文件名映射入登记表 |
| RULE-1~6 | 本仓库 | S3 赋名 |
| M1-M7 | 外部·元审计里程碑 | 首次出现处加脚注 |
| Phase-7B/7C | 外部·Cpp_Hub | |
| E1-E5 / A/B/C / H#·B#ID | 实例级 | 不入登记表 |

### DC5. 版本引用一致性（v1.9 新增，P-106）

> **动机**：版本号在四文档头部「基于…」行中被**复制**（非派生）；批内只改 front-matter 时，下游引用留旧值 ⇒ **静默漂移**（P-105 全量审计实证 18 处，其中 9 处属本类）。本契约把该面从「Layer-0 手工纪律」升为「提交瞬间机械拦截」。

| # | 规则 | 判据 |
|---|------|------|
| DC5-1 | **判据面（收窄）** | 仅行首（允许 `>`）为 `**基于实施\|基于设计\|基于调研\|设计来源\|设计依据\|被验收物**` + `:` 的**头部声明行** |
| DC5-2 | **版本写法（两种）** | ① 链接文本尾部 `vX.Y`；② 链接右括号后紧邻 `vX.Y`（允许 `**` 包裹） |
| DC5-3 | **真值源** | 目标 `.md` 的 front-matter `version`（唯一权威，禁反向） |
| DC5-4 | **不判定面** | 无版本写法 / 目标无 front-matter 或无 `version` / 目标不存在（断链归 DC3）/ 代码围栏内 / 行内代码跨度内 |
| DC5-5 | **扫描面** | **全仓**（非 staged 子集）——否则「改 A 的 version、未改引用 A 的 B」检不出 |
| DC5-6 | **违规等级** | **P2**（阻断提交），消息须含「写 vX.Y / 目标 front-matter 为 vA.B」 |

**边界（诚实声明）**：`CODE_WIKI` §2.1 树 / §9 索引 / `PROGRESS` 汇总行为**自然语言行**，形态不稳定 ⇒ **不在 DC5 判据面**，仍属 Layer-0 手工纪律。

### DC6. 实施复用证据结构（v2.0 新增，P-187；v2.1 判据加固，P-188）

> **动机**：外部方案 / 复用决策 / 源码锚点此前无固定落点（E1：21 份实施文档 **0** 份含外部仓库或许可证信息）；F4 只约束 Step 2。本契约把 Step 5 五节形态机读化，**只验结构、不验论证为真**。

| # | 规则 | 判据 |
|---|---|---|
| DC6-1 | **作用域（只前向）** | `spec/<feature>/IMPLEMENTATION.md` 且 feature 关联 P≥187；「验收标准」列位以 PROGRESS **表头**定位（不硬编码列号）；行 ID 接受 `P-\d{3,}` 与加粗 / 链接包裹；`spec/templates/**` 排除；PROGRESS 不可读或**表头不可解析** ⇒ P3 诚实降级（不伪装通过） |
| DC6-2 | **二形态** | `## 11. 外部复用证据` + ① `> 外部复用: N/A（理由：…）`（理由非空）或 ② 五节 |
| DC6-3 | **五节** | 外部方案扫描 / 源码级锚点 / 复用决策 / 集成与回退 / 验证锚点 |
| DC6-4 | **候选** | §11.1 表行 ≥2，或「单候选」+「理由」；须含「许可证」「适配度」 |
| DC6-5 | **决策** | §11.3 **决策陈述行** `决策: <Adopt / Adapter / Fork / Build>` 命中（任意位置的词表不计数——「默认顺序」样板句 / 未填占位不算）；决策 = Build ⇒「为何不用成熟方案」+「代价」；出现「拒绝」⇒「拒绝理由」+「代价」 |
| DC6-6 | **锚点** | §11.2 匹配 `@<7-40 hex>` 或 `#L<数字>`；含「复杂度」 |
| DC6-7 | **集成回退** | §11.4 含「回退」「升级路径」 |
| DC6-8 | **验证锚点** | §11.5 含 golden vector / 上游测试 / 补丁清单 任一 |
| DC6-9 | **违规等级** | 结构违规 = **P2**（阻断提交）；只验形态，不验论证真实性 |

**边界（诚实声明）**：版本真实存在、URL 可解析、许可证兼容、算法与上游一致**不在机械面**；由 Step 6 人工复核 + R8/R9 独立复核承担。存量 21 份实施文档不追溯；回退 = `REUSE_MIN_P` 置哨兵值。

---

## 2. 逐文档修改清单（25 处，v1.1 基数）

### SPEC_PROCESS.md（6 处）

| # | 位置 | 修改点 |
|---|------|--------|
| S1 | L1-7 头部 | → front-matter（id: SPEC-PROCESS, type: process-spec, version: 1.3, status: active）；修订史从 L4 长行改文末标准修订历史表 |
| S2 | **7 行**（P2-1 修正：L28/38/56/73/107/110/295） | `docs/spec/` → `spec/` 全局替换；执行方式：grep 逐行替换后 `docs/spec/` 零命中复核（E1 闭环） |
| S3 | L119-173 规则 1-6 | 冠稳定 ID（RULE-1~RULE-6）；文末新增 ` ```rules ` 登记块：`{id, 来源事故, 失效条件, 拦截记录[]}` |
| S4 | L245 分级 | 正文 P1/P2/P3 不动 |
| S5 | ~~改名~~ | **已撤销**（P1-2）："P0 审计项"保留原名，消歧入 ADR-0007 术语节 |
| S6 | L285 + 正文 M 码首现处 | `docs/adr/` → `adr/`；M1/M2/M6/M7 加命名空间脚注 |

### adr/ADR-0004（3 处）

| # | 位置 | 修改点 |
|---|------|--------|
| A4-1 | L3-13 | + front-matter（id: ADR-0004, type: adr, status: accepted） |
| A4-2 | L11 | 2×META_AUDIT + 1×ADR-0003 → `[外部·未随迁]`（三处零命中实证）；SPEC_PROCESS 有效链接不动 |
| A4-3 | L16-47 | L1/S1-S5 码首现处 + 一行来源说明（外部·元审计改进报告） |

### adr/ADR-0005（2 处，v1.1 减 1）

| # | 位置 | 修改点 |
|---|------|--------|
| A5-1 | L3-13 | + front-matter（id: ADR-0005, status: accepted） |
| A5-2 | L11 | META_AUDIT_IMPROVEMENT_REPORT.md → `[外部·未随迁]` |

### docs/DIS-007 文件（4 处，v1.2 增 1）

| # | 位置 | 修改点 |
|---|------|--------|
| D1 | L1-8 头部 | → front-matter（id: DIS-007, type: discovery, status: toolized） |
| D2 | L3 | RESOLVED → `toolized`（词表化） |
| D3 | L4 模块字段 | → `depends` + `upstream`（源项目有同名 discovery，声明本仓库份身份） |
| D4 | **L68 + L86 两处**（P2-7 修正，含复审漏报的 L68） | `scripts/assertion_audit.py` → `[本地工具·仓库外]` 标注；L85 PHASE7C → `[源项目·Cpp_Hub/docs/research/PHASE7C_RESEARCH.md]` |

### docs/ASSERTION_EVIDENCE_FRAMEWORK.md（4 处，v1.2 增 1）

| # | 位置 | 修改点 |
|---|------|--------|
| F1 | L3-7 头部 | → front-matter（id: FWK-ASSERTION, type: framework, version: 1.0, status: active, **upstream: 声明与 Cpp_Hub 份的权威关系**） |
| F2 | §7 模板内状态词表（v1.2 行号 L262-264） | 状态词表声明为全局词表权威来源（DC2 引用此处） |
| F3 | assertion_audit.py 共 3 处（§4.3 / §7 引言 / §7 审计闭环，v1.2 行号 L137/L207/L258） | → `[本地工具·仓库外]`（DC3 第 4 档） |
| F4 | （新增）upstream 语义落地 | 与 Cpp_Hub/docs/ASSERTION_EVIDENCE_FRAMEWORK.md 的双份关系：本仓库份 = 权威源（ADR-0006 accepted，v1.2 合并已执行），Cpp_Hub 份待加迁移指针对齐 |

### spec/templates/ 4 份（9 处，v1.2 增 1）

| # | 模板 | 位置 | 修改点 |
|---|------|------|--------|
| T1 | RESEARCH | L1-7 | front-matter 模板化（id: `<feature>-RESEARCH` 占位） |
| T2 | RESEARCH | L113（v1.1 已正：非 L123） | 签字行 + `[自查·并发]`/`[已复核]` 标注位（RULE-1 执行接口） |
| T3 | DESIGN | L1-8 | front-matter（depends: [RESEARCH] 形式化） |
| T4 | DESIGN | L29 | `../../adr/` 随 S2 校验（路径统一后自然成立） |
| T5 | IMPL | L1-8 | front-matter（depends: [DESIGN, RESEARCH]） |
| T6 | IMPL | L20-25 | 验证状态列统一词表（P2-5 修正，目标明确）：**`✅已验证 / ⚠️待验证 / ❌不适用`** 三态，替换现存三种混用形态 |
| T7 | CHECKLIST | L1-8 | front-matter（status: pending/accepting/accepted） |
| T8a | CHECKLIST | L117 | §8.2 删 P0 行 → P1/P2/P3 三级 |
| T8b | CHECKLIST | L159（P2-2 修正） | §10.2 "所有 P0/P1 项通过" → "所有 P1 项通过"（随 T8a 消除孤立引用） |

---

## 3. 配套新增（4 份实体文件，v1.5 全部落盘）

0. **adr/ADR-0006-assertion-framework-dual-copy-authority.md** —— 双份并存差异分析 + 权威源决策：~~proposed，方案 B 待用户确认~~ **accepted（v1.5 改判，2026-08-17 方案 B 确认，v1.2 合并已执行）**
1. **adr/ADR-0007-unified-document-contract.md** —— ~~待建~~ **已落盘（v1.5 改判）**: accepted 2026-08-17，承载五项裁决 D1-D5（M7 账本唯一载体 / G1-G4→DC1-DC4 / 命名空间登记补全附录 A / design 入 type 词表 / 状态词英文 token）+ P0 消歧术语节附录 B
2. **spec/templates/ADR_TEMPLATE.md** —— ~~从 ADR-0004/0005 提取骨架~~ **已建成（2026-08-18，含 DC1 front-matter 占位）**
3. **spec/doc-contract/PLAN.md** —— 本方案（已落盘，v1.5）

## 4. 尾随同步（CODE_WIKI.md，P2-6 修正后账目）

| 项 | 内容 |
|----|------|
| 头部计数 | 存量 **9** 个文档 → 改造后 **13** 个（+ADR-0006 分歧 / +ADR-0007 / +ADR_TEMPLATE / +PLAN） |
| §3.3 分级注 | S4/T8 执行后改写（模板 P0 行已删） |
| §6.4 两处 | 路径差异（已统一 `spec/`）、分级差异（已统一 P1/P2/P3）→ 标记已解决 |
| §5.2 悬空表 | D7 行 → `[源项目·可解析]`；ADR/META_AUDIT 行 → "三处零命中实证" |
| 新增 | §2.1 目录树补 spec/doc-contract/ 与 adr/ADR-0007 |

## 5. 执行顺序

```
Step A  DC3/DC4 基础标注（零风险：断链/工具/源项目标注 + 命名空间登记素材）✅ 2026-08-17/18
Step B  S2 路径统一（7 行替换 + grep 零命中复核）✅ 2026-08-17
Step C  DC1/DC2 front-matter 批量（存量 + 4 模板占位）✅ 2026-08-17/18
Step D  S4/S5/T8 分级统一（T8a+T8b 联动）✅ 2026-08-18（T8a/T8b 落地；S4 正文不动；S5 已撤销）
Step E  S3 rules 登记块（RULE-1~6 冠名 + ```rules 登记块 + S6 M 码命名空间说明）✅ 2026-08-18
Step F  新增 3 份（ADR-0007 / ADR_TEMPLATE / PLAN 已在）✅ 2026-08-18（ADR_TEMPLATE 落盘）
Step G  CODE_WIKI 尾随同步 ✅ 2026-08-18（Wiki v1.2：路径/分级/悬空表/差异注记/索引/目录树）
```

**完成定义（P3-12 补）**: A-G 全步执行后复核四项 grep 零命中/命中——`docs/spec/`（零）、`RESOLVED` 于 DIS-007（零）、front-matter `id:`（12 文件全命中）、`P0` 于 CHECKLIST（零）。

> **复核结论（2026-08-18 执行，E1 grep 闭环）**: ① `P0` 于 CHECKLIST_TEMPLATE：**零命中** ✅；② front-matter `id:`：**21 文件命中**（≥12，含 ADR_TEMPLATE 新增）✅；③ `docs/spec/`：3 处命中均为改名元描述（本 PLAN 的 S2 定义行/完成定义行 + CODE_WIKI"已统一"注记），**实际路径引用零命中** ✅；④ `RESOLVED` 于 DIS-007：1 处命中为"原 RESOLVED，DC2 词表化改标"的历史说明，**状态字段实值 toolized** ✅。——描述替换动作的文字必然包含被替换字符串，此为字面 grep 的已知边界，语义甄别后四项全过。

## 6. M7 数据点留痕（v1.5 降为指针，ADR-0007 D1 裁决）

> **指针**: M7 审计轮数据的**唯一活载体** = [docs/M7_EVIDENCE_LOG.md](../../docs/M7_EVIDENCE_LOG.md)（样本登记表 / 形态 II 复发分桶 / 命中率 baseline）。本节原两轮数据（同基座自查 10 项 / 异构复审 12 项）已作为样本 ①② 迁入账本；后续每轮审计样本直接登记账本，本节不再更新——活数据不进决策快照（生命周期错配论证见 ADR-0007 §决策分析 D1）。

<details>
<summary>历史快照（v1.2 原文，仅供追溯，勿在此追加）</summary>

| 审计轮 | 基座 | 发现 | 特征 |
|--------|------|------|------|
| 自查 | GLM 5.3（既写又审） | 10 项（2P1+5P2+3P3） | 笔误级：行号/计数/断链数 |
| 异构复审 | DeepSeek V4 Pro（双盲） | 12 项（7P2+5P3） | 系统性遗漏：涟漪/档位越界/目标缺失 |
| 交叉 | P2 重叠率 1/12；异构复审自身漏计 1 处（DIS-007 L68，E1 亲验发现） | 双向印证：无单一审查视角充分 | |

</details>

## 7. 本版修正记录（P2×7 亲验融入）

| P2 | 修正 | E1 亲验结果 |
|----|------|------------|
| P2-1 | S2 覆盖 6 区域 → **7 行**清单化 + grep 闭环 | ✅ 7 行实测 |
| P2-2 | T8 拆 T8a(L117)+T8b(L159) | ✅ 2 行实测 |
| P2-3 | G3（现 DC3）三档 → 四档（+本地工具） | 定义级 |
| P2-4 | G1（现 DC1）六字段 → 七字段（+upstream 及语义） | 定义级 |
| P2-5 | T6 目标词表明确三态 | 定义级 |
| P2-6 | 尾随同步 8→9 更正为 **9→12**（含 PLAN 自身） | 计数级 |
| P2-7 | D4 扩展 L86 → **L68+L86**（复审漏报 L68，亲验补） | ✅ 3 行实测（L4/L68/L86） |

## 8. 遗留 P3（不阻断，ADR-0007 定稿时处理）

1. ~~G2 双语取舍（全英/全中/映射表）~~ 已裁决（ADR-0007 D5）：英文 token 为准，不建映射表
2. ~~`design` 是否入 type 词表（本 PLAN 自举暴露的缺口）~~ 已裁决（ADR-0007 D4）：入，状态词表 draft/in-review/verified
3. ~~upstream 权威源方向~~ 已解决：[ADR-0006](../../adr/ADR-0006-assertion-framework-dual-copy-authority.md) accepted（方案 B），v1.2 合并已执行
4. Crucix 消费方的变更通知机制（职责边界声明）
5. 规则 re-qualification（90 天重审）——学习回路升级独立议题，不在本方案范围
