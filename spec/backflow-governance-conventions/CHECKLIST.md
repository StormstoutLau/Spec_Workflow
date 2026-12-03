# 审查验收 Checklist：补回流——`a003d98` 3 条仓治理惯例去项目化

---

id: backflow-governance-conventions-CHECKLIST
type: design
version: 1.0
status: accepting
date: 2026-12-04
depends: [backflow-governance-conventions-IMPLEMENTATION, backflow-governance-conventions-DESIGN]
upstream: null

---

> **Feature**: backflow-governance-conventions（P-173 / T1）
> **基于实施**: [IMPLEMENTATION.md](./IMPLEMENTATION.md)
> **基于设计**: [DESIGN.md](./DESIGN.md)
> **Spec 步骤**: Step 7-8, 10

## 1. 文档一致性验收（Step 8）

| 检查项 | 状态 | 说明 |
|---|---|---|
| RESEARCH A-5/A-6/A-7 被 DESIGN D1~D3 使用 | ✅ | D1←A-5/B-1；D2←A-6/B-2；D3←A-7/B-3 |
| DESIGN D1~D5 在 IMPLEMENTATION §2 有对应实施 | ✅ | D1→PLAN DC1；D2→PLAN DC3；D3→SPEC_PROCESS；D4→版本；D5→边界 |
| IMPLEMENTATION 的功能点在本文有验收项 | ✅ | §2 C1~C8 / §3 条款位置 |
| 术语一致（DC1 / DC3 / fixture / 本地留存） | ✅ | 四文档统一 |
| 无文档间矛盾 | ✅ | 3 条上限 / 不追溯 / 零门禁逐项一致 |

## 2. 功能验收

| 项 | 验收内容 | 通过条件 | 状态 | 证据 |
|---|---|---|---|---|
| C1 | PLAN DC1 适用范围注 | L59-60 命中且含「仅新文档 / 不追溯 / skip」 | ✅ | `grep` + 条款文本 |
| C2 | PLAN DC3 本地留存子注 | L109-111 命中且含「档 4 / 断链有意 / 正文结论」 | ✅ | `grep` + 条款文本 |
| C3 | SPEC_PROCESS fixture 来源注 | L603-605 命中且含「来源 / 可获得性 / 不得入库」 | ✅ | `grep` + 条款文本 |
| C4 | 版本号 | PLAN 1.9.2 / SPEC_PROCESS 1.7.3 | ✅ | front-matter |
| C5 | 零新增字段 / 档位 / 门禁 | DC1 表、DC3 表、校验器零改动 | ✅ | `git diff` 审阅 |
| C6 | 仅新文档 / 新 fixture、不追溯 | 三条均写明 | ✅ | 条款文本 |
| C7 | 视图同步 | CODE_WIKI 版本引用 + 树/§9 + PROGRESS + CONSOLE | ✅ | repo_stats / console check |
| C8 | session 五步 + digest | 5/5 + `digest_bound=1` | ✅ | step-gate / step_enforce |

## 3. 条款位置验收

| 项 | 通过条件 | 状态 |
|---|---|---|
| DC1 注位置 | DC1「位置约定」之后、DC2 之前 | ✅ |
| DC3 注位置 | DC3 四档表之后、DC4 之前 | ✅ |
| fixture 注位置 | 「契约取证字段形态」节末、文件末尾 | ✅ |

## 4. 不变式验收（DESIGN §6）

| 不变式 | 验证方法 | 状态 |
|---|---|---|
| I-D1 DC1 七字段零改动 | `git diff` 仅新增注，表未动 | ✅ |
| I-D2 DC3 四档零新增 | 表未动，仅加子注 | ✅ |
| I-D3 不新增 RULE / 门禁 | 无 hook / 校验器改动 | ✅ |
| I-D4 仅新文档 / 新 fixture | 三条均写明「不追溯」 | ✅ |

## 5. 错误处理验收

