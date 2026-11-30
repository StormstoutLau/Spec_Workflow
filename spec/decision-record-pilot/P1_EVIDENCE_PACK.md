# P1 阶段调研证据包（已填）

---

id: decision-record-pilot-P1-EVIDENCE-PACK
type: design
version: 1.2
status: verified
date: 2026-11-23
depends: [decision-record-pilot-DESIGN, decision-model-borrowing-RESEARCH]
upstream: null

---

> **用途**: P-166 §17 / C-13「阶段调研证据包」在 P1 记录层的实例。
> **状态**: verified（2026-11-30 收口；2026-11-23 填充；§8 四条判据通过**自检口径**，独立复核仍未做）。
> **结论**: **通过**（四条收口判据满足；见 §8）。
> **边界**: 只覆盖 P1 记录形态；不覆盖 P2 模型行为；所有外部读数日期 = 2026-11-23。

---

## 0. 填写规则

1. 只调研**会改变 P1 实现选择**的问题；不改变决策的来源不读。
2. 每条来源必须可定位：源码记 `repo + commit + 文件 + 行`，标准 / 论文记 `§`，问答记 URL + 日期。
3. 问答（GitHub Issue / Stack Overflow / Reddit）属 T3，**只作失败模式**，须与标准或源码交叉验证。
4. 候选池（§10）**不是证据**；未填入 §3 的候选一律按「未核」处理。
5. 时间盒：3–5 个主来源，够了就停，不以调研替代实施。

**C-13 七字段映射**：

| C-13 字段 | 本文件位置 |
|---|---|
| `question` | §2 问题与回答 |
| `source` | §3 来源表的「引用」列 |
| `grade` | §3 来源表的「等级」列 |
| `claim` | §4 Claim 表 |
| `impact` | §5 Impact 表 |
| `license` | §3 来源表的「许可证」列 |
| `unresolved` | §6 未解决项表 |

---

## 1. 证据包头

| 字段 | 填写 |
|---|---|
| 阶段 | P1 记录层（零模型） |
| 提交人 | assistant（用户指令「好的，开始填 P1 证据包并用 §8 判据验收」） |
| 日期 | 2026-11-23 |
| 决策范围 | C-3 五测路由 / C-4 Toulmin 三键 / C-1 闭集三键 / C-2 锚点四态 |
| 调研窗口 | 2026-11-23（单日） |
| 结论 | **通过**（§8 四条满足；自检，非独立复核） |

---

## 2. 问题与回答

| # | 问题 | 回答摘要 | 证据 |
|---|---|---|---|
| Q1 | 现有 schema 标准如何表达闭集选项与「未选项理由」？ | MADR 把 **Considered Options** 与 **Decision Outcome** 分开，并用 **Pros and Cons of the Options** 记录每项理由；但没有机器可读的 `reject_reason` 字段。C-1 需要补 `status_quo` / `abstain` 与短文本理由。 | S1 |
| Q2 | 现有标准如何表达锚点与结论的支持关系？ | MADR 的 **Confirmation** 是实施后的合规确认（review / test），不是证据锚点的支持状态；DMN 的决策元模型（§6.3.7）以决策逻辑为中心，未见证据锚点层。C-2 的四态 `support` 属扩展，不是标准字段。 | S1 / S2 |
| Q3 | 校验实现有哪些坑（必填、枚举、空值、版本）？ | `required` 只检查属性存在，空字符串仍通过；`format` 默认只是注解，不启用校验；即使显式启用 `FormatChecker`，解析器宽松也可能放过畸形值。 | S3 / S4 |

---

## 3. 来源表

| # | 类型 | 引用（URL + commit / § / 行） | 等级 | 获取日期 | 许可证 | 可复跑命令 | 支撑 claim |
|---|---|---|---|---|---|---|---|
| S1 | 标准 | MADR 4.0.0（2024-09-17），模板节：Considered Options / Decision Outcome / Pros and Cons of the Options / Confirmation；`https://adr.github.io/madr/`；tag `4.0.0` | T1 | 2026-11-23 | MIT OR CC0-1.0 | 不适用 | C1 / C2 |
| S2 | 标准 | OMG DMN 1.5（formal/24-01-01），§5.3.2 Decision logic level / §6.3.7 Decision metamodel；`https://www.omg.org/spec/DMN/1.5/` | T1 | 2026-11-23 | OMG RF-Limited | 不适用 | C3 |
| S3 | 源码 | `python-jsonschema/jsonschema` @ `cfe8a4071672b9652c8f083faed1c4ffa7d67705`（v4.23.0）；`jsonschema/_keywords.py:304`（required）/ `:231`（minLength）/ `:269`（enum）；`jsonschema/_format.py:23`（FormatChecker） | E1 | 2026-11-23 | MIT | `python <TEMP>/p1_evidence_probe.py`（脚本见 §12） | C4 / C5 / C6 |
| S4 | 问答 | `python-jsonschema/jsonschema#1610`（open，2026-11-17）：Draft-3 time format accepts unpadded components and non-ASCII digits；`https://github.com/python-jsonschema/jsonschema/issues/1610` | T3 | 2026-11-23 | GitHub ToS（Issue 文本；非代码许可证） | 不适用 | C6 |

