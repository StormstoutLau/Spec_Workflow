# 调研文档：Jev 类决策模型全景——机制、竞品、对比、借鉴与决策审计（P-166 大型任务）

---

id: decision-model-borrowing-RESEARCH
type: design
version: 2.4
status: draft
date: 2026-11-22
depends: [SPEC-PROCESS, ADR-0010, FWK-DECISION-RECORD]
upstream: null

---

> **Feature**: decision-model-borrowing（Jev 类决策模型：机制、生态竞品、与小模型对比、对本仓决策记录与证据锚点的形态借鉴——**P-166 汇总大型任务**）
> **创建日期**: 2026-11-14
> **状态**: draft（只出分析与候选建议，不改记录 schema、不改门禁、零代码、零依赖）
> **Spec 步骤**: Step 1-2
> **任务来源**: 用户指令「补充调研 本框架在这个问题上有什么可以借鉴jev之类的决策模型的」→「补充分析 jev这类模型对比qwen3.8 27B这类小模型是否有什么不可替代的优势」→「对jev类型的其它三个模型补充调研 将之前几轮调研汇总为一个大型任务」→「补充调研一个问题 引入jev类模型机制对于工作流的改善效果是什么 如果不用jev只使用单基座模型收益代价是什么 社区 学术有什么案例反馈 RPC框架当前已经完成调研可以实际部署这几个模型」→「落文档」→「P166是否能够可以给出分阶段执行路线 不引入jev为第一阶段 按照此思路进行分析」→「把这份路线落成 P-166 的 §16 分阶段执行路线」→「实施方案阶段是否可以要求agent寻找开源社区 学术源 问答等算法 源码级别的调研结果 按照类似思路 其他阶段能否再细化」→「按这个方案生成 P-166 §17 和 C-13 文档」
> **版本合并说明**: v1.0 = Jev 机制 + DMN/Toulmin/IBIS + 本仓缺口 + C-1~C-5；v2.0 = **把后续两轮（Jev vs Qwen3.8-27B、三个同类模型）并入同一任务**，形成「机制 → 竞品 → 对比 → 选型 → 借鉴」的单一纵切面；**v2.1 = 并入决策审计视角（P-015 Semantica 复用调研 + P-016 决策记录契约 + P-035 ARC）**，形成「记录契约 → 确定性重放 → 语义先例检索」三层；**v2.2 = 新增 §13 工作流改善效果、单基座对照、社区/学术案例与 RPC 部署可行性**，把「要不要用 Jev」落到「哪类判断适合、哪类必须留给基座、RPC 现在能到哪一步」；**v2.3 = 新增 §16 分阶段执行路线**，把 C-1~C-11 重排为 P1→P5 五个阶段门，明确第一阶段不引入 Jev、不引入任何新模型；**v2.4 = 新增 §17 阶段调研输入与证据门槛 + C-13**，规定每个阶段进入前必须拿到什么级别的开源源码 / 学术 / 问答证据，并给出反形式化护栏。历史结论不删除，只追加与汇总。

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 43 | A-1~A-9 Jev 机制与效果（官站 T1 + 第三方 T2）；A-10~A-12 其他决策模型（DMN / Toulmin / IBIS）；A-13~A-15 本仓现状（E1）；**A-16~A-19 Jev vs Qwen3.8-27B 与 Open-Jev（T1 预印本）**；**A-20~A-25 三个代表模型与生态全景（T2 模型卡/聚合站）**；**A-26~A-30 决策审计视角（P-015 Semantica / P-016 契约 / P-035 ARC，E1）**；**A-31~A-41 工作流改善、单基座对照与社区/学术案例（T1/T2）**；**A-42 本地 decision 模型部署（T2）；A-43 RPC 部署现状（E1）** |
| B 推断类 | 11 | B1~B3 形态判定；**B4 品类商品化；B5 本仓可走路径；B6 「不可替代优势」判定；B7 复用边界；B8 决策审计三层**；**B9 工作流收益分层；B10 本仓基线；B11 RPC 三门槛** |
| C 类（决策） | 13 | C-1~C-5 记录形态建议；**C-6 选型建议；C-7 复刻与回放配方；C-8 单一 schema 纪律**；**C-9 模型臂只升不放；C-10 专用模型准入线；C-11 RPC 试点最小包；C-12 分阶段执行路线；C-13 阶段调研证据包**；均未实施 |
| 假设区 | 8 | H1~H3 原有；**H4 第三方读数未本机复现；H5 长文本方案裁决未覆盖；H6 语义先例检索需求未验证**；**H7 工作流案例未独立复现；H8 RPC 决策模型未实测** |

> **取证口径**：Jev 机制以 **docs.typesafe.ai 官站直读**为准；对比、竞品与工作流案例数字来自 **arXiv 预印本 / 独立 field note / 厂商案例 / 模型聚合站**，标 T1 或 T2，**未在本机或 RPC 复现**（H4 / H7 / H8）。本仓与 RPC 现状一律为 **E1**。

---

## 1. 调研目标

1. **机制**：Jev 的形态是什么，哪些机制可迁移到「决策记录 + 证据锚点」层？
2. **竞品**：Jev 类生态在 2026-09 之后出现了哪些可本地部署的同类模型？
3. **对比**：Jev 相对 Qwen3.8-27B 这类小模型，是否存在不可替代的优势？
4. **选型与借鉴**：本仓在零依赖 / 本地优先 / 中文约束下应走哪条路径？
5. **决策审计**：已完成的 Semantica 复用调研与决策记录契约，如何并入同一张决策审计图？
6. **工作流改善**：引入 Jev 类机制到底改善工作流的哪一段，边界在哪？
7. **单基座对照**：不用 Jev、只用一个基座模型，收益与代价分别是什么？
8. **部署可行性**：RPC 框架已完成调研，能否实际部署这些模型，还差什么？

## 2. 方法

| 来源 | 方式 | 证据等级 |
|---|---|---|
| `docs.typesafe.ai/introduction` / `confidence` | 官站直读（2026-11-14） | **T1** |
| Reactify Jev Handbook / CellCog / SerpApi | 第三方直读（2026-09） | **T2** |
| arXiv 2610.06625（JEV vs LLMs，七项复现） | 全文直读（2026-11-14） | **T1 预印本** |
| arXiv 2609.23959（Open-Jev / JevLite） | 全文直读（2026-11-14） | **T1 预印本** |
| arXiv 2609.36965（Chinese-Jev） | 摘要直读（2026-11-14） | **T1 预印本** |
| `systemonemodels.ai` 与各模型卡（Julia 1 / Laya / Bespoke Nimble / AnyJev） | 聚合站与模型卡直读（2026-11-14） | **T2** |
| OMG DMN / Toulmin / IBIS | 规范与二手资料 | **T1 / T1 二手** |
| 本仓 `FWK-DECISION-RECORD` / `spec_runner.py` / sessions | 源码直读 + 机械重数 | **E1** |
| Seldon 决策模型综述（2026-11-10） | 直读 + 关键段落检索片段 | **T2** |
| Wavera Health 路由 field note（2026-09-26） | PDF 全文直读 | **T2 独立** |
| arXiv 2609.26550（JEV-as-a-Judge） | 全文直读（关键段） | **T1 预印本** |
| arXiv 2610.24929（What Can't Jev Decide?） | 全文直读 | **T1 预印本** |
| arXiv 2610.14576（Iterate on an LLM, Serve on an SLM） | 全文直读 | **T1 workshop** |
| madewithjev / Firecrawl / Layer3Labs / AgentUnicorn | 直读（社区/实践者） | **T2** |
| Ollama decision models（2026-09-29） | 直读 | **T2** |
| `D:\RPC` multi-model / infer-load / model-eval 三份文档 | 源码与设计直读 | **E1** |

**取证字段（F1-F5）**：F1 来源日期 = 2026-11-14（v1.0~v2.1）/ **2026-11-15（v2.2 新增来源）**；F2 来源版本 = Jev `jev-1.13.0`（对比论文）/ `jev-1.14`（OpenRouter 文档）/ Julia 1 `1.0.0` / Laya 2026-09-18 / Bespoke Nimble 2026-09-24 checkpoint / Chinese-Jev arXiv v1 / **Ollama 0.35** / **Seldon 2026-11-10** / **Wavera 2026-09-26**；F3 降级链 = **T1 全文无降级**；**Seldon / AgentUnicorn / Layer3Labs 属 T2 摘要或片段直读（已登记）**；F4 见 §14.1；F5 = **N/A**（零代码）。

---

## 3. Jev 的机制（A 类）

