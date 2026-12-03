# 审查验收 Checklist：决策记录契约 v1.2-draft（C-1 + C-2 + 警告级 lint）

---

id: decision-record-contract-v12-CHECKLIST
type: design
version: 1.0
status: accepting
date: 2026-12-04
depends: [decision-record-contract-v12-IMPLEMENTATION, decision-record-contract-v12-DESIGN]
upstream: null

---

> **Feature**: decision-record-contract-v12（P-171 / Layer-1 · T1）
> **Spec 步骤**: Step 7-8, 10
> **基于实施**: [IMPLEMENTATION.md](./IMPLEMENTATION.md)
> **基于设计**: [DESIGN.md](./DESIGN.md)

## 1. 文档一致性验收（Step 8）

| 检查项 | 状态 | 说明 |
|---|---|---|
| RESEARCH 的 A-2~A-5 被 DESIGN D1~D3 使用 | ✅ | D1 依据 A-5/B-4；D2 依据 A-2；D3 依据 A-3 |
| DESIGN D1~D5 在 IMPLEMENTATION §2 有对应实施 | ✅ | D1 → 契约头注；D2 → §1.1；D3 → §1.2；D4 → lint；D5 → §5 |
| IMPLEMENTATION 的功能点在本文有验收项 | ✅ | §2 C1~C8 / §3 I1~I3 |
| 术语一致（C-1 / C-2 / CLOSED-SET / SUPPORT） | ✅ | 四文档统一使用契约 §1.1 / §1.2 名称 |
| 无文档间矛盾 | ✅ | 版本 / 作用域 / exit 0 / 零 hook 逐项一致 |

## 2. 功能验收

| 项 | 验收内容 | 通过条件 | 状态 | 证据 |
|---|---|---|---|---|
| C1 | 契约 front-matter v1.2 / `status: active` / 头注 draft-candidate | 实测 `version: 1.2` / `status: active` | ✅ | 契约 L6-L8 / L13 |
| C2 | §1.1 C-1 三键规定（≥2 / status_quo 或 abstain / chosen ∈ options / reject_reason） | 逐条可读且与 DESIGN D2 一致 | ✅ | 契约 §1.1 |
| C3 | §1.2 C-2 四态 + 缺省 `insufficient_evidence` | 四值齐全、缺省声明 | ✅ | 契约 §1.2 |
| C4 | §4 I-5 lint 非阻断 | 明文「警告级 / 不接 pre-commit / 不改 step-gate」 | ✅ | 契约 §4 I-5 |
| C5 | lint 作用域 = 显式声明事件 | 1001 decision（含本批 5 条）/ 作用域内 0 | ✅ | IMPLEMENTATION §3.2 |
| C6 | lint 检查码 C1a~C1d + C2 | 9 例测试覆盖 5 码 | ✅ | `tests/test_decision_record_lint.py` |
| C7 | lint 恒 exit 0 | 真实会话 / 测试内均 0 | ✅ | IMPLEMENTATION §3.1 / §3.2 |
| C8 | 向后兼容：八字段 + I-1~I-4 零变化 | diff 仅新增 §1.1/§1.2/I-5/修订行 | ✅ | 契约 diff（工作区） |

## 3. 接口验收

| 项 | 验收内容 | 通过条件 | 状态 |
|---|---|---|---|
| I1 | `--session <SID>` 单会话 | 仅扫描指定文件 | ✅ |
| I2 | `--sessions-dir DIR` 测试注入 | 临时目录可跑（9 例使用） | ✅ |
| I3 | `--json` 机读 | 输出含 `warnings` / `in_scope` / `scanned` | ✅ |

## 4. 不变式验收（DESIGN §6）

| 不变式 | 验证方法 | 状态 |
|---|---|---|
| I-D1 lint 恒 `exit 0` | `test_exit_zero_with_warnings` + 真实会话 `LINT_EXIT=0` | ✅ |
| I-D2 未声明不告警 | `test_legacy_event_out_of_scope`（`in_scope=0`）+ 真实会话 0 警告 | ✅ |
| I-D3 旧语义零变化 | `dc_validator --check-all` 通过 + 契约旧节逐字未动 | ✅ |

## 5. 错误处理验收

| 场景 | 触发方式 | 预期 | 状态 |
|---|---|---|---|
| sessions 目录缺失 | `--sessions-dir` 指向不存在路径 | 汇总 0 警告 / exit 0 | ✅ |
| 坏 JSON 行 | 注入非 JSON 行 | 记 WARN 不中止 / exit 0 | ✅ |
| 非 decision 事件 | 历史 `event != decision` | 不扫描 / 不告警 | ✅ |

## 6. 性能验收

| 指标 | 目标 | 实测 | 状态 |
|---|---|---|---|
| 全量 996 decision 扫描 | < 5 s（单遍 / 无重复 I/O） | < 1 s（本地实跑） | ✅ |

## 7. 兼容性验收

| 项 | 状态 | 说明 |
|---|---|---|
| 契约 v1.1 八字段 / 两时点 / §2 映射 | ✅ | 未改动 |
| 旧 decision 事件（0 声明） | ✅ | 零告警（作用域外） |
| DC2 校验（`framework` + `active`） | ✅ | dc_validator 通过 |
| `step-gate` / `verify-anchor` / 六 hook | ✅ | 零改动；门禁链复跑 exit 0 |

## 8. ADD 审计（Step 10）

| 项 | 状态 | 说明 |
|---|---|---|
| 测试通过后的 4 类盲区检查 | ✅ | 断言非恒真（含反例）；lint 为独立脚本无单文件盲区；设计独有约束（作用域/exit 0）均有测试；无修正阻断项 |
| Spec 质量门 | ✅ | 可测试约束 8 项 / 模块映射 3 文件 / 接口 3 形态 / 跨文档一致 |
| 独立 pass | N/A | 本批非 RULE-1 强制独立 pass 面（未改 pass/fail 语义）；异基座轮未触发 |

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
| 不变式 | 3 | 3 | 0 | 0 |
| 错误处理 | 3 | 3 | 0 | 0 |
| 性能 | 1 | 1 | 0 | 0 |
| 兼容性 | 4 | 4 | 0 | 0 |
| ADD 审计 | 3 | 3 | 0 | 0 |
| **总计** | 30 | 30 | 0 | 0 |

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
| PROGRESS P-171 → done | 主代理 | 2026-12-04 | ✅ |
| 视图回写（CODE_WIKI v1.236 / CONSOLE） | 主代理 | 2026-12-04 | ✅ |
| 观察期样本累计（≥3 个显式声明批次后重审） | 后续批次 | 观察期 | 待触发 |
| 回退 R-P171-1 / R-P171-2（如需） | 后续批次 | 触发时 | 未触发 |
