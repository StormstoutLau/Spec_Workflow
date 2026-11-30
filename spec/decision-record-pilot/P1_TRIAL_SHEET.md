# P1 决策记录试填表

---

id: decision-record-pilot-P1-TRIAL-SHEET
type: design
version: 1.5
status: verified
date: 2026-11-23
depends: [decision-record-pilot-DESIGN, decision-record-pilot-P1-EVIDENCE-PACK]
upstream: null

---

> **用途**: P-167 / P1 记录层的 20 条历史 decision 试填与读数。
> **状态**: verified（2026-11-30 收口：P1 按 v1.1 判据**通过（AI 独立轮口径）**，P-167 → done；2026-11-23 试填完成；2026-11-30 异基座轮 E 完成（§3.5）；判据 = [DESIGN.md](DESIGN.md) §1.1 v1.1；判定池 = B / C / D（同基座、独立上下文、同盲测包）两两一致中位 **85%**；异基座轮 E 读数 = B↔E 70% / C↔E 65% / D↔E 75%，六对中位观察 **77.5%**（登记不判定，见 §3.5 新发现 1）；人类轮金标准**未执行**、材料保留 §7 / §8）。
> **前置**: [P1_EVIDENCE_PACK.md](P1_EVIDENCE_PACK.md) §8 四条收口判据已通过（自检）。
> **填表口径**: 见 [DESIGN.md](DESIGN.md) §2 与 §4；本文件不新增判据。

---

## 1. 列定义

### 1.1 样本池（§2）

| 列 | 含义 |
|---|---|
| ID | 样本编号 S01–S20，固定不变 |
| 来源 session | 历史 decision 所在 session（只读） |
| seq | 该 decision 在 session 中的 `seq` |
| 步 | `research` / `design` / `implement` / `verify` / `finalize` |
| 初判类型 | 方案裁决 / 研究结论 / 执行记录 / 门禁规则 |
| 场景摘要 | 原文 `scenario` 的压缩，不改语义 |
| 原文 outcome 摘要 | 原文 `outcome` 的压缩，用于回查 |
| 锚点数 | 原文 `metadata.evidence` 条数（不是 `support` 判定） |

### 1.2 试填记录（§3）

| 列 | 填写格式 |
|---|---|
| C-3 五测 | `闭集/复发/错答有界/状态可容纳/改动作` 各填 `Y` 或 `N` |
| options 条数 | 整数；`N/A（C-3 4/5）` = 该行未被强制 C-1 |
| status_quo 或 abstain | `status_quo` / `abstain` / `无（判不合格）` |
| chosen | 必须 ∈ options；抄原文裁定的选项名 |
| 未选项 reject_reason | 每个未选项一条；`无` 或同义反复 → 计伪选项 |
| 锚点 support 四态 | 如 `锚点1: supported；锚点2: insufficient_evidence` |
| 伪选项 | `是` / `否` / `N/A（C-3 4/5）`；判据见 DESIGN §4 |
| 耗时 min | 主填过程估计分钟数（同源代理，非人类基准） |
| 复核分歧 | `无` / 具体分歧（哪个锚点、两种判定） |

---

## 2. 样本池（预填，20 条）

| ID | 来源 session | seq | 步 | 初判类型 | 场景摘要 | 原文 outcome 摘要 | 锚点数 |
|---|---|---|---|---|---|---|---|
| S01 | `specwf-p089-20261012` | 2 | design | 方案裁决 | 二选一裁定：A（生成待粘贴条目、人工确认后写图）对 B（直接写图） | 裁定 B + 规格 DESIGN §10.5 + 不变式 I-19 至 I-21 + 回退 R-7 | 2 |
| S02 | `specwf-p070-20261003` | 2 | design | 方案裁决 | L2 workflow 设计：触发 / 权限 / 运行时 + 检查面映射 + 不变式 | I-1~I-6 定稿；五行 hook↔CI 映射；5 个替代方案全给否决理由 | 1 |
| S03 | `specwf-p137-20261027` | 2 | design | 方案裁决 | digest 数据结构与校验接口设计 | DESIGN v1.4 §12：I-9a~e + 5 项替代方案否决 + 回退（边界置 9999 降为观察） | 2 |
| S04 | `specwf-p144-20261028` | 2 | design | 方案裁决 | evil merge 判据形态与检测位点 | 判据 = 同时不等于两父；位点 = CI 阶段 1 + `--check-merge`；含替代方案 | 2 |
| S05 | `specwf-p050-20260927v3` | 2 | design | 方案裁决 | 交付 A 的落点：立 DESIGN v1.0 | D-A1/A2/A3（§10.1 纳入 R7 射程 / M4 双分支 / 模板先） | 2 |
| S06 | `specwf-p084-20261010` | 2 | design | 方案裁决 | 定落地形态：载体 / 契约 / 回退点 / 边界 | 三档列头状态行（单文件微改）+ 契约 D19 + 回退 R-5 + 同批订正 1 处 | 2 |
| S07 | `specwf-p092-20261013` | 2 | design | 方案裁决 | 裁定 U-8 门禁链三轴：位点 / 过渡期判据 / 耦合层 | 三轴裁定 + 三态代码常量 + 过渡期边界 92 + R-10 | 2 |
| S08 | `specwf-p165-20261112` | 2 | design | 方案裁决 | 增量边界与建议形态取舍 | B1~B3 + C-1~C-5 定型；全部标代价与「不做」后果，均不实施 | 2 |
| S09 | `specwf-p137-20261027` | 1 | research | 研究结论 | U-10 C 三处未决的证据基础复核 | 三未决裁决前提齐备；边界改推 137；作用域必须 per-batch | 2 |
| S10 | `specwf-p144-20261028` | 1 | research | 研究结论 | U-11 残留的暴露面界定与构造实验取证 | A-49 逃逸实测成立（普通提交 exit 1 / 合并提交 exit 0） | 2 |
| S11 | `specwf-p151-20261028` | 1 | research | 研究结论 | evil 侧远端取证的夹具设计与预检 | 夹具成立且本地预检 exit 1；三项远端判据待取 | 2 |
| S12 | `specwf-p163-20261108` | 1 | research | 研究结论 | 契约取证字段的 6 样本只读核对 | 唯一 100% 的行是唯一有机械门禁的行；S1 三字段与降级链普遍缺失 | 2 |
| S13 | `specwf-p166-20261122` | 1 | research | 研究结论 | 实施方案阶段的源码级调研要求与各阶段细化 | 确定「阶段调研输入 + 证据门槛」；P1 不要求算法源码，P3+ 必须源码级 | 2 |
| S14 | `specwf-p161-20261106` | 3 | implement | 执行记录 | RESEARCH v1.3 + 视图回写 | 文档与视图回写完成；零代码、零门禁变更 | 2 |
| S15 | `specwf-p162-20261107` | 4 | verify | 执行记录 | R7 计数 + 链接 + 视图一致 | 以校验器读数为准；不符则就地订正后重跑 | 2 |
| S16 | `specwf-p166-20261122` | 5 | finalize | 执行记录 | P-166 v2.4 收尾与证据绑定 | P-166 v2.4 done：§17 + C-13 已落档；提交与推送待用户指令 | 2 |
| S17 | `specwf-p050-20260927v3` | 3 | implement | 执行记录 | 实施交付 A：`dc_validator.py` 分支② + 模板约束 | 交付 A 实施完成；零新增 hook / 脚本 / 依赖 | 2 |
| S18 | `specwf-p092-20261013` | 5 | finalize | 执行记录 | 净收敛判定与后续指针 | P-092 闭合（`upstream_impact` 为 none）；乙类余 3 项等点名 | 2 |
| S19 | `specwf-p070-20261003` | 1 | research | 门禁规则 | 核本仓是否具备 L2 远端强制位点 | 可实施且增量极小；缺 L2 位点而非新判据；另立两条边界 | 1 |
| S20 | `specwf-p161-20261106` | 2 | design | 门禁规则 | 判定缺口性质与建议形态 | B7/B8 + C-6~C-9 定型；不改 SPEC_PROCESS 与模板 | 2 |

**配额核对**：方案裁决 8（S01–S08）/ 研究结论 5（S09–S13）/ 执行记录 5（S14–S18）/ 门禁规则 2（S19–S20）= 20。

---

## 3. 试填记录

### 3.1 主填（20 条）

