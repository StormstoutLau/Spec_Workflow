---
id: ADR-0012
type: adr
version: 1.1
status: accepted
date: 2026-12-24
depends: [ADR-0006, ADR-0009, FWK-ASSERTION, SPEC-PROCESS]
upstream: null
---

# ADR-0012: A 类断言「本机可复算（A-E1）」变体是否成立——C-5 裁决请求（下游消费仓 finance2kg 提出）

> **受理结果（P-190，2026-12-24）**：Q1 **是**（定义 A-E1 三要素）／Q2 **成立子形态、以三要素为界**／Q3 **是**（url/quote 可 null = B 类依赖源位）；入 [ADR-0006 附录 A](./ADR-0006-assertion-framework-dual-copy-authority.md) **RF-002**（计入）；R1 受理为后续 Layer-1 待办（本批不实施）。上游规范落点 = [ASSERTION_EVIDENCE_FRAMEWORK v1.5.0 §1.1](../docs/ASSERTION_EVIDENCE_FRAMEWORK.md) + [SPEC_PROCESS v1.8.2](../SPEC_PROCESS.md) E1 行。

## 元数据

| 字段 | 值 |
|------|-----|
| 编号 | ADR-0012 |
| 日期 | 2026-12-24（立案日 = 裁定日；事件归属窗口 W2 [2026-11-15, 2027-02-13)） |
| 状态 | accepted（2026-12-24，上游裁定 Q1/Q2/Q3） |
| 决策者 | Scott (鹏) + Trae（上游；受理批 = P-190，session `specwf-p190-20261224`） |
| 相关文档 | 源侧：`F:\finance2kg\docs\audit\P018_UPSTREAM_ADJUDICATION_PACKAGE.md` 与 `P018_UPSTREAM_ADJUDICATION_PREREVIEW.md`（SHA-256 见 §4.1）；上游：[ADR-0006](./ADR-0006-assertion-framework-dual-copy-authority.md)（决策 4 / 附录 A）、[ADR-0009](./ADR-0009-discoveries-log-mechanism.md)（Discovery 网关）、[SPEC_PROCESS.md](../SPEC_PROCESS.md) v1.8.1 L413（E1 行）、[ASSERTION_EVIDENCE_FRAMEWORK.md](../docs/ASSERTION_EVIDENCE_FRAMEWORK.md) v1.4.2 §1（A 类证据形式） |
| 取代 | 无 |

## 范围声明

**本决策仅裁断 A 类断言的证据形式（A-E1 本机可复算变体）与 E1「第三方可原样重放」的适用口径；不改 B/C 类判据、不改 DC1–DC6 契约、不新增门禁、不代下游改判。** 下游符合性判定表本体仍归 finance2kg 自持（承 ADR-0006 决策 5）。

## 1. 背景与请求

### 1.1 三层偏离（源侧提出）

层 A 证据形式（本仓 5 条 A 类断言以「可重放命令 + 本机读数」承载，无 URL/引文）；层 B 取证等级口径（上游 E1 = 第三方可原样重放，对本机私有路径不成立）；层 C 轴向错置（上游 schema 的 url/quote 可 null = 框架内 B 类依赖源位，非本仓缺陷）。上游自身实践同形：32 份 RESEARCH.md 共 616 条 A 类行，仅 82 条含 URL（13.3%），534 条不含（上游受理轮复算：大小写敏感口径 79 / 537，见 §4.4）。源侧申报：外部锚点 8 条已原文级直取；NASEM 2019 与 ACM badging 原页未直取（403/反爬），不作判据支撑——**上游受理轮已补直取（§2 第 2、3 行）**。

### 1.2 决策请求（源侧原文）

| 编号 | 请求 | 源侧倾向（工程建议，非上游结论） |
|---|---|---|
| Q1 | 层 A：A 类断言可否采用「可重放命令 + 读数」作为外部证据形式之外的本机变体？ | 请求定义「A-E1 本机可复算变体」，不降级、不改判据 |
| Q2 | 层 B：E1「第三方可原样重放」对本机私有路径证据如何适用？ | 建议成立子形态，但须写进变体定义三要素（复算协议 + 固定环境 + 内容锚） |
| Q3 | 层 C：`sources[].url` / `sources[].quote` 可 null 是否即框架内 B 类依赖源位？ | 源侧自认「是」（非本仓缺陷），请上游确认口径 |
| R1 | 登记请求：把 finance2kg 登记进上游 `scripts/downstream_compliance.py` 的 `CONSUMERS` | 建议登记；本仓非 git 仓，J-1/J-2/J-4 需人工口径变体（**本批不实施，转后续 Layer-1 待办**，见 §4.3） |

### 1.3 裁断两问（附录 A 口径，源侧自答；上游确认见 §4.2）

