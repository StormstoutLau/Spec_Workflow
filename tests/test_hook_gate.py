#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""hook_gate wrapper 集成测试（P-179 / P2-12 / DESIGN V9）。

真实 `scripts/hook_gate.py` + 真实 `spec_runner.py`（gate-record）；临时镜像仓
（scripts/ + tools/spec_runner/），零写入真实仓事件流；stdlib only。
覆盖：失败写 fail 事件 + 退出码透传 / 成功零写入 / 默认 session / 记录失败不掩盖红灯。
"""
from __future__ import annotations

import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
HOOK_GATE = REPO_ROOT / "scripts" / "hook_gate.py"
RUNNER = REPO_ROOT / "tools" / "spec_runner" / "spec_runner.py"


class HookGateTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="p179_hookgate_"))
        self.root = self.tmp / "repo"
        (self.root / "scripts").mkdir(parents=True)
        (self.root / "tools" / "spec_runner").mkdir(parents=True)
        shutil.copy2(HOOK_GATE, self.root / "scripts" / "hook_gate.py")
        shutil.copy2(RUNNER, self.root / "tools" / "spec_runner" / "spec_runner.py")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def _run(self, *args, session="test-sid"):
        env = dict(os.environ)
        env.pop("SPECWF_SESSION", None)
        if session:
            env["SPECWF_SESSION"] = session
        env["PYTHONIOENCODING"] = "utf-8"
        return subprocess.run(
            [sys.executable, str(self.root / "scripts" / "hook_gate.py"), *args],
            cwd=str(self.root), env=env, capture_output=True, text=True,
            encoding="utf-8", errors="replace")

    def _events(self, sid):
        p = self.root / "tools" / "spec_runner" / "sessions" / f"{sid}.jsonl"
        if not p.exists():
            return []
        return [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines()
                if line.strip()]

    def test_failure_records_verdict_and_preserves_exit(self):
        r = self._run("--name", "dc-validator", "--",
                      sys.executable, "-c",
                      "import sys; print('boom'); sys.exit(5)")
        self.assertEqual(r.returncode, 5, r.stderr + r.stdout)
        self.assertIn("boom", r.stdout)
        ev = self._events("test-sid")
        self.assertEqual(len(ev), 1)
        self.assertEqual(ev[0]["gate"]["name"], "dc-validator")
        self.assertEqual(ev[0]["gate"]["verdict"], "fail")
        self.assertEqual(ev[0]["gate"]["exit"], 5)

    def test_success_writes_nothing(self):
        r = self._run("--name", "dc-validator", "--",
                      sys.executable, "-c", "print('ok')")
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        self.assertEqual(self._events("test-sid"), [])

    def test_default_session_is_hooklog_local(self):
        r = self._run("--name", "repo-stats", "--",
                      sys.executable, "-c", "import sys; sys.exit(3)",
                      session=None)
        self.assertEqual(r.returncode, 3, r.stderr + r.stdout)
        ev = self._events("hooklog-local")
        self.assertEqual(len(ev), 1)
        self.assertEqual(ev[0]["gate"]["verdict"], "fail")

    def test_record_failure_does_not_mask_red(self):
        """gate-record 不可用（runner 缺失）时只警告，原退出码不变。"""
        (self.root / "tools" / "spec_runner" / "spec_runner.py").unlink()
        r = self._run("--name", "m7-stats", "--",
                      sys.executable, "-c", "import sys; sys.exit(7)")
        self.assertEqual(r.returncode, 7, r.stderr + r.stdout)
        self.assertIn("警告", r.stderr)


if __name__ == "__main__":
    unittest.main(verbosity=2)