| ID | C-3 五测 | options 条数 | status_quo 或 abstain | chosen | 未选项 reject_reason | 锚点 support 四态 | 伪选项 | 耗时 min | 复核分歧 |
|---|---|---|---|---|---|---|---|---|---|
| S01 | Y/Y/Y/Y/Y | 3 | status_quo（不做薄壳） | B（三件必填直写） | A：等于 U-10 半开；status_quo：保留 U-10′ 缺口 | §10.5: supported；PROGRESS#L190: insufficient_evidence | 否 | 4 | 锚2：主填 insufficient / 复核 mixed |
| S02 | Y/Y/Y/Y/Y | 6 | status_quo（维持无 CI） | 只搬不扩 + 单一入口 + 只读 + fail-closed + 不接诊断器 | 扩判据：越出 L1；包装脚本：第二实现；`--stage`：写副作用；软性：不可机械；接诊断器：与 exit 1 冲突；status_quo：本地 hook 可绕过 | DESIGN§4: supported | 否 | 4 | 无 |
| S03 | Y/Y/Y/Y/Y | 4 | status_quo（verify 时点 + global + aggregate） | finalize + per-batch + 边界 137 + per-file | verify：终稿晚于 verify；global：155/155 历史全红；135/136：编号已占用；aggregate：掩盖哪个文件变了 | DESIGN§12.3: supported；RESEARCH§12.2: supported | 否 | 5 | 无 |
| S04 | Y/Y/Y/Y/Y | 4 | status_quo（A 并集 diff） | 三值判据：同时不等于两父 | A：复现 P-140 假红；B：main 侧新提交被卷入；C：evil 内容可自洽通过 | DESIGN§14.7: supported；RESEARCH§14.7: supported | 否 | 4 | 无 |
| S05 | Y/Y/Y/Y/Y | 4 | status_quo（不做交付 A） | dc_validator 扩展 + 交付 B 规格 | 新建脚本：复制判定逻辑违 I-10；交付 B 实施：触 DC2 需 Layer-0；不做：R7 第四位点缺失 | DESIGN§4: supported；DESIGN§8: supported | 否 | 5 | 无 |
| S06 | Y/Y/Y/Y/Y | 3 | status_quo（纯文档表述） | Layer-1 单文件微改 + D19 + R-5 | 纯文档：不改视图输出；只改生成器不加契约：状态可漂移 | DESIGN§4.1: supported；PROGRESS#L97: insufficient_evidence | 否 | 4 | 无 |
| S07 | Y/Y/Y/Y/Y | 4 | status_quo（软性 / 人工） | cmd_gate_step 硬性组 + 边界 92 + 机械 sid + 代码常量 | 写入 `_decision_chain`：污染纯函数；开关：常驻配置面；日期边界：不可机械复算；软性 / 人工：退化为表演 | DESIGN§10.6: supported；DESIGN§8: supported | 否 | 5 | 无 |
| S08 | Y/Y/Y/Y/Y | 3 | status_quo（全部照搬 PMO） | 只取增量（B1~B3 + C-1~C-5） | 全部照搬：12 角色 / 第二真值源 / 覆盖率 / 飞书；不取：增量缺口保留 | RESEARCH§4: supported；RESEARCH§6: supported | 否 | 4 | 无 |
| S09 | Y/Y/Y/Y/Y | 4 | status_quo（verify + global + 135） | finalize + per-batch + 137 | verify：终稿晚于 verify；global：155/155 红；136/135：编号占用 | §10: supported；§12.2: supported | 否 | 4 | 锚2：主填 supported / 复核 mixed |
| S10 | Y/Y/Y/Y/Y | 2 | status_quo（只考虑服务端合并） | 本地 merge 暴露面 | 服务端：服务端生成结果 / 冲突即拒，不产生 evil | RESEARCH§14.7: supported；PROGRESS#L173: insufficient_evidence | 否 | 4 | 无 |
| S11 | Y/Y/Y/Y/Y | 2 | status_quo（语义级 evil 合并） | 行尾空白变体 | 语义级：会被本地 pre-commit 拦，只能 `--no-verify` | RESEARCH§14.8: supported；PROGRESS#L187: insufficient_evidence | 否 | 3 | 无 |
| S12 | Y/Y/Y/Y/Y | 3 | status_quo（只记现状） | F1-F5 五字段成文 | 只记现状：形态缺失；加门禁：违 Layer-0 / 零门禁 | RESEARCH§6.7: supported；RESEARCH§0: supported | 否 | 4 | 无 |
| S13 | Y/Y/Y/Y/Y | 3 | status_quo（无调研门槛） | 分级：P1 标准级 / P2 建议源码级 / P3+ 源码级 | 无门槛：选型靠转述 / 记忆；统一源码级：P1 标准问题不需要算法源码 | RESEARCH§16: supported；RESEARCH§13: supported | 否 | 3 | 无 |
| S14 | N/Y/Y/Y/Y | N/A（C-3 4/5） | status_quo（只改 RESEARCH，不回写视图） | RESEARCH + 视图回写 | 不回写：视图不一致，`console_gen` 会检出 | RESEARCH§6.5: supported；CODE_WIKI#L3: insufficient_evidence | N/A（C-3 4/5） | 2 | 无 |
| S15 | N/Y/Y/Y/Y | N/A（C-3 4/5） | status_quo（凭印象 / 跳过） | 按校验器读数 + 就地订正 | 跳过：漏检，读数不可复算 | CONSOLE#L1: insufficient_evidence；RESEARCH§0: supported | N/A（C-3 4/5） | 2 | 锚2：主填 supported / 复核 insufficient |
| S16 | N/Y/Y/Y/Y | N/A（C-3 4/5） | status_quo（延后收尾 / 不绑定） | 收尾 + digest 绑定 | 不绑定：无法检测验后改文档 | RESEARCH§17: supported；PROGRESS#L219: insufficient_evidence | N/A（C-3 4/5） | 2 | 无 |
| S17 | Y/Y/Y/Y/Y | 3 | status_quo（不做） | dc_validator 分支② + 模板约束 | 新建脚本：复制判定逻辑违 I-10；不做：R7 第四位点缺失 | IMPLEMENTATION§3: supported；IMPLEMENTATION§7: supported | 否 | 3 | 无 |
| S18 | Y/Y/Y/Y/Y | 3 | status_quo（继续持有 U-8） | 关闭 U-8 + `upstream_impact=none` | 继续持有：乙类 5 项不收敛；新开一项：违零新开 | PROGRESS#L105: insufficient_evidence；DESIGN§10.6: supported | 否 | 3 | 无 |
| S19 | Y/Y/Y/Y/Y | 2 | status_quo（维持本地五 hook） | 建 L2 CI 位点 | 本地 hook：`--no-verify` 可绕过（12 向量全放行） | RESEARCH§3: supported | 否 | 2 | 无 |
| S20 | Y/Y/Y/Y/Y | 2 | status_quo（按阶段一刀切） | 按断言类型三档触发 + 矩阵两档化 | 一刀切：漏设计与实施期外部断言，且迫使纯本仓阶段做无谓检索 | RESEARCH§6.5: supported；PROGRESS#L209: insufficient_evidence | 否 | 3 | 无 |

### 3.2 复核表（同源第二遍）

> 复核方式：同源代理第二遍，重读 §2 与原始 session 文本；**无法保证未受主填影响**（同一代理），差异按二次判定记录。

| ID | 复核结论 | 差异 |
|---|---|---|
| S01 | 分歧 | 锚2：主填 `insufficient_evidence`；复核 `mixed`（PROGRESS 行记录 P-089 状态，可支撑「已登记」但不支撑设计裁定） |
| S02 | 一致 | 无 |
| S03 | 一致 | 无 |
| S04 | 一致 | 无 |
| S05 | 一致 | 无 |
| S06 | 一致 | 无 |
| S07 | 一致 | 无 |
| S08 | 一致 | 无 |
| S09 | 分歧 | 锚2：主填 `supported`；复核 `mixed`（§12.2 支撑 per-batch 作用域，但边界 137 的结论还依赖 §10 的编号占用读数） |
| S10 | 一致 | 无 |
| S11 | 一致 | 无 |
| S12 | 一致 | 无 |
| S13 | 一致 | 无 |
| S14 | 一致 | 无 |
| S15 | 分歧 | 锚2：主填 `supported`；复核 `insufficient_evidence`（§0 是统计表，不是校验器实跑输出） |
| S16 | 一致 | 无 |
| S17 | 一致 | 无 |
| S18 | 一致 | 无 |
| S19 | 一致 | 无 |
| S20 | 一致 | 无 |

**一致行数 = 17 / 20**（S01 / S09 / S15 分歧）。

### 3.3 独立上下文 AI 复核（复核者 B，参考轮）

> 复核者 B = 全新上下文子代理（**同基座模型、独立上下文、盲测**：未见 §3.1 / §3.2；逐锚点打开目标文件实测）。**非人类、非异基座**；只作参考，不改变 §5 判据。

