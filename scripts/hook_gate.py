#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pre-commit hook 失败入流 wrapper（P-179 / P2-12）。

用法（.pre-commit-config.yaml）：
  entry: python scripts/hook_gate.py --name dc-validator -- python scripts/dc_validator.py

行为：
  - 执行 `--` 之后的命令，原样透传 stdout/stderr 与退出码；
  - **仅失败**时调用 `spec_runner.py gate-record` 写一条 `verdict=fail` 的 gate 事件
    （事件流不再系统性偏绿：红灯被前置 hook 吸收也有记录）；
  - session 解析优先级 = `SPECWF_SESSION` > 分支名 `pNNN` 的最新 `specwf-pNNN-*` >
    `hooklog-local`（无 `specwf-p` 前缀，不进批次映射/控制台）；
  - 记录失败只警告，**不改变**原退出码（绝不掩盖红灯）。

零第三方依赖；只读仓库元数据 + 追加事件流（失败时）。
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNNER = ROOT / "tools" / "spec_runner" / "spec_runner.py"
SESSIONS = ROOT / "tools" / "spec_runner" / "sessions"
BRANCH_P_RE = re.compile(r"(?:^|[/_-])p(\d{3})(?:$|[/_-])", re.I)
TAIL = 2000


def _branch_session() -> str:
    try:
        r = subprocess.run(["git", "-C", str(ROOT), "branch", "--show-current"],
                           capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=10)
        branch = (r.stdout or "").strip()
    except Exception:
        return ""
    m = BRANCH_P_RE.search(branch)
    if not m:
        return ""
    # 自然序：`...v10` 须晚于 `...v9`（字典序相反；同 step_enforce._natural_key）
    def _natural(p):
        return [int(t) if t.isdigit() else t
                for t in re.split(r"(\d+)", p.stem)]
    cands = sorted(SESSIONS.glob(f"specwf-p{m.group(1)}-*.jsonl"), key=_natural)
    return cands[-1].stem if cands else ""


def _session() -> str:
    return (os.environ.get("SPECWF_SESSION") or "").strip() or _branch_session() \
        or "hooklog-local"


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(prog="hook_gate")
    ap.add_argument("--name", required=True, help="gate 名（写入事件流）")
    ap.add_argument("--session", default=None, help="覆盖自动 session 解析")
    ap.add_argument("rest", nargs=argparse.REMAINDER,
                    help="-- <command...>（pre-commit 追加的文件名会接在命令之后）")
    args = ap.parse_args(argv)

    cmd = [x for x in args.rest]
    if cmd and cmd[0] == "--":
        cmd = cmd[1:]
    if not cmd:
        print("hook_gate: 缺少 -- 之后的命令", file=sys.stderr)
        return 2

    proc = subprocess.run(cmd, capture_output=True, text=True,
                          encoding="utf-8", errors="replace")
    if proc.stdout:
        sys.stdout.write(proc.stdout)
        sys.stdout.flush()
    if proc.stderr:
        sys.stderr.write(proc.stderr)
        sys.stderr.flush()
    if proc.returncode == 0:
        return 0

    sid = args.session or _session()
    tail = ((proc.stdout or "") + "\n" + (proc.stderr or ""))[-TAIL:]
    cmd_str = subprocess.list2cmdline(cmd)
    rec = subprocess.run(
        [sys.executable, str(RUNNER), "gate-record",
         "--session", sid, "--name", args.name, "--exit", str(proc.returncode),
         "--cmd", cmd_str, "--stdout-tail", tail],
        cwd=str(ROOT), capture_output=True, text=True,
        encoding="utf-8", errors="replace")
    if rec.returncode != 0:
        print(f"hook_gate: 警告: fail 事件未写入（{rec.returncode}）: "
              f"{(rec.stderr or rec.stdout).strip()[:200]}", file=sys.stderr)
    else:
        print(f"hook_gate: fail 事件已入流（session={sid}, gate={args.name}）",
              file=sys.stderr)
    return proc.returncode       # 始终透传原退出码


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