① 去项目化通用增量？= 是（该张力源于判据形式 × 取证等级两轴正交，任何消费仓都会出现）
② 已按决策 4 回流？= 本次立案即构成回流，计入判定由上游入表时给出

## 2. 决策锚点（外部原文级直取，2026-12-24，E1）

| # | 来源 | 锚点原文（≤3 行，可 grep） | 位置 / 标识 |
|---|------|---------------------------|-------------|
| 1 | Reproducible Builds · Definitions（社区标准定义） | "A build is **reproducible** if given the same source code, build environment and build instructions, any party can recreate bit-by-bit identical copies of all specified artifacts." | https://reproducible-builds.org/docs/definition/ |
| 2 | ACM · Artifact Review and Badging v1.1（2020-08-24） | "Reproducibility (Different team, same experimental setup) ... an independent group can obtain the same result using the author's own artifacts."；"Repeatability (Same team, same experimental setup) ... a researcher can reliably repeat her own computation." | https://www.acm.org/publications/policies/artifact-review-and-badging-current |
| 3 | NASEM 2019《Reproducibility and Replicability in Science》Ch.4 | "reproducibility relates strictly to computational reproducibility—obtaining consistent results using the same input data, computational methods, and conditions of analysis"；"assign a unique identifier to every version of the data and code, describe within each publication the computing environment used" | https://www.nationalacademies.org/read/25303/chapter/7 · DOI 10.17226/25303 |
| 4 | Sandve et al. 2013 · PLOS Comput Biol · Rule 1 / Rule 3 | "If the step is performed by a computer program, the critical details include the name and version of the program, as well as the exact parameters and inputs that were used."；"As a minimum, you should note the exact names and versions of the main programs you use." | https://doi.org/10.1371/journal.pcbi.1003285 |
| 5 | SLSA v1.2 · Provenance | "In SLSA 'provenance' refers to verifiable information that can be used to track an artifact back, through all the moving parts in a complex supply chain, to where it came from." | https://slsa.dev/spec/v1.2/provenance |
| 6 | Software Heritage · SWHID（ISO/IEC 18670，2025） | "Intrinsic, verifiable, and immutable identifiers"；"Long-term traceability of code, even if moved or renamed" | https://www.softwareheritage.org/software-hash-identifier-swhid/ |
| 7 | FAIR Guiding Principles（Wilkinson et al. 2016；go-fair.org） | F1: "(Meta)data are assigned a globally unique and persistent identifier"；R1.2: "(Meta)data are associated with detailed provenance" | https://www.go-fair.org/fair-principles/ |
| 8 | Zenodo · DOI versioning | "You should normally always use the DOI for the specific version of your record in citations. This is to ensure that other researchers can access the exact research artefact you used for reproducibility." | https://zenodo.org/help/versioning |

**锚点合成**：学界、社区标准与工程先例的一致解法**不是降低断言等级，而是把环境与内容钉住使其可被第三方重放**——复算协议（build instructions / 命令 + 读数）、固定环境（build environment / 程序名与版本 / 依赖锁）、内容锚（代码 specific revision / commit / SHA-256 / SWHID / 版本化 DOI）三要素与源侧建议**同构**，且分别由上表 8 条独立支撑。ACM 的 Repeatability × Reproducibility 二分给出 Q2 的边界锚：**无内容锚的本机读数只到 Repeatability，不是 Reproducibility（E1）**。

## 3. 上游裁定（Decision，accepted 2026-12-24）

### 3.1 Q1 层 A：成立——定义「A-E1 本机可复算变体」

**裁定：是。** A 类证据形式在「URL + 原文引文」之外，增列 **A-E1 本机可复算变体**：标注仍为【A】（A 类是子形态、不是第四类；A 计数口径不变），**不降级、不改 A 类判据**（仍须单点可验证）。

**三要素（齐备才可标 E1；缺任一条不得标 E1）**：

| 要素 | 必备形态 | 常见缺项（反例） |
|---|---|---|
| 复算协议 | 一条可复制执行的原样命令/脚本 + 期望读数 + 判读规则（如何判 true/false） | 只写「已实测可跑」，无命令或无期望读数 |
| 固定环境 | 程序/运行时名与版本 + 依赖锁（或显式「零外部依赖」）+ 必要平台条件（OS/编码等） | 未写版本；换环境读数可能变 |
| 内容锚 | 版本库路径 + commit hash / 内容 SHA-256 / 版本化归档 DOI / SWHID | 仅本机私有路径，无版本、无哈希 |

### 3.2 Q2 层 B：成立子形态，但以三要素为界