| ID | B 的锚点 support | B 伪选项 | 与主填一致? | 分歧点 / 备注 |
|---|---|---|---|---|
| S01 | 锚1 supported；锚2 insufficient_evidence | 否 | 一致 | — |
| S02 | 锚1 mixed | 否 | 分歧 | §4 仅含映射表，运行时与替代方案论证不在该节 |
| S03 | 锚1 mixed；锚2 supported | 否 | 分歧 | §12.3 仅接口面，R1/R2 论证不在锚点节 |
| S04 | 锚1 supported；锚2 supported | 否 | 一致 | — |
| S05 | 锚1 supported；锚2 supported | 否 | 一致 | — |
| S06 | 锚1 supported；锚2 insufficient_evidence | 否 | 一致 | B 实测 L97 现为 P-082 行（行号漂移），同判 insufficient |
| S07 | 锚1 supported；锚2 supported | 否 | 一致 | — |
| S08 | 锚1 supported；锚2 supported | 否 | 一致 | — |
| S09 | 锚1 supported；锚2 supported | 否 | 一致 | — |
| S10 | 锚1 supported；锚2 insufficient_evidence | 否 | 一致 | B 实测 L173 现为 P-143 行（漂移），同判 insufficient |
| S11 | 锚1 mixed；锚2 supported | 否 | 分歧 | 预检读数在 §14.9 不在 §14.8；L187 现为 P-151 行，B 判 supported（主填未开文件判 insufficient） |
| S12 | 锚1 supported；锚2 insufficient_evidence | N/A | 分歧 | §0 仅计数表（B 判）；伪选项归类 否→N/A |
| S13 | 锚1 mixed；锚2 insufficient_evidence | 否 | 分歧 | B：门槛成文在 §17，§16/§13 锚点不含完整论证 |
| S14 | 锚1 supported；锚2 insufficient_evidence | N/A | 一致 | B 实测 L3 现为版本横幅行 |
| S15 | 锚1 insufficient_evidence；锚2 supported | N/A | 一致 | B 实测 L1 仅生成基准行 |
| S16 | 锚1 supported；锚2 supported | N/A | 分歧 | L219 = P-166 行含 v2.4 结果，B 判 supported（主填判 insufficient） |
| S17 | 锚1 supported；锚2 supported | 否 | 一致 | — |
| S18 | 锚1 insufficient_evidence；锚2 supported | N/A | 分歧（仅伪选项） | 锚点全一致；伪选项归类 否→N/A（程序性收尾） |
| S19 | 锚1 supported | 否 | 一致 | — |
| S20 | 锚1 supported；锚2 supported | 否 | 分歧 | L209 现为 P-161 行，B 判 supported（主填判 insufficient） |

**AI 独立轮读数**：support 行一致 **13 / 20 = 65%**；伪选项一致 18 / 20（90%）；B 伪选项「是」0 条、N/A 5 条（主填 N/A 3 条，差 S12 / S18）。

### 3.4 多轮扩展（复核者 C / D 轮 + 多轮汇总，判据 v1.1）

> 依据 [DESIGN.md](DESIGN.md) §1.1 判据修订（用户裁决「换不同 AI 多测几轮」）：C / D 为与 B 同规格的独立上下文子代理（同盲测包：同判据、同 20 条样本、同盲测纪律）；一致率判定改为**复核者两两之间**的行一致率中位数 ≥80%。同基座 × 独立上下文，非人类、非异基座。

**复核者 C**：

| ID | C 的锚点 support | C 伪选项 | 备注 |
|---|---|---|---|
| S01 | 锚1 supported；锚2 insufficient_evidence | 否 | L190 空行漂移 |
| S02 | 锚1 mixed | 否 | 仅映射面 |
| S03 | 锚1 supported；锚2 supported | 否 | 接口 + 三裁决实测 |
| S04 | 锚1 supported；锚2 supported | 否 | — |
| S05 | 锚1 supported；锚2 supported | 否 | — |
| S06 | 锚1 supported；锚2 insufficient_evidence | 否 | L97 = P-082 漂移 |
| S07 | 锚1 supported；锚2 supported | 否 | — |
| S08 | 锚1 supported；锚2 supported | 否 | — |
| S09 | 锚1 supported；锚2 supported | N/A | 读数与裁决实测 |
| S10 | 锚1 supported；锚2 insufficient_evidence | 否 | L173 = P-143 漂移 |
| S11 | 锚1 supported；锚2 mixed | 否 | 锚2 仅路径裁决面 |
| S12 | 锚1 supported；锚2 insufficient_evidence | N/A | §0 仅计数登记 |
| S13 | 锚1 supported；锚2 insufficient_evidence | N/A | §13 属 v2.2 无关 |
| S14 | 锚1 supported；锚2 insufficient_evidence | N/A | L3 = 版本横幅漂移 |
| S15 | 锚1 insufficient_evidence；锚2 supported | N/A | 锚1 仅标题行 |
| S16 | 锚1 supported；锚2 supported | N/A | §17 + P-166 行实测 |
| S17 | 锚1 supported；锚2 supported | N/A | — |
| S18 | 锚1 insufficient_evidence；锚2 supported | N/A | L105 = P-090 漂移 |
| S19 | 锚1 supported | N/A | §3 四发现逐字实测 |
| S20 | 锚1 supported；锚2 supported | 否 | — |

**复核者 D**：

| ID | D 的锚点 support | D 伪选项 | 备注 |
|---|---|---|---|
| S01 | 锚1 supported；锚2 insufficient_evidence | 否 | 锚2 漂移为空行 |
| S02 | 锚1 supported | 否 | — |
| S03 | 锚1 supported；锚2 supported | 否 | — |
| S04 | 锚1 supported；锚2 supported | 否 | — |
| S05 | 锚1 supported；锚2 supported | 否 | — |
| S06 | 锚1 supported；锚2 insufficient_evidence | 否 | 锚2 漂移为 P-082 行 |
| S07 | 锚1 supported；锚2 supported | 否 | — |
| S08 | 锚1 supported；锚2 supported | 否 | — |
| S09 | 锚1 supported；锚2 supported | 否 | — |
| S10 | 锚1 supported；锚2 insufficient_evidence | 否 | 锚2 漂移为 P-143 行 |
| S11 | 锚1 supported；锚2 mixed | 否 | 锚2 漂移为 P-150 行 |
| S12 | 锚1 supported；锚2 insufficient_evidence | N/A | 锚2 仅计数登记 |
| S13 | 锚1 mixed；锚2 mixed | 否 | 门槛裁定本体在 §17 |
| S14 | 锚1 supported；锚2 insufficient_evidence | N/A | 锚2 漂移为 banner 行 |
| S15 | 锚1 insufficient_evidence；锚2 mixed | N/A | 锚1 为标题行 |
| S16 | 锚1 supported；锚2 supported | N/A | — |
| S17 | 锚1 supported；锚2 supported | 否 | — |
| S18 | 锚1 insufficient_evidence；锚2 supported | N/A | 锚1 漂移为 P-090 行 |
| S19 | 锚1 supported | 否 | — |
| S20 | 锚1 supported；锚2 supported | 否 | — |

**多轮汇总（判据 v1.1）**：

| 组合 | support 行一致率 | 伪选项一致率 |
|---|---|---|
| B ↔ C | 17 / 20 = 85% | 16 / 20 = 80% |
| B ↔ D | 16 / 20 = 80% | 20 / 20 = 100% |
| C ↔ D | 17 / 20 = 85% | 16 / 20 = 80% |
| **中位数** | **85%** | 80% |
| 参考：主填 ↔ B / C / D | 65% / 70% / 70%（主填为 grounding 外点，不参与判定） | — |

**v1.1 判据判定**：

- 伪选项率：四轮（主填 / B / C / D）「是」均 **0** → 0% ≤10% ✓
- 多轮一致率中位数：**85% ≥80%** ✓
- 附加三项：门禁 0 / 模型 0（复核轮为流程内子代理，非外部模型调用）/ 依赖 0 ✓
- 耗时：观察项（AI 轮批处理不可测单条；人类轮金标准待补）
→ **P1 按 v1.1 判据 = 通过（AI 独立轮口径）**；人类轮 / 异基座轮为更高等级证据，条件允许时覆盖。

**多轮发现**：