| 场景 | 触发方式 | 预期 | 状态 |
|---|---|---|---|
| 本地路径用相对链接 | 新文档写 `[x](../research/a.md)` 且目标不存在 | 按 D2 应改用档位标注 / 行内代码；M5 不新增豁免 | ✅ 条款已写明 |
| 版本引用漂移 | 只改 PLAN 版本、不改 CODE_WIKI | DC5 0 违规（仅头部声明行）；当前态引用已同步 | ✅ |
| fixture 来源缺失 | 未来引入外部副本未标注 | 按 D3 视为违规形态（无机械门禁，靠 Review） | ✅ 条款已写明 |

## 6. 性能验收

| 指标 | 目标 | 实测 | 状态 |
|---|---|---|---|
| 纯文档批，无运行时代码 | N/A | 无代码改动 | ✅ |

## 7. 兼容性验收

| 项 | 状态 | 说明 |
|---|---|---|
| DC1 七字段 / 词表 | ✅ | 零改动 |
| DC3 四档 / M5 | ✅ | 零新增、判据未动 |
| 存量 `docs/**` | ✅ | 不追溯，skip 行为保持 |
| 存量 fixture | ✅ | 无目录；不追溯 |
| 校验器 / hook | ✅ | 零改动；六项门禁 exit 0 |

## 8. ADD 审计（Step 10）

| 项 | 状态 | 说明 |
|---|---|---|
| 测试通过后的 4 类盲区检查 | ✅ | 条款存在性有 grep；DC1/DC3 表零改动有 diff 审阅；版本有一致性检查；无代码无断言恒真面 |
| Spec 质量门 | ✅ | 可测试约束 8 项 / 条款位置 3 处 / 接口（文档条款）明确 |
| 独立 pass | N/A | 同轮 Step 8 一致性审查；如需 RULE-1 独立 pass 另行触发 |

## 9. 文档完整性

| 文档 | 存在 | 与实现一致 |
|---|---|---|
| RESEARCH.md | ✅ | ✅ |
| DESIGN.md | ✅ | ✅ |
| IMPLEMENTATION.md | ✅ | ✅ |
| CHECKLIST.md（本文件） | ✅ | ✅ |
| ADR（如有） | N/A | — |
| 开发日志 | N/A | 批次记录走 PROGRESS + session |

## 10. 验收结论

### 10.1 验收统计

| 类别 | 总数 | 通过 | 失败 | 待办 |
|---|---|---|---|---|
| 文档一致性 | 5 | 5 | 0 | 0 |
| 功能 | 8 | 8 | 0 | 0 |
| 接口 | 3 | 3 | 0 | 0 |
| 不变式 | 4 | 4 | 0 | 0 |
| 错误处理 | 3 | 3 | 0 | 0 |
| 性能 | 1 | 1 | 0 | 0 |
| 兼容性 | 5 | 5 | 0 | 0 |
| ADD 审计 | 3 | 3 | 0 | 0 |
| **总计** | 32 | 32 | 0 | 0 |

### 10.2 验收决定

- [x] **验收通过**：所有 P1 项通过，无阻塞性问题
- [ ] **有条件通过**：—
- [ ] **验收失败**：—

### 10.3 签字

| 角色 | 签字 | 日期 |
|---|---|---|
| 实施者 | 主代理（DeepSeek-V4.1-Flash） | 2026-12-04 |
| 审查者 | Step 8 同轮一致性审查（非独立 pass） | 2026-12-04 |

## 11. 后续行动

| 行动 | 责任人 | 期限 | 状态 |
|---|---|---|---|
| PROGRESS P-173 → done | 主代理 | 2026-12-04 | ✅ |
| 视图回写（CODE_WIKI / CONSOLE） | 主代理 | 2026-12-04 | ✅ |
| 首个第三方 fixture 出现时按 D3 执行 | 后续批次 | 触发时 | 待触发 |
| 存量未标注外部路径清理（如需要） | 后续批次 | 另立批 | 未触发 |