**裁定：E1「第三方可原样重放」定义不变；A-E1 具备 E1 资格 ⇔ 三要素齐备（第三方在固定环境按复算协议可原样重放）。** 缺内容锚（仅本机私有、第三方不可恢复）⇒ 只具备 ACM 定义的 **Repeatability（同队同装置）**，**不是 E1**：应降级或移入假设区，不得标 E1。

- **对下游现有 5 条（A-17~A-21）**：保留 A 标签；按三要素逐条自评补齐（逐行命令/读数；环境与版本；内容锚 = 内容 SHA-256 或版本化归档）。三要素不齐前，取证等级不得宣称 E1（可标「本机自证（Repeatability，非 E1）」或移假设区——下游自裁）。
- **只前向**：适用于 2026-12-24 之后新写的 A 类行；存量行不追溯（上游自身 534~537 条无 URL 的 A 类行同此不追溯，作为已知边界登记）。

### 3.3 Q3 层 C：确认

**裁定：是。** `sources[].url` / `sources[].quote` 可为 null = 框架内 **B 类依赖源位**：AEF §7 附录 B 的 `assertions` 机读块是 B 类断言登记表（`sources[].path` 允许本地路径，`url`/`quote` 允许 null）；非消费仓缺陷。A 类证据形式由 AEF §1 管（URL + 引文，或 A-E1 三要素）。

### 3.4 规范落点（本裁定同步）

| 载体 | 落点 |
|---|---|
| [ASSERTION_EVIDENCE_FRAMEWORK.md](../docs/ASSERTION_EVIDENCE_FRAMEWORK.md) v1.4.2 → **v1.5.0** | §1 A 类证据形式增 A-E1；新增 §1.1 三要素定义与边界；§3 / §7 模板与自检同步 |
| [SPEC_PROCESS.md](../SPEC_PROCESS.md) v1.8.1 → **v1.8.2** | 取证矩阵 E1 行附加约束：A-E1 三要素边界 |
| [ADR-0006](./ADR-0006-assertion-framework-dual-copy-authority.md) v1.12 → **v1.13** | 附录 A 增 RF-002（正常回流 / 强 / 计入 / W2） |
| 下游 | C-5 可按三要素收敛（下游自持判定表，见 §6） |

## 4. 受理记录（P-190，2026-12-24）

### 4.1 源侧锚（SHA-256，复算 2026-12-24）

| 文件 | SHA-256 |
|---|---|
| `F:\finance2kg\docs\audit\P018_UPSTREAM_ADJUDICATION_PACKAGE.md` | `08C3E3BB0D7A0EF6182C1E2F34C8BAA3B019E173F9453F4E2B99B53DD7A8238E` |
| `F:\finance2kg\docs\audit\P018_UPSTREAM_ADJUDICATION_PREREVIEW.md` | `96EE8D6F7050D4681BC01CE232FE3949B267298DC46A2E91A43A62999A409444` |

### 4.2 裁断两问 ⇒ RF-002

| 问 | 上游裁定 | 依据 |
|---|---|---|
| ① 去项目化通用增量？ | **是** | 张力源于「判据形式 × 取证等级」两轴正交，任何消费仓都会出现；三要素定义与仓库无关 |
| ② 已按决策 4 回流？ | **是** | 经 ADR-0009 网关立案 ADR-0012 并由上游受理，即决策 4 回流（人工纪律） |

⇒ 入 [ADR-0006 附录 A](./ADR-0006-assertion-framework-dual-copy-authority.md) **RF-002**：日期 2026-12-24；方向 finance2kg → 本仓；源侧提交 = 无 git（源侧锚 = 上表 SHA-256）；落地提交 = P-190 批；网关 = Discovery/ADR（ADR-0009 网关；ADR-0012 立案）；强度 强；边界 否；计入 是；类型 正常回流。

### 4.3 R1（CONSUMERS 登记）：受理，本批不实施

- 实测 2026-12-24：`F:\finance2kg\.git` 不存在（非 git 仓）⇒ `scripts/downstream_compliance.py` 的 J-1（`git ls-files`）/ J-2 / J-4 对该仓结构性不适用；直接登记会把「非 git」误报为阻塞/结构项。
- 裁定：**本批不实施**（本批 T3 纯文档）；登记为 **后续 Layer-1 待办**（需先设计非 git 仓的 J-1~J-4 人工口径变体，属 T1 完整管线；待立批）。未立批前 `CONSUMERS` 不增加 finance2kg，下游自持等价读数面（P018 包 §5.1）保留。

### 4.4 复核读数（E1，2026-12-24）