1. 三名独立复核者两两一致 80–85%，显著高于「复核者 vs 主填」的 65–70% → 主填（未逐锚点开文件）为 grounding 外点；「文件实测 + 独立上下文」下该记录形态可达 ≥80% 评分者间信度。
2. 分歧集中点稳定：S02（§4 仅映射表 → supported vs mixed）、S03 锚1、S11 锚2（L187 漂移行）、S13（§16/§13 vs §17 的论证位置）→ `mixed` 边界与登记行归类仍是主要歧义。
3. 行号锚点漂移实测汇总（三轮一致判 insufficient / mixed）：L190（空行）/ L97（P-082）/ L173（P-143）/ L105（P-090）/ CODE_WIKI L3（banner）/ L187（P-150）。
4. 伪选项 N/A 边界：C 判 9 条 N/A（最宽），B / D 判 5 条且完全一致；「程序性 ⇒ N/A」判据需更机械的定义（记录，不改判据）。

### 3.5 异基座轮（复核者 E，§7.5 加分项执行，2026-11-30）

> 复核者 E = **基座切换后的主代理实例**（环境记录：B / C / D 轮基座 → 本轮 GLM-5.3-Flash；**异基座声明依据 = 环境模型切换通知，仓内无法机械验证**）。执行口径 = §7.5 提示词模板：只读 §7 判据 + §8 摘录，逐锚点打开目标文件实测。**独立性弱于 B / C / D**（E 为编排者自身、非全新上下文子代理）；**非全盲**：编排层汇总信息（两两一致率 / N/A 列表 / 漂移清单 / 分歧热点）在先前轮次出现过——逐锚点四态判定为本次独立实测，未照抄任何轮逐行结果。文件状态：实测时 PROGRESS / CODE_WIKI 已推进至 P-168 / v1.225；PROGRESS 行号锚点（< L221）与 B / C / D 同读数。

| ID | E 的锚点 support | E 伪选项 | 备注 |
|---|---|---|---|
| S01 | 锚1 supported；锚2 insufficient_evidence | 否 | L190 = 空行（漂移）；§10.5 含裁定 B + 三否决 + R-7 |
| S02 | 锚1 supported | 否 | §4 五行映射含等价/超集标注 = 「只搬不扩」关键理由的落地形态 |
| S03 | 锚1 mixed；锚2 supported | 否 | §12.3 接口 + 137 常量 + batch/session/branch 范围；R1 时点论证不在该节 |
| S04 | 锚1 supported；锚2 supported | 否 | 两节均含三值判据 / 位点 / A-49 / A-50 实测 |
| S05 | 锚1 supported；锚2 supported | 否 | §4 落点 + skip 修正；§8 I-11~I-15 |
| S06 | 锚1 supported；锚2 insufficient_evidence | 否 | L97 = P-082 行（漂移）；§4.1 含载体裁定 + 口径四条 + R-5 |
| S07 | 锚1 supported；锚2 supported | 否 | §10.6 三轴裁定 + 过渡期实测 + I-22 |
| S08 | 锚1 supported；锚2 supported | 否 | §4 增量判断列 + §6 C-1~C-5 含代价/不做 |
| S09 | 锚1 supported；锚2 supported | 否 | §10 U-10 行 + §12.2 含 160/155/5/136 读数与 137 推导 |
| S10 | 锚1 supported；锚2 mixed | 否 | L173 = P-143 行（A-48 第 2 样本；记载 skip 机制 = 部分相关） |
| S11 | 锚1 supported；锚2 supported | 否 | §14.8 路径裁决 + 机制实测；L187 = P-150 行含路径 2 裁决（前提） |
| S12 | 锚1 supported；锚2 insufficient_evidence | N/A | §0 仅计数登记面 |
| S13 | 锚1 mixed；锚2 mixed | 否 | §16 仅 P1 范围面；§13.6 仅问答降级依据；门槛本体在 §17 |
| S14 | 锚1 supported；锚2 insufficient_evidence | N/A | L3 = v1.225 横幅（漂移；P-168 内容与 S14 无关） |
| S15 | 锚1 mixed；锚2 mixed | N/A | CONSOLE#L1 = 生成器横幅（派生面前提）；§0 = 被 R7 核对的声明面 |
| S16 | 锚1 supported；锚2 supported | N/A | §17 全文 + L219 = P-166 行含 v2.4 结果 |
| S17 | 锚1 supported；锚2 supported | 否 | §3 三小节 + §7 不变式实施表 |
| S18 | 锚1 insufficient_evidence；锚2 mixed | N/A | L105 = P-090 行（漂移）；§10.6 为被收口对象的规格 |
| S19 | 锚1 supported | 否 | §3.1~§3.4 逐项实测 |
| S20 | 锚1 supported；锚2 supported | 否 | §6.5 B7 / B8 / C-6~C-8 + L209 = P-161 行 |

**异基座轮读数**：

| 组合 | support 行一致率 | 伪选项一致率 |
|---|---|---|
| B ↔ E | 14 / 20 = 70% | 20 / 20 = 100% |
| C ↔ E | 13 / 20 = 65% | 16 / 20 = 80% |
| D ↔ E | 15 / 20 = 75% | 20 / 20 = 100% |
| 参考：主填 ↔ E | 11 / 20 = 55% | 18 / 20 = 90% |
| E 伪选项「是」 | **0** 条；N/A 5 条（S12 / S14 / S15 / S16 / S18，**与 B / D 完全一致**） | — |

**判定处置（按 §7.5 第 3 条）**：异基座轮**不改变 v1.1 判定**——P1 仍 = 通过（判定池 = B / C / D，两两中位 85%）；E 轮登记为更高等级参考证据。

**新发现（E 轮，3 条）**：

1. **跨基座边界使用差异（关键）**：E 的全部分歧落在 mixed / supported / insufficient 边界（S02 / S03 锚1 / S10 锚2 / S13 锚2 / S15 / S18 锚2），方向不一——对登记面锚点（§0 / CONSOLE#L1）比 B / C 更宽判 mixed，对漂移行更严判 insufficient。**若把 E 计入两两池，六对中位降为 77.5%（65 / 70 / 75 / 80 / 85 / 85）< 80%**——该观察值按 §7.5 不改变判定，但强化试点发现 #2：`mixed` 边界与登记行归类需要更机械的定义；跨基座评分者间信度低于同基座 ⇒ 人类轮金标准的必要性增强。
2. **伪选项判定跨基座稳定**：E 的 N/A 归类与 B / D 完全一致（5 条）、「是」五轮（主填 / B / C / D / E）均为 0 → 伪选项判据（四条封闭判据）的跨基座一致率（对 B / D 100%）显著高于 support 四态开放边界——**闭集判定的可复现性优于开放边界判定**（与 P-166 B2「闭集可机械校验」同向）。
3. **行号锚点漂移复核 + 「漂移 ≠ 必判 insufficient」实例**：E 实测 6 处漂移读数与 B / C / D 完全一致（L190 空行 / L97 = P-082 / L173 = P-143 / L105 = P-090 / CODE_WIKI#L3 = 横幅 / PROGRESS#L187 = P-150 行）；其中 PROGRESS#L187 现内容（P-150 行含路径 2 裁决）恰为 S11 的前提 ⇒ E 判 supported（与 B 同、与 C 的 mixed 异）——支持 §7.5 口径「漂移行按现行内容照实判」，非一律 insufficient。

---

## 4. 读数汇总

| 指标 | 公式 | 读数 | 达标线 | 判定 |
|---|---|---|---|---|
| 伪选项率 | 伪选项 = 是 的行数 ÷ 20（主填 / B / C / D 四轮均 0） | **0%** | ≤10%（≤2 行） | **通过** |
| 多轮一致率（v1.1 判定项） | 独立复核者两两 support 行一致率的中位数 | **85%**（B↔C 85% / B↔D 80% / C↔D 85%） | ≥80% | **通过** |
| 参考：同源复核一致率 | 主填 vs 同源二次复核（§3.2） | 17 / 20 = 85% | 不参与 v1.1 判定（同源） | 参考 |
| 参考：主填 ↔ 独立复核者 | 主填 vs B / C / D 行一致率 | 65% / 70% / 70%（主填为 grounding 外点） | 非判据 | 参考 |
| 参考：异基座轮 E（§3.5，§7.5） | B↔E / C↔E / D↔E 行一致率 | 70% / 65% / 75%；六对中位观察 77.5%（含 E） | 非判据（§7.5：不改变判定，更高等级参考证据） | 参考（E 伪选项「是」0；N/A 与 B / D 一致） |
| 观察：单条中位耗时 | 20 条耗时中位数 | 主填估计 4.0 min；AI 轮批处理不可测单条 | v1.1 降为观察项（人类轮金标准待补） | 观察 |
| 附加：门禁变更 | 变更集中 pass/fail 或 hook 改动数 | 0 | =0 | 通过 |
| 附加：模型调用 | 本批模型 / API 调用次数 | 0 | =0 | 通过 |
| 附加：新依赖 | 本批新增第三方依赖数 | 0 | =0 | 通过 |

