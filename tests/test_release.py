"""Exercise the README commands in a temporary project using only synthetic data."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "tools" / "build_release.py"
ARCHIVE = "CoreChestra-v0.3.0.zip"


class ReleaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "sample project"
        self.project.mkdir()
        self.archive = self.project / ARCHIVE
        self.run_python(BUILD, "--out", self.project)

    def run_python(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, "-B", *args], cwd=self.project, capture_output=True,
            env=dict(os.environ, CODEX_HOME=str(self.project / "empty"), CODEX_THREAD_ID="synthetic"),
            text=True, timeout=15)
        self.assertEqual(result.returncode, status, result.stderr)
        return result.stdout

    def test_repeatable_package_and_digest(self):
        first = self.archive.read_bytes()
        digest = hashlib.sha256(first).hexdigest()
        self.assertEqual(self.archive.with_suffix(".zip.sha256").read_text().strip(),
                         f"{digest}  {ARCHIVE}")
        self.run_python(BUILD, "--out", self.project)
        self.assertEqual(first, self.archive.read_bytes())
        with zipfile.ZipFile(self.archive) as bundle:
            self.assertIsNone(bundle.testzip())
            self.assertCountEqual(bundle.namelist(), ["corechestra/" + name for name in (
                "SKILL.md", "LICENSE", "agents/openai.yaml", "assets/HANDOFF.template.md",
                "references/continuity.md", "references/delegation.md", "references/monitoring.md",
                "references/verification.md", "scripts/context_monitor.py")])

    def test_install_update_and_remove(self):
        base = self.project / ".agents/skills"
        install = base / "corechestra"
        sentinel = base / "other/SKILL.md"
        sentinel.parent.mkdir(parents=True)
        sentinel.write_text("untouched")
        command = ("-m", "zipfile", "-e", ARCHIVE, ".agents/skills")
        self.run_python(*command)
        self.assertIn("name: corechestra", (install / "SKILL.md").read_text(encoding="utf-8"))
        monitor = install / "scripts/context_monitor.py"
        self.assertEqual(json.loads(self.run_python(monitor, status=2))["error"], "consent_required")
        self.assertEqual(json.loads(self.run_python(monitor, "--allow-local-logs", status=2))["error"],
                         "state_unavailable")
        (install / "custom.md").write_text("preserve")
        backup = self.project.parent / "previous"
        install.rename(backup)
        self.run_python(*command)
        self.assertFalse((install / "custom.md").exists())
        self.assertEqual((backup / "custom.md").read_text(), "preserve")
        install.rename(self.project.parent / "removed")
        self.assertFalse(install.exists())
        self.assertEqual(sentinel.read_text(), "untouched")


if __name__ == "__main__":
    unittest.main()