【A】A-1 **Jev 是 TypeSafe AI 的「System One」决策模型**：输入一个 `state`（文本 / JSON / 图片）与若干**类型化问题**，输出结构化答案；**不生成文本**，答案带概率分布，部分类型带 `confidence`。来源：[docs.typesafe.ai/introduction](https://docs.typesafe.ai/introduction)（T1）。

【A】A-2 **四个原语与返回形态**：`Choice`（选一，返回 `choice` / `probabilities` / `confidence`）、`Score`（有序量表，返回 `score` / `probabilities` / `confidence`）、`Noul`（判断题概率 0–1，不带 confidence）、`Box`（图像位置）；一次请求可并行多问。来源：同 A-1（T1）。

【A】A-3 **原子问题原则**：每个问题只问一件具体、范围明确的事；需延伸推理或多因素权衡时应拆成子问题，再由代码合成。来源：同 A-1（T1）。

【A】A-4 **confidence 语义**：由答案概率分布导出（集中 = 1，均匀 = 0）；阈值按风险分层；官方明确「I don't know 是有用信号」。来源：[docs.typesafe.ai/confidence](https://docs.typesafe.ai/confidence)（T1）。

【A】A-5 **类型化不保证正确**：第三方手册明确「Typed does not mean correct」；CellCog 指出它对注入内容不免疫，只能作 escalate-only 第二意见。来源：[Reactify](https://www.reactify-solutions.com/handbooks/jev/overview) / [CellCog](https://cellcog.ai/blog/how-to-use-jev-in-your-agent/)（T2）。

【A】A-6 **五条准入测试**：闭集 / 复发 / 错答有界 + abstain / state 可容纳 / 概率会改变代码行为；任一不满足应留在会推理的模型侧。来源：CellCog（T2）。

【A】A-7 **两组第三方读数**：2,000 封钓鱼邮件上单裁决 62.6%（小模型 81.3%），五个子问题合成后 95.1%；7,000 次调用审计中移除 `unknown` 使校准误差 0.023 → 0.793。来源：CellCog（T2，转述）。

【A】A-8 **事实核查四态**：`supported` / `contradicted` / `mixed` / `insufficient_evidence`，以 `Choice` 承载、`criteria` 定义各态。来源：[SerpApi](https://serpapi.hashnode.dev/getting-started-with-jev-building-a-fact-checker-with-serpapi)（T2）。

【A】A-9 **LLM-as-Jev 路线**：arXiv 2610.02076v2 从 next-token 概率在方括号数字标识符上的分布抽取校准决策，提供免训练推理配方 + 树因子化 listwise 损失，在 Qwen3.5-4B / Qwen3-0.6B 上验证。来源：[arXiv 2610.02076v2](https://arxiv.org/pdf/2610.02076v2)（T1 摘要）。

## 4. 其他决策模型（A 类）

【A】A-10 **DMN 两层 + hit policy**：决策需求层（DRG/DRD）与决策逻辑层（决策表 + FEEL）；hit policy 七类（Unique / Any / Priority / First / Collect / Output Order / Rule order），默认 Unique 且规则不得重叠。来源：[OMG DMN 1.7 Beta1](https://www.omg.org/spec/DMN/1.7/Beta1/PDF)（T1）。

【A】A-11 **Toulmin 六要素**：claim / grounds / **warrant** / backing / **rebuttal** / qualifier；warrant 是「证据→结论」的担保，rebuttal 是失效条件。来源：[Toulmin 讲义](https://sjc.awsl.im/writingcenter/docs/handouts/Toulmin%20Model%20of%20Argumentative%20Writing.pdf)（T1 二手）。

【A】A-12 **IBIS / QOC / DRL**：IBIS = Issue → Position → Argument；QOC = Question → Options → Criteria；共同点 = 把被否决选项与正反论证做成显式节点。来源：[Design Rationale 综述](https://notes.dsebastien.net/30+Areas/33+Permanent+notes/33.02+Content/Design+Rationale) / [ACM CI 论文 §2.2](https://dl.acm.org/doi/10.1145/3715928.3737479)（T1 二手）。

## 5. 本仓现状与缺口（E1）

【A】A-13 **记录契约已在位**：`FWK-DECISION-RECORD` v1.1 定义八字段 + 两时点 + 三载体映射 + I-1~I-4；`confidence` 固定 0.9 占位，明确「非质量度量」。来源：[DECISION_RECORD_CONTRACT.md](../../docs/DECISION_RECORD_CONTRACT.md)（E1）。

【A】A-14 **强制面只到「存在性」**：`step-gate` 硬校验 DREQ 五字段 + `metadata.step_id/step_seq` + `evidence` 非空 + 步序；`evidence[].anchor` 只做形态正则（软性）；`verify-anchor` 能查真实性但**不在 pre-commit 六道 hook 内**；F1-F5 明示「不新增门禁」。来源：[spec_runner.py](../../tools/spec_runner/spec_runner.py#L194-L260) + [.pre-commit-config.yaml](../../.pre-commit-config.yaml) + [SPEC_PROCESS.md](../../SPEC_PROCESS.md#L596-L600)（E1）。

【A】A-15 **实践读数**（187 session 机械重数）：含 decision 182 / 五步齐全 174；decision **886** / evidence 非空 **886**；锚点 **1,576**（§ 锚 762）/ 本地文件缺失 **0**；`reasoning` 显式提「替代 / 否决 / 备选」**87（9.8%）**；平均 429 字符。来源：本轮脚本复算（E1）。

**基础对照矩阵**

| 维度 | 本仓现状（E1） | Jev 类形态 | 缺口判断 |
|---|---|---|---|
| 选项集 | `outcome` 自由文本，无 `options` | 闭集选项 + 每项概率（A-2/A-6） | **缺** |
| 备选记录 | 仅 9.8% reasoning 显式提及 | Choice 全分布；IBIS Position（A-12） | **缺** |
| 证据裁决 | 只有等级，无「支持 / 反对」 | 四态 verdict + `insufficient_evidence`（A-8） | **缺** |
| 无法判断 | 流程失败 / 阻塞，不是选项 | abstain / unknown 一等公民（A-4/A-7） | **缺** |
| 置信度 | 固定 0.9 占位 | 概率分布 + 风险阈值（A-4） | **不借数值**（B3） |
| 逻辑链 | `reasoning` 自由文本 | Toulmin warrant / rebuttal（A-11） | **缺** |
| 多规则冲突 | 无 | DMN hit policy（A-10） | **暂缺** |
| 分解粒度 | 七维取证已存在但非强制 | 原子问题 + 代码合成（A-3/A-7） | **部分具备** |

## 6. 判断（B 类，v1.0 部分）

**B1（可迁移核心）** Jev 真正可迁移的是四个**记录形态**——闭集选项、abstain、分解判断、类型化裁决；不是模型或置信度。依据：A-1 / A-2 / A-3 / A-4 / A-8 / A-13 / A-14。

**B2（成本分层）** 最便宜的补位是 **schema 级、可机械校验**的两项——`options/chosen/reject_reason` 与锚点 `support` 四态；Toulmin 的 warrant / rebuttal 属散文级，只能 Review 抽样。依据：A-11 / A-13 / A-14 / A-15。

**B3（置信度边界）** Jev 式校准只对**闭集且复发**的决策成立（五条准入测试）；把概率引入一次性架构决策会制造伪精度，与 P-016 D2 冲突。依据：A-4 / A-6 / A-13。

## 7. 候选建议（C 类，v1.0 部分，均未实施）

【C】C-1 **决策事件增闭集三键**：`options[]`（≥2，含 `status_quo` 或 `abstain`）、`chosen`、未选项的 `reject_reason`；机械校验 `chosen ∈ options` / 无重复 / 非选中项均有理由。**代价** = schema 升版 + step-gate 一条规则；**不做** = 替代方案继续靠自觉（当前 9.8%）。

【C】C-2 **锚点增 `support` 四态**：`supported` / `contradicted` / `mixed` / `insufficient_evidence`，默认「未验证」；`verify-anchor` 继续只查存在性。**代价** = 一行 schema + Review 负担；**不做** = 锚点只能证明「有文件」。

【C】C-3 **五测路由**：只对闭集 / 复发 / 错答有界 + abstain / 状态可容纳 / 会改变动作的决策启用类型化强制；一次性架构决策保留散文 + Toulmin 结构。**代价** = 一份分类表；**不做** = 全部形式化或全部裸奔。

【C】C-4 **Toulmin 三键并入 `reasoning`**：`warrant` / `rebuttal` / `qualifier`；至少对 A/B 类断言相关决策强制。**代价** = 记录变长；**不做** = 逻辑链不可复核「为什么这条证据够」。

【C】C-5 **验证臂纪律**：任何模型验证臂必须 **escalate-only** + 版本锁定 + 上线前用 886 条历史 decision 做影子回放。**代价** = 一次性流程；**不做** = 模型臂可能悄悄降低门槛（A-5）。

## 8. 不借清单

- **云端 Jev API / 闭源依赖**：违零依赖与本地优先；如确需，只能走 LLM-as-Jev 式本地概率抽取（A-9）。
- **用分数替代论证**：Jev 不生成文本、不提出选项；审计仍需 warrant / rebuttal 散文。
- **把类型化当正确性**：官方与第三方均否认（A-5）；不得以「字段齐全」冒充「结论正确」。
- **对一次性决策强制 confidence**：无复发样本即无校准（B3）。
- **DMN 全套引擎**：当前无多规则命中场景；只借 hit policy 词汇。
- **追品类军备竞赛**：Jev 类模型 4 周内出现 20+ 竞品（A-25）；本仓不追新模型，只取形态（B4）。

---

## 9. Jev vs Qwen3.8-27B：是否存在不可替代优势（v2.0 新增）

【A】A-16 **对比设计**：arXiv 2610.06625v2 复现七项已发表的政治学文本任务，以人类编码为基准，比较 JEV 1.13、GPT-6 Luna（中档商业 LLM）与 **Qwen3.8-27B**（开放权重）；JEV 经 OpenRouter / TypeSafe 端点调用。来源：[arXiv 2610.06625v2](https://arxiv.org/pdf/2610.06625)（T1 预印本）。

【A】A-17 **核心结论**：JEV **准确率与两个对手相当**；**相对 GPT-6 Luna 的 batch 价格与本地开放模型没有成本优势**；**速度优势明确**；校准上优于 GPT-6 Luna 的 token 概率，但**不总是优于 Qwen3.8-27B**（以人类编码为基准时两者校准相似）。作者结论：除非需要速度，JEV 的明显优势只剩「底层选项概率易于解析」。来源：同 A-16。

【A】A-18 **机制读数**：GPT-6 Luna 有 **74%** 的概率落在 <0.01 或 >0.99（过度自信），Qwen3.8-27B 仅 **16%**；JEV 的 `confidence` 几乎恰为选中项概率的线性缩放（**r = 0.9997**），不携带额外信息；JEV 把问题与全部选项计入输入，导致每题输入 token 比 Luna 多 **1.2–3.3×**。来源：同 A-16。

【A】A-19 **Open-Jev / JevLite 的可复制性**：在 41 个 CallScreenBench 场景（577 次逐轮决策）上，**Qwen3-4B + LoRA + label-token 读出 + 单温度拟合**（三 seed 集成）达到 **AUROC .974 / 校准误差 .052 / 64.5 ms 每决策**，在预注册 .02 非劣界内不劣于 LLM judge，且对合法通话零误报。来源：[arXiv 2609.23959](https://arxiv.org/html/2609.23959)（T1 预印本）。

**B4（品类商品化）** Jev 的护城河不在模型本身，而在「接口 + 校准数据 + 集成」；到 2026-10，144M–9B 的开放模型已在多个基准上逼近 Jev（A-10 之外的 A-20~A-25），且「label-token 读出 + 温度校准」可在 4B 级复刻（A-19）。依据：A-17 / A-19 / A-20~A-25。

**B6（不可替代性判定）** **Jev 对 Qwen3.8-27B 没有不可替代的优势**：唯一站得住的差异是**速度**（70–500 ms vs 本地 27B 秒级）与**概率输出开箱即用**；准确率相当、校准不稳定更优、成本无优势、数据治理与可微调性反而更差。依据：A-16 / A-17 / A-18 / A-19。

## 10. Jev 类生态与三个代表模型（v2.0 新增）

> 选型口径：优先**开放权重 / 可本地部署 / 中文可用 / 有公开配方**。据此深挖三个：**Chinese-Jev**（中文）、**Bespoke Nimble 9B**（开源配方）、**Julia 1**（CPU 极小）。其余入全景表。

【A】A-20 **Chinese-Jev**：针对现有 Jev 模型中文决策准确率有限的问题，采用**编码器主干 + 决策导向训练**；先以 1,000 万条通用语料训练，再按医疗 / 法律 / 金融分域微调；提出 **CJ-Bench**。结果：第一阶段后中文通用域准确率**超过闭源 Jev 1.24%**、**20.3× 加速**；分域微调后在医疗域**超过 Jev 4.0%**，在专门域平均达到 Jev 的 **92%**，**17× 加速 / 平均 15 ms**；INT8 量化后可在移动端约 **1.0 s** 完成一次决策。来源：[arXiv 2609.36965](https://arxiv.org/abs/2609.36965)（T1 预印本摘要）。

【A】A-21 **Bespoke Nimble 9B**：Bespoke Labs 的 **Qwen3.5-9B LoRA**，用 **2,676** 条对比式筛选样本训练，直接对允许答案 token 打分（枚举 / 布尔 / 量表）；**配方、数据与公开基准套件一并发布**。在自家 324 条留出集上 **90.1%**（Jev 93.2%），温度拟合后 **ECE 0.054**；13 个人工标注子集上宏平均 **74.8%**（Jev 76.0%）；9B / 8K 上下文 / Apache-2.0；demo 中位延迟 **106 ms**（H100）。来源：[systemonemodels.ai 模型卡](https://systemonemodels.ai/bespoke-labs/bespoke-nimble-9b)（T2）。

【A】A-22 **Julia 1**：Supersonic Labs 的 **144M** 参数模型，主干为多语言 **mmBERT-small**，接收 state + 问题 + **2–20 个选项**，在 **CPU** 上返回 choice / score / yes-no 概率；8K 上下文 / Apache-2.0。官方报告 typed-decisions 测试集（400 例 / 2,000 问）**73.15%**，同集 Jev **72.70%**（choice 71.3% / yes-no 80.7% / score 68.9%）；MASSIVE 场景分类 52 locale 平均 **71.5%**；API 中位 **169 ms**（A40），CPU 免费。来源：[systemonemodels.ai 模型卡](https://systemonemodels.ai/supersonic-labs/julia-1)（T2）。

【A】A-23 **Laya**：Convai Innovations 的开放权重模型，**ModernBERT-large 全量微调 + 从零决策头**，为每个选项打一个标记，单次前向回答所有问题；**421M** 参数 / 512 上下文 / Apache-2.0；报告延迟 **39.5 ms**（T4 英文）/ **32.8 ms** 多语言 / CPU **193–464 ms**；API 输入 $0.02932 / 1M tokens。来源：[systemonemodels.ai 模型卡](https://systemonemodels.ai/convai-innovations/laya)（T2）。

【A】A-24 **Nokia AnyJev**：**8B** 开放权重（Apache-2.0）的「免训练层」——不改动基座权重，通过一次 prefill 读取 choice / yes-no / score 答案，**无标签**消除选项顺序偏差，并用数百条标注做校准或闭式头拟合；报告在 LLaMA/typed-decisions 的 2,000 条留出决策上 **77.1%**（L2，每问 300 条标注）。来源：[systemonemodels.ai 模型卡](https://systemonemodels.ai/nokia/anyjev)（T2）。

【A】A-25 **生态广度与碎片化**：Jev 发布后约 4 周内出现 **20+** 同类替代；托管侧含 OpenAI Decisions API（preview）、Liquid AI `d1`、Upstage Solar Decide；开放侧含 AnyJev、Juspay Xor（报告 90.0%）、InternLM Intern-Decision、Laya、Julia 1、Decider、GLiNER2.5-Decide 等；社区同时存在**四套独立榜单 + 一个视觉子榜**，名次互不迁移。来源：[System One Models](https://systemonemodels.ai/) / [MarkTechPost](https://www.marktechpost.com/2026/10/17/20-jev-alternatives-the-decision-models-taking-on-typesafe-in-2026/) / [品类全景](https://jev.meetcoding.cn/ecosystem/landscape)（T2/T3）。

**B5（本仓可走路径）** 本仓应取「**小模型 + label-token 读出 + 温度校准**」而非云端 Jev：中文首选 Chinese-Jev 形态（A-20），有公开配方与数据者优先 Bespoke（A-21），纯 CPU 场景用 Julia 1（A-22）；27B 仅保留给开放式推理，不用于闭集裁决。依据：A-19 / A-20 / A-21 / A-22 / A-17。

## 11. 汇总矩阵与选型建议（v2.0 新增）

### 11.1 六模型 × 维度

| 模型 | 参数 / 部署 | 类型 | 公开基准（自报） | 中文 | 许可 | 对本仓的含义 |
|---|---|---|---|---|---|---|
| **Jev（TypeSafe）** | 未公开 / 云端 | 托管决策模型 | 七项复现：与 Qwen27B 相当 | 英文优先，中文弱（A-20 前提） | 闭源 | **不可用**（数据外发） |
| **Qwen3.8-27B** | 27B / 本地 GPU | 通用 LLM | 同七项：与 Jev 相当，校准相似 | 原生 | 开放 | **仅开放推理**，闭集裁决过重 |
| **Chinese-Jev** | 编码器（未公开）/ 本地 | 专用决策模型 | 中文通用超 Jev 1.24%；医疗超 4.0%；15 ms | **原生** | 项目开放（见项目页） | **中文闭集裁决首选形态** |
| **Bespoke Nimble 9B** | 9B / 本地 GPU | Qwen3.5 LoRA | 90.1%（Jev 93.2%）；ECE .054 | 未单列 | Apache-2.0 | **配方/数据可复刻** |
| **Julia 1** | 144M / **CPU** | mmBERT-small 决策模型 | 73.15%（Jev 72.70%） | 多语言（52 locale） | Apache-2.0 | **最轻量，适合门禁前置** |
| **Laya** | 421M / CPU 或 GPU | ModernBERT 决策模型 | 39.5 ms（T4）/ 193–464 ms（CPU） | 多语言（标签） | Apache-2.0 | 低延迟备选 |

### 11.2 选型建议（C 类）

【C】C-6 **三层选型**：① **门禁前置 / 闭集裁决** → 用 144M–421M 编码器类（Julia 1 / Laya / Chinese-Jev 形态），目标 <100 ms、CPU 可跑；② **中文域内分类** → 优先 Chinese-Jev 形态；③ **开放推理 / 方案生成** → 保留 Qwen3.8-27B，不承担闭集裁决。**代价** = 需要标注样本与温度拟合；**不做** = 继续用 27B 做闭集裁决（慢、贵、无概率形状保证）。

【C】C-7 **复刻与回放配方**：label-token 读出 + 单温度拟合 + 300–2,676 条标注；上线前先用本仓 **886 条历史 decision** 做离线影子回放（与 C-5 合并），校准误差与「不支持 / 冲突」率达标后才接入。**代价** = 一次性数据工程；**不做** = 无法证明本地替代优于现状。

## 12. 决策审计视角：Semantica 复用调研并入（v2.1 新增）

> **并入对象**：P-015 [SEMANTICA_ABSORPTION_RESEARCH.md](../semantica-absorption/SEMANTICA_ABSORPTION_RESEARCH.md) v1.4 + P-016 [DECISION_RECORD_CONTRACT.md](../../docs/DECISION_RECORD_CONTRACT.md) v1.1 + P-035 [tools/arc](../../tools/arc/README.md)。本节只做汇总，不修改原文；原调研仍是其自身结论的权威源。

【A】A-26 **Semantica 调研的范围与结论**：P-015 对 `semantica-agi/semantica` 0.6.6 做源码级核验（25A+2B+6C+5H，其中 9 条为源码直读级），核心发现 = 与本仓**哲学与机制高度同构**——决策记录字段逐列对应、因果链（CAUSED / INFLUENCED / PRECEDENT_FOR）、显式冲突检测、时点快照、确定性层零 LLM、边界声明、策略门禁；差异在技术形态（图库 + 推理引擎 vs 纯文档 + 四脚本）与领域（企业合规 vs 单人研究）。来源：P-015 RESEARCH v1.4 §3.1~§3.2（E1 直读）。

【A】A-27 **三条方向的裁决**：**方向 A** = 把 M7 / ADR / PROGRESS 决策导入 Context Graph，换取 `find_similar_decisions` 式语义先例检索——**候选、未触发**，代价为多 GB 依赖栈（torch / transformers / spacy / faiss 等约 40 包）与工作站落点；**方向 B** = 决策记录 schema 吸收——**已实施**为 `FWK-DECISION-RECORD`；**方向 C** = 全量引入图存储 / 推理引擎作基础设施——**否决**（与「纯文档 + 零依赖」定位冲突）。来源：P-015 §4.1~§4.3（E1）。

【A】A-28 **契约层已落地且边界明确**：`FWK-DECISION-RECORD` v1.1 定义八字段（`category / scenario / reasoning / outcome / confidence / entities / decision_maker / metadata`）+ 两时点 + 三载体映射 + I-1~I-4；其中 **I-4 明示「本契约不是验证机制」**，`confidence` 固定 0.9 占位（非质量度量），`severity` 走无损分流（禁止编码进 `confidence`）。来源：[DECISION_RECORD_CONTRACT.md](../../docs/DECISION_RECORD_CONTRACT.md) §1~§4（E1）。

【A】A-29 **ARC 是轻量替代路径而非 Semantica 替代品**：P-035 在 `tools/arc/` 落地 **8 个 ADR 实体 / 7 条 depends_on 边**，可做 `trace` / `impact` 递归；但 `.arc` 是**导入时点快照、不追平**，`arc_drift_check.py` 为手动、**不接门禁**（D6）。来源：[tools/arc/README.md](../../tools/arc/README.md)（E1）。

【A】A-30 **实践程度**：方向 A **未实施**——当前没有语义先例检索；决策审计的实际形态 = session JSONL + `step-gate` + `verify-anchor` + M7 账本；契约的 `decision_maker` / `valid_from` / `valid_until` **无机械消费者**（P-050 v1.1 实测：全仓仅文档引用），`confidence` 已写 153 次 / 33 session 但为固定占位。来源：P-050 RESEARCH v1.1 §3.8（E1）+ 本批 A-13 / A-14（E1）。

**B7（复用边界）** Semantica 对本仓真正可迁移的是**决策审计词汇 + 图形态**（八字段、三关系、时点、冲突显式化），不是运行时；运行时路径已被 ARC / 轻量脚本占位，**无需引入 Semantica 本体**。依据：A-26 / A-27 / A-29。

**B8（决策审计三层）** 本仓决策审计可分三层：① **记录契约**（B，已落地）；② **确定性重放**（E1，已落地：session / replay / step-gate）；③ **语义先例检索**（A，缺位）。P-166 的 C-1 / C-2 补的是①的「选项闭合 + 锚点支持」，不补③；③ 在当前 886 条 decision 规模下**无需求信号**。依据：A-27 / A-28 / A-30。

【C】C-8 **单一 schema 纪律**：继续以 `FWK-DECISION-RECORD` 为唯一决策记录 schema，把 C-1（闭集三键）与 C-2（锚点 support 四态）作为**同一契约的增量**，不另建 Semantica 形状的第二套 schema；若未来语义检索触发，先试 ARC 轻量路径（P-035），ARC 不足再评估 Semantica 方向 A。**代价** = 契约升版一次；**不做** = 两套字段语义并存，重演 DIS-009 的指代漂移。依据：A-27 / A-28 / A-29。

## 13. 工作流改善效果、单基座对照与 RPC 部署可行性（v2.2 新增）

> **本节回答三问**：① 引入 Jev 类模型机制对工作流的改善效果是什么；② 不用 Jev、只用单基座模型的收益与代价是什么；③ RPC 框架已完成调研，能否实际部署这些模型。**结论先行**：改善是**局部的**——只对闭集、高频、单次前向可判的判断成立；单基座在开放式、多步推导、状态校验上更优；RPC 的**硬件与模型层可行**，但**适配层、网关寻址、决策评测**三件未完成。

### 13.1 改善效果：四个机制 + 三条硬边界

Jev 类机制对工作流的改善只有四条来源，均已在 §3 取证：

| 改善来源 | 机制 | 工作流表现 | 边界 |
|---|---|---|---|
| 输出即分支 | Choice / Noul / Score 返回类型化值 | 省去 JSON 解析、格式重试、正则兜底 | 选项对 ≠ 答案对（A-5） |
| 单次前向 | 70–500 ms，无 token 生成 | 可放进 agent loop 的每一步 | 需要中间步骤的判断做不到（A-35） |
| 概率可路由 | 分布 + confidence 阈值 | 高置信自动、低置信升级 | confidence 只标记自身错误，不标记 stale input（A-35） |
| 一次多问 | 原子问题并行 | 一次请求回答多个闭集问题 | 子问题拆错会放大错误（A-3） |

**三条硬边界**（A-35 / A-41 / A-5）：

1. **需要“写中间步骤”的判断做不到**：Jev 在 1,131 条真实决策项上覆盖 97.5% 的单次前向可解项，但只覆盖 74% 的 thinking 需求项；16 次状态更新后准确率 53–80%，并会跟随 stale summary（61–100%）。
2. **confidence 不是“输入可信”**：自身错误 AUROC 0.83，继承性错误（stale input）0.53；高置信不能替代状态校验。
3. **无对抗鲁棒性**：提示注入/对抗措辞会扭曲概率；只支持文本、单选项 ≤255、无流式（A-41）。

### 13.2 社区与学术读数

【A】A-31 **采用度**：Jev 在 Vercel AI Gateway 上线两周触达 **35.3% 付费团队**（该网关历史最快），9 月请求量超过其他任何模型，但花费占比仅 **0.15%**。来源：[Seldon](https://seldon-ai.com/blog/state-of-decision-models)（T2）。

【A】A-32 **路由基准**：Wavera Health 2,000 条合成临床路由（1,000 留出）上，Jev 96.1% vs 通用基座 84.6%，错误 154→39；中位 168.1 vs 592.6 ms；$0.055 vs $0.328/千次；0.90 置信阈值接受 80%，接受样本 800/800 正确；Jev-first cascade 97.5% / 175 ms / $0.120/千次，p95 835 ms。来源：[Wavera PDF](https://www.waverahealth.com/media/jev-routing-benchmark.pdf)（T2 独立 field note，合成数据）。

【A】A-33 **招聘初筛**：Jack & Jill 在 150 个岗位、6,000→2,000 初筛上，Jev recall 94.6% vs Gemini 3.1 Flash Lite 93.9%（CI −0.4~+1.8），成本 −88%，每岗位中位筛选用时 20.3→10.3 s；10 天部署并扩展到 15+ 工作流。来源：Seldon 转引 TypeSafe 客户案例（T2）。

【A】A-34 **judge 基准**：JEV-as-a-Judge 在 4,850 条公开判断上排 15 个 judge 第 8，落后 GPT-6 1.7 分，但便宜 277×（$0.044/千次）、中位 0.15 s；对“可从文本读出”的裁决在 3 分内，对需要推导的数学/代码/逻辑掉队；live cascade 在 570 对上新工作负载与 GPT-6 准确率持平、升级 74%、省 1/4 费用。来源：[arXiv 2609.26550](https://arxiv.org/html/2609.26550)（T1 预印本）。

【A】A-35 **能力边界**：Jev 1.13.0 与 23 个开放配置在受控基准上检索/选择到 20k tokens、64 options 全对；但 16 次状态更新后准确率 53–80%，stale summary 被跟随 61–100%；confidence 对自身错误 AUROC 0.83、对继承性错误 0.53；1,131 条真实决策中覆盖 97.5% 单次前向可解项、仅 74% thinking 需求项；带 thinking 的 Qwen3.8-27B 多更新 96%、拒绝 stale 95%。来源：[arXiv 2610.24929](https://arxiv.org/pdf/2610.24929v1)（T1 预印本）。

【A】A-36 **蒸馏替代**：家庭护理排班中，零样本 8B 有 23% 输出畸形；LoRA 调优 Qwen3-8B 在 11.6k 生产决策上达 0.913 一致率，教师 GPT-5.4-nano 重跑自身 prompt 仅 72.7% 自一致；盲评调度员在分歧时支持学生 48–29；SLM 中位延迟约 2.5× 更低、推理成本 5–40× 更低。来源：[arXiv 2610.14576](https://arxiv.org/pdf/2610.14576)（T1 workshop）。

【A】A-37 **社区读数**：Every 1,709 条编辑判断 0.35 s/段 vs 8.83 s、总成本 <$0.01；Firecrawl 编辑缺陷测试 Jev 6/7 vs Fable 7/7；madewithjev 汇总 100,000 帖 20.4 s/$0.67 vs 214 帖/$0.98，26 页施工图 2.9 s/$0.0052（17–21× 便宜、5× 快）；但单 Choice 最多 255 选项、纯文本、无流式。来源：[madewithjev](https://madewithjev.com/jev-vs-llm) / [Firecrawl](https://www.firecrawl.dev/blog/what-is-jev)（T2）。

【A】A-38 **门控/动作/路由案例**：Modem Smart Triggers 在 agent 前置语义门上报告 <1 s、约 $0.0001/事件，未公布 false negative；Browserbase Stagehand 的 act 中位 1.97→0.46 s；Salesforce Agentforce 路由 26 ms vs 1,446 ms（厂商），并需要 prompt drift、组织级 rollout、区域 fallback、仪表盘与回滚。来源：Seldon 转引（T2）。

【A】A-39 **反例**：SecureWorks 仓库用 Jev 判断“上下文是否变化到需要重读”，1,626 次比较 68% 一致；在 1,307 条全读判定“已改”中 382 条被判“未改”（约 29%，容忍度 2%），门控从未真正跳过重读并被关闭；Seldon 另记一次退款工具选择在客户提供退款方式前以 0.98 置信选中，随后保留的 LLM 编造参数；200 任务设置中 34 个 Jev 失败均始于不可逆的错误工具选择。来源：[SecureWorks commit](https://github.com/SecureWorks-GROUP/secureworks-backend/commit/7ea94175297ae81f39284d3d0337ced7866b50a0) + Seldon（T2）。

【A】A-40 **生产化负担**：AgentUnicorn 指出 demo 只能证明集成能跑，不能证明 `0.94` 对应 6% 还是 1% 线上错误；生产需要决策契约（版本化）、代表样本、校准、risk/coverage、threshold + fallback、shadow、trace/replay、监控、结果回收与重评；决策契约应作为版本化制品。来源：[AgentUnicorn](https://agentunicorn.ai/research/decision-models-production)（T2）。

【A】A-41 **能力限制**：Layer3Labs review 指出 Jev 不能做算术/任期计算，提示注入与对抗措辞可扭曲概率，单 Choice 最多 255 选项，仅文本、无流式。来源：[Layer3Labs](https://www.layer3labs.io/guides/jev-review)（T2）。

| 案例 / 研究 | 场景 | 读数 | 证据等级 | 对工作流的含义 |
|---|---|---|---|---|
| **Seldon 采用度**（A-31） | Vercel AI Gateway | 两周触达 35.3% 付费团队；9 月请求量第一；花费占比 0.15% | T2 平台统计 | 采用快 ≠ 替换成功 |
| **Wavera Health**（A-32） | 2,000 条合成路由 / 1,000 留出 | Jev 96.1% vs 84.6%；错误 154→39；168 vs 593 ms；$0.055 vs $0.328/千次；0.90 阈值接受 80% 且 800/800 正确；cascade 97.5% / 175 ms / $0.120（p95 835 ms） | T2 独立 field note，合成数据 | 闭集路由收益真实；cascade 提准确率但抬尾部 |
| **Jack & Jill**（A-33） | 招聘初筛 6,000→2,000 | recall 94.6% vs 93.9%（CI −0.4~+1.8）；成本 −88%；20.3→10.3 s/岗位 | T2 供应商案例 | 同等 recall 下的成本/时延替代 |
| **JEV-as-a-Judge**（A-34） | 4,850 条 judge 判断 | 8/15，落后 GPT-6 1.7 分；277× 便宜；0.15 s；读得出裁决在 3 分内；需推导的掉队；cascade 与 GPT-6 持平、升级 74%、省 1/4 费用 | T1 预印本 | 只适合“读得出”的裁决 |
| **What Can't Jev Decide**（A-35） | 受控 + 1,131 真实决策 | 20k tokens / 64 options 检索全对；16 次更新 53–80%；stale summary 跟随 61–100%；97.5% / 74% | T1 预印本 | 状态校验必须留给推理模型 |
| **Iterate on LLM, Serve on SLM**（A-36） | 家庭护理排班 | 零样本 8B 23% 畸形；调优 8B 0.913 一致率 vs 教师自一致 72.7%；盲评 48–29；2.5× 低延迟 | T1 workshop | 专用小模型可更一致，但需蒸馏 |
| **Every / Firecrawl / madewithjev**（A-37） | 编辑判断 / 缺陷检测 | 0.35 s vs 8.83 s；<$0.01；6/7 vs 7/7 缺陷；100k 帖 20.4 s / $0.67 | T2 社区 | 快/便宜，但漏检不可忽略 |
| **Modem / Browserbase / Salesforce**（A-38） | agent 前置门 / 动作选择 / 路由 | <1 s & $0.0001/event（漏放率未公布）；1.97→0.46 s；26 vs 1,446 ms（厂商） | T2 厂商 | 省整次 run；候选构造与运营生命周期仍是软件 |
| **SecureWorks / Seldon 反例**（A-39） | 重读门控 / 工具选择 | 68% 一致；29% 该改判未改判 vs 2% 容忍；0.98 自信错误；200 任务中 34 个失败均始于不可逆错误工具选择 | T2 公共仓库 + 调研 | 总体一致率掩盖代价高的方向；门控必须 shadow |
| **AgentUnicorn**（A-40） | 生产化 | 决策契约、代表样本、校准、risk/coverage、shadow、trace/replay、监控、变更控制缺一不可 | T2 实践者 | demo 便宜，授权不便宜 |
| **Layer3Labs**（A-41） | 能力边界 | 算术/任期计算失败；注入可扭曲概率；≤255 选项；纯文本；无流式 | T2 review | 不能当通用判断器 |

### 13.3 单基座 vs Jev + cascade

| 维度 | 单基座 | Jev + 基座 cascade | 依据 |
|---|---|---|---|
| 开放式 / 多步推理 | **强** | Jev 不能 | A-35 |
| 状态正确性 | thinking Qwen 96% 多更新 / 95% 拒绝 stale | Jev 53–80% / 跟随 61–100% | A-35 |
| 闭集高频 | 慢、贵、输出需解析 | **快、便宜、typed** | A-32 / A-33 |
| 校准 | token 概率常过自信（Luna 74% 极端值） | 原生分布，但 confidence ≈ p_max（r≈0.9997），不携带额外信息 | A-18（§9） |
| 一致性 | 教师自一致 72.7% | 蒸馏 8B 0.913；零样本 8B 23% 畸形 | A-36 |
| 运维 | 1 个模型 | 决策契约 + 校准 + 阈值 + 监控 + 回放 | A-40 |
| 尾部延迟 | 单次调用 | Jev-only 213 ms；cascade p95 835 ms | A-32 |
| 成本 | $0.328/千次 | $0.055；cascade $0.120 | A-32 |
| 失败形态 | 自信长段落 | 错误选项 + 低置信；也可能 0.98 自信错 | A-39 |

**B9（工作流收益分层）** 成立：Jev 类机制的收益只落在“闭集、高频、单次前向可判、错答有界且可 abstain”的判断；开放式、多步推导、状态校验、一次性方案裁决仍应留给基座推理模型。最优形态不是二选一，而是**确定性脚本 → 专用小模型 → 基座推理 → 人**四层分工，Jev 只在第二层。依据：A-32 / A-34 / A-35 / A-36 / A-40。

补充读数：小模型 + 提示优化在 guarded query routing 上可到 95.74（Qwen3.5 9B），距 Gemma 3 27B 的 96.01 仅 0.3 分；说明部分路由任务“单个小基座”已够，Jev 的边际价值主要是延迟与 typed 输出，而不是准确率。

### 13.4 对本仓 Spec 工作流的判断

**E1 规模**：本仓 187 个 session / 886 条 decision（A-15）。按 Wavera 的每千次差价，886 条的总节省不足 1 美元；按 madewithjev 的单条差价约 17 美元。**推理成本与延迟都不是本仓瓶颈**；瓶颈是评审注意力与证据质量。因此 Jev 在本仓的收益不在吞吐/成本，而在**记录形态**与**可选第二意见**。

| Spec 工作流判断 | 闭集 | 高频 | 需要推导/状态 | 适配 |
|---|---|---|---|---|
| 任务是否需要起 agent / 走哪条流程 | 是 | 高 | 低 | **适合**（RPC 场景） |
| 路由到哪个站/模型/审查臂 | 是 | 高 | 低-中 | **适合**（RPC 场景） |
| 评审发现 P1/P2/P3 分级 | 是 | 中 | 中-高 | 仅第二意见 |
| 锚点 support 四态 | 是 | 高 | 中 | 短锚点可试；跨文档合成不行 |
| 断言 A/B/C 分级 | 是 | 中 | 高 | **不适合** |
| 一次性方案裁决 | 否 | 低 | 高 | **不适合** |
| 是否 done / 是否返工 | 是 | 中 | 高（跨 session 状态） | **不适合**（stale state 盲区） |

**B10（本仓基线）** 本仓应继续“单基座 + 确定性校验器 + 记录契约”；Jev 类模型只作为 **escalate-only 第二意见**，且必须先用历史 decision 做影子回放（C-5/C-7）。不得把模型接进 `step-gate` / pre-commit 的 pass/fail：typed ≠ correct（A-5）、stale state 不自知（A-35）、注入可扭曲概率（A-41）。依据：A-15 / A-35 / A-39 / A-40 / A-41。

【C】C-9 **模型臂只升不放**：任何模型输出只能**增加**审查（标记“待人工复核”/升级到更强模型），不能**减少**审查或直接给“通过”；记录 `model` / `version` / `state_hash` / `options` / `probabilities` / `threshold`，上线前用历史样本 shadow 回放，阈值按本地标注校准。代价 = 一条记录契约增量；不做 = 模型臂可能悄悄降低门槛。

【C】C-10 **专用模型准入线**：只有当判断同时满足①闭集、②高频（建议 ≥100 次/周）、③false negative 代价有界、④本地有 ≥200 条可标注样本，才考虑专用模型；否则保留单基座 + 确定性检查。代价 = 一份准入表；不做 = 为低频判断引入第二套系统与校准负担。

### 13.5 RPC 部署可行性：能装、能跑、能被工作流调用

【A】A-42 **本地 decision 模型**：Ollama 0.35 起提供 `/v1/systemone`，可本地跑 `nimble`（Bespoke 9B）、`tev1`（4B/0.8B）、Clef、pplx-decider-flash；Nimble 9B 在 M5 Max 上平均 91 ms/决策；13 个公开数据集 / 3,880 条决策上平均准确率 Jev 76.0% / Nimble 75.7% / Tev1 4B 73.3% / Tev1 0.8B 63.5%。来源：[Ollama blog](https://ollama.com/blog/ollama-now-supports-jev-style-decision-models)（T2）。

【A】A-43 **RPC 现状（E1）**：三站 Strix Halo 128 GB UMA / GTT 125.8 GB；B 站 DeepSeek 占 84 GB 后余约 41.8 GB，A 站余约 15.2 GB；`infer-load` / `infer-unload` + `llama-server@<alias>` + per-alias conf/port + 容量门 + `--keep` 已具备；`model-eval` 为生成式评测；vLLM 仅 AWQ；未装 Ollama；`multi-model-per-station` 将 P2 端口真值 / P3 网关寻址列为非目标，客户端硬编码 `127.0.0.1:8080`，第二模型只能 `ssh <站> curl`。来源：`D:\RPC\spec\multi-model-per-station\DESIGN.md` §1.2/§2.1/§2.3 + `D:\RPC\spec\infer-load\DESIGN.md` + `D:\RPC\spec\model-eval\DESIGN.md`（E1）。

**三门槛**：

| 门槛 | 现状 | 结论 |
|---|---|---|
| 能装 | 125.8 GB GTT；9B Q4/Q8 可放 B/C；144M–421M CPU 可跑 | ✅ |
| 能跑 | GGUF 生成模型可跑；decision 模型需 `/v1/systemone` 或 logits 包装；encoder 模型需 ONNX/PyTorch 服务 | ⚠️ 部分 |
| 能被工作流调用 | 第二模型无网关寻址；客户端 8080 写死；无 systemone 适配层 | ❌ 未完成 |

**逐模型**：

| 模型 | 形态 | 现在能否跑 | 最短路径 |
|---|---|---|---|
| **Bespoke Nimble 9B** | Qwen3.5-9B LoRA | **能**（B/C 余量足够） | Ollama 0.35+ `nimble` + `/v1/systemone`；本地 91 ms（M5 Max，A-42） |
| **Tev1 4B / 0.8B** | Together AI 实验模型 | **能** | Ollama `tev1` / `tev1:0.8b` |
| **PPLX Decider Flash** | 4B/27B 开放模型 | **能**（27B 需 B/C） | Ollama 兼容端点 |
| **Julia 1** | 144M encoder | 硬件能，工具不能 | ONNX/PyTorch CPU 服务 |
| **Laya** | 421M ModernBERT | 硬件能，工具不能 | ONNX/PyTorch CPU 服务；CPU 193–464 ms |
| **Chinese-Jev** | 编码器 + 分域头 | 硬件能，工具不能 | 项目代码 + CPU 服务；报告平均 15 ms |
| **AnyJev 8B** | 8B 免训练层 | 能，需 adapter | Transformers/vLLM + prefill logits |
| **Open-Jev Qwen3-4B** | 4B LoRA | 能，需 adapter | llama.cpp LoRA + logprob / vLLM |
| **托管 Jev** | 云端 | 不推荐 | 数据外发，违本地优先 |

**B11（RPC 三门槛）** “能装”已由 `infer-load` / `multi-model-per-station` / `model-eval` 调研回答；“能跑”对 0.8B–9B 开放 decision 模型已具备（Ollama 0.35+），对 encoder 类需新增 CPU 服务；“能被工作流调用”尚未完成（systemone 适配层 + 第二模型网关寻址 + 决策评测口径）。因此现在应做**不改 D7 门禁的 shadow 试点**，不是直接上生产门控。依据：A-42 / A-43。

【C】C-11 **RPC 决策模型试点最小包**：① 选一个高频闭集判断（如“任务是否需要起 agent”/“路由到哪个站/模型”）；② 从 task card / run 记录构造 200–500 条带标签样本；③ 基线 = 当前单基座，候选 = Nimble 9B 或 Tev1 0.8B（Ollama，B/C 站）；④ 只测 accuracy、阈值下 coverage、ECE、p50/p95、false negative 代价；⑤ shadow 1–2 周，模型只记录不裁决；⑥ 达标后才允许 escalate-only，最后才做网关寻址。代价 = 一次性数据工程与 1–2 周观察；不做 = 无法证明本地替换优于现状，也无法证明不会漏放。

### 13.6 本节诚实边界

- 社区/供应商案例均为自报，未在本仓或 RPC 复现（H7）；Wavera 为合成数据、单域流量。
- Jev 架构未公开；`confidence` 仅 p_max，不能当“输入正确”的证据（A-35）。
- RPC 的 Strix Halo latency / accuracy 未实测（H8）；Ollama 与容量门、网关的交互未验证。
- C-9/C-10/C-11 均为候选建议，未实施；本节不改任何门禁、schema、运行时代码。

## 14. 证据边界与文献验证

### 14.1 文献验证表（F4）

| 引用 | ID | 验证方式 | 状态 | 命中或差异 |
|---|---|---|---|---|
| TypeSafe Jev Introduction | `https://docs.typesafe.ai/introduction` | 官站直读 | 已解析 | 命中：四原语 / 原子问题 |
| TypeSafe Jev Confidence | `https://docs.typesafe.ai/confidence` | 官站直读 | 已解析 | 命中：分布导出 / 风险阈值 / unknown |
| Reactify Handbook | `https://www.reactify-solutions.com/handbooks/jev/overview` | 直读 | 已解析（T2） | 命中：typed ≠ correct |
| CellCog Jev 指南 | `https://cellcog.ai/blog/how-to-use-jev-in-your-agent/` | 直读 | 已解析（T2） | 命中：五测 / 62.6%→95.1% / 0.023→0.793 |
| SerpApi 事实核查 | `https://serpapi.hashnode.dev/getting-started-with-jev-building-a-fact-checker-with-serpapi` | 直读 | 已解析（T2） | 命中：四态裁决 |
| JEV vs LLMs（七项复现） | `arXiv:2610.06625v2` | 全文直读 | 已解析（T1 预印本） | 命中：准确率相当 / 无成本优势 / 速度优势 / 校准不总优于 Qwen27B |
| Open-Jev / JevLite | `arXiv:2609.23959` | 全文直读 | 已解析（T1 预印本） | 命中：Qwen3-4B + LoRA + 温度 → AUROC .974 / ECE .052 / 64.5 ms |
| Chinese-Jev | `arXiv:2609.36965` | 摘要直读 | 已解析（T1 摘要） | 命中：中文超 Jev 1.24% / 医疗 +4.0% / 15 ms |
| System One Models 聚合站 | `https://systemonemodels.ai/` | 直读 | 已解析（T2） | 命中：20+ 竞品 / 各模型卡 |
| Julia 1 模型卡 | `https://systemonemodels.ai/supersonic-labs/julia-1` | 直读 | 已解析（T2） | 命中：144M / 73.15% / 169 ms / Apache-2.0 |
| Laya 模型卡 | `https://systemonemodels.ai/convai-innovations/laya` | 直读 | 已解析（T2） | 命中：421M / 39.5 ms / 512 上下文 |
| Bespoke Nimble 9B 模型卡 | `https://systemonemodels.ai/bespoke-labs/bespoke-nimble-9b` | 直读 | 已解析（T2） | 命中：90.1% / ECE .054 / 配方数据公开 |
| AnyJev 模型卡 | `https://systemonemodels.ai/nokia/anyjev` | 直读 | 已解析（T2） | 命中：8B / 免训练层 / 77.1% |
| OMG DMN 1.7 Beta1 | `https://www.omg.org/spec/DMN/1.7/Beta1/PDF` | 规范片段直读 | 已解析 | 命中：两层 / hit policy |
| Toulmin 模型讲义 | `https://sjc.awsl.im/writingcenter/docs/handouts/Toulmin%20Model%20of%20Argumentative%20Writing.pdf` | 直读 | 已解析（T1 二手） | 命中：六要素 |
| Seldon 决策模型综述 | `https://seldon-ai.com/blog/state-of-decision-models` | 直读 + 片段 | 已解析（T2） | 命中：Vercel 35.3% / 0.15%；SecureWorks 68% / 29%；Salesforce 26 vs 1,446 ms |
| Wavera 路由 field note | `https://www.waverahealth.com/media/jev-routing-benchmark.pdf` | PDF 全文直读 | 已解析（T2 独立） | 命中：96.1 vs 84.6；168 vs 593 ms；$0.055 vs $0.328；cascade 97.5% |
| JEV-as-a-Judge | `arXiv:2609.26550` | 全文直读（关键段） | 已解析（T1 预印本） | 命中：8/15；1.7 分；277×；0.15 s；cascade 升级 74% |
| What Can't Jev Decide? | `arXiv:2610.24929` | 全文直读 | 已解析（T1 预印本） | 命中：20k / 64 options；53–80%；AUROC .83/.53；97.5%/74% |
| Iterate on an LLM, Serve on an SLM | `arXiv:2610.14576` | 全文直读 | 已解析（T1 workshop） | 命中：0.913 vs 72.7%；48–29；2.5×；23% 畸形 |
| madewithjev | `https://madewithjev.com/jev-vs-llm` | 直读 | 已解析（T2） | 命中：67.8%；1/290 成本；1/195 时间；6/7 vs 7/7；255 选项 |
| Ollama decision models | `https://ollama.com/blog/ollama-now-supports-jev-style-decision-models` | 直读 | 已解析（T2） | 命中：v0.35 `/v1/systemone`；nimble 91 ms；76.0/75.7 |
| AgentUnicorn 生产化 | `https://agentunicorn.ai/research/decision-models-production` | 直读（关键段） | 已解析（T2） | 命中：决策契约 / 校准 / risk-coverage / replay |
| Layer3Labs Jev Review | `https://www.layer3labs.io/guides/jev-review` | 直读（摘要） | 已解析（T2） | 命中：算术失败；注入；255 选项；纯文本 |
| SecureWorks 迁移记录 | `https://github.com/SecureWorks-GROUP/secureworks-backend/commit/7ea94175297ae81f39284d3d0337ced7866b50a0` | 直读 | 已解析（T2） | 命中：68%；382/1,307；门控关闭 |

### 14.2 诚实边界

- **预印本**：2610.06625 / 2609.23959 / 2609.36965 / 2609.26550 / 2610.24929 均未经同行评审；2610.14576 为 NeurIPS 2026 workshop（已接收，非期刊）；Jev 架构未公开，RLCD 无法直接核验。
- **第三方读数未本机复现**：各模型卡的 accuracy / latency 为厂商或聚合站自报，未在本仓硬件上复测（H4）。
- **中文适用性**：Chinese-Jev 的「超 Jev 1.24%」是在其自建 CJ-Bench 上；本仓语料未测。
- **任务形态差异**：现有基准以短文本分类 / 标注为主；「方案裁决」类长文本、多约束决策未覆盖（H5）。
- **形态借鉴 ≠ 有效性证据**：本批不声称「加字段会提升决策质量」（H1）。
- **工作流案例未独立复现**：Seldon / Wavera / 厂商案例 / 社区读数均为自报或合成数据，未在本仓或 RPC 上复测（H7）；Wavera 为单域合成流量，不能外推真实请求分布。
- **RPC 未实测**：Strix Halo 上的 decision 模型 latency / accuracy、Ollama 与容量门 / 网关的交互均未验证（H8）；C-9/C-10/C-11 未实施。

## 15. 外部来源清单

- [TypeSafe Jev — Introduction](https://docs.typesafe.ai/introduction)
- [TypeSafe Jev — Confidence](https://docs.typesafe.ai/confidence)
- [Reactify Handbook — What is Jev?](https://www.reactify-solutions.com/handbooks/jev/overview)
- [CellCog — Where Does Jev Fit?](https://cellcog.ai/blog/how-to-use-jev-in-your-agent/)
- [SerpApi — Building a Fact Checker with Jev](https://serpapi.hashnode.dev/getting-started-with-jev-building-a-fact-checker-with-serpapi)
- [arXiv 2610.06625 — JEV versus LLMs](https://arxiv.org/pdf/2610.06625)
- [arXiv 2609.23959 — Open-Jev on CallScreenBench](https://arxiv.org/html/2609.23959)
- [arXiv 2609.36965 — Chinese-Jev](https://arxiv.org/abs/2609.36965)
- [arXiv 2610.02076v2 — LLMs Are Already Jev-Style Decision Models](https://arxiv.org/pdf/2610.02076v2)
- [System One Models](https://systemonemodels.ai/)
- [Julia 1 模型卡](https://systemonemodels.ai/supersonic-labs/julia-1)
- [Laya 模型卡](https://systemonemodels.ai/convai-innovations/laya)
- [Bespoke Nimble 9B 模型卡](https://systemonemodels.ai/bespoke-labs/bespoke-nimble-9b)
- [AnyJev 模型卡](https://systemonemodels.ai/nokia/anyjev)
- [MarkTechPost — 20 Jev Alternatives](https://www.marktechpost.com/2026/10/17/20-jev-alternatives-the-decision-models-taking-on-typesafe-in-2026/)
- [决策模型品类全景](https://jev.meetcoding.cn/ecosystem/landscape)
- [OMG DMN 1.7 Beta1](https://www.omg.org/spec/DMN/1.7/Beta1/PDF)
- [Toulmin Model 讲义](https://sjc.awsl.im/writingcenter/docs/handouts/Toulmin%20Model%20of%20Argumentative%20Writing.pdf)
- [Design Rationale（IBIS/QOC/DRL）](https://notes.dsebastien.net/30+Areas/33+Permanent+notes/33.02+Content/Design+Rationale)
- [Seldon — The state of decision models](https://seldon-ai.com/blog/state-of-decision-models)
- [Wavera Health — Specialized Decisions, Frontier Reasoning](https://www.waverahealth.com/media/jev-routing-benchmark.pdf)
- [arXiv 2609.26550 — JEV-as-a-Judge](https://arxiv.org/html/2609.26550)
- [arXiv 2610.24929 — What Can't Jev Decide?](https://arxiv.org/pdf/2610.24929v1)
- [arXiv 2610.14576 — Iterate on an LLM, Serve on an SLM](https://arxiv.org/pdf/2610.14576)
- [madewithjev — Jev vs an LLM](https://madewithjev.com/jev-vs-llm)
- [Ollama — Jev-style decision models](https://ollama.com/blog/ollama-now-supports-jev-style-decision-models)
- [AgentUnicorn — Decision models in production](https://agentunicorn.ai/research/decision-models-production)
- [Layer3Labs — Jev Review 2026](https://www.layer3labs.io/guides/jev-review)
- [Firecrawl — What Is Jev?](https://www.firecrawl.dev/blog/what-is-jev)
- [SecureWorks — disabling commit](https://github.com/SecureWorks-GROUP/secureworks-backend/commit/7ea94175297ae81f39284d3d0337ced7866b50a0)

## 16. 分阶段执行路线（v2.3 新增）

> **本节是执行计划，不是新证据**：把 §13 的判断与 C-1~C-11 重排为五个阶段门；每阶段只回答一个问题，不通过就停。**第一阶段明确不引入 Jev、不引入任何新模型**；后续阶段是否启动由前一阶段读数决定。依据：A-15 / A-32 / A-35 / A-36 / A-40 + B9 / B10 / B11。

【C】C-12 **分阶段执行路线**：按 P1→P2→P3→P4→P5 推进，每阶段设退出判据；**P1 零模型、P2 单基座 shadow、P3 专用模型 shadow、P4 escalate-only、P5 可选级联**；Spec 轨道止于 P1/P2，RPC 轨道才可能到 P4/P5。**代价** = 一份路线表与阶段读数；**不做** = 直接引入 Jev，给未验证的记录形态加速。

### 16.1 路线总览

| 阶段 | 只回答的问题 | 引入什么 | 退出判据 | 不通过 |
|---|---|---|---|---|
| **P1 记录层** | 闭集记录本身有没有价值？ | **零模型**：C-3 五测路由 + C-4 Toulmin 三键 + C-1/C-2 人工试填 + C-8 单一 schema | 20 条历史 decision：伪选项 ≤10%、support 一致率 ≥80%、单条中位 ≤2 分钟 | 退为模板指引，**停止**，不进入 P2 |
| **P2 单基座辅助** | 现有基座 + 结构化 prompt 是否已经够用？ | 现有 Qwen/DeepSeek，**shadow，无裁决权** | 100–200 条：option recall ≥90%、support 一致 ≥80%、false-support ≤5%、成本/延迟可接受 | 失败集中在闭集/校准 → P3；否则停止 |
| **P3 专用模型影子** | Jev 类小模型是否真的更好？ | Nimble 9B / Tev1 0.8B / Chinese-Jev / Julia 1，本地或 RPC，**shadow** | 200–500 条：accuracy ≥ 基线 + margin、false negative ≤ 容忍、coverage ≥ 目标、p95 达标、无切片退化 | 保留 shadow，不部署 |
| **P4 只升不放** | 模型能不能安全地增加审查？ | 接入选定模型，**只能升级审查，不能给通过** | shadow 1–2 周：false negative 不升、评审负担可接受、回滚演练通过 | 回退 P2/P1 |
| **P5 级联/路由（可选）** | 级联的经济性是否成立？ | Jev-first cascade + 尾部延迟监控 | 高频、false-negative 代价有界、p95 可接受 | 停在 P4 |

### 16.2 P1 记录层（零模型）

**范围**：

- **C-3 五测路由**：闭集 / 复发 / 错答有界 / 状态可容纳 / 会改变动作；满足才用闭集记录。
- **C-4 Toulmin 三键**：`warrant` / `rebuttal` / `qualifier`，只对 A/B 类断言相关决策要求，不做硬门禁。
- **C-1 闭集三键**：`options[]`（≥2，含 `status_quo` 或 `abstain`）、`chosen`、未选项 `reject_reason`。
- **C-2 锚点 support 四态**：`supported / contradicted / mixed / insufficient_evidence`。
- **C-8 单一 schema**：全部并入 `FWK-DECISION-RECORD` v1.2，不另建第二套。

**交付**：

1. `DECISION_RECORD_CONTRACT` v1.2-draft（字段先选填）。
2. 20 条历史 decision 试填表 + 三项读数。
3. 一份 Review 抽检清单。
4. 一张“通过 / 退回”结论。

**约束**：

- 不改 `step-gate` 的 pass/fail；最多加 lint 警告。
- 不引入任何模型、API、校准、label-token。
- 不碰 RPC、M7 账本、pre-commit 六 hook。

**为什么先做**：本仓 886 条 decision / 187 个 session，推理成本与延迟都不是瓶颈；真正的缺口是替代方案记录率只有 **9.8%**（A-15），以及锚点只能证明“文件存在”。P1 先验证记录形态本身是否可填、可复核，再谈模型。

### 16.3 P2 单基座辅助（仍不引入 Jev）

**目的**：在进入专用模型前，先回答“现有基座 + 结构化 prompt 是否已经够用”。

**做法**：

- 用现有 Qwen/DeepSeek 生成候选 `options[]` 与 `support` 初判；
- **shadow**：模型只填草稿，人做最终 `chosen` / `reject_reason` / `support`；
- 100–200 条历史 decision 对照，记录 option recall、support 一致率、false-support 率、成本与延迟。

**退出判据**：option recall ≥90%、support 一致 ≥80%、false-support ≤5%、成本/延迟可接受。

**停止规则**：P2 达标 ⇒ **不进入 P3、不引入 Jev**。这是本路线最重要的省钱点；已有读数显示小模型 + 提示优化在部分路由任务上可接近 27B，而零样本 8B 仍可能 23% 输出畸形（A-36），所以必须先测“够不够”，而不是直接换模型。

### 16.4 P3 专用模型影子（Jev 类）

**前置**：P2 失败且失败集中在闭集/校准；判断同时满足 C-10 四条准入（闭集 / 高频 / false negative 代价有界 / ≥200 条本地标注）。

**范围**：

- 候选：Nimble 9B、Tev1 0.8B、Chinese-Jev、Julia 1；优先本地或 RPC，不接托管 Jev（数据外发）。
- 200–500 条带标签样本；版本锁定；**shadow，无裁决权**。
- 指标：accuracy、阈值下 coverage、ECE、false negative、p50/p95、切片退化。

**退出判据**：accuracy ≥ 基线 + margin；false negative ≤ 容忍；coverage ≥ 目标；p95 达标；无关键切片退化。

**边界**：只用于闭集判断；不用于需要中间步骤、状态校验、开放式方案裁决（A-35）。Jev 类模型的 `confidence` 只是 p_max，不能当“输入正确”的证据。

### 16.5 P4 只升不放（escalate-only）

**前置**：P3 通过。

**做法**：

- 模型输出只能**增加**审查（标记“待人工复核”/升级到更强模型），不能**减少**审查或直接给“通过”；
- 记录 `model` / `version` / `state_hash` / `options` / `probabilities` / `threshold`；
- 阈值按本地标注校准；shadow 1–2 周；回滚演练通过后才接入。

**退出判据**：false negative 不升、评审负担可接受、回滚可执行。**不通过** ⇒ 回退 P2/P1。

### 16.6 P5 级联/路由（可选）

**前置**：P4 稳定，且判断满足高频、false-negative 代价有界。

**做法**：Jev-first cascade；监控 p95（Wavera 的 cascade p95 为 835 ms，高于 Jev-only 的 213 ms，A-32）；比较总成本与总准确率。

**退出判据**：级联的净收益为正且尾部延迟可接受。**否则停在 P4**。

### 16.7 两条轨道

| 轨道 | 路径 | 停止点 |
|---|---|---|
| **Spec_Workflow** | P1 → P2 | P2 通过即停止；886 条 decision 规模下 P3 之后的成本收益大概率不成立 |
| **RPC 集群** | P1 → P2 → P3 → P4 → P5 | 只有高频、闭集、false-negative 代价有界的判断才进入 P3+ |

### 16.8 与 C-1~C-11 的映射

| 阶段 | 复用的建议 |
|---|---|
| P1 | C-1 / C-2 / C-3 / C-4 / C-8 |
| P2 | 单基座结构化辅助（本阶段新增，不占 C 编号） |
| P3 | C-6 / C-7 / C-10 / C-11 |
| P4 | C-5 / C-9 |
| P5 | C-11 + cascade 监控 |

### 16.9 最小第一步与回退

**最小第一步**：开一个 **T3 / Layer-0 试点批**（P 号待裁决），只做 P1：

1. 写 C-3 路由表 + C-4 Toulmin 清单；
2. 选 20 条历史 decision 做 C-1/C-2 试填；
3. 记录伪选项率、support 一致率、单条耗时；
4. 达标 → 契约 v1.2 + lint；不达标 → 只保留模板指引；
5. 不进入 P2，直到 P1 有读数。

**回退（R-P166-5）**：删 §16 + 还原 RESEARCH v2.2 + 删 C-12 + 还原 §0 C 计数 11 + 删 PROGRESS / CODE_WIKI 的 v2.3 行。

## 17. 阶段调研输入与证据门槛（v2.4 新增）

> **本节补的是 §16 的“阶段入口条件”**：每个阶段进入实施前，agent 必须提交一份与决策相关的调研证据包；**不是每个阶段都要求算法源码**——P1 只到标准/校验器级，P2 建议源码级，P3/P4/P5 必须源码级。问答只作失败模式，必须与源码或论文三角验证。

【C】C-13 **阶段调研证据包**：每个阶段进入前提交“问题 / 来源 / 等级 / 影响 / 许可证 / 未解决项”证据包；P1 标准/校验器级、P2 建议源码级、P3/P4/P5 必须源码级；**3 类来源各 ≥1、1 个可运行参考、2 个失败模式、1 个被否决方案**；问答只作失败模式并须三角验证。**代价** = 每阶段一份证据包；**不做** = 实施阶段靠转述与记忆选型。

### 17.1 五条原则

| 原则 | 含义 | 反例 |
|---|---|---|
| **决策相关** | 只调研会改变本阶段实现选择的问题 | 为“完整性”通读整个仓库 |
| **分级要求** | P1 标准/契约级；P2 建议源码级；P3/P4/P5 必须源码级 | 所有阶段统一要求算法源码 |
| **源码优先** | 记录 `repo + commit + 文件 + 行`；论文记 `§` | 只引用博客二手结论 |
| **问答降级** | GitHub Issue / Stack Overflow / Reddit 属 T3，只作失败模式 | 用一条 Issue 决定架构 |
| **时间盒** | 每阶段 3–5 个主来源，够了就停 | 无限调研、以调研替代实施 |

### 17.2 阶段 × 调研矩阵

| 阶段 | 调研问题 | 最低来源要求 | 证据包产物 | 不满足 |
|---|---|---|---|---|
| **P1 记录层** | 现有 schema 标准如何表达闭集选项与 support 四态？校验器有哪些坑？ | 2 个标准（MADR / ADR / DMN / Toulmin / IBIS 中选）+ 1 个校验实现（JSON Schema / pydantic / cue）；**不要求算法源码** | C-3 路由表 + C-4 清单 + 20 条试填读数 | 退为模板指引，停止 |
| **P2 单基座辅助** | 结构化输出、约束解码、置信度校准、prompt 优化怎么做？ | 3 个源码级参考（Outlines / Guidance / llama.cpp GBNF / vLLM guided decoding 中选）+ 1 个可运行 + 2 篇论文 + 2 条问答 | prompt spec + shadow 方案 + 失败模式清单 | 只做零样本 shadow，不进入 P3 |
| **P3 专用模型影子** | label-token 读出、LoRA、logits 接口、温度校准、许可证 | 3 个模型/推理仓库（Open-Jev / Nimble / Laya / Julia 1 / vLLM / llama.cpp 中选）+ commit + 文件行 + 2 篇论文 + 2 条部署问答 | 部署配方 + 决策评测套件 + 许可证记录 | 保留 shadow，不部署 |
| **P4 escalate-only** | 路由/fallback、guardrail、人工复核、trace 怎么实现？ | 2 个实现（RouteLLM / FrugalGPT / LiteLLM / Guardrails 中选）+ 1 篇论文 + 1 条 Issue | escalate-only 设计 + 回滚预案 | 回退 P2/P1 |
| **P5 级联/路由** | 级联、尾部延迟、成本-质量怎么权衡？ | 2 个实现 + 2 篇论文 + 1 个公开 benchmark | 级联评估报告 | 停在 P4 |

**关键区分**：

- **进入实施阶段前**：必须提交证据包，作为阶段入口门。
- **实施过程中**：只允许针对阻塞点做**定向源码阅读**，不允许重新开一轮开放式调研。

### 17.3 研究证据包模板

| 字段 | 内容 |
|---|---|
| `question` | 1–3 个会改变实现的问题 |
| `source` | 类型（源码/论文/问答/官方文档）+ URL + commit / § / 行 |
| `grade` | E1 源码直读 / T1 论文 / T2 社区 / T3 问答 |
| `claim` | 这条来源支持/反对什么 |
| `impact` | adopt / reject / avoid，具体改哪一行设计 |
| `license` | 代码来源的许可证（Apache-2.0 / MIT 等） |
| `unresolved` | 未解决问题 + 触发条件 |

### 17.4 收口判据

一份证据包**同时满足**以下四条，才算通过阶段入口：

1. **3 类来源齐全**：源码 + 论文 + 问答至少各 1 条（P1 可用标准替代论文）。
2. **1 个可运行参考**：能在本机或 RPC 复跑的最小示例。
3. **2 个失败模式**：来自 Issue / 论文 / 源码注释，不能只写“可能失败”。
4. **1 个被否决方案**：说明为什么不选，避免只列支持证据。

任一缺失 → 只能记“证据不足”，不得进入下一阶段。

### 17.5 反形式化护栏

1. **不改变决策的源码不读**——读了也要在 `impact` 写“无影响”；连续两次出现即停止该类调研。
2. **问答不能单独作证据**——至少与源码或论文交叉。
3. **源码级调研 ≠ 复制代码**——零依赖仓库默认只读；复制须过许可证与兼容性裁决。
4. **阶段入口门 ≠ 阶段出口门**——证据包在实施前验收；实施后再补调研视为事后合理化。
5. **P1 明确不要求算法源码**——记录层是标准与契约问题，不是算法问题。
6. **调研包不新增真值源**——它是阶段门的证据附件，不替代 session / PROGRESS / M7。

### 17.6 与 §16 / C-12 的关系

- **§16 定阶段**：P1→P5 的顺序与退出判据。
- **§17 定入口**：每个阶段进入前需要什么级别的调研证据。
- **C-12 定路线**：整体分阶段执行；**C-13 定证据包**：阶段入口的调研门槛。
- 两者都是计划，不是有效性证据；未执行前不得声称“调研充分”。

**回退（R-P166-6）**：删 §17 + 删 C-13 + 还原 §0 C 计数 12 + 还原 RESEARCH v2.3 + 删 PROGRESS / CODE_WIKI 的 v2.4 行。

---

## 附录 A. A 事实类断言清单（43 条）

| # | 断言 | 取证 |
|---|---|---|
| A-1 | Jev = TypeSafe System One；state + 类型化问题 → 结构化答案，不生成文本 | T1 官站 |
| A-2 | 四原语 Choice / Score / Noul / Box 及返回形态 | T1 官站 |
| A-3 | 原子问题原则：复杂判断拆子问题 + 代码合成 | T1 官站 |
| A-4 | confidence 由分布导出；阈值按风险；unknown 有用 | T1 官站 |
| A-5 | 类型化不保证正确；只能 escalate-only | T2 Reactify / CellCog |
| A-6 | 五条准入测试 | T2 CellCog |
| A-7 | 单裁决 62.6%→五子问 95.1%；移除 unknown 校准误差 0.023→0.793 | T2 CellCog |
| A-8 | 四态事实裁决 | T2 SerpApi |
| A-9 | LLM-as-Jev 从方括号标识符概率抽取决策 | T1 arXiv 2610.02076v2 |
| A-10 | DMN 两层 + hit policy 七类 | T1 OMG |
| A-11 | Toulmin 六要素 | T1 二手 |
| A-12 | IBIS / QOC / DRL | T1 二手 |
| A-13 | FWK-DECISION-RECORD v1.1 八字段 + 两时点 + I-1~I-4 | E1 契约 |
| A-14 | step-gate 硬校验与锚点软形态；verify-anchor 不接门禁；F1-F5 自述 | E1 源码 |
| A-15 | 187 session / 886 decision / 886 evidence / 1,576 锚点 / 87（9.8%）/ 429 字符 | E1 机械重数 |
| A-16 | 七项政治学复现：JEV vs GPT-6 Luna vs Qwen3.8-27B | T1 arXiv 2610.06625 |
| A-17 | 准确率相当 / 无成本优势 / 速度优势 / 校准不总优于 Qwen27B | T1 同上 |
| A-18 | Luna 74% 极端概率 / Qwen 16% / confidence r=.9997 / 输入 token 1.2–3.3× | T1 同上 |
| A-19 | Qwen3-4B + LoRA + 温度 → AUROC .974 / ECE .052 / 64.5 ms / 非劣 | T1 arXiv 2609.23959 |
| A-20 | Chinese-Jev：中文通用超 Jev 1.24% / 医疗 +4.0% / 15 ms / 20.3× | T1 arXiv 2609.36965 |
| A-21 | Bespoke Nimble 9B：90.1%（Jev 93.2%）/ ECE .054 / 配方数据公开 | T2 模型卡 |
| A-22 | Julia 1：144M / 73.15%（Jev 72.70%）/ CPU / Apache-2.0 | T2 模型卡 |
| A-23 | Laya：421M / ModernBERT / 39.5 ms（T4）/ 512 上下文 | T2 模型卡 |
| A-24 | AnyJev：8B / 免训练层 / 77.1% / 300 标注校准 | T2 模型卡 |
| A-25 | 4 周 20+ 竞品；四套独立榜单，名次不迁移 | T2/T3 聚合站 |
| A-26 | P-015 Semantica 0.6.6 源码级核验（25A+2B+6C+5H）；与本仓哲学/机制同构 | E1 P-015 RESEARCH v1.4 |
| A-27 | 方向 A 语义先例检索 = 候选未触发；B schema 吸收 = 已实施；C 全量替换 = 否决 | E1 P-015 §4 |
| A-28 | FWK-DECISION-RECORD v1.1 八字段 + 两时点 + I-1~I-4；I-4 非验证机制；confidence 固定占位 | E1 契约 |
| A-29 | ARC = 8 ADR 实体 / 7 depends_on 边；导入时点快照、不追平；drift 手动不接门禁 | E1 tools/arc |
| A-30 | 方向 A 未实施；决策审计实态 = session + step-gate + verify-anchor + M7；契约字段无机械消费者 | E1 P-050 §3.8 + 本批 A-13/A-14 |
| A-31 | Vercel：Jev 两周触达 35.3% 付费团队；9 月请求量第一；花费占比 0.15% | T2 Seldon |
| A-32 | Wavera：96.1% vs 84.6%；168 vs 593 ms；$0.055 vs $0.328/千次；cascade 97.5% | T2 独立 field note |
| A-33 | Jack & Jill：recall 94.6% vs 93.9%；成本 −88%；20.3→10.3 s/岗位 | T2 供应商案例 |
| A-34 | JEV-as-a-Judge：8/15；落后 1.7 分；277× 便宜；0.15 s；cascade 升级 74% | T1 预印本 |
| A-35 | What Can't Jev Decide：20k/64 options 全对；16 更新 53–80%；AUROC .83/.53；97.5%/74% | T1 预印本 |
| A-36 | Iterate/Serve：零样本 8B 23% 畸形；调优 8B 0.913 vs 教师 72.7%；盲评 48–29；2.5× | T1 workshop |
| A-37 | 社区：Every 0.35 vs 8.83 s；Firecrawl 6/7 vs 7/7；100k 帖 20.4 s/$0.67；255 选项 | T2 社区 |
| A-38 | Modem <1 s / $0.0001；Browserbase 1.97→0.46 s；Salesforce 26 vs 1,446 ms | T2 厂商 |
| A-39 | SecureWorks 68%；29% 该改判未改判 vs 2%；0.98 自信错误；34/200 失败始于不可逆工具选择 | T2 公共仓库 + 调研 |
| A-40 | AgentUnicorn：决策契约 / 代表样本 / 校准 / risk-coverage / shadow / replay / 监控 | T2 实践者 |
| A-41 | Layer3Labs：算术失败；注入可扭曲概率；≤255 选项；纯文本；无流式 | T2 review |
| A-42 | Ollama 0.35 `/v1/systemone`；nimble 91 ms；76.0/75.7/73.3/63.5 | T2 Ollama |
| A-43 | RPC：125.8 GB GTT；B 余 41.8 GB；无 Ollama / 无 systemone / P2/P3 未做 / 8080 写死 | E1 D:\RPC 三文档 |

## 附录 B. B 推断类断言清单（11 条）

```
{"id": "B1", "type": "可迁移核心", "text": "Jev 可迁移的是闭集选项、abstain、分解判断、类型化裁决四个记录形态，不是模型或置信度"}
{"id": "B2", "type": "成本分层", "text": "options/chosen/reject_reason 与锚点 support 四态可机械校验，成本最低；Toulmin 字段属散文层，不能做硬门禁"}
{"id": "B3", "type": "置信度边界", "text": "Jev 式校准仅对闭集复发决策成立；对一次性架构决策强行引入 confidence 属伪精度，与 P-016 D2 冲突"}
{"id": "B4", "type": "品类商品化", "text": "Jev 的护城河是接口 + 校准数据 + 集成，不是模型本身；144M–9B 开放模型已在多个基准上逼近"}
{"id": "B5", "type": "本仓路径", "text": "本仓应走小模型 + label-token 读出 + 温度校准；中文优先 Chinese-Jev 形态、配方优先 Bespoke、CPU 优先 Julia 1"}
{"id": "B6", "type": "不可替代性判定", "text": "Jev 对 Qwen3.8-27B 没有不可替代优势：仅速度与概率易解析占优，准确率相当、校准不总更优、成本无优势"}
{"id": "B7", "type": "复用边界", "text": "Semantica 可迁移的是决策审计词汇与图形态，不是运行时；ARC/轻量脚本已占位，无需引入 Semantica 本体"}
{"id": "B8", "type": "决策审计三层", "text": "记录契约（已落地）→ 确定性重放（已落地）→ 语义先例检索（缺位）；C-1/C-2 补第一层，第三层在 886 条规模下无需求信号"}
{"id": "B9", "type": "工作流收益分层", "text": "Jev 类机制的收益只落在闭集、高频、单次前向可判、错答有界且可 abstain 的判断；开放式、多步推导、状态校验、一次性方案裁决留给基座推理"}
{"id": "B10", "type": "本仓基线", "text": "本仓应继续单基座 + 确定性校验器 + 记录契约；Jev 只做 escalate-only 第二意见，不得进入 step-gate 或 pre-commit 的 pass/fail"}
{"id": "B11", "type": "RPC 三门槛", "text": "能装已具备、能跑对 0.8B–9B 部分具备、能被工作流调用未完成（systemone 适配层 + 第二模型网关寻址 + 决策评测口径）"}
```

## 附录 C. 假设区（8 条）

| # | 假设 | 未验证原因 |
|---|---|---|
| H1 | [H1] 增加闭集选项与四态锚点会提升决策可审计性与返工率 | 无对照样本；须另立试点并记录前后读数 |
| H2 | [H2] A-7 的两组第三方数字可代表 Jev 的真实校准水平 | 实践者转述，未回溯原始测试报告；Jev 发布极新 |
| H3 | [H3] 闭集选项在「方案尚未收敛」的调研阶段可行 | 过早闭集可能制造伪选项；需真实批次观察 |
| H4 | [H4] 各模型卡报告的 accuracy / latency 在本仓硬件与语料上可复现 | 均为厂商或聚合站自报；未做本机复测 |
| H5 | [H5] Jev 类模型适用于长文本、多约束的「方案裁决」 | 现有基准以短文本分类 / 标注为主；方案裁决未覆盖 |
| H6 | [H6] 语义先例检索（Semantica 方向 A）会提升本仓决策质量 | 当前 886 条 decision 无需求信号；未做召回实验与对照 |
| H7 | [H7] 社区/供应商案例的准确率、成本、延迟收益可迁移到本仓或 RPC 的真实流量 | 均为自报或合成数据；未做独立复现与分布外测试 |
| H8 | [H8] RPC Strix Halo 上 decision 模型的延迟/准确率与 Ollama 容量门交互符合预期 | 未实测；Ollama 不在现有容量门与网关寻址范围内 |

**Review 签字**: _________ 日期: _________
