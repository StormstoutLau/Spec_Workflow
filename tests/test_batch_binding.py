#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批次绑定门禁集成测试（P-130 / U-1 O3 Phase 1）。

真实 `spec_runner.py` + 临时 git 仓；零写入真实仓；stdlib only。
覆盖 DESIGN §3.5 的 12 类模式 / 故障注入 + git 错误 fail-closed。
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
STEP_ENFORCE = REPO_ROOT / "scripts" / "step_enforce.py"
SPEC_MAP = REPO_ROOT / "scripts" / "spec_map.py"
RUNNER = REPO_ROOT / "tools" / "spec_runner" / "spec_runner.py"

STEPS = ("research", "design", "implement", "verify", "finalize")

INITIAL_PROGRESS = """# PROGRESS

| P | 事项 | 依据 | 状态 | 优先 | 说明 |
|---|---|---|---|---|---|
| P-001 | demo | [spec/demo/](../spec/demo/) | done | 中 | - |
| P-002 | other | [spec/other/](../spec/other/) | done | 中 | - |
"""

INITIAL_WIKI = """# WIKI

## 9. 文档索引

| 文件 | 定位 |
|---|---|
| [spec/demo/](./spec/demo/) | P-001 demo |
| [spec/other/](./spec/other/) | P-002 other |

## 10. 统计
"""


class BatchBindingTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="p130_batch_"))
        self.root = self.tmp / "repo"
        (self.root / "scripts").mkdir(parents=True)
        (self.root / "docs").mkdir(parents=True)
        (self.root / "spec" / "demo").mkdir(parents=True)
        (self.root / "spec" / "other").mkdir(parents=True)
        (self.root / "tools" / "spec_runner" / "sessions").mkdir(parents=True)
        shutil.copy2(STEP_ENFORCE, self.root / "scripts" / "step_enforce.py")
        shutil.copy2(SPEC_MAP, self.root / "scripts" / "spec_map.py")
        shutil.copy2(RUNNER, self.root / "tools" / "spec_runner" / "spec_runner.py")
        self._write("docs/PROGRESS.md", INITIAL_PROGRESS)
        self._write("CODE_WIKI.md", INITIAL_WIKI)
        self._write("spec/demo/RESEARCH.md", "# Demo\n\ncontent\n")
        self._write("spec/other/RESEARCH.md", "# Other\n\ncontent\n")
        self._git("init", "-q")
        self._git("config", "user.email", "t@example.com")
        self._git("config", "user.name", "tester")
        self._git("add", ".")
        self._git("commit", "-q", "-m", "init")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    # ------------------------------------------------------------ helpers

    def _write(self, rel: str, text: str):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8", newline="\n")

    def _git(self, *args):
        return subprocess.run(["git", *args], cwd=str(self.root),
                              capture_output=True, text=True,
                              encoding="utf-8", errors="replace", check=True)

    def _stage(self, *rels):
        self._git("add", "--", *rels)

    def _commit(self, msg="step"):
        self._git("add", "-A")
        self._git("commit", "-q", "-m", msg)

    def _append_p_row(self, pid="P-130", status="done", links=("demo",),
                      item="demo batch"):
        text = (self.root / "docs" / "PROGRESS.md").read_text(encoding="utf-8")
        cell = " ".join(f"[spec/{f}/](../spec/{f}/)" for f in links) or "-"
        row = f"| {pid} | {item} | run | {status} | 高 | {cell} |\n"
        self._write("docs/PROGRESS.md", text + row)

    def _pin_wiki(self, pid: str):
        """维护模式的 feature→P 映射优先取 CODE_WIKI §9，须同步改写。"""
        self._write("CODE_WIKI.md", INITIAL_WIKI.replace("P-001 demo", f"{pid} demo"))

    def _session(self, sid="specwf-p130-20261026", n=5,
                 anchor="spec/demo/RESEARCH.md", digest=None, rebind=None,
                 exempt=None):
        """五步链；P-137 起可带 finalize `evidence_digest`（U-10 C）。

        rebind = (digest, reason)：末次 finalize 之后追加 verify（受控回边）+ 再入 finalize。
        exempt = session-progress 的 `metadata.digest_exempt_reason`（P-179 / P1-2）。
        """
        rows = []
        for i, step in enumerate(STEPS[:n], 1):
            md = {"step_id": step, "step_seq": i,
                  "evidence": [{"grade": "E1", "anchor": anchor}]}
            if step == "finalize":
                md["upstream_impact"] = "none"
                if digest is not None:
                    md["evidence_digest"] = digest
                if exempt is not None:
                    md["digest_exempt_reason"] = exempt
            rows.append(self._row(sid, i, step, i, md))
        if rebind is not None:
            re_digest, reason = rebind
            md_v = {"step_id": "verify", "step_seq": 4,
                    "evidence": [{"grade": "E1", "anchor": anchor}]}
            md_f = {"step_id": "finalize", "step_seq": 5,
                    "evidence": [{"grade": "E1", "anchor": anchor}],
                    "upstream_impact": "none", "evidence_digest": re_digest}
            if reason is not None:
                md_f["rebind_reason"] = reason
            rows.append(self._row(sid, n + 1, "verify", 4, md_v))
            rows.append(self._row(sid, n + 2, "finalize", 5, md_f))
        rel = f"tools/spec_runner/sessions/{sid}.jsonl"
        self._write(rel, "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n")
        return rel

    @staticmethod
    def _row(sid, seq, step, step_seq, md):
        return {
            "ts": "2026-10-26T00:00:%02d+08:00" % (seq % 60),
            "seq": seq, "session": sid, "source": "assistant",
            "model": None, "provider": None, "event": "decision",
            "input": {"category": step, "scenario": "s",
                      "reasoning": "r", "outcome": "o",
                      "confidence": 0.9, "metadata": md},
            "output": None, "gate": None,
        }

    def _doc_digest(self, *features):
        """调用生成侧 `--doc-digest`（唯一实现）——测试不自行重算 sha256。"""
        cmd = [sys.executable, str(self.root / "scripts" / "step_enforce.py")]
        for f in features:
            cmd += ["--doc-digest", f]
        r = subprocess.run(cmd, cwd=str(self.root), capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        return json.loads(r.stdout)

    def _run(self, files, base=None, branch=None):
        cmd = [sys.executable, str(self.root / "scripts" / "step_enforce.py")]
        if base:
            cmd += ["--base", base]
        if branch:
            cmd += ["--branch", branch]
        cmd += list(files)
        env = dict(os.environ)
        env["PYTHONUTF8"] = "1"
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONDONTWRITEBYTECODE"] = "1"   # 防 __pycache__ 污染变更集
        return subprocess.run(cmd, cwd=str(self.root), env=env,
                              capture_output=True, text=True,
                              encoding="utf-8", errors="replace")

    def _assert_pass(self, r, mode):
        self.assertEqual(r.returncode, 0, r.stderr + r.stdout)
        self.assertIn(f"mode={mode}", r.stdout)

    def _assert_fail(self, r, needle=""):
        self.assertEqual(r.returncode, 1, r.stderr + r.stdout)
        if needle:
            self.assertIn(needle, r.stderr)

    # ------------------------------------------------------------ cases

    def test_batch_pass(self):
        self._append_p_row()
        rel = self._session()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        self._assert_pass(self._run(["docs/PROGRESS.md",
                                     "spec/demo/RESEARCH.md", rel]), "batch")

    def test_all_files_mode_ignores_unchanged(self):
        """pre-commit --all-files：全量 argv 退化为实际变更集（DESIGN §3.3 步 2a）。"""
        self._append_p_row()
        rel = self._session()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        all_files = ["docs/PROGRESS.md", "spec/demo/RESEARCH.md",
                     "spec/other/RESEARCH.md", rel]
        self._assert_pass(self._run(all_files), "batch")
        # 求交不得放行真实改动：other 实际变更后同一 argv 必须失败
        self._write("spec/other/RESEARCH.md", "# Other\n\nchanged\n")
        self._stage("spec/other/RESEARCH.md")
        self._assert_fail(self._run(all_files), "未被声明 P 覆盖")

    def test_partial_argv_uses_git_change_set(self):
        """pre-commit 分块：单次 argv 只含四文档子集，仍应按整批变更判定。"""
        self._append_p_row()
        rel = self._session()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        # 模拟 pre-commit 一个 chunk：只传文档，不含 PROGRESS / session
        self._assert_pass(self._run(["spec/demo/RESEARCH.md"]), "batch")

    def test_batch_one_step_fails(self):
        self._append_p_row()
        rel = self._session(n=1)
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        self._assert_fail(self._run(["docs/PROGRESS.md",
                                     "spec/demo/RESEARCH.md", rel]), "无 5/5")

    def test_zero_step_session_fails(self):
        """0/5：无 decision 的 session 内部不合法，必须判红。"""
        self._append_p_row()
        rel = self._session(n=0)
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        self._assert_fail(self._run(["docs/PROGRESS.md",
                                     "spec/demo/RESEARCH.md", rel]), "内部不一致")

    def test_four_step_session_fails(self):
        """4/5：内部合法但缺 finalize，必须判红。"""
        self._append_p_row()
        rel = self._session(n=4)
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        self._assert_fail(self._run(["docs/PROGRESS.md",
                                     "spec/demo/RESEARCH.md", rel]), "无 5/5")

    def test_maintenance_boundary_128_legacy_partial_passes(self):
        """U-2 边界 129：P-128 维护模式只验内部合法，不要求 5/5。"""
        self._append_p_row(pid="P-128", links=("demo",))
        self._pin_wiki("P-128")
        self._session("specwf-p128-20261025", n=1)
        self._commit("legacy batch")
        self._write("spec/demo/RESEARCH.md", "# Demo\n\ncontent   \n")
        self._stage("spec/demo/RESEARCH.md")
        self._assert_pass(self._run(["spec/demo/RESEARCH.md"]), "maintenance")

    def test_maintenance_boundary_129_requires_complete(self):
        """U-2 边界 129：P-129 维护模式必须 5/5（边界含 129）。"""
        self._append_p_row(pid="P-129", links=("demo",))
        self._pin_wiki("P-129")
        self._session("specwf-p129-20261025", n=1)
        self._commit("boundary batch")
        self._write("spec/demo/RESEARCH.md", "# Demo\n\ncontent   \n")
        self._stage("spec/demo/RESEARCH.md")
        self._assert_fail(self._run(["spec/demo/RESEARCH.md"]), "无 5/5")

    def test_legacy_declaration_with_docs_still_requires_complete(self):
        """边界只作用于维护/登记：P<129 的显式声明带文档改动仍须 5/5。"""
        self._append_p_row(pid="P-128", links=("demo",))
        rel = self._session("specwf-p128-20261025", n=1)
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        self._assert_fail(self._run(["docs/PROGRESS.md",
                                     "spec/demo/RESEARCH.md", rel]), "无 5/5")

    def test_no_declaration_fails(self):
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nsemantic change\n")
        self._stage("spec/demo/RESEARCH.md")
        self._assert_fail(self._run(["spec/demo/RESEARCH.md"]), "缺少批次声明")

    def test_session_mode_pass(self):
        self._append_p_row()
        base = self._session("specwf-p130-20261025")
        self._commit("base batch")
        rel = self._session("specwf-p130-20261027")
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("spec/demo/RESEARCH.md", rel)
        self._assert_pass(self._run(["spec/demo/RESEARCH.md", rel]), "session")

    def test_branch_mode_pass(self):
        self._append_p_row()
        self._session("specwf-p130-20261025")
        self._commit("base batch")
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("spec/demo/RESEARCH.md")
        self._assert_pass(self._run(["spec/demo/RESEARCH.md"],
                                    branch="docs/p130-demo"), "branch")

    def test_maintenance_whitespace_pass(self):
        self._write("spec/demo/RESEARCH.md", "# Demo\n\ncontent   \n")
        self._stage("spec/demo/RESEARCH.md")
        self._assert_pass(self._run(["spec/demo/RESEARCH.md"]), "maintenance")

    def test_multi_feature_batch_pass(self):
        self._append_p_row(links=("demo", "other"))
        rel = self._session()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._write("spec/other/RESEARCH.md", "# Other\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md",
                    "spec/other/RESEARCH.md", rel)
        self._assert_pass(self._run(["docs/PROGRESS.md",
                                     "spec/demo/RESEARCH.md",
                                     "spec/other/RESEARCH.md", rel]), "batch")

    def test_new_p_row_no_links_fails(self):
        self._append_p_row(links=())
        rel = self._session()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        self._assert_fail(self._run(["docs/PROGRESS.md",
                                     "spec/demo/RESEARCH.md", rel]),
                          "未声明任何 spec")

    def test_no_filename_sort_trap(self):
        self._append_p_row()
        v9 = self._session("specwf-p130-20261026v9", n=1)
        v10 = self._session("specwf-p130-20261026v10", n=5)
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", v9, v10)
        r = self._run(["docs/PROGRESS.md", "spec/demo/RESEARCH.md", v9, v10])
        self._assert_pass(r, "batch")
        self.assertIn("v10", r.stdout)
        self.assertNotIn("v9", r.stdout.split("sessions=")[1].split(" ")[0])

    def test_feature_not_covered_fails(self):
        self._append_p_row(links=("demo",))
        rel = self._session()
        self._write("spec/other/RESEARCH.md", "# Other\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/other/RESEARCH.md", rel)
        self._assert_fail(self._run(["docs/PROGRESS.md",
                                     "spec/other/RESEARCH.md", rel]),
                          "未被声明 P 覆盖")

    def test_session_progress_passes(self):
        self._append_p_row()
        self._commit("base batch")
        rel = self._session("specwf-p130-20261027", n=1)
        self._stage(rel)
        self._assert_pass(self._run([rel]), "session-progress")

    def test_batch_registration_passes(self):
        self._append_p_row(status="pending")
        self._stage("docs/PROGRESS.md")
        self._assert_pass(self._run(["docs/PROGRESS.md"]), "batch-registration")

    # ------------------------------------------------------------ U-10 C digest（P-137）

    def _p137_batch(self, with_digest=True, rebind=None, sid="specwf-p137-20261027"):
        """P-137 批次夹具；返回 (session 相对路径, digest 块或 None)。

        rebind = None（单次 finalize）| "" / "原因"（追加 verify 回边 + 再入 finalize）。
        digest 在文档终稿后由**生成侧**算出（`--doc-digest`），测试不自行重算。
        """
        self._append_p_row(pid="P-137", links=("demo",))
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        need = with_digest or rebind is not None
        dig = self._doc_digest("demo") if need else None
        reb = (dig, rebind) if rebind is not None else None
        rel = self._session(sid, digest=dig, rebind=reb)
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        return rel, dig

    def test_digest_bound_pass_p137(self):
        """P-137 + finalize digest 与提交内容一致 → pass；作用域 = 四文档命名。"""
        _, dig = self._p137_batch()
        self.assertEqual(sorted(dig["files"]), ["spec/demo/RESEARCH.md"])
        r = self._run([])
        self._assert_pass(r, "batch")
        self.assertIn("digest_bound=1", r.stdout)

    def test_digest_missing_fails_p137(self):
        """P≥137 且带文档改动但 finalize 无 evidence_digest → exit 1。"""
        self._p137_batch(with_digest=False)
        self._assert_fail(self._run([]), "evidence_digest")

    def test_digest_mismatch_after_finalize_fails(self):
        """验后改文档：digest 记录后再改同一文档并提交 → exit 1（digest 不匹配）。"""
        self._p137_batch()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged after finalize\n")
        self._stage("spec/demo/RESEARCH.md")
        self._assert_fail(self._run([]), "digest 不匹配")

    def test_digest_file_set_mismatch_fails(self):
        """finalize 后新增四文档 → 文件集不一致（digest 作用域变了）。"""
        self._p137_batch()
        self._write("spec/demo/DESIGN.md", "# Demo design\n")
        self._stage("spec/demo/DESIGN.md")
        self._assert_fail(self._run([]), "文件集不一致")

    def test_digest_rebind_without_reason_fails(self):
        """同一 session 再次 finalize（rebind）但无 rebind_reason → exit 1。"""
        self._p137_batch(rebind="")
        self._assert_fail(self._run([]), "rebind 缺原因")

    def test_digest_rebind_with_reason_passes(self):
        """rebind 带原因且 digest 一致 → pass（受控回边 + 再入 finalize 仍判 5/5）。"""
        self._p137_batch(rebind="P-137 verify 后补订正：RESEARCH 措辞")
        r = self._run([])
        self._assert_pass(r, "batch")
        self.assertIn("digest_bound=1", r.stdout)

    def test_digest_historical_p136_not_checked(self):
        """历史批次（P<137）无 digest 不被追溯判红（存量零回归）。"""
        self._append_p_row(pid="P-136", links=("demo",))
        rel = self._session("specwf-p136-20261027")
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel)
        r = self._run([])
        self._assert_pass(r, "batch")
        self.assertNotIn("digest_bound", r.stdout)

    def test_digest_not_applied_without_docs(self):
        """无文档改动的两种模式（session-progress / batch-registration）不受 digest 影响。"""
        rel = self._session("specwf-p137-20261027", n=1)
        self._stage(rel)
        r = self._run([])
        self._assert_pass(r, "session-progress")
        self.assertNotIn("digest_bound", r.stdout)
        self._commit("session only")
        self._append_p_row(pid="P-137", links=("demo",))
        self._stage("docs/PROGRESS.md")
        r2 = self._run([])
        self._assert_pass(r2, "batch-registration")
        self.assertNotIn("digest_bound", r2.stdout)

    # ------------------------------------------------------------ P-179 门禁加固（V1~V5）

    def test_base_without_files_exit_2(self):
        """V1（P1-3）：--base 但空文件列表 → exit 2（空输入不等于通过）。"""
        r = self._run([], base="HEAD")
        self.assertEqual(r.returncode, 2, r.stderr + r.stdout)
        self.assertIn("空输入", r.stderr)

    def test_unstaged_progress_resolved_from_worktree(self):
        """V2（P1-7）：PROGRESS 改了未 stage，声明仍按 WORKTREE 解析（原读 INDEX 漏判）。"""
        self._append_p_row()            # 工作树改动，不 stage
        rel = self._session()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._stage("spec/demo/RESEARCH.md", rel)
        self._assert_pass(self._run(["spec/demo/RESEARCH.md"]), "batch")

    def test_t3_touching_gate_path_fails(self):
        """V3（P0-1）：事项声明 T3 而变更触碰 scripts/** → exit 1。"""
        self._append_p_row(item="demo batch T3")
        rel = self._session()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._write("scripts/step_enforce.py",
                    (self.root / "scripts" / "step_enforce.py").read_text(
                        encoding="utf-8") + "\n# touched\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md",
                    "scripts/step_enforce.py", rel)
        self._assert_fail(self._run(["docs/PROGRESS.md", "spec/demo/RESEARCH.md",
                                     "scripts/step_enforce.py", rel]),
                          "声明 T3 但触碰门禁路径")

    def test_t1_touching_gate_path_passes(self):
        """V3（P0-1）反例：同路径声明 T1 → pass（只拦 T3 误判档）。"""
        self._append_p_row(item="demo batch T1")
        rel = self._session()
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        self._write("scripts/step_enforce.py",
                    (self.root / "scripts" / "step_enforce.py").read_text(
                        encoding="utf-8") + "\n# touched\n")
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md",
                    "scripts/step_enforce.py", rel)
        self._assert_pass(self._run(["docs/PROGRESS.md", "spec/demo/RESEARCH.md",
                                     "scripts/step_enforce.py", rel]), "batch")

    def test_digest_includes_extra_md_p137(self):
        """V4（P1-2）：feature 目录非四文档 .md 进入 digest；验后改它 → exit 1。"""
        self._write("spec/demo/MIGRATION.md", "# M\n\nv1\n")
        self._append_p_row(pid="P-137", links=("demo",))
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        dig = self._doc_digest("demo")
        self.assertEqual(sorted(dig["files"]),
                         ["spec/demo/MIGRATION.md", "spec/demo/RESEARCH.md"])
        rel = self._session("specwf-p137-20261027", digest=dig)
        self._stage("docs/PROGRESS.md", "spec/demo/RESEARCH.md",
                    "spec/demo/MIGRATION.md", rel)
        self._assert_pass(self._run([]), "batch")
        self._write("spec/demo/MIGRATION.md", "# M\n\nv2\n")
        self._stage("spec/demo/MIGRATION.md")
        self._assert_fail(self._run([]), "digest 不匹配")

    def test_session_progress_exempt_reason_p137(self):
        """V5（P1-2）：session-progress 且 P≥137 → 缺豁免理由红 / 带理由绿。"""
        self._append_p_row(pid="P-137", links=("demo",))
        self._commit("base batch")
        rel = self._session("specwf-p137-20261027")
        self._stage(rel)
        self._assert_fail(self._run([rel]), "digest_exempt_reason")
        rel = self._session("specwf-p137-20261027",
                            exempt="仅补录 session 证据，无四文档改动")
        self._stage(rel)
        self._assert_pass(self._run([rel]), "session-progress")

    # ------------------------------------------------------------ P-186 RULE-5 弱判据

    def _p186_batch(self, tier="T1", with_sample=True, pid="P-186", sample_pid=None):
        """P-186 夹具：T1 批 + 可选 M7「输入面隔离」样本（P≥137 须带 digest）。"""
        self._append_p_row(pid=pid, item=f"demo batch {tier}")
        self._write("spec/demo/RESEARCH.md", "# Demo\n\nchanged\n")
        dig = self._doc_digest("demo")
        shutil.rmtree(self.root / "scripts" / "__pycache__", ignore_errors=True)
        sid = f"specwf-{pid.lower().replace('-', '')}-20261208"
        rel = self._session(sid, digest=dig)
        staged = ["docs/PROGRESS.md", "spec/demo/RESEARCH.md", rel]
        if with_sample:
            mark = sample_pid or pid
            self._write("docs/M7_EVIDENCE_LOG.md",
                        "# M7\n\n## 1. 样本登记表\n\n"
                        "| # | 日期 | 载体 | 审查配置 | 发现 | 形态II复发 | 来源 |\n"
                        "|---|---|---|---|---|---|---|\n"
                        f"| 1 | 2026-12-08 | spec/demo {mark} R8 | 输入面隔离复核 | 0 | 0 | 本轮 |\n")
            staged.append("docs/M7_EVIDENCE_LOG.md")
        self._stage(*staged)
        return rel

    def test_r8_t1_without_sample_fails(self):
        """T1 批（P≥186）未见「输入面隔离」样本 → exit 1。"""
        self._p186_batch(with_sample=False)
        self._assert_fail(self._run([]), "输入面隔离")

    def test_r8_t1_with_sample_passes(self):
        """T1 批 + M7 样本同时含 P-186 与「输入面隔离」→ pass。"""
        self._p186_batch()
        self._assert_pass(self._run([]), "batch")

    def test_r8_t3_skips(self):
        """T3 批不要求 R8 样本（只拦 T1）。"""
        self._p186_batch(tier="T3", with_sample=False)
        self._assert_pass(self._run([]), "batch")

    def test_r8_forward_only_p185(self):
        """只前向：P-185（< 186）为 T1 无误配样本也不判红。"""
        self._p186_batch(pid="P-185", with_sample=False)
        self._assert_pass(self._run([]), "batch")

    def test_r8_pid_superstring_fails(self):
        """样本只含 P-1860（词在、P 号不精确）→ 不得当作 P-186 的样本。"""
        self._p186_batch(sample_pid="P-1860")
        self._assert_fail(self._run([]), "输入面隔离")

    def test_git_error_returns_2(self):
        root = Path(tempfile.mkdtemp(prefix="p130_nogit_"))
        try:
            (root / "scripts").mkdir()
            (root / "docs").mkdir()
            shutil.copy2(STEP_ENFORCE, root / "scripts" / "step_enforce.py")
            shutil.copy2(SPEC_MAP, root / "scripts" / "spec_map.py")
            (root / "docs" / "PROGRESS.md").write_text(INITIAL_PROGRESS, encoding="utf-8")
            r = subprocess.run([sys.executable, str(root / "scripts" / "step_enforce.py"),
                                "docs/PROGRESS.md"], cwd=str(root),
                               capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
            self.assertEqual(r.returncode, 2, r.stderr + r.stdout)
        finally:
            shutil.rmtree(root, ignore_errors=True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