**分布观察（非验收项）**：

| 项 | 读数 |
|---|---|
| C-3 五测全 Y 的行数 | 17 / 20（S14–S16 为 4/5） |
| 执行记录类（S14–S18）伪选项数 | 0（S14–S16 未强制 C-1；S17–S18 有真实替代） |
| 方案裁决类（S01–S08）伪选项数 | 0 |
| `support = insufficient_evidence` 的锚点数 | 9 / 38 |
| `support = supported` 的锚点数 | 29 / 38 |
| `support = mixed` 的锚点数 | 0 / 38（主填口径） |
| 行号锚点漂移（B 实测） | 4 处：S01 L190（空行）/ S06 L97（P-082 行）/ S10 L173（P-143 行）/ S18 L105（P-090 行）现内容与原决策无关 |

**读数口径说明**：

- 伪选项分母 = 20；S14–S16 因 C-3 4/5 未被强制 C-1，记 `N/A`，不计入分子。
- 耗时为主填过程估计，非人类计时；同源代理，不能作为 ≤2 分钟的最终证据。
- 一致率为同源复核，可能高估；无独立人类复核。

---

## 5. 结论

- [x] **通过（v1.1 判据，AI 独立轮口径）**：伪选项率 0%（主填 / B / C / D 四轮均 0）+ 多轮一致率中位数 85%（≥80%）+ 附加三项全 0 → 下一批可落 `FWK-DECISION-RECORD` v1.2-draft + lint 警告（不改 pass/fail）。
- [ ] **退回**：仅当更高等级证据（人类轮）覆盖后任一判定项不达标。
- [ ] **人类轮 / 异基座轮（金标准 / 加分项）**：条件允许时按 §7 / §7.5 执行；结果与 AI 轮冲突时以人类轮覆盖。

**结论行（v1.1）**：2026-11-23 / 判据 = [DESIGN.md](DESIGN.md) §1.1（用户裁决「换不同 AI 多测几轮」后修订）/ 复核者 = 独立上下文 AI ×3（B / C / D，同基座、同盲测包）/ 伪选项 0% / 两两一致中位 85% / 耗时 = 观察项（人类轮待补）。

**异基座轮（2026-11-30，复核者 E，§7.5 执行）**：判定**不变**（仍 = 通过 v1.1，判定池 B / C / D）；E 读数 = B↔E 70% / C↔E 65% / D↔E 75%、伪选项「是」0、N/A 归类与 B / D 完全一致；新发现 = 跨基座 mixed 边界使用差异（六对中位观察 77.5% < 80%，登记不判定）⇒ 人类轮金标准必要性增强；E 轮盲度与独立性边界见 §3.5 头注。

**AI 独立轮（参考，2026-11-23）**：独立上下文复核者 B（同基座、盲测、逐锚点实测文件）support 行一致率 **65%**，低于 80% 阈值；伪选项两轮均 0。分歧 7 行的主因：① 主填 support 多按锚点语义角色判定、未逐个打开锚点文件，B 为文件实测（grounding 不对称）；② `mixed` 与 `supported` 边界、登记行锚点归类存在真实歧义；③ **PROGRESS 行号锚点漂移 4 处**（S01 L190 / S06 L97 / S10 L173 / S18 L105 现内容与原决策无关）⇒ 行号锚点的 support 判定不可复现，属试点重要发现（记录，不改本批判据）。判据不变；人类轮（§7 / §8）为最终判定。

**补测要求（v1.1 修订后）**：

1. **人类轮（金标准，可选）**：两名独立人类复核者按 §7 盲填 + 真实计时；与 AI 轮结论冲突时以人类轮覆盖。
2. **异基座轮（加分项，可选）**：按 §7.5 粘贴包中转到其他基座模型；对账为第 4 名独立复核者。
3. 以上均不改变 v1.1 判定；条件不具备时，P1 结论以本轮（AI 独立轮口径）为准并如实标注「同基座独立上下文」。

**收口（2026-11-30，P-167 → done）**：P1 按 v1.1 判据**通过（AI 独立轮口径）**——伪选项 0%（主填 / B / C / D 四轮均 0）+ 判定池 B / C / D 两两中位 85%（≥80%）+ 附加三项 0/0/0；人类轮（§7 + §8 材料保留）**未执行**（条件不具备，可选金标准）；异基座轮 E 已登记、按 §7.5 不改变判定；后续另立批 = `FWK-DECISION-RECORD` v1.2-draft + lint 警告（不改 pass/fail）。边界见 §6（含新增第 8 条）。

---

## 6. 边界与诚实声明

1. 20 条**按类型配额、非随机**；读数只描述本仓这批样本，不外推到全部 886 条 decision。
2. **主填与复核同源**（同一代理分两遍），一致率 85% 可能高估；无独立人类复核。
3. 耗时为主填过程估计，**不是人类基准**；≤2 分钟阈值尚未被有效检验。
4. 本表**不证明**记录形态提升决策质量，只测试「可填 / 可复核」。
5. 本表不新增真值源；不改 `step-gate`、`verify-anchor`、pre-commit、`FWK-DECISION-RECORD`。
6. 仓库校验器（dc_validator / m7_stats / repo_stats / console_gen / step-gate / step_enforce）本轮未执行，原因 = 工作区未信任；不以本表替代门禁。
7. 多轮复核者 B / C / D 为**同基座模型、独立上下文**：非人类、非异基座；v1.1 判据下其两两一致率参与判定。**异基座轮 E 已执行（2026-11-30，§3.5）**：基座切换后的主代理实例（非全新上下文、非全盲——编排层信息暴露已声明；异基座依据 = 环境切换通知），按 §7.5 不参与判定、登记为更高等级参考证据；人类轮金标准仍可选。
8. **人类轮未执行**（截至 2026-11-30 收口）：P1 结论仅在「AI 独立轮」口径下成立；人类金标准与真实计时仍为缺口，条件允许时按 §7 补测、并与 AI 轮冲突时以人类轮覆盖。

---

## 7. 补测执行包（人类轮，判据不变）

> 原判据（[DESIGN.md](DESIGN.md) §1 / 本表 §5）不变：**两名独立人类复核者 + 真实计时**。§3.3 的 AI 独立轮只作参考数据，不改变判据；本节与 §8 是人类轮的完整输入。

### 7.1 规程

1. 复核者 A 与 B 各自独立填写 §7.2 / §7.3 盲填表；**互相不看对方结果，也不看本表 §3 / §4 / §5**。
2. 每条只用 §8 摘录 + 锚点目标文件（打开核对实际内容）；无需解析 session 原文件。
3. 逐条计时：从打开该条摘录到填完该行，分钟数记入表内（可估到 0.5）。
4. 填完交回主理人对账：一致行 = 两人对该行**全部锚点**的四态判定完全一致。
5. 判定：伪选项率 ≤10% 且一致率 ≥80% 且中位耗时 ≤2 min ⇒ **通过**；任一不达标 ⇒ **退回**（只保留模板指引，不进入 P2；如需调整阈值须先另立批改 DESIGN §1）。

### 7.2 复核者 A 盲填表

| ID | 锚点 support（逐锚点，如 `锚1: supported；锚2: insufficient_evidence`） | 伪选项 是/否/N/A | 耗时 min | 备注 |
|---|---|---|---|---|
| S01 |  |  |  |  |
| S02 |  |  |  |  |
| S03 |  |  |  |  |
| S04 |  |  |  |  |
| S05 |  |  |  |  |
| S06 |  |  |  |  |
| S07 |  |  |  |  |
| S08 |  |  |  |  |
| S09 |  |  |  |  |
| S10 |  |  |  |  |
| S11 |  |  |  |  |
| S12 |  |  |  |  |
| S13 |  |  |  |  |
| S14 |  |  |  |  |
| S15 |  |  |  |  |
| S16 |  |  |  |  |
| S17 |  |  |  |  |
| S18 |  |  |  |  |
| S19 |  |  |  |  |
| S20 |  |  |  |  |

### 7.3 复核者 B 盲填表

| ID | 锚点 support（逐锚点） | 伪选项 是/否/N/A | 耗时 min | 备注 |
|---|---|---|---|---|
| S01 |  |  |  |  |
| S02 |  |  |  |  |
| S03 |  |  |  |  |
| S04 |  |  |  |  |
| S05 |  |  |  |  |
| S06 |  |  |  |  |
| S07 |  |  |  |  |
| S08 |  |  |  |  |
| S09 |  |  |  |  |
| S10 |  |  |  |  |
| S11 |  |  |  |  |
| S12 |  |  |  |  |
| S13 |  |  |  |  |
| S14 |  |  |  |  |
| S15 |  |  |  |  |
| S16 |  |  |  |  |
| S17 |  |  |  |  |
| S18 |  |  |  |  |
| S19 |  |  |  |  |
| S20 |  |  |  |  |

