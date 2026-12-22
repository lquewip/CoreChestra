"""Synthetic fixtures only. Never open the developer's own Codex home."""
import importlib.util
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "skills/corechestra/scripts/context_monitor.py"
spec = importlib.util.spec_from_file_location("monitor", SCRIPT)
monitor = importlib.util.module_from_spec(spec)
spec.loader.exec_module(monitor)


def event(kind, **fields):
    return json.dumps({"type": "event_msg", "timestamp": "2025-01-01T12:00:00Z",
                       "payload": {"type": kind, **fields}}) + "\n"


def sample(used, window=1000):
    return event("token_count", info={"last_token_usage": {"total_tokens": used},
                                      "total_token_usage": {"total_tokens": 9999999},
                                      "model_context_window": window})


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        logs = self.home / "sessions"
        logs.mkdir()
        self.lead = logs / "lead.jsonl"
        self.worker = logs / "worker.jsonl"
        self.lead.write_text(event("task_started") + sample(600))
        self.worker.write_text(event("task_started") + sample(450, 500) + event("task_complete"))
        self.db = self.home / "state_5.sqlite"
        db = sqlite3.connect(self.db)
        with db:
            db.executescript("""
                CREATE TABLE threads(id TEXT PRIMARY KEY, agent_path TEXT, rollout_path TEXT);
                CREATE TABLE thread_spawn_edges(parent_thread_id TEXT, child_thread_id TEXT);
                INSERT INTO thread_spawn_edges VALUES ('main','mid'),('mid','leaf');
            """)
            db.executemany("INSERT INTO threads VALUES (?,?,?)", [
                ("main", None, str(self.lead)),
                ("mid", "/root/manager", str(self.lead)),
                ("leaf", "/root/manager/private-label", str(self.worker)),
                ("other", "/root/unrelated", str(self.lead)),
            ])
        db.close()

    def cli(self, *args, root="main", status=0, consent=True):
        if consent:
            args = ("--allow-local-logs", *args)
        result = subprocess.run([sys.executable, "-B", str(SCRIPT), *args],
                                env=dict(os.environ, CODEX_HOME=str(self.home), CODEX_THREAD_ID=root),
                                capture_output=True, text=True, timeout=8)
        self.assertEqual(result.returncode, status, result.stderr)
        self.assertFalse(result.stderr)
        for canary in ("private-label", "synthetic-secret", "private-log", "unrelated",
                       "9999999", "sessions", self.home.name):
            self.assertNotIn(canary, result.stdout)
        return json.loads(result.stdout)

    def test_consent_precedes_all_local_access(self):
        for flags in [(), ("--tree",), ("--thread", "other"), ("--agent", "/root/manager")]:
            with self.subTest(flags=flags):
                self.assertEqual(self.cli(*flags, status=2, consent=False),
                                 {"error": "consent_required", "action": "check_manually"})
                with patch.object(sys, "argv", ["monitor", *flags]), patch.object(
                        monitor, "collect", side_effect=AssertionError("unexpected access")), patch("builtins.print"):
                    self.assertEqual(monitor.main(), 2)

    def test_consent_is_not_persistent(self):
        self.assertEqual(self.cli()["version"], "0.3.0")
        self.assertEqual(self.cli(consent=False, status=2)["error"], "consent_required")
        self.assertEqual(self.cli("--allow-local", consent=False, status=2)["error"], "invalid_arguments")

    def test_worker_context_and_nested_scope(self):
        full = self.cli("--tree")["nodes"]
        self.assertEqual([r["policy"] for r in full], ["lead", "lead", "worker"])
        self.assertEqual([r["state"] for r in full], ["running", "running", "completed"])
        self.assertEqual([r["percent"] for r in full], [60, 60, 90])
        self.assertEqual(full[-1]["action"], "handoff")
        self.assertEqual(self.cli("--agent", "/root/manager/private-label")["nodes"], [full[-1]])
        self.assertEqual(len(self.cli("--tree", root="mid")["nodes"]), 2)
        self.assertEqual(len(self.cli()["nodes"]), 1)
        self.cli("--agent", "/root/unrelated", status=2)

    def test_agent_resolves_only_the_unique_target_log_path(self):
        # SQLite will raise an integer overflow if any other log path is requested.
        db = sqlite3.connect(self.db)
        self.addCleanup(db.close)
        db.executescript("""
            ALTER TABLE threads RENAME TO source_threads;
            CREATE VIEW threads AS
              SELECT id, agent_path, CASE WHEN id='leaf' THEN rollout_path
                ELSE abs(-9223372036854775808) END AS rollout_path FROM source_threads;
        """)
        target = "/root/manager/private-label"
        self.assertEqual(self.cli("--agent", target)["nodes"][0]["percent"], 90)
        with db:
            db.execute("UPDATE source_threads SET agent_path=? WHERE id='mid'", (target,))
        self.assertEqual(self.cli("--agent", target, status=2)["error"],
                         "agent_not_unique_or_missing")

    def test_boundaries_and_rounding(self):
        for threshold, action, previous in [(50, "prepare_handoff", "continue"),
                                             (70, "refresh_handoff", "prepare_handoff"),
                                             (80, "split_new_work", "refresh_handoff"),
                                             (90, "handoff", "split_new_work")]:
            self.assertEqual(monitor.recommendation(threshold, 100, True), action)
            self.assertEqual(monitor.recommendation(threshold*1000-1, 100000, True), previous)
        for n, action in [(69, "continue"), (70, "assess_rotation"),
                          (80, "rotate_after_step"), (90, "handoff")]:
            self.assertEqual(monitor.recommendation(n, 100, False), action)

    def test_missing_or_stale_never_becomes_zero(self):
        for suffix in [event("task_complete")+event("task_started"),
                       event("context_compacted"), '{"type":"compacted"}\n',
                       event("token_count", info={}), sample(1, 0), sample(0), sample(-5),
                       sample(1001), sample(True), sample("synthetic-secret"), '{"partial":']:
            with self.subTest(suffix=suffix):
                self.lead.write_text(sample(999) + suffix)
                row = monitor.collect(self.home, "main")[0]
                self.assertIsNone(row["used"])
                self.assertEqual(row["action"], "check_manually")

    def test_fresh_sample_after_compaction(self):
        self.lead.write_text(sample(994) + event("context_compacted") + sample(310))
        self.assertEqual(self.cli()["nodes"][0]["percent"], 31)

    def test_no_secrets_or_mutation(self):
        self.lead.write_text(event("user_message", text="synthetic-secret") +
                             sample(450) + event("token_count", info=None) +
                             event("agent_message", text="private-log") + event("turn_aborted"))
        before = {p:p.read_bytes() for p in self.home.rglob("*") if p.is_file()}
        row = self.cli()["nodes"][0]
        self.assertEqual((row["used"], row["state"]), (450, "interrupted"))
        self.assertEqual(row["action"], "check_manually")
        self.assertEqual(before, {p:p.read_bytes() for p in self.home.rglob("*") if p.is_file()})

    def test_no_guessing(self):
        self.cli(root="", status=2)
        self.cli(root="unrelated", status=2)
        self.cli("--agent", "", status=2)
        self.cli("--agnt", "/root/private-label", status=2)
        self.worker.unlink()
        self.assertIsNone(self.cli("--tree", status=1)["nodes"][-1]["percent"])
        self.db.unlink()
        self.assertEqual(self.cli(status=2)["error"], "state_unavailable")
        self.assertFalse(self.db.exists())

    def test_uncertain_sample_needs_review(self):
        self.lead.write_text(sample(25))
        row = self.cli()["nodes"][0]
        self.assertEqual((row["state"], row["action"]), ("unknown", "check_manually"))
        self.lead.write_text(event("task_started") + sample(25).replace(
            "2025-01-01T12:00:00Z", "synthetic-secret"))
        self.assertEqual(self.cli()["nodes"][0]["action"], "check_manually")

    def test_worker_rotation_after_a_large_call(self):
        self.worker.write_text(event("task_started") + sample(390, 500) + sample(414, 500)
                               + event("task_complete"))
        row = self.cli("--tree", root="mid")["nodes"][1]
        self.assertEqual((row["percent"], row["action"]), (82.8, "rotate_after_step"))
        self.worker.write_text(event("task_started") + sample(414, 500)
                               + event("task_complete") + event("task_started"))
        self.assertIsNone(self.cli("--tree", root="mid", status=1)["nodes"][1]["percent"])

    def test_nonlocal_path_shapes(self):
        for value in ("../private-log", "//host/share/private-log", r"\\host\share\private-log",
                      r"\\?\UNC\host\share\private-log"):
            with self.assertRaises(ValueError):
                monitor.local_path(value)

    def test_log_outside_session_directory(self):
        outside = self.home / "private-log.jsonl"
        outside.write_text(sample(150))
        db = sqlite3.connect(self.db)
        with db:
            db.execute("UPDATE threads SET rollout_path=? WHERE id='main'", (str(outside),))
        db.close()
        self.assertEqual(self.cli(status=1)["nodes"][0]["reason"], "log_unavailable")


if __name__ == "__main__":
    unittest.main()
