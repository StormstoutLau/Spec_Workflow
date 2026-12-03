#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""决策记录 lint 回归（P-171：FWK-DECISION-RECORD v1.2-draft C-1/C-2 警告级）。

覆盖：
  - 合法 C-1/C-2 事件 → 0 警告；
  - C1a 重复 options / 元素非法、C1b 缺 status_quo/abstain、C1c chosen 不在 options、
    C1d 未选项缺理由 / 同义反复、C2 support 非法值；
  - 未声明 C-1/C-2 的历史事件 → 不进作用域（零历史告警）；
  - **恒 exit 0**（警告级不阻断，契约 I-5）。
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
LINT = REPO_ROOT / "scripts" / "decision_record_lint.py"


def _decision(seq, **extra):
    rec = {
        "ts": "2026-12-04T10:00:00+08:00", "seq": seq, "session": "t",
        "source": "assistant", "model": None, "provider": None,
        "event": "decision",
        "input": {"category": "x", "scenario": "s", "reasoning": "r",
                  "outcome": "o", "confidence": 0.9,
                  "metadata": {"step_id": "research", "step_seq": 1,
                               "evidence": [{"grade": "E1", "anchor": "a.md §1"}]}},
        "output": None, "gate": None,
    }
    rec["input"].update(extra)
    return rec


def _run(events):
    with tempfile.TemporaryDirectory() as td:
        with open(Path(td) / "t.jsonl", "w", encoding="utf-8") as fh:
            for e in events:
                fh.write(json.dumps(e, ensure_ascii=False) + "\n")
        p = subprocess.run([sys.executable, str(LINT), "--sessions-dir", td, "--json"],
                           capture_output=True, text=True, encoding="utf-8")
        return p.returncode, json.loads(p.stdout)


VALID_C1 = {
    "options": ["A", "B", "status_quo（不做）"],
    "chosen": "B",
    "reject_reason": {"A": "越出 L1 边界", "status_quo（不做）": "缺口保留成本更高"},
}


class TestDecisionRecordLint(unittest.TestCase):
    def test_valid_record_zero_warnings(self):
        rc, out = _run([_decision(1, **VALID_C1)])
        self.assertEqual(rc, 0)
        self.assertEqual(out["warnings"], [])
        self.assertEqual(out["in_scope"], 1)

    def test_duplicate_options(self):
        rc, out = _run([_decision(1, **{**VALID_C1, "options": ["A", "A", "status_quo"],
                                        "chosen": "A",
                                        "reject_reason": {"status_quo": "不做"}})])
        self.assertEqual(rc, 0)
        self.assertIn("C1a", [w["code"] for w in out["warnings"]])

    def test_missing_status_quo(self):
        rc, out = _run([_decision(1, options=["A", "B"], chosen="A",
                                  reject_reason={"B": "不选 B 的理由"})])
        self.assertEqual(rc, 0)
        self.assertIn("C1b", [w["code"] for w in out["warnings"]])

    def test_chosen_not_in_options(self):
        rc, out = _run([_decision(1, **{**VALID_C1, "chosen": "C"})])
        self.assertEqual(rc, 0)
        self.assertIn("C1c", [w["code"] for w in out["warnings"]])

    def test_missing_reject_reason(self):
        rc, out = _run([_decision(1, options=["A", "B", "status_quo"], chosen="A",
                                  reject_reason={"status_quo": "不做"})])
        self.assertEqual(rc, 0)
        self.assertIn("C1d", [w["code"] for w in out["warnings"]])

    def test_trivial_reject_reason(self):
        rc, out = _run([_decision(1, options=["A", "B", "status_quo"], chosen="A",
                                  reject_reason={"B": "无", "status_quo": "不选"})])
        self.assertEqual(rc, 0)
        codes = [w["code"] for w in out["warnings"]]
        self.assertEqual(codes.count("C1d"), 2)

    def test_bad_support_state(self):
        rec = _decision(1)
        rec["input"]["metadata"]["evidence"][0]["support"] = "maybe"
        rc, out = _run([rec])
        self.assertEqual(rc, 0)
        self.assertIn("C2", [w["code"] for w in out["warnings"]])

    def test_legacy_event_out_of_scope(self):
        rc, out = _run([_decision(1)])
        self.assertEqual(rc, 0)
        self.assertEqual(out["warnings"], [])
        self.assertEqual(out["in_scope"], 0)

    def test_exit_zero_with_warnings(self):
        rc, _ = _run([_decision(1, options=["A"], chosen="Z")])
        self.assertEqual(rc, 0)


if __name__ == "__main__":
    unittest.main()
