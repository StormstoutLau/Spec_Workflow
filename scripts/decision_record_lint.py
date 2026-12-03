#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""决策记录 lint（P-171；FWK-DECISION-RECORD v1.2-draft 的 C-1 / C-2 **警告级**检查）。

定位（契约 I-5）：**警告级，永不阻断**——exit 0 恒真；不改 `step-gate` 的 pass/fail、
不接 pre-commit / CI 门禁。转正须另立裁决。

作用域（实现批 DESIGN D4 预注册）：
  - 只扫描 `event = "decision"` 的事件；
  - 只检查**显式声明**了 C-1 键（`options` / `chosen` / `reject_reason`）或
    `metadata.evidence[].support` 的事件；未声明 = 不检查（**零历史告警**）；
  - C-1 三键位于记录顶层（与 `category` 同级），声明任一即按整组校验。

检查项：
  C1a `options` 为 list、≥2、元素为非空 str（≤200 字符）、无重复
  C1b `options` 含 `status_quo` 或 `abstain`（允许带括注，如 `status_quo（不做）`）
  C1c `chosen` 为 str 且 ∈ `options`
  C1d 每个未选项在 `reject_reason` 中有非空、非同义反复的理由
  C2  `metadata.evidence[].support` ∈ {supported, contradicted, mixed, insufficient_evidence}

用法：
  python scripts/decision_record_lint.py                    # 全量 sessions
  python scripts/decision_record_lint.py --session <SID>    # 单 session
  python scripts/decision_record_lint.py --sessions-dir DIR --json
"""
import argparse
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SESSIONS = os.path.join(ROOT, "tools", "spec_runner", "sessions")

SUPPORT_STATES = ("supported", "contradicted", "mixed", "insufficient_evidence")
C1_KEYS = ("options", "chosen", "reject_reason")
RE_STATUS_QUO = re.compile(r"^(status_quo|abstain)([（(].*)?$")
TRIVIAL_REASONS = {"", "无", "无。", "n/a", "na", "none", "-", "不选", "未选", "没选"}


def _iter_events(sessions, only_session=None):
    """产出 (文件名, 行号, 事件 dict)；坏行只记 WARN 级（不中止）。"""
    names = sorted(n for n in os.listdir(sessions) if n.endswith(".jsonl"))
    for name in names:
        if only_session and name[:-len(".jsonl")] != only_session:
            continue
        path = os.path.join(sessions, name)
        with open(path, encoding="utf-8", errors="replace") as fh:
            for lineno, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except json.JSONDecodeError:
                    yield name, lineno, None
                    continue
                yield name, lineno, rec


def _check_c1(seq, inp, warn):
    opts = inp.get("options")
    chosen = inp.get("chosen")
    rr = inp.get("reject_reason")

    # C1a
    if not isinstance(opts, list) or len(opts) < 2:
        warn(seq, "C1a", "options 须为 ≥2 元素的 list（实为 %r）" % (type(opts).__name__,))
        opts = None
    else:
        bad = [o for o in opts if not isinstance(o, str) or not o.strip() or len(o) > 200]
        if bad:
            warn(seq, "C1a", "options 元素须为非空 str 且 ≤200 字符：%r" % (bad[:3],))
        if len(set(opts)) != len(opts):
            warn(seq, "C1a", "options 存在重复项")

    # C1b
    if isinstance(opts, list) and not any(
            isinstance(o, str) and RE_STATUS_QUO.match(o.strip()) for o in opts):
        warn(seq, "C1b", "options 未含 status_quo 或 abstain（不做 / 弃权须为显式候选）")

    # C1c
    if not isinstance(chosen, str) or not chosen.strip():
        warn(seq, "C1c", "chosen 须为非空 str")
    elif isinstance(opts, list) and chosen not in opts:
        warn(seq, "C1c", "chosen 不在 options 中：%r" % (chosen,))

    # C1d
    if isinstance(opts, list) and isinstance(chosen, str):
        reasons = rr if isinstance(rr, dict) else {}
        for opt in opts:
            if opt == chosen:
                continue
            reason = reasons.get(opt)
            if not isinstance(reason, str) or reason.strip().lower() in TRIVIAL_REASONS:
                warn(seq, "C1d", "未选项缺有效 reject_reason：%r" % (opt,))
            elif reason.strip() == opt.strip():
                warn(seq, "C1d", "reject_reason 属同义反复：%r" % (opt,))


def _check_c2(seq, meta, warn):
    ev = meta.get("evidence")
    if not isinstance(ev, list):
        return
    for item in ev:
        if not isinstance(item, dict) or "support" not in item:
            continue
        if item["support"] not in SUPPORT_STATES:
            warn(seq, "C2", "support 非法值 %r（允许: %s）"
                 % (item["support"], " / ".join(SUPPORT_STATES)))


def run(sessions, only_session=None):
    warnings, scanned, in_scope = [], 0, 0
    for name, lineno, rec in _iter_events(sessions, only_session):
        if rec is None:
            warnings.append((name, lineno, "parse", "行不可解析（WARN 级，跳过）"))
            continue
        if rec.get("event") != "decision":
            continue
        scanned += 1
        inp = rec.get("input") if isinstance(rec.get("input"), dict) else {}
        meta = inp.get("metadata") if isinstance(inp.get("metadata"), dict) else {}
        c1_declared = any(k in inp for k in C1_KEYS)
        ev = meta.get("evidence")
        c2_declared = isinstance(ev, list) and any(
            isinstance(x, dict) and "support" in x for x in ev)
        if not (c1_declared or c2_declared):
            continue
        in_scope += 1
        seq = rec.get("seq")
        if c1_declared:
            _check_c1(seq, inp, lambda s, c, d: warnings.append((name, s, c, d)))
        if c2_declared:
            _check_c2(seq, meta, lambda s, c, d: warnings.append((name, s, c, d)))
    return warnings, scanned, in_scope


def main(argv=None):
    ap = argparse.ArgumentParser(prog="decision_record_lint",
                                 description="决策记录 C-1/C-2 警告级 lint（P-171）")
    ap.add_argument("--sessions-dir", default=DEFAULT_SESSIONS)
    ap.add_argument("--session", help="仅扫描指定 session id")
    ap.add_argument("--json", action="store_true", help="JSON 输出")
    args = ap.parse_args(list(sys.argv[1:] if argv is None else argv))

    if not os.path.isdir(args.sessions_dir):
        print("decision_record_lint: sessions 目录不存在: %s" % args.sessions_dir,
              file=sys.stderr)
        return 0   # 警告级：即便输入异常也不阻断

    warnings, scanned, in_scope = run(args.sessions_dir, args.session)
    if args.json:
        print(json.dumps({
            "warnings": [{"file": f, "seq": s, "code": c, "detail": d}
                         for f, s, c, d in warnings],
            "scanned_decisions": scanned,
            "in_scope": in_scope,
        }, ensure_ascii=False, indent=2))
    else:
        for f, s, c, d in warnings:
            print("[WARN] %s:seq%s %s %s" % (f, s, c, d))
        print("decision_record_lint: %d 警告 / 决策事件 %d（作用域内 %d）"
              % (len(warnings), scanned, in_scope))
    return 0   # I-5：警告级，恒 exit 0


if __name__ == "__main__":
    sys.exit(main())