| 读数 | 命令/方法 | 值 |
|---|---|---|
| 上游 A 类行 URL 占比 | 32 份 `spec/**/RESEARCH.md` 逐行匹配 `【A】` 与 `http`（PowerShell `-match` 默认大小写不敏感） | 命中 **82**（13.3%）/ 不含 **534** / 总 **616**（与源侧一致） |
| 同口径（大小写敏感） | 同枚举，`http` 区分大小写 | 命中 **79**（12.8%）/ 不含 **537** — 差 3 条为大写 `HTTP` 词（非 URL） |
| 下游 5 条 A-E1 | 读 `F:\finance2kg\spec\finance2kg-knowledge-engineering\RESEARCH.md` §2.3 | A-17~A-21：有读数；复算协议仅节级声明、固定环境未写明、内容锚缺（路径 + 读数，无 hash/commit）⇒ 按 §3.2 需补齐 |

> 口径注（P3）：源侧「82 条含 URL（13.3%）」依赖 PowerShell `-match` 大小写不敏感默认；按大小写敏感为 79 条（12.8%）。结论方向不变（534~537 条不含 URL）。不追溯改写源侧文件。

## 5. 考虑的替代方案

### 方案 A: 否决 Q1——A 类必须 URL + 原文引文（否决）

- 优点：判据面不扩张，最严格。
- 缺点：与上游自身实践（616 条中 534~537 条不含 URL）矛盾；把「可重放命令 + 读数」这类可核证据降为假设，违背 8 条外部锚点的一致解法（不降等级、钉环境）。
- 否决理由：判据定义与实践长期分叉，只会让 A 类计数沦为形式审查表演（本仓核心目标的反面）。

### 方案 B: 接受但三要素不设降级后果（否决）

- 优点：下游零补充工作量。
- 缺点：三要素是本裁定的唯一增量；无后果则 A-E1 退化为可任意贴的标签，等于放宽 E1 的「第三方可原样重放」定义。
- 否决理由：缺内容锚不得标 E1 是 Q2 的边界；去掉它 = 实质否决 E1 定义。

### 方案 C: 接受 + 三要素为界（选择）

- 优点：承认两轴正交；用三要素把「本机」升格为第三方可重放；与外部锚点 8 条同构；不新增门禁、不改 DC1–DC6。
- 缺点：下游 5 条须补锚（中等工作量）；上游存量不追溯 ⇒ 规则与实践并存一段过渡期。
- 缓解：只前向 + 已知边界登记（§7）。

## 6. 后果

### 正面

- A 类证据形式覆盖本机可复算证据（不在 URL 一根轴上误伤）；C-5 可按三要素关闭（下游补锚后）。
- 三要素与外部标准同构（reproducible builds / ACM / NASEM / Sandve / SLSA / SWHID / FAIR / Zenodo），跨仓可引。

### 负面

- 下游 5 条须补锚；上游自身存量 A 类行同形问题不追溯（记为已知边界）。

### 中性 / 后续行动

- **R1**：另立 Layer-1 T1 批（非 git 仓 J-1~J-4 人工口径变体 + CONSUMERS 登记；本批未立）。
- **闸门触发**：出现「未带三要素却标 A-E1」≥1 例 ⇒ 重审是否加机械校验（当前不接门禁）。
- 下游在补锚后自行更新判定表 C-5 与派生视图（本仓零写入下游）。

## 7. 验证（Validation）

### 已有实证

| 依据 | 取证方式 | 等级 | 状态 |
|------|---------|------|------|
| 外部锚点 8 条（§2） | WebFetch 原文级直取（2026-12-24，本仓独立） | E1 | ✅ |
| 上游实践读数 616 / 82 / 534（大小写敏感 79 / 537） | Python 逐行枚举（2026-12-24） | E1 | ✅ |
| 源侧包两文件 SHA-256（§4.1） | `Get-FileHash -Algorithm SHA256` | E1 | ✅ |
| 下游 A-17~A-21 三要素齐备度 | 读源文件 §2.3（2026-12-24） | E2 | ✅（结论 = 需补） |
| finance2kg 非 git 仓 | `Test-Path F:\finance2kg\.git` = False | E1 | ✅ |

### 待验证项

- 下游补锚后三要素齐备的实际比例；A-E1 是否出现滥用（无锚标 E1）。

### 失效条件（何时重审本 ADR）

- 出现「未带三要素却标 A-E1」≥1 例 ⇒ 重审是否加机械校验；
- A-E1 变体与「A 类必须外部可验证」的定义冲突导致 A 类计数口径不可比 ⇒ 重审。

## 8. 修订历史

| 日期 | 变更 |
|------|------|
| 2026-12-24 | 初始版本（proposed，v1.0）：C-5 裁决请求登记（下游消费仓 finance2kg 提出；Q1/Q2/Q3 + R1） |
| 2026-12-24 | accepted（v1.1）：P-190 受理——Q1 是 / Q2 三要素为界 / Q3 确认；外部决策锚点 8 条直取；RF-002 入表；R1 转后续 Layer-1 待办 |
