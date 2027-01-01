"""Smoke tests for Developer Systems Studio tooling.

Uses only the Python 3 standard library (unittest, subprocess, tempfile, etc.).
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VALIDATE = ROOT / "scripts" / "validate_pack.py"
NEW_PROJECT = ROOT / "scripts" / "new_project.py"
MANIFEST = ROOT / "skill-manifest.json"
UNIX_INSTALLER = ROOT / "install-global-unix.sh"
WIN_INSTALLER = ROOT / "install-global-windows.ps1"

SUPPORTED_AGENTS = [
    "antigravity", "claude-code", "codex", "cursor", "vscode-copilot",
    "opencode", "gemini-cli", "windsurf",
]


def run_python(script: Path, *args, cwd=None):
    """Run a Python script, returning (returncode, stdout, stderr)."""
    proc = subprocess.run(
        [sys.executable, str(script), *args],
        cwd=str(cwd or ROOT),
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout, proc.stderr


class ValidatePackTests(unittest.TestCase):
    def test_validate_pack_passes(self):
        rc, out, err = run_python(VALIDATE)
        self.assertEqual(rc, 0, f"validate_pack.py failed:\nSTDOUT:\n{out}\nSTDERR:\n{err}")
        self.assertIn("VALIDATION PASSED", out)


class NewProjectTests(unittest.TestCase):
    def test_creates_expected_scaffold(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            rc, out, err = run_python(NEW_PROJECT, "my-project", cwd=td)
            self.assertEqual(rc, 0, f"new_project.py failed:\nSTDOUT:\n{out}\nSTDERR:\n{err}")
            root = td / "my-project"
            self.assertTrue(root.is_dir(), f"project root missing: {root}")
            for d in ["docs", "src", "tests", "artifacts"]:
                self.assertTrue((root / d).is_dir(), f"missing dir: {d}")
            self.assertTrue((root / "README.md").is_file(), "missing README.md")
            docs = root / "docs"
            for tmpl in ["project-brief.yaml", "decision-log.md", "delivery-report.md"]:
                self.assertTrue((docs / tmpl).is_file(), f"missing template: {tmpl}")

    def test_no_templates_skips_copy(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            rc, out, err = run_python(NEW_PROJECT, "no-tmpl", "--no-templates", cwd=td)
            self.assertEqual(rc, 0, f"new_project.py failed:\nSTDOUT:\n{out}\nSTDERR:\n{err}")
            docs = td / "no-tmpl" / "docs"
            for tmpl in ["project-brief.yaml", "decision-log.md", "delivery-report.md"]:
                self.assertFalse((docs / tmpl).exists(), f"template should be skipped: {tmpl}")

    def test_rejects_unsafe_names(self):
        with tempfile.TemporaryDirectory() as td:
            td = Path(td)
            for unsafe in ["../escape", "..\\..\\escape", "/abs/path", "a/b", "a\\b"]:
                rc, out, err = run_python(NEW_PROJECT, unsafe, cwd=td)
                self.assertNotEqual(
                    rc, 0, f"unsafe name should be rejected: {unsafe!r}"
                )
            # Empty / whitespace names are rejected before any creation.
            for unsafe in ["", "   "]:
                rc, out, err = run_python(NEW_PROJECT, unsafe, cwd=td)
                self.assertNotEqual(
                    rc, 0, f"unsafe name should be rejected: {unsafe!r}"
                )


class ManifestTests(unittest.TestCase):
    def test_manifest_structure_and_agents(self):
        self.assertTrue(MANIFEST.is_file(), "skill-manifest.json missing")
        data = json.loads(MANIFEST.read_text(encoding="utf-8"))
        self.assertIn("version", data)
        self.assertTrue(str(data["version"]).strip())
        self.assertEqual(data.get("master_skill"), "developer-systems-studio")
        self.assertEqual(data.get("discoverable_skills"), 1)
        self.assertEqual(data.get("index_file"), "references/INDEX.md")
        modules = data.get("internal_modules", [])
        self.assertEqual(len(modules), 10)
        self.assertEqual(data.get("module_count"), 10)
        self.assertEqual(len(modules), data.get("module_count"))
        supported = data.get("supported_agents", [])
        self.assertEqual(set(supported), set(SUPPORTED_AGENTS))
        for agent in SUPPORTED_AGENTS:
            self.assertIn(agent, supported)


class InstallerTests(unittest.TestCase):
    def test_installers_exist(self):
        self.assertTrue(UNIX_INSTALLER.is_file(), "install-global-unix.sh missing")
        self.assertTrue(WIN_INSTALLER.is_file(), "install-global-windows.ps1 missing")

    def test_unix_installer_is_lf_only(self):
        data = UNIX_INSTALLER.read_bytes()
        self.assertNotIn(b"\r", data, "install-global-unix.sh must use LF line endings")

    def test_installers_contain_all_targets(self):
        for installer in [UNIX_INSTALLER, WIN_INSTALLER]:
            text = installer.read_text(encoding="utf-8")
            for agent in SUPPORTED_AGENTS:
                self.assertIn(
                    agent, text,
                    f"{installer.name} does not contain target {agent!r}",
                )


if __name__ == "__main__":
    unittest.main()