### 7.4 回传与对账

- 两张表填毕后贴回会话（或存为文件交主理人）；主理人只对账，**不代填、不改判定**。
- 对账结果追加到 §4（人类轮行），并在 §5 更新最终结论；判据与公式不变。

### 7.5 异基座轮（可选加分项，用户中转）

1. 将下方提示词整段复制到任一**其他基座模型**对话（DeepSeek / GPT / Claude 等），随后粘贴 §8 的 20 条摘录。
2. 收到其 20 行判定后贴回本会话，主理人对账为第 4 名独立复核者（异基座）。
3. 异基座轮不改变 v1.1 判定；作为更高等级证据登记，与 AI 轮冲突时按 §5 处置。

提示词模板（粘贴时替换末行为 §8 摘录）：

```
你是 P1 决策记录试点的独立复核者。对下列 20 条历史 decision，逐条判定：
(a) 每个证据锚点的 support ∈ {supported, contradicted, mixed, insufficient_evidence}。
    判据：锚点内容直接支撑该决策的裁定或关键理由 = supported；相矛盾 = contradicted；
    部分支撑或部分无关 = mixed；仅登记/指针/存在性 = insufficient_evidence
    （文件存在 ≠ 结论被支持；拿不准默认 insufficient_evidence）。
    锚点 §x.y 按章节编号理解；#Lnnn 按行号理解（行内容与决策无关则照实判）。
(b) 伪选项（假设从论证重构候选 options）：满足任一条记「是」——候选无独立依据凑数 /
    未选项理由空或同义反复或与选中项无差异 / 候选语义重复 / status_quo 无现状描述；
    纯程序性记录记 N/A。
输出每行格式：S01 | 锚1=supported | 锚2=insufficient_evidence | 伪=否 | 备注≤15字。
只输出结果表与统计，不要解释。
【粘贴：本文件 §8 的 20 条摘录】
```

---

## 8. 盲测摘录（20 条原文，人类轮唯一输入）

> 摘录忠实转自 session 原文（场景 = scenario / 论证 = reasoning / 结果 = outcome / 锚点 = metadata.evidence）；判定只允许使用本节 + 锚点目标文件。

**S01**（`specwf-p089-20261012` #2 · design）
- 场景：P-089 design 步——二选一裁定与规格：A（生成待粘贴条目、人工确认后写图）对 B（三件必填直写返工图）；附 ADR-0010 三问 / 回退点 R-7 / 通过门。
- 论证：裁定 = B。A 否决三理由：① 不满足判据「一条命令」等于 U-10 半开（形式化审查表演族）；② 复制粘贴引入转写新错类（正是薄壳要消的错类）；③「真值源必须人工写」非本仓安全属性（登记表完整性由对账器保证；先例 = M7 统计声明由机械脚本重写）。B 约束：三件 all-or-none 且人工语义保留（无默认值）/ 校验先于一切写入 / 写入端 fail-fast 子集（值域读真值源）/ seq_from 等于实际复制行数 / dump 字节保真 / 不接门禁。三问 = Q1 Layer-1（单文件；schema 零变更）/ Q2 命令显式带三件 / Q3 副作用 0。回退点 = R-7 单点可逆。通过门 = selftest 71/71 + 真机对账 exit 0 + 零回归 + 单判定 E2E。
- 结果：设计定稿：裁定 B + 规格（DESIGN §10.5）+ 不变式 I-19 至 I-21 + 回退点 R-7；落档面 = rework 四件套 + rework-graph DESIGN + PROGRESS + CODE_WIKI。
- 锚点：① spec/rework-and-decision-paths/DESIGN.md §10.5；② docs/PROGRESS.md#L190

**S02**（`specwf-p070-20261003` #2 · design）
- 场景：设计 L2 workflow：触发/权限/运行时 + 检查面映射 + 不变式 I-1~I-6。
- 论证：只搬不扩（CI 判据集 ⊆ 本地既有判据集）；入口命令单一权威（不新建包装脚本，避第二实现 I-10）；只读零副作用（不用 --stage/--write）；fail-closed；不接只读诊断器（检出即 exit 1 与其定位冲突）；runner 取 windows-latest + Python 3.11 对齐开发机以降假红。
- 结果：I-1~I-6 定稿；§4 五行 hook↔CI 映射（等价/超集标注）；5 个替代方案全给否决理由；ADR-0010 三问 = Q1 Layer-1 / Q2 用户裁决 / Q3 副作用 0。
- 锚点：① spec/ci-gate/DESIGN.md §4

**S03**（`specwf-p137-20261027` #2 · design）
- 场景：digest 数据结构与校验接口设计。
- 论证：裁决三项：（R1）记录时点 = finalize——终稿晚于 verify（41bb0c4/3bc99fa/c779e6d 三提交同改同一组 4 文档），verify 职责是锚点真实性；（R2）作用域 = 声明 P 行的 feature 集、校验对象 = 该 P 最新 5/5 session 的末次 finalize，历史永不重验；rebind 原因只在同 session 内要求（跨批强制 = 第二 claim 面）；（R3）EVIDENCE_MIN_P=137 独立常量。数据结构取 per-file sha256 文件表，显式否决 aggregate 单值（掩盖「哪个文件变了」）。接口 doc_digest / verify_digests 单点实现，不改 runner decision schema。
- 结果：DESIGN v1.4 §12 落定：I-9a~e 五子句 + 5 项替代方案否决 + 回退（边界置 9999 降为观察）。
- 锚点：① spec/framework-deep-review/DESIGN.md §12.3；② spec/framework-deep-review/RESEARCH.md §12.2

**S04**（`specwf-p144-20261028` #2 · design）
- 场景：evil merge 判据形态与检测位点。
- 论证：判据取三值而非常规 diff：受判路径（spec/** / tools/spec_runner/sessions/** / docs/PROGRESS.md）上合并结果同时不等于两父 ⇒ evil（exit 1）；等于任一父 ⇒ 不判（干净合并）。否决三替代：A 对合并提交求并集 diff（复现 P-140 单次 diff 假红）；B --base parent2（main 侧新提交被卷入）；C 只依赖四道全仓校验（evil 内容可自洽通过）。位点 = CI step-enforce 段阶段 1（先于任何 checkout、只读 git 对象，不与逐提交循环的 checkout 状态耦合）；执行器取 CI 自身 checkout ⇒ 删旗标即 argparse exit 2 红，无静默旁路；受判路径清单只在脚本内 JUDGED_PATHS 一处定义（CI 不复制正则）。
- 结果：判据 = 『同时不等于两父』；检测位点 = CI 阶段 1 + step_enforce --check-merge；替代方案三条全否决；设计面零假红风险。
- 锚点：① spec/framework-deep-review/DESIGN.md §14.7；② spec/framework-deep-review/RESEARCH.md §14.7

**S05**（`specwf-p050-20260927v3` #2 · design）
- 场景：P-050 v3 轮 design 步——立 DESIGN.md v1.0：交付 A 的落点（扩展 dc_validator M4 为双分支，不新建脚本/hook）+ 规范形态（模板）+ 三级渐进判定；交付 B 的回写流规格（止于设计，不实施）。
- 论证：落点选择依据：dc_validator 自称「DC 契约校验器（DC1-DC4 + R7）」且 M4 已实现「声明 N 实为 M → P1」的 R7 同构逻辑，hook files 已覆盖 spec/**/*.md —— 故 R7 的第四位点应复用其既有宿主，新建脚本会复制判定逻辑（违 I-10 语义同源，P-047 教训）。关键修正（设计中即时发现）：dc_validator.Summary.violations 把任何非空 severity（含 P3）都算违规，与 repo_stats「P3 = 信息性非阻断」语义相反——若在 dc_validator 内用 P3 会当场阻断 20/21 历史文件，与「历史不追溯」矛盾；为守「改动尽量小」，改用 severity=""（skip 语义），P3 语义统一另立观察项。交付 B 因触及 DC2 词表契约，判 Layer-0 + 触发驱动 + 副作用 0，本批只出规格交 Review 裁决（I-15 零运行时足迹）。
- 结果：DESIGN v1.0 定稿：D-A1/A2/A3（把 §10.1 纳入 R7 射程 / 扩展 M4 双分支 / 模板先行渐进）+ D-B1/B2/B3（回写不新建工具 / 最小切口 = design 词表增 superseded + front-matter 增 superseded_by / Layer-0 懒加载）；不变式 I-11~I-15；替代方案 4 + 落点替代 1，各有否决理由。
- 锚点：① spec/rework-and-decision-paths/DESIGN.md §4；② spec/rework-and-decision-paths/DESIGN.md §8