**P1 最低来源结构**：标准 2（S1 / S2）+ 校验实现 1（S3）+ 问答 1（S4）。「标准」替代论文位。

---

## 4. Claim 表

| # | Claim（支持 / 反对什么） | 来源 # | 反向证据 |
|---|---|---|---|
| C1 | MADR 将「考虑过的选项」与「最终决定」分离，并要求逐项记录 pros / cons → 支持 `options[]` + `chosen` + 未选项理由的存在；但 MADR 没有机器可读 `reject_reason`，C-1 需扩展。 | S1 | 未发现 |
| C2 | MADR 的 Confirmation 是实施后的合规确认，不是证据支持；DMN 的决策元模型（§6.3.7）未见证据锚点层 → C-2 的 `support` 四态不能声称来自标准，只能作为扩展。 | S1 / S2 | 未发现 |
| C3 | DMN 在 §5.3.2 / §6.3.7 把决策建模为带决策逻辑（表达式 / 决策表）的元素，不是「备选方案 + 否决理由」的记录 → 反对把 DMN 作为记录 schema。 | S2 | 未发现 |
| C4 | JSON Schema `required` 只检查属性存在；空字符串通过 → `reject_reason` / `chosen` / `anchor` 必须加 `minLength: 1` 或非空白 pattern。 | S3 / S4 | 未发现 |
| C5 | `enum` 能机械拒绝 `support` 四态之外的取值 → C-2 可校验，但只校验取值，不校验证据是否真的支持。 | S3 | 未发现 |
| C6 | `format` 默认仅注解；即使显式启用 `FormatChecker`，宽松解析也可能接受畸形值 → 不能只靠 `format` 校验 `date` / `license` 等关键字段。 | S3 / S4 | 未发现 |

---

## 5. Impact 表

| # | Impact | 具体改哪一行 | 验证方式 |
|---|---|---|---|
| I1 | adopt | `DESIGN §2.3` C-1：`options[]` ≥2 + `chosen` + 每个未选项 `reject_reason`；理由用短文本，完整论证留在 `reasoning`。 | 20 条试填能否稳定填出短理由 |
| I2 | adopt（有保留） | `DESIGN §2.4` C-2：`support` 四态作为**扩展**，默认 `insufficient_evidence`；不声称标准已背书。 | 双人 `support` 一致率 |
| I3 | reject | 不把 DMN 1.5 作为记录 schema；它需要元模型 / XML / 引擎，且不原生表达未选项理由与证据支持。 | 本证据包 §10 取舍表 |
| I4 | adopt | `DESIGN §2.5` C-8：若下一批落 lint，`required` 必须配 `minLength`，`format` 必须显式传 `FormatChecker` 或用 `pattern`。 | §12 探针输出 |
| I5 | avoid | 不把 `format: date` 当充分校验；证据包日期字段保留人工核对。 | §11 FM2 |

---

## 6. 未解决项

| # | 未解决问题 | 触发条件 | 裁决人 | 期限 |
|---|---|---|---|---|
| U1 | 一行 `reject_reason` 是否会丢失 MADR pros / cons 的多论证细节？ | 试填中 >20% 的行需要多行理由 | P1 主填 + 复核 | 20 条试填完成时 |
| U2 | 日期字段用 `format: date` 还是 `date-time`？ | 下一批把 F1 / F2 字段写入 schema 时 | P1 复核 | schema v1.2-draft |
| U3 | DMN 决策表是否作为后续模型工件（而非记录 schema）保留？ | 出现需要重复规则表的场景（P3 之后） | P2 / P3 评审 | 未定 |

---

## 7. P1 最低证据集（收口清单）

- [x] **2 个标准**：MADR 4.0.0（S1）、DMN 1.5（S2）；已记版本与节。
- [x] **1 个校验实现**：jsonschema v4.23.0（S3）；已记 repo + commit + 文件 + 行。
- [x] **1 个可运行参考**：§12 探针，本机 Python 3.13.5 + jsonschema 4.23.0 实跑。
- [x] **2 个失败模式**：§11 FM1（required 空串）、FM2（format 宽松）。
- [x] **1 个被否决方案**：§5 I3 / §10，否决 DMN 1.5 作为记录 schema。

---

## 8. 收口判据（四条同时满足才通过）

