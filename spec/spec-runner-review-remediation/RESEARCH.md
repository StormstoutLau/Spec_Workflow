---
id: spec-runner-review-remediation-RESEARCH
type: design
version: 1.3
status: draft
date: 2026-11-30
depends: [SPEC-PROCESS, ADR-0010]
upstream: null
---

# 调研文档：spec_runner 评审整改（SW-1 双源漂移 / SW-2 编码加固 / H12 档位跨仓适用性）

> **Feature**: spec-runner-review-remediation
> **创建日期**: 2026-11-30
> **修订**: v1.1（2026-11-30，P-168 追加轮：§9 补充调研 **U-1 双源真值裁决的外部锚点**——T1 学术/工程 4 条 + T1 官方治理 6 条；新增 **10A+5B+2C+2H**；C-1~C-8 均未实施）
> **修订**: v1.2（2026-11-30，P-169 裁决执行轮：**U-1 裁决落定 = 终态 A + 过渡 B**，新增 §10 裁决记录；U-1 裁决部分关闭、新开 **U-5**；参考文献顺延 §11；编号断言计数不变 **27A+12B+8C+7H**）
> **修订**: v1.3（2026-11-30，P-172 SW-1 执行轮：C-2/C-3/C-7/C-8 **已实施**（外仓 FREEZE + 模板修复 + 迁移指针 + 版本钉住）；U-5 **关闭**（见 §7.4）；C-1/C-4/C-5 状态不变；计数不变）
> **状态**: draft（调研 + U-1 裁决记录；不改任何被测文件）
> **Spec 步骤**: Step 1-2
> **任务来源**: 用户转述评审意见（SW-1 / SW-2 / H12 观测）+ 用户指令「先按照吃狗粮模式 对上述评审进行立项 先写调研文档 遵守自身规范」
> **批次属性**: **Layer-0 / T3**（改动仅 `spec/` 与视图；零代码、零依赖、零新门禁、外仓零写入）；修复批将按 [SPEC_PROCESS §判档规则](../../SPEC_PROCESS.md#L559-L568) 落 **Layer-1 / T1**。

---

## 0. 断言统计表

| 级别 | 条数 | 说明 |
|---|---|---|
| A 事实类 | 27 | 本仓 / 外仓文件直读 17（E1）+ 外部 T1 锚点 10（§9；学术/工程 4 + 官方治理 6） |
| B 推断类 | 12 | 由 A 类推出的判定（B-1~B-7 + v1.1 B-8~B-12，见附录 B） |
| C 类（决策） | 8 | 整改建议（C-1~C-8，见 §5 / §9.5）；**C-1 已裁决（终态 A + 过渡 B，§10）**，C-2~C-8 未实施 |
| 假设区 | 7 | 未实测 / 未裁决项（H-1~H-7，见附录 C） |

> **取证口径**：A 类全部为 **2026-11-30 直读**（E1，给文件 + 行号）；评审的 SW-2 崩溃读数**未本机复现**（工作区未信任，未执行任何仓库脚本），标 **E2 转引**并登记 H-1；C 类均**未实施**。
> **v1.1 增补**：§9 新增 **10A+5B+2C+2H**（外部锚点补充调研）；本表与附录按 v1.1 计数。
> **计数纪律（R7）**：本表与附录 A/B/C 的条数逐项一致；PROGRESS / CODE_WIKI 视图行引用同一组数字。v1.2 不新增编号断言（§10 为裁决记录，不计入 A/B/C/H）。

---

## 1. 调研目标

1. **SW-1**：`F:\Spec_Runner` 与本仓 `tools/spec_runner/` 的双源状态——「冻结为历史存档」是否成立？下游依赖面多大？两份通用模板为何仍指向外仓？治理选项与裁决点是什么？
2. **SW-2**：`run_cli` / `check()` 的编码缺陷代码路径、触发条件与最小修复边界；修复是否必须双端一致？
3. **H12**：T1/T3 判档规则的跨仓适用性缺口——学术仓为何全落 T3？学术仓实际生效的执行纪律是什么？应登记为最小充分集增补，还是声明本仓适用性？

---

## 2. 方法

### 2.1 来源清单（F1 来源日期 / F2 来源版本）

| # | 来源 | 版本 / 标识 | 读取方式 | 读取日期 | 等级 |
|---|---|---|---|---|---|
| S1 | 本仓 `tools/spec_runner/README.md` | 无独立版本头；含 P-019 归巢注 | 直读 | 2026-11-30 | E1 |
| S2 | 本仓 `tools/spec_runner/templates/spec_runner_adapter.py` | v1.0（文内标注 2026-09-07） | 直读 | 2026-11-30 | E1 |
| S3 | 本仓 `tools/spec_runner/templates/examples/spec_workflow_adapter.py` | 无独立版本头 | 直读 | 2026-11-30 | E1 |
| S4 | 本仓 `tools/spec_runner/spec_runner.py` | `VERSION = "1.11.0"` | 直读 | 2026-11-30 | E1 |
| S5 | 外仓 `F:\Spec_Runner\spec_runner.py` | `VERSION = "1.0.0"` | 直读 | 2026-11-30 | E1 |
| S6 | 外仓 `F:\Spec_Runner\README.md` | 无版本头；自述「独立仓库」 | 直读 | 2026-11-30 | E1 |
| S7 | 外仓 `F:\Spec_Runner\templates\spec_runner_adapter.py` | 同 S2 模板（v1.0） | 直读 | 2026-11-30 | E1 |
| S8 | 外仓 `F:\Spec_Runner\sessions\*.jsonl` | 52 文件；HEAD `340be827` | 全量逐行 JSON 解析 + `git log` | 2026-11-30 | E1 |
| S9 | 本仓 `SPEC_PROCESS.md` | `version: 1.7.2`（档位节 v1.7.0 新增） | 直读 | 2026-11-30 | E1 |
| S10 | 本仓 `spec/academic-writing-workflow/ACADEMIC_FILE_SPEC.md` | `version: 1.1` | 直读 | 2026-11-30 | E1 |
| S11 | 本仓 `spec/academic-writing-workflow/RESEARCH.md` | `version: 1.28` | 直读 | 2026-11-30 | E1 |
| S12 | 用户转述评审意见（SW-1 / SW-2 / H12） | 无版本；评审方未署名 | 转引（含实测读数） | 2026-11-30 | **E2** |

> **v1.1 增补来源**：S13~S22 为外部锚点（论文 / 官方书 / 平台文档），逐条见 §9.6 来源验证表（同 F1/F2 格式）。

### 2.2 降级链（F3）

- **目标通道**：在本机执行 `spec_runner.py selftest`，复现 SW-2 的三种控制台/环境组合。
- **实际通道**：工作区处于未信任状态 ⇒ **未执行**仓库脚本；改用「静态代码路径直读 + 评审实测读数转引」。
- **读到的事实**：编码缺陷的代码位置与触发字符可静态定位（A-11/A-12）；三种组合的具体读数仅来自评审（E2）。
- **未取证声明**：83 项 selftest 的当前通过态、三种环境的实测崩溃点**本轮未取证**（H-1）。

---

## 3. 取证

### 3.1 SW-1 双源事实（A-1~A-10）

【A】A-1 本仓 README 明示外仓已冻结。原文（[README.md](../../tools/spec_runner/README.md#L5-L9)）：「外仓 `F:\Spec_Runner` 冻结为历史存档」，并注明 P-019（2026-09-08）归巢背景。

【A】A-2 外仓仍在接收提交。`git -C F:\Spec_Runner log -1`：HEAD `340be827dfe90f860e2e8a61fdb55d91d82903ed`，时间 **2026-11-22 21:37:35 +0800**，提交信息 `gate:mypy-check:pass (session factorlab-mypy-check-20261122)`；`rev-list --count HEAD` = **243**。

【A】A-3 外仓事件流读数（S8 全量解析，2026-11-30）：`sessions/*.jsonl` 共 **52** 个文件；事件 **244** 条，**全部**为 `event = gate` / `source = gate`；`decision` 事件 **0** 条。

【A】A-4 外仓 session 前缀分布：`factorv3` 22 / `factorlab` 10 / `finagent` 7 / `macrodata` 6 / `oe` 5 / `specwf` 1 / `myproj` 1（合计 52）；文件名日期范围 **2026-09-07 ~ 2026-11-22**（8 个不同日期）。⇒ 至少 5 个下游项目前缀在持续写入。

【A】A-5 两份通用模板均指向外仓。本仓 [spec_runner_adapter.py:51](../../tools/spec_runner/templates/spec_runner_adapter.py#L51) 与外仓 `F:\Spec_Runner\templates\spec_runner_adapter.py:51` 均为：
`RUNNER = r"F:\Spec_Runner\spec_runner.py"`。

【A】A-6 本仓「已配置成品」适配器是干净的，但有陈旧注释。[spec_workflow_adapter.py:78](../../tools/spec_runner/templates/examples/spec_workflow_adapter.py#L78) 的 `RUNNER` 指向 `F:\Spec_Workflow\tools\spec_runner\spec_runner.py`；同文件 [L41](../../tools/spec_runner/templates/examples/spec_workflow_adapter.py#L41) 注释仍写「事件流: F:\Spec_Runner\sessions\...」。

【A】A-7 双源版本与体量。外仓：`VERSION = "1.0.0"`（`F:\Spec_Runner\spec_runner.py:25`）、**519 内容行**、22,638 B、mtime 2026-08-26，SHA256 前 16 位 `5c05e1de4ca59be6`。本仓：`VERSION = "1.11.0"`（[spec_runner.py:27](../../tools/spec_runner/spec_runner.py#L27)）、**1586 内容行**、87,578 B、mtime 2026-10-28，SHA256 前 16 位 `93481c152687b193`。⇒ 两文件不同源。

【A】A-8 命令面差异。外仓仅有 `run / gate / status / replay / fork / selftest` 六个子命令（`F:\Spec_Runner\spec_runner.py:314-342`），全文件**零命中** `step-gate` / `verify-anchor` / `decision`。本仓另有 `step-gate`（[L917](../../tools/spec_runner/spec_runner.py#L917)）、`verify-anchor`（[L927](../../tools/spec_runner/spec_runner.py#L927)）、`backflow-audit`（[L936](../../tools/spec_runner/spec_runner.py#L936)）。

【A】A-9 适配器命令面同样不含决策管线。通用模板仅支持 `gates / gate / run / status / replay / fork / probe / dry-run`（S2），无 `step-gate` / `verify-anchor` 透传子命令。

【A】A-10 外仓自述与「冻结」冲突。外仓 [外部·Spec_Runner README:3](file:///F:/Spec_Runner/README.md#L3) 自称「独立仓库」，并把设计规格指向本仓 `SPEC_RUNNER_DESIGN.md`（[外部·Spec_Runner README:13](file:///F:/Spec_Runner/README.md#L13)）；与本仓 README 的「冻结为历史存档」构成两份互相矛盾的权威声明。

### 3.2 SW-2 编码缺陷路径（A-11~A-13）

【A】A-11 `run_cli` 未指定编码。[spec_runner.py:1016-1018](../../tools/spec_runner/spec_runner.py#L1016-L1018)：

```python
def run_cli(*argv):
    return subprocess.run([sys.executable, me, *argv],
                          capture_output=True, text=True, env=env)
```

`text=True` 使用 locale 编码（Windows 中文环境通常 cp936），未给 `encoding` / `errors`。

【A】A-12 `check()` 直接打印，且 F48 名称含 cp936 不可编码字符。[check()](../../tools/spec_runner/spec_runner.py#L992-L995) 无 stdout reconfigure；F48 名称含 `⊆`（U+2286，[L1270](../../tools/spec_runner/spec_runner.py#L1270)）。cp936 控制台下该字符不可编码 ⇒ 静态路径可解释评审的 `UnicodeEncodeError` / exit 1。

【A】A-13 同文件已有正确先例。gate 子进程调用 [L172](../../tools/spec_runner/spec_runner.py#L172) 已使用 `encoding="utf-8", errors="replace"`。⇒ SW-2 是**局部不一致**（selftest 的 `run_cli` 漏加固），不是仓内无先例。

### 3.3 H12 档位跨仓（A-14~A-16）

【A】A-14 判档规则以本仓路径与本仓契约为判据。[SPEC_PROCESS.md:561](../../SPEC_PROCESS.md#L561)：改动路径 ∩ `{scripts/, tests/, tools/, .pre-commit-config.yaml, .github/workflows/}` = ∅ → Layer-0 → 默认 T3；否则 Layer-1 → T1。[:562-567](../../SPEC_PROCESS.md#L562-L567) 的五条强制升级全部引用**本仓**契约对象（RULE-1~6 / DC1-DC5 / M7 hits / stats 块 / 命名空间）。

【A】A-15 学术规范的对应条款。[ACADEMIC_FILE_SPEC.md:21-29](../academic-writing-workflow/ACADEMIC_FILE_SPEC.md#L21-L29)：不变量 I「一份真值」、II「名 = 身份，版本 = 元数据」、III「声明 = 机械重数」；[§4.3 L171-175](../academic-writing-workflow/ACADEMIC_FILE_SPEC.md#L171-L175)：双源存在时须标注真值候选与依据，**未裁决时标 `undecided` 且禁止删除**。

【A】A-16 学术仓实际生效的执行纪律。[RESEARCH.md:675](../academic-writing-workflow/RESEARCH.md#L675) A-92：strangler-fig 增量迁移，每个迁移步独立可回滚；H12 最小充分集观测见 [RESEARCH.md:669](../academic-writing-workflow/RESEARCH.md#L669)、[L734-741](../academic-writing-workflow/RESEARCH.md#L734-L741) 与 [PILOT_TASK_CARD.md:59](../academic-writing-workflow/PILOT_TASK_CARD.md#L59)、[L81-86](../academic-writing-workflow/PILOT_TASK_CARD.md#L81-L86)。

### 3.4 登记基线（A-17）

【A】A-17 本批登记前：`docs/PROGRESS.md` 在册 **P-001 至 P-167（167 行）**；`spec/` 下物理目录 **45** 个，其中 feature 目录 **44**（`templates/` 不计）；本批新增 `spec/spec-runner-review-remediation/` 后应为 **45 feature / 168 任务**（视图回写值）。

---

## 4. 判断（B 类）

【B】B-1 **「冻结」声明与事实不符**：外仓仍在接收下游 gate 写入（A-2/A-3/A-4），是活跃依赖而非历史存档。该声明属「声明 ≠ 重数」的典型失真。

【B】B-2 **SW-1 根因 = 归巢时只更新了成品适配器**：P-019 归巢（2026-09-08）把 runner 迁入本仓并更新了 `examples/spec_workflow_adapter.py`（A-6），但两份**通用模板**的默认值仍保留归巢前的外仓路径（A-5）；模板 v1.0 标注日期 2026-09-07，早于归巢与 `step-gate`（P-020）/ `verify-anchor`（P-025）的引入。

【B】B-3 **新接入项目存在能力缺口**：照通用模板接入 ⇒ runner = v1.0.0（无 `step-gate` / `verify-anchor` / `decision`，A-8）且适配器本身也无透传（A-9）⇒ RULE-1 的决策步序物理化与 RULE-6 的锚点取证对新项目**不可用**。外仓 0 条 decision（A-3）说明这是**能力缺口**，不是历史证据丢失。

【B】B-4 **SW-2 是局部不一致，修复面小**：L172 已有正确写法（A-13），selftest 的 `run_cli` 与 `check()` 漏加固（A-11/A-12）。但评审给出的三种失败读数为 **E2 转引**，本机未复现（H-1），修复后须在可信环境验证。

【B】B-5 **严重度排序 = SW-1 > SW-2 > H12**：SW-1 影响对外可用性与单一真值治理，且需用户裁决；SW-2 一改即修但影响所有非 UTF-8 环境的读数可信度；H12 属方法论可移植性，登记即可、不影响本仓运行。

【B】B-6 **H12 缺的是「跨仓映射层」而不是规则写错**：SPEC_PROCESS 明确以本仓路径与本仓契约为判据（A-14），学术仓没有这些对象 ⇒ 机械判档全落 Layer-0/T3；学术仓实际生效的是执行卡 §2 的逐行原子可回滚 + A-92（A-16）。应登记为 H12 最小充分集增补（映射件），不改判档规则。

【B】B-7 **改模板默认值不能替代治理裁决**：在「外仓是否真冻结」未裁决前直接改默认值，只会掩盖双源状态（A-1 vs A-10），仍违反 A-15 的 `undecided` 纪律。

---

## 5. 建议（C 类；C-1 已裁决 → §10；C-2/C-3/C-4/C-7/C-8 已实施〔P-172 / P-170〕；C-5 未实施；C-6 = 分批纪律）

【C】C-1 **单一真值裁决（已裁决，P-169 → §10）**：终态 A「仓内 `tools/spec_runner/` = 唯一真值；外仓转只读历史存档」+ 过渡 B（旧路径弃用告警 + 版本钉住 + 迁移清单）；「外仓为真值、仓内回迁」否决（与 P-019 裁决冲突）；双源长期并存仅接受 vendor branch 受控副本形态（须另裁）。裁决记录见 §10。

【C】C-2 **外仓冻结执行件（C-1 已裁 A + B）**：外仓 README 加 FREEZE 横幅 + 停止接收新 session 的说明 + 下游迁移清单；两侧 README 同步真值归属与弃用指针（版本 / hash 依据）；标注口径 = 「已弃用 / 只读待归档 + 指向真值」（`undecided` 仅适用于裁决前）。

【C】C-3 **模板与适配器修复**：两份通用模板的 `RUNNER` 默认值改为不可误用的占位（如 `<SPEC_RUNNER_DIR>`）或改为相对定位；加「最低版本须含 `step-gate` / `verify-anchor`」门槛注释；清理 `examples` L41 陈旧注释；适配器补 `step-gate` / `verify-anchor` 透传，或 README 明示需直调 runner。

【C】C-4 **编码加固（双端一致）**：① `run_cli` 用 `encoding="utf-8", errors="replace"` **且**给子进程 env 注入 `PYTHONIOENCODING=utf-8`（或 `PYTHONUTF8=1`）；② 入口处 `sys.stdout/stderr.reconfigure(errors="replace")`（保留控制台编码，只改错误策略）；③ 适配器 `_exec` 补子进程 `PYTHONIOENCODING=utf-8`（现只改父端解码，存在反向乱码风险）；④ 新增非 UTF-8 控制台回归用例。

【C】C-5 **档位跨仓映射**：在 SPEC_PROCESS 档位节补一句「路径集与强制升级条款均以本仓为参照」，并给出最小映射模板（目标仓路径 → Layer → 档位）；或显式声明 T1/T3 仅本仓适用，学术仓以执行卡 §2 + A-92 为准。作为 H12 增补登记，不造门禁。

【C】C-6 **分批顺序**：先 SW-2（Layer-1/T1 小批，可立即验证）→ 再 SW-1（Layer-1/T1，须先完成 C-1 裁决）→ 最后 H12（Layer-0/T3 文档）。每批独立回退点，不合并。

> **v1.1 增补**：C-7 / C-8 见 §9.5（外仓归档执行件、迁移指针与版本钉住）。

---

## 6. 幻觉抑制审查

### 6.1 来源验证表（F4）

| 引用 | 验证方式 | 状态 |
|---|---|---|
| S1 / S2 / S3 / S4 本仓四文件 | 逐行直读，行号已记录 | ✅ |
| S5 / S6 / S7 外仓三文件 | 逐行直读，行号已记录 | ✅ |
| S8 外仓 sessions 统计 | 全量逐行 JSON 解析；`git log` / `rev-list` 实读 | ✅ |
| S9 / S10 / S11 本仓规范与调研 | 逐行直读，行号已记录 | ✅ |
| S12 评审实测读数（SW-2 三组合） | 未能本机复现（工作区未信任） | ⚠️ E2 转引（H-1） |

**F5 引用完整性**：本文件所有引用均为仓内相对路径或本机绝对路径，2026-11-30 逐条手工核对存在性；无外部 URL 引用。

### 6.2 技术声明验证

| 声明 | 来源 | 验证状态 |
|---|---|---|
| 「外仓冻结为历史存档」 | S1（本仓 README） | ❌ 与 A-2/A-3/A-4 冲突——**被审对象的事实失真**，非本文件错误 |
| 「两份模板 L51 均硬编码外仓」 | S12 | ✅ 两处均核实；但定性应为「配置区默认值（注释标『必改』）指向外仓」，而非不可改的硬编码（见 §6.3 ①） |
| 「52 session / 244 gate / 0 decision」 | S12 | ✅ 全量统计精确命中 |
| 「v1.0.0/519 行 vs v1.11.0/1586 行，SHA 不同」 | S12 | ✅（按内容行计；两文件均以换行结尾） |
| 「cp936 崩于 F48 / F21 / PYTHONUTF8=1 通过」 | S12 | ⚠️ 代码路径可解释，但未本机复现（H-1） |
| 「违反不变量 I 与 §4.3」 | S10 | ⚠️ 条款属实（A-15），但属**学术仓规范**，本仓无同名成文不变量；应表述为「借用学术仓规范作方法论标尺」 |

### 6.3 待修正项

- [ ] ① 评审措辞「硬编码」宜订正为「配置区默认值指向冻结仓」——缺陷仍成立，但修复形态不同（默认值策略 vs 去硬编码）。
- [ ] ② 「不变量 I / §4.3」引用须注明出自 `ACADEMIC_FILE_SPEC`（A-15），避免被误读为本仓已立不变量。
- [ ] ③ `examples` 成品适配器不需修改 `RUNNER`（A-6），只清 L41 注释——避免过度修复。
- [ ] ④ SW-2 三种失败读数待本机复现（H-1）。
- [ ] ⑤ 「两份模板」之外是否还有仓外适配器副本，待扫描（H-4）。

---

## 7. 对设计的输入

### 7.1 可用方案

- **治理**：终态 A（仓内真值 + 外仓归档）/ 过渡 B（旧路径弃用告警 + 版本钉住 + 迁移清单）/ 不推荐 C（外仓真值、仓内回迁）。已裁决 A + B（§10）。
- **模板**：占位默认值 / 相对定位 / 保留绝对路径但加版本门槛与显式警告。
- **编码**：父端解码 + 子端输出 + 控制台错误策略三处同时加固；只改一处会在另一组合回归。
- **档位**：声明本仓适用 + 最小映射模板 / 仅声明本仓适用（不成文映射）。

### 7.2 关键约束

- 本批零代码、外仓零写入、不新增门禁、不改任何被测文件。
- 修复批按 [SPEC_PROCESS:561-567](../../SPEC_PROCESS.md#L561-L567) 机械落 **Layer-1 / T1**（改 `tools/`，且模板属对外接入面）。
- 任何「外仓冻结 / 双源并存」动作须先有用户裁决（C-1），不得由文档批自行决定。
- 声明类数字（52 / 244 / 0 / 519 / 1586 / 167 / 44）须可当场重算；本轮均给出口径。

### 7.3 风险

- 模板默认值变更会改变下游复制行为；旧适配器副本无法穷举（H-4）。
- 冻结外仓可能直接打断 5 个下游项目（H-2/H-3）；须迁移清单 + 观察窗。
- 编码修复若只改父端或只改子端，会在另一组合下回归；`errors="replace"` 可能把不匹配吞成乱码而非报错。
- 调研读数只覆盖本机当前文件状态与外仓工作树；未覆盖未提交写入或其它机器副本。

### 7.4 未决项登记（四元块）

- **U-1 双源真值裁决**
  - **状态（v1.2 / P-169）**：**裁决部分已关闭**——终态 A + 过渡 B（见 §10）；**执行一致性部分转 U-5**。
  - **判据**：用户裁决落定，且两侧 README / CODE_WIKI 的表述一致（冻结归档 + 弃用指针同一口径）。
  - **触发条件**：已触发（P-169，2026-11-30）。
  - **当前结论**：终态 A（仓内真值 + 外仓只读归档），过渡 B（旧路径弃用告警 + 版本钉住 + 迁移清单）；C（外仓真值回迁）否决。
  - **证据等级**：E1（A-1~A-10）+ T1 外部锚点（§9，A-18~A-27）。
- **U-2 SW-2 复现与修复验证**
  - **判据**：可信环境下复现三种组合 → 修复后 83/83 + 非 UTF-8 控制台回归用例通过。
  - **触发条件**：工作区信任恢复或迁移到可执行环境。
  - **当前倾向**：按 C-4 三处加固 + 1 条回归用例。
  - **证据等级**：E2 转引 + E1 代码路径（H-1）。
- **U-3 下游迁移面**
  - **判据**：5 个前缀项目逐一确认接入方式（直连 / 复制模板 / 自建壳）、所用版本与迁移成本。
  - **触发条件**：U-1 裁决为 A（冻结）时。
  - **当前倾向**：迁移清单 + 观察窗；不一次性切断。
  - **证据等级**：E1（A-4 前缀统计），接入方式未测（H-2）。
- **U-4 H12 映射成文与否**
  - **判据**：学术仓 ≥1 轮执行反馈，确认映射表是否可用。
  - **触发条件**：下一轮学术仓执行。
  - **当前倾向**：仅声明本仓适用 + 最小映射模板，不成文造门禁。
  - **证据等级**：E1（A-14/A-16）。
- **U-5 外仓归档执行与表述一致性**
  - **状态（v1.3 / P-172）**：**已关闭**——外仓 FREEZE（README 横幅 + 冻结提交 `e981541` + ACL 只读 + 写探针 4/4 拒绝）；本仓 README / CODE_WIKI 同口径；模板弃用告警 + 迁移清单已落；证据 = [P-172 DESIGN/IMPLEMENTATION/CHECKLIST](../spec-runner-dual-source-archive/DESIGN.md) J1~J8 实跑。
  - **判据**：外仓 README 置 FREEZE 横幅 + 停止接收新 session 写入说明；本仓 `tools/spec_runner/README.md` / CODE_WIKI 与之一致；旧路径保留转向指针 + 弃用告警；迁移清单（U-3）建立。
  - **触发条件**：SW-1 批（C-2 / C-3 / C-7 / C-8）执行时。
  - **当前结论**：C-7 三模式并集已执行（只读 + 可见状态 + 稳定 URL + 不删除）+ C-8（旧路径告警 + 版本钉住 + 迁移清单）。
  - **证据等级**：E1（P-172 实跑读数）+ B-8~B-12（T1 外部锚点）。

> v1.1：新开 4 项、关闭 0 项；四项均带触发条件，符合净收敛纪律（新开 ≥1 项且必带触发条件）。
> **v1.2 变更**：U-1 裁决部分关闭（§10）；新开 **U-5**（归档执行一致性，触发 = SW-1 批）；U-2 / U-3 / U-4 不变。
> **v1.3 变更**：**U-5 关闭**（P-172 执行：外仓 FREEZE + 模板修复 + 迁移清单）；U-1 / U-2 / U-3 / U-4 不变。

---

## 8. 边界与诚实声明

- 本批 **Layer-0 / T3、零代码、零依赖、零新门禁**；外仓 **零写入**；未修改任何被测文件（含两份模板、`spec_runner.py`、外仓 README）。
- 本轮因工作区未信任，**未执行** `spec_runner.py selftest`、三校验器、`console_gen` 与门禁链；SW-2 的三条失败读数来自评审（E2 转引），未本机复现（H-1）。
- 样本只覆盖本机路径与外仓当前工作树；下游接入方式、未提交写入、其它机器副本未测（H-2~H-4）。
- 外部锚点为**仓库 / 包治理层**（归档、重定位、弃用、vendor drop），与「同一工具两份本地副本」是**类比映射**而非直接同构；未做本仓对照实验（H-6/H-7）。
- 结论不外推：SW-1 的「能力缺口」判断基于命令面与模板面，不代表所有下游都已受损；外仓 0 decision 说明未发生历史决策证据丢失。
- 本文件只出调研、建议与裁决记录，**不实施任何修复**；**v1.2 时点** C-2~C-8 均未落地；执行侧已由 P-170（C-4）与 P-172（C-2/C-3/C-7/C-8）落地，见各批 IMPLEMENTATION / CHECKLIST。
- **裁决边界（v1.2）**：§10 裁决由 AI 按用户指令执行（**非用户逐项签字**，用户可否决/改裁）；裁决的**执行侧**（外仓只读、两侧表述一致、旧路径指针）未发生，由 **U-5** 承接；本轮外仓仍**零写入**。（**v1.3**：执行侧已由 P-172 完成——外仓 FREEZE 提交 `e981541` + ACL 只读 + 写探针 4/4 拒绝；U-5 关闭。）

---

## 9. 补充调研（v1.1）：U-1 双源真值裁决的外部锚点

> **触发**：用户指令「U-1（双源真值裁决）搜素调研社区案例 学术资料等外部高质量信息锚点 进行补充调研」。
> **口径**：外部锚点分两类——**T1 学术/工程**（论文原文 / 官方在线书 / 官方工具文档）与 **T1 官方治理**（平台归档、包重定位、弃用、vendor 分支的官方规程）。全部为 **2026-11-30** 网页直读；克隆研究仅读到 ACM 摘要（未下载全文），限制见 §9.6。
> **边界**：以下为**类比映射**——外部对象是仓库 / 包 / 依赖，不是「同一工具两份本地副本」；映射结论需用户裁决（H-6）。

### 9.1 学术/工程锚点（A-18~A-21）

【A】A-18 **单仓 = 单一真值**。CACM 论文摘要原文：「Google's monolithic repository provides a common source of truth for tens of thousands of developers around the world.」来源：Potvin & Levenberg, *Why Google Stores Billions of Lines of Code in a Single Repository*, CACM 59(7):78-87, 2016-06-24, DOI `10.1145/2854146`（ACM DL 摘要，2026-11-30 直读）。

【A】A-19 **One-Version Rule 是 Single Source of Truth 的延伸**。官方在线书原文（检索摘录）：「This extends the 'Single Source of Truth' concept … ensuring that a developer knows which branch and repository is their source of truth … For every dependency in our repository, there must be only one version of that dependency to choose.」来源：*Software Engineering at Google*（Winters / Manshreck / Wright，O'Reilly 2020）ch16「Version Control and Branch Management」，`abseil.io/resources/swe-book/html/ch16`。**限制**：本轮仅检索摘录，未完整抓取该章节正文。

【A】A-20 **Google 对第三方依赖强制执行 One-Version Rule**。Bazel 官方文档原文：「Google enforces a strict One-Version Rule for all third-party dependencies in our codebase.」并说明多版本会引发 diamond dependency，而「Following the One-Version Rule makes this conflict impossible」。来源：Bazel 8.1.1 *Dependency Management* §The One-Version Rule，`bazel.build/versions/8.1.1/basics/dependencies`（2026-11-30 直读）。

【A】A-21 **克隆不必然可被重构消除，长期克隆需要维护**。ACM 摘要原文：「It has been broadly assumed that code clones are inherently bad and that eliminating clones by refactoring would solve the problems of code clones. … Our study contradicts some conventional wisdom about clones.」来源：Kim / Sazawal / Notkin / Murphy, *An Empirical Study of Code Clone Genealogies*, ESEC/FSE 2005, pp.187-196, DOI `10.1145/1081706.1081737`。**限制**：本轮仅读到 ACM 摘要（搜索摘录），未下载全文；结论按摘要级使用，不扩写为「克隆一律有害」。

### 9.2 官方治理机制（A-22~A-27）

【A】A-22 **平台归档 = 只读 + 明确不再维护**。GitHub Docs 原文：「You can archive a repository to make it read-only for all users and indicate that it's no longer actively maintained. You can also unarchive repositories that have been archived.」并建议归档前「update the README file and description」。来源：GitHub Docs *Archiving repositories*，`docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories`（2026-11-30 直读）。

【A】A-23 **归档项目显示状态徽标并保留数据**。GitLab Docs 原文：「Archive a project to make it read-only and preserve its data for future reference.」归档后「The project becomes inactive and displays an `Archived` badge」「Most features become read-only」。来源：GitLab Docs *Manage projects* §Archive a project，`docs.gitlab.com/user/project/working_with_projects/`（2026-11-30 直读）。

【A】A-24 **Apache Attic = 不再开发/发布，但不删除、保留稳定入口**。Attic 官站原文：「the Apache Attic […] is not authorized to actively develop and release the projects under its oversight」；「It is not intended to: Rebuild community / Make bugfixes / Make releases」；离开 Attic 的方式包括「Forking the project outside the Apache Software Foundation」或重启项目。来源：`attic.apache.org`（2026-11-30 直读）。

【A】A-25 **旧坐标重定位 = 自动重定向 + 升级告警**。Maven 官方指南原文：「Projects using the old groupId will automatically be redirected to the new groupId and a warning telling the user to update their dependencies will be issued.」并给出 Apache Ant / Apache POI 两个真实迁移案例（旧坐标保留 relocation POM）。来源：Maven *Guide to relocation*，`maven.apache.org/guides/mini/guide-relocation.html`（页面 Last Published 2026-11-28；2026-11-30 直读）。

【A】A-26 **包弃用 = 对所有安装者发警告，可按版本范围**。npm Docs 原文：「This command will update the npm registry entry for a package, providing a deprecation warning to all who attempt to install it.」支持版本范围（如 `my-thing@"< 0.2.3"`），并可用空字符串取消弃用。来源：npm Docs *npm-deprecate*（CLI v11.21.3），`docs.npmjs.com/cli/v11/commands/npm-deprecate/`（2026-11-30 直读）。

【A】A-27 **vendor 分支 = 受控副本 + 版本可知 + 本地改动原位保存**。SVN Book 原文：「by storing the currently supported vendor drop in your own version control system, you ensure that the members of your project never need to question whether they have the right version of the vendor's data」「because the data lives in your own Subversion repository, you can store your custom changes to it in-place」。来源：*Version Control with Subversion* 1.8 §Vendor Branches，`svnbook.red-bean.com/en/1.8/svn.advanced.vendorbr.html`（2026-11-30 直读）。

### 9.3 对照矩阵（SW-1 × 外部机制）

| 本仓 SW-1 要素 | 外部对应机制 | 可迁移结论 |
|---|---|---|
| 外仓声称「冻结」但仍接收写入（A-2/A-3） | GitHub / GitLab archive + Apache Attic（只读 + 状态徽标 + 不开发/不发布） | 「冻结」必须是**物理只读 + 可见状态**；口头声明无效 |
| 下游仍用旧版（A-4） | Maven relocation + npm deprecate（旧坐标重定向 + 安装告警） | 旧路径必须有**转向指针 + 告警**，不能静默留着 |
| 两份通用模板默认指向旧路径（A-5） | Maven relocation POM / npm deprecate message | 默认值应指向真值或显式占位；旧路径保留警告 |
| 若下游必须保留副本 | SVN vendor branch（vendor drop + 本地改动 in-place） | **受控副本 + 版本/来源记录**；禁止无记录分叉 |
| 长期单一真值 | CACM 单仓 + One-Version Rule | **单一权威 + 单一版本**；重复版本本身即风险源 |
| 重复实现演化 | clone genealogy（A-21） | 克隆不一定可重构消除 ⇒ 双源若保留必须有 owner 与对账 |

### 9.4 判断（B-8~B-12）

【B】B-8 **外部机制收敛为四要素**：① 单一权威源；② 旧副本只读 / 归档并有可见状态；③ 旧位置保留**转向指针或弃用告警**；④ 迁移窗内**版本钉住 + 清单**。GitHub / GitLab / Apache Attic / Maven / npm / SVN 六种机制均可归入这四要素（A-22~A-27）。

【B】B-9 **学术证据支持「单一真值优先；重复副本若保留必须受控」**：单仓论文把「单一真值」列为单仓的首要优势（A-18），One-Version Rule 把「唯一版本」作为依赖治理的硬规则（A-19/A-20）；克隆研究说明重复实现不总能靠重构消除，长期克隆需要维护（A-21）——因此双源不是天然错，**无 owner、无版本、无对账的双源才是错**。

【B】B-10 **SW-1 是外部机制要消除的反模式**：既未物理只读（A-2/A-3），也无转向指针（模板仍指旧路径，A-5），也无版本钉住与迁移清单（A-4 下游继续写旧流）——三项同时缺失，比「真归档」和「显式双源」都差。

【B】B-11 **U-1 选项映射**：终态 A（仓内真值 + 外仓只读归档）= GitHub / GitLab / Apache Attic 模式；过渡 B（显式 `undecided` + 版本钉住）= Maven relocation / npm deprecate 的「告警 + 迁移窗」模式；若下游必须保留副本 = SVN vendor branch 模式（vendor drop + 本地改动 + 来源记录），而不是临时复制。

【B】B-12 **外部锚点支持 C-1 的「终态 A + 过渡 B」**；不支持两种做法：① 静默双源（无只读、无指针、无版本）；② 裁决前删除旧副本（Apache Attic 明确不删除，且本仓 §4.3 禁止裁决前删除）。

### 9.5 建议增补（C-7~C-8，已实施 → P-172）

【C】C-7 **归档执行件取三模式并集**：外仓只读（GitHub/GitLab 归档语义）+ 可见状态（Archived / FREEZE 徽标）+ 稳定 URL（Apache Attic「perpetuity」语义）+ 停止接收新 session + README 迁移通知；**不删除**。

【C】C-8 **迁移指针取 Maven/npm 模式**：旧路径 / 旧模板保留**显式告警**并指向仓内 runner；下游在迁移窗内**钉住版本**（SemVer 或 commit）；维护**迁移清单**（对应 U-3）。

### 9.6 来源验证与边界（F1-F4）

| # | 来源 | 版本 / 标识 | 读取日期 | 等级 | 状态 |
|---|---|---|---|---|---|
| S13 | Potvin & Levenberg, CACM 2016 | CACM 59(7):78-87；DOI `10.1145/2854146` | 2026-11-30 | T1 / E1（摘要页） | ✅ |
| S14 | *Software Engineering at Google* ch16 | 在线版；`abseil.io/.../ch16` | 2026-11-30 | T1（检索摘录） | ⚠️ 未抓全文 |
| S15 | Bazel Dependency Management | v8.1.1 | 2026-11-30 | T1 / E1 | ✅ |
| S16 | Kim et al., ESEC/FSE 2005 | DOI `10.1145/1081706.1081737` | 2026-11-30 | T1（摘要） | ⚠️ 未下载全文 |
| S17 | GitHub Docs, Archiving repositories | 在线文档 | 2026-11-30 | T1 / E1 | ✅ |
| S18 | GitLab Docs, Manage projects §Archive | 在线文档 | 2026-11-30 | T1 / E1 | ✅ |
| S19 | Apache Attic | 官站 | 2026-11-30 | T1 / E1 | ✅ |
| S20 | Maven Guide to relocation | Last Published 2026-11-28 | 2026-11-30 | T1 / E1 | ✅ |
| S21 | npm-deprecate Docs | CLI v11.21.3 | 2026-11-30 | T1 / E1 | ✅ |
| S22 | SVN Book 1.8 §Vendor Branches | 1.8 | 2026-11-30 | T1 / E1 | ✅ |

- **F1/F2**：上表逐条给读取日期与版本 / DOI；无「近期 / 最新」等不可核表述。
- **F3 降级链**：目标通道 = 抓取论文全文 / 书章节全文；实际通道 = ACM 摘要页 + 官方在线书检索摘录 + 平台文档直读；未取证 = A-19 章节全文、A-21 论文全文。
- **F4**：A-18 / A-21 的引文逐字来自 ACM 摘要页或检索摘录；A-22~A-27 的引文逐字来自官方文档直读。
- **H-6**：外部锚点为仓库 / 包治理层，与「同一工具两份本地副本」是类比映射，不是直接同构；未做本仓对照实验。
- **H-7**：未检索到针对「已声明冻结但仍被写入」这一具体反模式的量化研究；现有证据为机制级（官方文档）与案例级（Ant/POI 重定位、Apache Attic 项目退休），按设计指引使用，不当作效果量。

### 9.7 对 U-1 的裁决输入

- 外部锚点**支持**：仓内为唯一真值；外仓物理只读 + 可见归档状态 + 稳定 URL；旧路径保留转向指针与告警；迁移窗内版本钉住 + 清单（C-7/C-8）。
- 外部锚点**不支持**：静默双源（无只读 / 无指针 / 无版本）；裁决前删除旧副本。
- **U-1 已裁决（P-169）**：终态 A + 过渡 B（§10）；C-2/C-3/C-7/C-8 归 SW-1 批执行件，C-4 归 P-170（T1）。

## 10. U-1 裁决记录（v1.2 / P-169，2026-11-30）

> **触发**：用户指令「先执行 P-168 双源真值裁决，再立 T1 批」。
> **依据**：§3.1 SW-1 事实（A-1~A-10）+ §9 外部锚点（A-18~A-27 / B-8~B-12）+ §7.4 U-1 四元块。
> **裁决方式（诚实）**：AI 按用户指令执行裁决并落档，**非用户逐项签字**；用户可随时否决或改裁（改裁 = 重写本节 + 回退 P-169）。外部锚点为仓库/包治理层的类比映射（H-6），不构成本仓效果的直接证据（H-7）。

### 10.1 裁决内容

- **终态 = A（采用）**：本仓 `tools/spec_runner/` = **唯一真值**；外仓 `F:\Spec_Runner` 转**只读历史存档**——不删除、保留稳定入口与历史数据、停止接收新 session 写入、README 置 FREEZE 横幅与迁移通知（对应 C-2 + C-7；执行件 = SW-1 批）。
- **过渡 = B（采用，作为 A 的执行机制）**：迁移窗内**旧路径保留转向指针 + 弃用告警**（两份通用模板默认值与旧入口不得静默指向旧版）；下游**钉住所用版本**（SemVer 或 commit）；建立**迁移清单**（U-3）；两侧 README / CODE_WIKI **同一表述**（对应 C-8）。
  - **口径澄清**：C-1 原文的过渡期标注为 `undecided`，那是**裁决前**口径（A-15 纪律）；本裁决落定后不再标 `undecided`，改标「已弃用 / 只读待归档 + 指向真值」，**仍不删除**。
- **否决 C**（外仓为真值、仓内回迁）：与 P-019 归巢裁决冲突（A-1），且外仓命令面缺 `step-gate` / `verify-anchor` / `decision`（A-8），无法支撑本仓决策管线。
- **否决「双源长期并存」**：B-10 三缺反模式（无只读 / 无指针 / 无版本钉住）；若下游确需保留副本，仅按 **SVN vendor branch 模式**（受控副本 + 版本/来源记录 + 对账 owner），须另开裁决。

### 10.2 依据映射

| 裁决要素 | 外部对应 | 锚点 |
|---|---|---|
| 单一权威源（A） | 单仓 = 单一真值 / One-Version Rule | A-18 / A-19 / A-20 |
| 旧副本只读 + 可见状态（A） | GitHub / GitLab 归档；Apache Attic | A-22 / A-23 / A-24 |
| 转向指针 + 弃用告警（B） | Maven relocation；npm deprecate | A-25 / A-26 |
| 受控副本（仅当必须） | SVN vendor branch；clone genealogy | A-27 / A-21 |

### 10.3 执行分解（按 C-6 顺序，不合并）

1. **P-170（已立项，Layer-1 / T1，`pending`）**：SW-2 编码加固（C-4 ①②③④）+ U-2 复现验证；前置 = 工作区信任恢复（修复可写但测试不可跑，不得以未执行冒充通过）。
2. **SW-1 批（已执行 P-172，2026-11-30，Layer-1 / T1）**：C-3 模板与适配器修复 + C-2/C-7 外仓冻结执行件 + C-8 迁移指针与版本钉住（U-3 迁移清单）；证据 = [spec-runner-dual-source-archive DESIGN / IMPLEMENTATION / CHECKLIST](../spec-runner-dual-source-archive/DESIGN.md)。
3. **H12 批（待登记，Layer-0 / T3）**：C-5 档位跨仓映射声明（U-4）。

### 10.4 未决项变更

- **U-1**：裁决部分**关闭**（A + B 落定）；执行一致性部分转入 **U-5**（新增）。
- **U-2 / U-3 / U-4**：不变。

## 11. 参考文献

1. 本仓 [tools/spec_runner/README.md](../../tools/spec_runner/README.md)（P-019 归巢注；读取 2026-11-30）
2. 本仓 [templates/spec_runner_adapter.py](../../tools/spec_runner/templates/spec_runner_adapter.py)（v1.0，2026-09-07）
3. 本仓 [templates/examples/spec_workflow_adapter.py](../../tools/spec_runner/templates/examples/spec_workflow_adapter.py)
4. 本仓 [spec_runner.py](../../tools/spec_runner/spec_runner.py)（v1.11.0）
5. 外仓 `F:\Spec_Runner\spec_runner.py`（v1.0.0；HEAD `340be827`）
6. 外仓 `F:\Spec_Runner\README.md`（自述「独立仓库」）
7. 外仓 `F:\Spec_Runner\templates\spec_runner_adapter.py`（v1.0）
8. 外仓 `F:\Spec_Runner\sessions\*.jsonl`（52 文件；244 gate 事件）
9. 本仓 [SPEC_PROCESS.md](../../SPEC_PROCESS.md)（v1.7.2；§批次档位与裁剪理由）
10. 本仓 [ACADEMIC_FILE_SPEC.md](../academic-writing-workflow/ACADEMIC_FILE_SPEC.md)（v1.1；§0 三不变量 / §4.3）
11. 本仓 [academic-writing-workflow/RESEARCH.md](../academic-writing-workflow/RESEARCH.md)（v1.28；A-92 / H12）
12. 本仓 [PILOT_TASK_CARD.md](../academic-writing-workflow/PILOT_TASK_CARD.md)（H12 观测）
13. 用户转述评审意见（SW-1 / SW-2 / H12；E2）
14. 外部锚点 S13~S22（CACM / SWE at Google / Bazel / clone genealogy / GitHub / GitLab / Apache Attic / Maven / npm / SVN）的 DOI、URL 与读取日期见 §9.6。

---

## 附录 A. A 事实类断言清单（27 条）

| # | 断言 | 来源（E1） |
|---|---|---|
| A-1 | 本仓 README 称外仓「冻结为历史存档」 | `tools/spec_runner/README.md:5-9` |
| A-2 | 外仓 HEAD `340be827` / 2026-11-22 / 243 commits | 外仓 git log |
| A-3 | 外仓 52 session / 244 gate / 0 decision | 外仓 sessions 全量解析 |
| A-4 | 前缀 factorv3 22 / factorlab 10 / finagent 7 / macrodata 6 / oe 5 / specwf 1 / myproj 1 | 同上 |
| A-5 | 两份通用模板 L51 均指向 `F:\Spec_Runner\spec_runner.py` | 本仓模板 L51 + 外仓模板 L51 |
| A-6 | examples 成品指向仓内 runner；L41 注释陈旧 | `examples/spec_workflow_adapter.py:78 / :41` |
| A-7 | v1.0.0/519 行 vs v1.11.0/1586 行；SHA 不同 | 两文件 stat + sha256 |
| A-8 | 外仓无 step-gate / verify-anchor / decision；本仓有 | 两文件命令面 |
| A-9 | 通用模板命令面不含决策管线透传 | 模板 argparse |
| A-10 | 外仓 README 自称「独立仓库」 | 外仓 README:3 / :13 |
| A-11 | `run_cli` 用 `text=True`，无 encoding/errors | `spec_runner.py:1016-1018` |
| A-12 | `check()` 无 reconfigure；F48 含 `⊆` | `spec_runner.py:992-995 / :1270` |
| A-13 | L172 已有 `encoding="utf-8", errors="replace"` 先例 | `spec_runner.py:172` |
| A-14 | 判档路径集与强制升级均以本仓为参照 | `SPEC_PROCESS.md:561-567` |
| A-15 | 学术规范不变量 I / §4.3 原文 | `ACADEMIC_FILE_SPEC.md:21-29 / :171-175` |
| A-16 | 学术侧 A-92 + H12 观测 | `academic RESEARCH.md:675 / :669 / :734-741`；`PILOT_TASK_CARD.md:59 / :81-86` |
| A-17 | 登记前 167 任务 / 44 feature 目录（物理 45） | `PROGRESS.md` + `spec/` 目录枚举 |
| A-18 | 单仓 = 单一真值（CACM 摘要） | CACM 59(7):78-87，DOI `10.1145/2854146` |
| A-19 | One-Version Rule 延伸 Single Source of Truth | *SWE at Google* ch16（检索摘录） |
| A-20 | Google 对第三方依赖强制 One-Version Rule | Bazel 8.1.1 文档 |
| A-21 | 克隆不必然可重构消除，长期克隆需维护 | ESEC/FSE 2005，DOI `10.1145/1081706.1081737`（摘要） |
| A-22 | 平台归档 = 只读 + 明确不再维护 | GitHub Docs |
| A-23 | 归档项目显示 Archived 徽标并保留数据 | GitLab Docs |
| A-24 | Apache Attic 不开发/不发布、不删除 | `attic.apache.org` |
| A-25 | 旧坐标自动重定向 + 升级告警 | Maven Guide to relocation |
| A-26 | 包弃用对所有安装者发警告 | npm-deprecate Docs |
| A-27 | vendor 分支 = 受控副本 + 版本可知 + 本地改动原位 | SVN Book 1.8 |

## 附录 B. B 推断类断言清单（12 条）

| # | 断言 | 依据 |
|---|---|---|
| B-1 | 「冻结」声明与事实不符，外仓是活跃依赖 | A-2/A-3/A-4 |
| B-2 | 根因 = 归巢只更新成品，通用模板默认值未同步 | A-5/A-6 + P-019 时间线 |
| B-3 | 新接入项目存在 RULE-1 决策步序 / RULE-6 锚点取证能力缺口 | A-8/A-9/A-3 |
| B-4 | SW-2 是局部不一致，修复面小；读数为 E2 | A-11/A-12/A-13 + S12 |
| B-5 | 严重度 SW-1 > SW-2 > H12 | A-2~A-10 / A-11~A-13 / A-14~A-16 |
| B-6 | H12 缺跨仓映射层，非规则错误 | A-14/A-16 |
| B-7 | 模板修复不能替代治理裁决 | A-1/A-10/A-15 |
| B-8 | 外部机制收敛为单一权威 / 只读归档 / 转向指针 / 版本钉住四要素 | A-22~A-27 |
| B-9 | 学术证据支持单一真值优先；重复副本须受控 | A-18~A-21 |
| B-10 | SW-1 同时缺只读、指针、版本钉住，属反模式 | A-2/A-3/A-4/A-5 |
| B-11 | U-1 选项映射：A=归档模式；B=迁移窗模式；保留副本=vendor 分支 | A-22~A-27 |
| B-12 | 外部锚点支持终态 A + 过渡 B；不支持静默双源 / 裁决前删除 | A-18~A-27 + A-15 |

**机读登记（R7 同构：`"id": "B<n>"`）**：

{"id": "B1", "claim": "「冻结」声明与事实不符，外仓是活跃依赖", "basis": "A-2/A-3/A-4"}
{"id": "B2", "claim": "根因 = 归巢只更新成品，通用模板默认值未同步", "basis": "A-5/A-6 + P-019 时间线"}
{"id": "B3", "claim": "新接入项目存在 RULE-1 决策步序 / RULE-6 锚点取证能力缺口", "basis": "A-8/A-9/A-3"}
{"id": "B4", "claim": "SW-2 是局部不一致，修复面小；读数为 E2", "basis": "A-11/A-12/A-13 + S12"}
{"id": "B5", "claim": "严重度 SW-1 > SW-2 > H12", "basis": "A-2~A-10 / A-11~A-13 / A-14~A-16"}
{"id": "B6", "claim": "H12 缺跨仓映射层，非规则错误", "basis": "A-14/A-16"}
{"id": "B7", "claim": "模板修复不能替代治理裁决", "basis": "A-1/A-10/A-15"}
{"id": "B8", "claim": "外部机制收敛为单一权威 / 只读归档 / 转向指针 / 版本钉住四要素", "basis": "A-22~A-27"}
{"id": "B9", "claim": "学术证据支持单一真值优先；重复副本须受控", "basis": "A-18~A-21"}
{"id": "B10", "claim": "SW-1 同时缺只读、指针、版本钉住，属反模式", "basis": "A-2/A-3/A-4/A-5"}
{"id": "B11", "claim": "U-1 选项映射：A=归档模式；B=迁移窗模式；保留副本=vendor 分支", "basis": "A-22~A-27"}
{"id": "B12", "claim": "外部锚点支持终态 A + 过渡 B；不支持静默双源 / 裁决前删除", "basis": "A-18~A-27 + A-15"}

## 附录 C. 假设区（7 条）

| # | 假设 / 未实测项 | 当前证据 |
|---|---|---|
| H-1 | SW-2 三种失败读数未本机复现 | E2 转引（S12）+ E1 代码路径 |
| H-2 | 5 个下游项目的接入方式与迁移成本未测 | 仅前缀统计（A-4） |
| H-3 | 外仓冻结时点与残留写入未验证 | 最后提交 2026-11-22（A-2） |
| H-4 | 仓外其它适配器副本未全盘扫描 | 仅覆盖 S2/S3/S7 |
| H-5 | H12 映射是否值得成文待学术仓反馈 | A-14/A-16 |
| H-6 | 外部锚点为仓库/包治理层，与同一工具两份本地副本是类比映射；未做本仓对照实验 | §9.6 |
| H-7 | 未检索到「冻结声明但仍被写入」的量化研究；证据为机制级 + 案例级 | §9.6 |

**机读条目（R7 同构：`[H<n>]`）**：

- [H1] SW-2 三种失败读数未本机复现（E2 转引 + E1 代码路径）。
- [H2] 5 个下游项目的接入方式与迁移成本未测（仅前缀统计 A-4）。
- [H3] 外仓冻结时点与残留写入未验证（最后提交 2026-11-22，A-2）。
- [H4] 仓外其它适配器副本未全盘扫描（仅覆盖 S2/S3/S7）。
- [H5] H12 映射是否值得成文待学术仓反馈（A-14/A-16）。
- [H6] 外部锚点为仓库/包治理层，与同一工具两份本地副本是类比映射；未做本仓对照实验（§9.6）。
- [H7] 未检索到「冻结声明但仍被写入」的量化研究；证据为机制级 + 案例级（§9.6）。

## 附录 D. 评审意见要点（用户转述，E2）

- **SW-1**：README 称外仓冻结，但外仓 2026-11-22 仍在接收下游 gate；两份模板 L51 指向 `F:\Spec_Runner`；v1.0.0/519 行 vs v1.11.0/1586 行、SHA 不同；外仓 52 session / 244 gate / 0 decision；新接入项目拿不到 `step-gate` / `verify-anchor` / `decision`。
- **SW-2**：`run_cli` 用 `text=True` 未指定 encoding；`check()` 打印非 ASCII 前未 reconfigure；cp936 崩于 F48 / F21；`PYTHONUTF8=1` 且不加 `-I` 时 83/83 passed。
- **H12 适用性缺口**：T1/T3 判档按本仓路径机械判定，学术仓无这些路径 ⇒ 全部落 Layer-0/T3；学术仓实际生效的是执行卡 §2「每行原子动作独立可回滚提交」+ A-92。

---

**Review 签字**: _________ 日期: _________