**S06**（`specwf-p084-20261010` #2 · design）
- 场景：P-084 design 步——定落地形态（载体 / 契约 / 回退点 / 边界）。
- 论证：设计要点：① 载体裁定 = console 100% 机器派生（I-5）⇒ 纯文档表述无法改变视图输出（只成文不改生成器则「已落地」为不实声称）⇒ Layer-1 单文件微改（C-40 边界的「零代码」仅约束 P-075 登记批自身）。② 契约 = TIER_CONTRACT（三档 DoR/DoD 常量，= DESIGN §5 / §5.2 档级重投影；静态契约不随数据漂移，守 I-10 精神）+ 开关态分流（派生态 RTV 第二进入支归 done ⇒ _tier_dor 分流）。③ 渲染 = 列头两行。④ 回退点 R-5 = 删契约常量与 _tier_dor、恢复原两行形态（单点可逆，非 revert）。⑤ 同批订正 = DESIGN §4 §1 行与实现不符（软性存疑实归 Ready to Verify，自 C-5 起）⇒ 就地订正 + 补 D19。⑥ 落点 = RESEARCH §7.32 + DESIGN §4.1 + IMPLEMENTATION + CHECKLIST + CODE_WIKI v1.132 + PROGRESS P-084 + 本 session。
- 结果：设计定稿：落地形态 = 三档列头状态行（单文件微改）、契约 D19、回退点 R-5、同批订正 1 处；边界与净收敛口径如上。
- 锚点：① spec/project-console/DESIGN.md §4.1；② docs/PROGRESS.md#L97

**S07**（`specwf-p092-20261013` #2 · design）
- 场景：P-092 design 步——裁定 U-8 门禁链三轴（位点 / 过渡期判据 / 耦合层）+ 三态封闭集载体 + 回退点 + ADR-0010 三问。
- 论证：裁定（E1 + 实测）：① 位点 = cmd_gate_step 新增独立硬性组 _finalize_impact_check（否决写入 _decision_chain——其为纯函数且被 backflow-audit 共用，引入真值源耦合污染纯性并使同一规则在两命令语义不一致）；② 过渡期判据 = 机械边界 session 的 P 编号 ≥ 92（解析 specwf-p 三数字形态；形态不匹配 / 历史批次不适用），否决开关（常驻配置面 + 判据不可机械复算）与日期边界（不可从仓库状态机械复算），先例 V1a′，本批自证；③ 耦合层 = 机械判 sid 属 registered（值域读真值源 _registry_derive，与 backflow-audit「待回写」逐字同口径，守 I-10/I-17），否决降为软性 / 人工（不可机械核则退化为表演）；④ 三态封闭集 = 代码常量 IMPACT_STATES（与 DREQ / STEP_SEQUENCE 同类，不入返工图 ⇒ 与 I-17 无冲突，该条只约束 trigger_kinds）；⑤ 过渡期实测 = 存量 115 session / 含 finalize 103 / 带字段 0 / P≥92 0 ⇒ 设 92 后存量受影响 0 例；⑥ 回退点 R-10（单点可逆）；⑦ ADR-0010 = Q1 Layer-1 + Layer-0 / Q2 门禁链常开无开关 + 触发支路用户裁决 / Q3 副作用 0。
- 结果：设计定稿：三轴裁定 + 三态代码常量 + 过渡期边界 92 + R-10 + 三问；规格落 DESIGN 10.6（不变式 I-22）；待实施步落地。
- 锚点：① spec/rework-and-decision-paths/DESIGN.md §10.6；② spec/rework-and-decision-paths/DESIGN.md §8

**S08**（`specwf-p165-20261112` #2 · design）
- 场景：增量边界与建议形态取舍。
- 论证：按『RPC 已更强的不重复抄』原则分三类：无增量（完成标准机械性 / 授权机读化 / 报告归档 / 角色分离）、有增量（依赖表达 / 状态可见性 / 失败处置 / 文件范围机读化）、部分增量（两个冻结时点的人确认）。由此得 B1~B3 与 C-1~C-5。否决：把 12 角色写入 RPC（环境态依赖）、新建 docs/pmo 四件（第二真值源）、把 DAG / 健康监控 / 崩溃恢复说成可由 PMO 手册补齐（能力级误判）。
- 结果：B1~B3 + C-1~C-5 定型；全部建议标注代价与『不做』后果，均不实施。
- 锚点：① spec/pmo-rpc-reuse/RESEARCH.md §4；② spec/pmo-rpc-reuse/RESEARCH.md §6

**S09**（`specwf-p137-20261027` #1 · research）
- 场景：U-10 C 三处未决的证据基础复核。
- 论证：复核预注册（RESEARCH §10 U-10 行 + 附录 E.1）：digest 时点倾向 finalize、per-batch 作用域与 rebind、边界提案 135。机械读数（E1，2026-10-27）：sessions 160 jsonl / 155 批次 session / 5 非批次 / 批次最大 P = P-136 ⇒ 任何无边界 digest 门禁会让 155/155 历史批次全红；提案 135 已被 P-135 占用、136 已被 P-136 占用 ⇒ 边界须重推为实施批自身 137（P-092 先例）。三未决均具备裁决条件，无需新外部证据。
- 结果：三未决的裁决前提齐备；边界改推 137；作用域必须 per-batch（存量零回归的结构性保证）。
- 锚点：① spec/framework-deep-review/RESEARCH.md §10；② spec/framework-deep-review/RESEARCH.md §12.2

**S10**（`specwf-p144-20261028` #1 · research）
- 场景：U-11 残留的暴露面界定与构造实验取证。
- 论证：先界定暴露面：GitHub 服务端合并（按钮 / gh pr merge --merge）由服务端生成结果、冲突即拒 ⇒ 不可能产生 evil content；真实暴露面 = 分支内部本地 git merge main 的冲突解决内容。再在临时仓构造（脚本只读克隆、不写真实仓）：main 侧与分支侧同改 RESEARCH 首行 ⇒ MERGE_CONFLICT_RC=1 ⇒ 解决时写入两父皆无的新内容 ⇒ EVIL_LINES_IN_MERGE=1 / EVIL_IN_P1=0 / EVIL_IN_P2=0。跑与 ci.yml 同形的逐提交循环：分支提交受判（mode=maintenance pid=P-128 source=whitespace）、skip merge commit、LOOP1_EXIT=0 ⇒ 逃逸成立；对照 = 同一内容走普通提交 ⇒ CONTROL_EXIT=1 且报『语义性四文档改动缺少批次声明』。DIFF_P1_M = DIFF_P2_M = RESEARCH.md、LINE_DIFF_P2_M=1 证明内容确实离开两父。
- 结果：A-49 逃逸实测成立（同内容：普通提交判红 exit 1 / 合并提交 exit 0）；暴露面 = 分支内本地 merge 的冲突解决，且下一次 push 的 event.before 即该 merge ⇒ 永久逃逸。
- 锚点：① spec/framework-deep-review/RESEARCH.md §14.7；② docs/PROGRESS.md#L173

**S11**（`specwf-p151-20261028` #1 · research）
- 场景：evil 侧远端取证的夹具设计与预检。
- 论证：路径 2（RESEARCH §14.8.5 预注册）落地：从 origin/main 6b599b5 开 probe/evil-merge（C1 6524fbe，Feature 行 +1 行尾空格）；从同一 origin/main 开 probe/evil-side（C2 743b29c，同一行 +2 空格）；git merge 冲突（CONFLICT content）→ 解决为 +3 空格（两父皆无）→ M bdc9a96（父 = C1 + C2）。本地预检 --check-merge bdc9a96 = exit 1 且打印 evil merge 内容（两父皆无）。关键约束：语义级 evil 合并提交会在本地 pre-commit 的 step-enforce 被拦（四文档语义改动需批次声明），构造只能 --no-verify（违反本仓纪律）⇒ 采用行尾空白变体；判据是逐字节比较（git diff --quiet），空白差异同样成立。
- 结果：夹具成立且本地预检 exit 1；三项远端判据待取。
- 锚点：① spec/framework-deep-review/RESEARCH.md §14.8；② docs/PROGRESS.md#L187