1. [x] **3 类来源齐全**：标准 S1 / S2 + 源码 S3 + 问答 S4，各 ≥1 条。
2. [x] **1 个可运行参考**：§12 探针输出 `probe_complete`，四项判定符合预期。
3. [x] **2 个失败模式**：§11 有具体来源与复现读数，不是「可能失败」。
4. [x] **1 个被否决方案**：§10 明确否决 DMN 1.5 作为记录 schema，并给出理由。

**验收结论**：**通过**（2026-11-23，自检）。**不能**据此声称外部有效性或独立复核已完成；20 条试填仍未执行。

---

## 9. 反形式化护栏

1. 不改变决策的源码不读；读了也要在 `impact` 写「无影响」；连续两次出现即停止。
2. 问答不能单独作证据，至少与标准或源码交叉。
3. 源码级调研不等于复制代码；零依赖仓库默认只读，复制须过许可证与兼容性裁决。
4. 阶段入口门不是阶段出口门；实施后补调研视为事后合理化。
5. **P1 明确不要求算法源码**：记录层是标准与契约问题。
6. 证据包不新增真值源；不替代 session / PROGRESS / M7。

本包遵守以上六条：S4 只用于失败模式，并与 S3 源码交叉；未复制任何源码；未新增真值源。

---

## 10. 候选池与取舍

| 候选 | 取舍 | 理由 |
|---|---|---|
| MADR 4.0.0 | **采用** | 直接提供 Considered Options / Decision Outcome / Pros and Cons / Confirmation 四节，最接近 C-1 与 C-4；MIT OR CC0 许可。 |
| DMN 1.5 | **否决为记录 schema** | 决策建模语言，带元模型 / XML / 决策表；不原生表达未选项理由与证据支持，且引入引擎依赖，违 C-8 单一 schema 纪律。 |
| Toulmin / IBIS | 未采用 | C-4 的 Toulmin 三键已在 `DESIGN §2.2` 作为散文层定义；P1 不需要再引一个标准。IBIS 的 supports / objects-to 关系留作后续词汇候选。 |
| JSON Schema 2020-12 | **采用为校验实现** | 跨语言标准；本机 jsonschema 4.23.0 可直接复跑；`enum` / `minLength` 足以表达 P1 的结构约束。 |
| pydantic 2.13.4 | 未采用 | 本机可用，但它是 Python 运行时模型；P1 只需要结构校验，且 JSON Schema 更便于跨语言引用。 |
| cue | 未采用 | 引入新工具链与依赖，违「零新依赖」；P1 不需要。 |

---

## 11. 失败模式

### FM1：`required` 只检查属性存在，空字符串通过

| 项 | 内容 |
|---|---|
| 现象 | `{"reject_reason": ""}` 在只写 `required` 的 schema 下判定为 VALID。 |
| 来源 | JSON Schema Validation 2020-12 §6.5.3（required）；jsonschema `_keywords.py:304`；§12 探针输出 `FM1 required_only empty_string: VALID`。 |
| 影响 | C-1 的 `reject_reason` 若只写 `required`，空理由也算「有理由」；`chosen` / `anchor` 同理。 |
| 处置 | 下一批 lint 候选：`minLength: 1` 或非空白 `pattern`；本批只记录，不改门禁。 |

### FM2：`format` 默认只是注解，且 checker 可能宽松

| 项 | 内容 |
|---|---|
| 现象 | `{"date": "not-a-date"}` 在 `format: "date"` 下，不传 `format_checker` 时 VALID；传 `FormatChecker()` 后 INVALID。另有 Issue #1610：显式启用 format checking 时，Draft-3 `time` 仍接受 `1:2:3` 与非 ASCII 数字。 |
| 来源 | JSON Schema Validation 2020-12 §7.2.1（Format-Annotation）；jsonschema `_format.py:23`；Issue #1610（2026-11-17，open）；§12 探针输出 `FM2 no_format_checker bad_date: VALID` / `FM2 with_format_checker bad_date: INVALID`。 |
| 影响 | 证据包日期字段不能只靠 `format`；`license` 等字符串也不能假设格式被校验。 |
| 处置 | P1 阶段人工核对；schema lint 若启用 `format`，必须显式传 `FormatChecker`，并对关键字段加 `pattern` 或人工复核。 |

---

## 12. 可运行参考

**环境**：Windows，Python 3.13.5（Anaconda），jsonschema 4.23.0。

**命令**：`python <TEMP>/p1_evidence_probe.py`

**实测输出**：

```
jsonschema 4.23.0
FM1 required_only empty_string: VALID
FM1 minLength1 empty_string: INVALID (expected)
FM2 no_format_checker bad_date: VALID (annotation only)
FM2 with_format_checker bad_date: INVALID (expected)
RECORD valid: VALID
RECORD bad: INVALID (expected); first_error_path= ['options', 0, 'reject_reason'] validator= minLength
RECORD bad_support: INVALID (expected); first_error_path= ['anchors', 0, 'support'] validator= enum
{"status": "probe_complete"}
```