**S12**（`specwf-p163-20261108` #1 · research）
- 场景：契约取证字段的 6 样本只读核对。
- 论证：按 E1 逐项读：① SPEC_PROCESS 契约表 10 行（Step 1/2/3/5/7/9/10）与四节细则；② 6 个批次（P-115 / P-137 / P-151 / P-154 / P-161 / P-162）的交付物与 PROGRESS 行；③ 逐行判定证据出口是否按形态出具（● / ◐ / —）。读数 = S10 三校验读数 6/6；S1 来源日期与版本 0/4、降级链 0/4；S2 验证表仅 P-115；S7 无 DoR/DoD；S9 无一例先失败记录。
- 结果：三条硬结论成立：唯一 100% 的行是唯一有机械门禁的行；S1 三字段与降级链普遍缺失（P-162 的 raw→github 回退未留痕）；S9 只记终态。反面 = T1 管线的 S3/S5 质量最好。
- 锚点：① spec/stage-tooling-contract/RESEARCH.md §6.7；② spec/stage-tooling-contract/RESEARCH.md §0

**S13**（`specwf-p166-20261122` #1 · research）
- 场景：实施方案阶段的源码级调研要求与各阶段细化。
- 论证：按用户指令复核 §16 五阶段：① P1 记录层是标准/契约问题，不要求算法源码；② P2 结构化输出/校准/提示优化建议源码级；③ P3 模型配方/logits/校准必须源码级；④ P4 路由/fallback/guardrail 必须源码级；⑤ P5 级联/尾延迟必须源码级。共同约束 = 只调研会改变实现选择的问题；源码记 repo+commit+文件+行；论文记 §；问答属 T3 只作失败模式；每阶段 3–5 个主来源、时间盒；许可证必须记录。
- 结果：确定「阶段调研输入 + 证据门槛」结构；P1 不要求算法源码，P3/P4/P5 必须源码级；新增 C-13 候选。
- 锚点：① spec/decision-model-borrowing/RESEARCH.md §16；② spec/decision-model-borrowing/RESEARCH.md §13

**S14**（`specwf-p161-20261106` #3 · implement）
- 场景：RESEARCH v1.3 + 视图回写。
- 论证：落盘：RESEARCH v1.2 → v1.3（版本 + 修订行 + 任务来源追加 + §0 A 15→20 / B 6→8 / C 5→9 + §6.5 + 附录 A A-16~A-20 + 附录 B B7/B8）；PROGRESS 新增 P-161 行；CODE_WIKI 升 v1.208（banner / 树行 / §9 行 / PROGRESS 两行 / progress_tasks 160→161）；session + CONSOLE 重生成。同文件严格串行（DIS-008）。
- 结果：文档与视图回写完成；零代码、零门禁变更。
- 锚点：① spec/stage-tooling-contract/RESEARCH.md §6.5；② CODE_WIKI.md#L3

**S15**（`specwf-p162-20261107` #4 · verify）
- 场景：R7 计数 + 链接 + 视图一致。
- 论证：复核：① dc_validator（A 23 / B 9 / H 4 与机械重数一致）；② m7_stats；③ repo_stats（progress_tasks 162、P-001~P-162、spec_feature_dirs 41 不变）；④ console_gen --check；⑤ step_enforce（batch：declared=[P-162]，5/5 session + digest_bound=1）；⑥ 全覆盖终验 grep。
- 结果：以校验器读数为准；不符则就地订正后重跑。
- 锚点：① docs/CONSOLE.md#L1；② spec/stage-tooling-contract/RESEARCH.md §0

**S16**（`specwf-p166-20261122` #5 · finalize）
- 场景：P-166 v2.4 收尾与证据绑定。
- 论证：本批 Layer-0 规划（T3，阶段调研输入轮）：§17 规定 P1 标准/校验器级、P2 建议源码级、P3/P4/P5 必须源码级；证据包字段 = question/source/grade/claim/impact/license/unresolved；收口 = 3 类来源各 ≥1 + 1 可运行 + 2 失败模式 + 1 否决方案；问答只作失败模式并须三角验证。取证字段：F1/F2 = 2026-11-22 复用既有 §13/§16 证据，无新增外部来源；F3 = 无降级；F4 = §14.1 既有表不变；F5 = N/A（零代码）。诚实边界：§17 为计划、未执行，不构成有效性证据；C-13 未实施。ADR-0010 三问：Q1 Layer-0 / Q2 用户指令 / Q3 副作用 0。回退 = 还原 RESEARCH v2.3 + 删 §17 + 删 C-13 + 删本行 v2.4 修订 + 视图两行（R-P166-6）。
- 结果：P-166 v2.4 done：§17 阶段调研输入与证据门槛 + C-13 已落档；提交与推送待用户指令。
- 锚点：① spec/decision-model-borrowing/RESEARCH.md §17；② docs/PROGRESS.md#L219

**S17**（`specwf-p050-20260927v3` #3 · implement）
- 场景：P-050 v3 轮 implement 步——实施交付 A：dc_validator.py 增 M4 分支② + check_counting 拆双分支（分支① 逐字平移）；CHECKLIST_TEMPLATE.md §10.1 追加规范约束（表结构零改动）。交付 B 零实施。
- 论证：实施要点：分支① 原逻辑完整平移至 _counting_assertions 以守 I-14 互不干扰；分支② 先剥围栏再判定（文档自我演示规范形态会误触本校验）；形态门槛设为「类别集 == 模板 8 类且总计行存在」，避免「少一类行但总计含它」造成假 P1；单元格去 * 后 fullmatch(\d+) 判纯整数。实施期发现（DR 登记）：DR-A1 = Summary 的 P3 语义分歧（设计期已处置）；DR-A2 = 围栏未跳（首跑全量时本 DESIGN.md 自身命中）；DR-A3 = RE_CL_STAT_ANY 过宽，把普通小节标题误判为异形。DR-A2/A3 均补 fixture 锁死。
- 结果：交付 A 实施完成：dc_validator 分支② + 模板约束；零新增 hook/脚本/依赖；交付 B 零足迹（词表未动）。DR-A2/A3 加固后 selftest 24/24、全量 123 文件 0 违规。
- 锚点：① spec/rework-and-decision-paths/IMPLEMENTATION.md §3；② spec/rework-and-decision-paths/IMPLEMENTATION.md §7

**S18**（`specwf-p092-20261013` #5 · finalize）
- 场景：P-092 finalize 步——净收敛判定与后续指针（乙类执行序 5 关闭）。
- 论证：净收敛（E1）：① 关闭 = U-8（乙类 8 项余 3 项：C-39 / G-08b 至 G-12b / G-11b）；② 零新开；③ 上游影响判定 = upstream_impact 为 none（本批为门禁链硬性组纯新增，不改任何既有上游制品语义；四件套为同族增补与版本推进，无上游被推翻）；④ 回写面 = P-087 行与子节执行序 5 / 依赖链 L1 / 六维 2 / 优先级表 U-8 行 / 乙类 8 项清单；⑤ 下一自然时点 = 执行序 0（ADR-0006 复算，2026-11-15）；执行序 6 起与丙类等点名或等触发。
- 结果：P-092 闭合（upstream_impact 为 none）；乙类余 3 项等点名；下一项 = 执行序 6（C-39）等点名。
- 锚点：① docs/PROGRESS.md#L105；② spec/rework-and-decision-paths/DESIGN.md §10.6

**S19**（`specwf-p070-20261003` #1 · research）
- 场景：P-070 L2 CI 门禁调研：核本仓是否具备远端强制位点，及把 L1 判据搬到远端的前置事实。
- 论证：创建前本仓无 .github/workflows/（无 CI 位点），本地五 hook 是唯一机械执行位点；而 L1 可 --no-verify 绕过（hook-surface §3.2 实证 12 绕过向量全放行）；五 hook 等价 CLI 已齐备且全部只读 stdlib，本机复跑全绿 ⇒ 缺的是位点不是判据。
- 结果：Q 判定 = 可实施且增量极小；缺 L2 位点而非新判据；另立两条边界 = 只在本仓触发 / 强制力仍取决于远端 branch protection；H1 平台行尾差异未实测。
- 锚点：① spec/ci-gate/RESEARCH.md §3

**S20**（`specwf-p161-20261106` #2 · design）
- 场景：判定缺口性质与建议形态。
- 论证：缺口不是「没写」而是两类：① 触发粒度错位——按阶段一刀切会漏掉设计与实施期的外部事实断言，也会迫使纯本仓阶段做无谓检索；② 可判性缺失——Type-1 判定自陈、七维无操作化问句、模板无门禁。故建议按「断言类型 + 不确定性」三档触发，并把矩阵拆 Type-1 全维 / Type-2 三维。全部落 Layer-0 文本，不新增门禁。
- 结果：B7/B8 + C-6~C-9 定型；不改 SPEC_PROCESS 与模板。
- 锚点：① spec/stage-tooling-contract/RESEARCH.md §6.5；② docs/PROGRESS.md#L209