**探针源码**（自包含，可复制到临时目录复跑）：

```python
import json
import importlib.metadata
import jsonschema
from jsonschema import FormatChecker

print("jsonschema", importlib.metadata.version("jsonschema"))

# FM1：required 只检查属性存在，空字符串通过
schema_required_only = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {"reject_reason": {"type": "string"}},
    "required": ["reject_reason"],
}
instance_empty = {"reject_reason": ""}
jsonschema.validate(instance_empty, schema_required_only)
print("FM1 required_only empty_string: VALID")

schema_minlen = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {"reject_reason": {"type": "string", "minLength": 1}},
    "required": ["reject_reason"],
}
try:
    jsonschema.validate(instance_empty, schema_minlen)
    print("FM1 minLength1 empty_string: VALID (unexpected)")
except jsonschema.ValidationError:
    print("FM1 minLength1 empty_string: INVALID (expected)")

# FM2：format 默认只是注解
schema_date = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {"date": {"type": "string", "format": "date"}},
}
instance_bad_date = {"date": "not-a-date"}
jsonschema.validate(instance_bad_date, schema_date)
print("FM2 no_format_checker bad_date: VALID (annotation only)")
try:
    jsonschema.validate(instance_bad_date, schema_date, format_checker=FormatChecker())
    print("FM2 with_format_checker bad_date: VALID (unexpected)")
except jsonschema.ValidationError:
    print("FM2 with_format_checker bad_date: INVALID (expected)")

# P1 最小决策记录探针
schema_record = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object",
    "properties": {
        "options": {
            "type": "array",
            "minItems": 2,
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string", "minLength": 1},
                    "reject_reason": {"type": "string", "minLength": 1},
                },
                "required": ["id"],
            },
        },
        "chosen": {"type": "string", "minLength": 1},
        "anchors": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "anchor": {"type": "string", "minLength": 1},
                    "support": {
                        "type": "string",
                        "enum": ["supported", "contradicted", "mixed", "insufficient_evidence"],
                    },
                },
                "required": ["anchor", "support"],
            },
        },
    },
    "required": ["options", "chosen"],
}

valid_record = {
    "options": [
        {"id": "status_quo"},
        {"id": "madr", "reject_reason": "模板较重"},
    ],
    "chosen": "madr",
    "anchors": [{"anchor": "spec/x.md §1", "support": "supported"}],
}
jsonschema.validate(valid_record, schema_record)
print("RECORD valid: VALID")

bad_record = {
    "options": [
        {"id": "status_quo", "reject_reason": ""},
        {"id": "madr"},
    ],
    "chosen": "madr",
    "anchors": [{"anchor": "spec/x.md §1", "support": "unknown"}],
}
try:
    jsonschema.validate(bad_record, schema_record)
    print("RECORD bad: VALID (unexpected)")
except jsonschema.ValidationError as e:
    print("RECORD bad: INVALID (expected); first_error_path=", list(e.path), "validator=", e.validator)

bad_support = {
    "options": [
        {"id": "status_quo"},
        {"id": "madr", "reject_reason": "模板较重"},
    ],
    "chosen": "madr",
    "anchors": [{"anchor": "spec/x.md §1", "support": "unknown"}],
}
try:
    jsonschema.validate(bad_support, schema_record)
    print("RECORD bad_support: VALID (unexpected)")
except jsonschema.ValidationError as e:
    print("RECORD bad_support: INVALID (expected); first_error_path=", list(e.path), "validator=", e.validator)

print(json.dumps({"status": "probe_complete"}, ensure_ascii=False))
```

**复跑边界**：探针只验证结构约束，不验证决策质量；`spec/x.md §1` 是占位锚点，不参与真实性校验。

---

## 13. 回退与边界

- 回退：还原为 v1.0 模板（删 §1–§12 的填写内容与读数），不影响 `DESIGN.md` 的验收线；整体回退见 [DESIGN.md](DESIGN.md) §7 的 **R-P167-1**。
- 边界 1：单日调研窗口，只覆盖 3 个主来源 + 1 个问答；不声称穷尽。
- 边界 2：Issue #1610 为 open 状态，属 T3 失败模式，不作为标准结论。
- 边界 3：本包为**自检通过**，独立复核未做；20 条试填仍未执行，P1 尚未产生伪选项率 / 一致率 / 耗时读数。
- 边界 4：仓库校验器（dc_validator / m7_stats / repo_stats / console_gen / step-gate / step_enforce）本轮未执行，原因 = 工作区未信任；不以本包替代门禁。
