"""Read a bounded, local Codex context snapshot. Python 3.10+, standard library."""
import argparse
from contextlib import closing
from datetime import datetime, timezone
import json
import os
from pathlib import Path, PureWindowsPath
import sqlite3
import sys

TAIL_BYTES = 4 * 1024 * 1024
MAX_NODES = 128
LEAD = ("continue", "prepare_handoff", "refresh_handoff", "split_new_work", "handoff")
WORKER = ("continue", "continue", "assess_rotation", "rotate_after_step", "handoff")
BOUNDARIES = (50, 70, 80, 90)
UNKNOWN = {"used": None, "limit": None, "percent": None, "action": "check_manually"}


class SafeParser(argparse.ArgumentParser):
    def error(self, message):
        print(json.dumps(dict(error="invalid_arguments", action="check_manually")))
        self.exit(2)


def local_path(value):
    """Reject network and device paths before filesystem access."""
    value = str(value)
    if os.name == "nt":
        value = value.replace("/", "\\").removeprefix("\\\\?\\")
        drive = PureWindowsPath(value).drive
        if len(drive) != 2 or not drive[0].isalpha() or drive[1] != ":":
            raise ValueError
    path = Path(value)
    if not path.is_absolute() or ".." in path.parts or value.startswith("//"):
        raise ValueError
    return path


def recommendation(used, window, lead):
    # Compare integers before rounding the displayed percentage.
    band = sum(used * 100 >= boundary * window for boundary in BOUNDARIES)
    return (LEAD if lead else WORKER)[band]


def tail_events(path):
    """Skip non-event records. Never return conversation text or raw payloads."""
    with path.open("rb") as stream:
        start = max(0, stream.seek(0, 2) - TAIL_BYTES)
        stream.seek(start)
        data = stream.read(TAIL_BYTES)
    if start:
        data = data.partition(b"\n")[2]
    if data and not data.endswith(b"\n"):
        yield "partial", None
        return
    for line in reversed(data.splitlines()):
        if b'"event_msg"' not in line and b'"compacted"' not in line:
            continue
        try:
            event = json.loads(line)
        except (ValueError, RecursionError):
            yield "invalid", None
            return
        if not isinstance(event, dict):
            continue
        if event.get("type") == "compacted":
            yield "compacted", None
            return
        payload = event.get("payload")
        if event.get("type") != "event_msg" or not isinstance(payload, dict):
            continue
        kind = payload.get("type")
        if kind == "token_count":
            info = payload.get("info")
            if info is None:  # Rate-limit notifications may carry no usage.
                continue
            if not isinstance(info, dict):
                yield "invalid", None
                return
            last = info.get("last_token_usage")
            used = last.get("total_tokens") if isinstance(last, dict) else None
            limit = info.get("model_context_window")
            if not (type(used) is int and type(limit) is int and 0 < used <= limit < 2**63):
                yield "invalid", None
                return
            yield kind, (used, limit, event.get("timestamp"))
        elif kind in ("task_started", "task_complete", "turn_aborted", "context_compacted"):
            yield kind, None


def snapshot(path, lead):
    state = "unknown"
    usage = None
    for event, data in tail_events(path):
        if event in ("invalid", "partial"):
            if usage:
                break
            return dict(UNKNOWN, state=state, reason=event)
        if event in ("task_complete", "turn_aborted"):
            if state == "unknown":
                state = "completed" if event == "task_complete" else "interrupted"
            if usage:
                break
        elif event in ("compacted", "context_compacted", "task_started"):
            if event == "task_started" and state == "unknown":
                state = "running"
            if not usage:
                reason = "no_sample" if event == "task_started" else "after_compaction"
                return dict(UNKNOWN, state=state, reason=reason)
            if state != "unknown" or event == "task_started":
                break
        elif event == "token_count" and not usage:
            usage = data
            if state != "unknown":
                break
    if usage is None:
        return dict(UNKNOWN, state=state, reason="no_sample")
    used, limit, stamp = usage
    row = dict(used=used, limit=limit, percent=round(100 * used / limit, 2),
               state=state, action=recommendation(used, limit, lead))
    if isinstance(stamp, str):
        try:
            dt = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
            if dt.tzinfo:
                row["sample_utc"] = dt.astimezone(timezone.utc).isoformat()
        except (ValueError, OverflowError):
            pass
    if state in ("unknown", "interrupted") or "sample_utc" not in row:
        row["action"] = "check_manually"
    return row


def threads(db, root, tree, agent):
    """Bound the walk to the selected thread and its verified descendants."""
    pending = [(root, "1")]
    seen = set()
    while pending:
        uid, label = pending.pop(0)
        if uid in seen:
            continue
        if len(seen) >= MAX_NODES:
            raise ValueError("tree_limit")
        seen.add(uid)
        # Match in SQLite. Do not fetch paths for unrelated workers.
        item = db.execute(
            "SELECT COALESCE(agent_path, '') = '', agent_path = ? COLLATE BINARY "
            "FROM threads WHERE id=?", (agent, uid)).fetchone()
        if not item:
            raise ValueError("missing_thread")
        if tree or agent is not None:
            children = db.execute(
                "SELECT child_thread_id FROM thread_spawn_edges WHERE parent_thread_id=? "
                "ORDER BY child_thread_id LIMIT ?", (uid, MAX_NODES + 1)).fetchall()
            pending.extend((child, f"{label}.{i}") for i, (child,) in enumerate(children, 1))
            has_children = bool(children)
        else:
            has_children = db.execute(
                "SELECT 1 FROM thread_spawn_edges WHERE parent_thread_id=? LIMIT 1",
                (uid,)).fetchone() is not None
        if agent is None or item[1]:
            yield label, uid, bool(item[0]) or has_children


def collect(home, root, tree=False, agent=None):
    home = local_path(home).resolve()
    sessions = (home / "sessions").resolve()
    file = home / "state_5.sqlite"
    if not root or not root.strip():
        raise ValueError("missing_thread_id")
    if agent is not None and not agent.strip():
        raise ValueError("agent_not_unique_or_missing")
    if not sessions.is_relative_to(home):
        raise ValueError("state_unavailable")
    if not file.is_file() or file.is_symlink():
        raise ValueError("state_unavailable")
    with closing(sqlite3.connect(file.as_uri() + "?mode=ro", uri=True, timeout=1)) as db:
        db.execute("PRAGMA query_only=ON")
        db.execute("BEGIN")
        selected = list(threads(db, root, tree, agent))
        if agent is not None and len(selected) != 1:
            raise ValueError("agent_not_unique_or_missing")
        nodes = []
        for label, uid, lead in selected:
            source = db.execute("SELECT rollout_path FROM threads WHERE id=?", (uid,)).fetchone()[0]
            nodes.append((label, source, lead))
    rows = []
    for label, source, lead in nodes:
        try:
            if not isinstance(source, str):
                raise ValueError
            raw = local_path(source)
            if not raw.is_relative_to(sessions):
                raise ValueError
            path = raw.resolve()
            if not path.is_relative_to(sessions) or path.suffix != ".jsonl" or not path.is_file():
                raise ValueError
            reading = snapshot(path, lead)
        except (OSError, ValueError, RuntimeError):
            reading = dict(UNKNOWN, state="unknown", reason="log_unavailable")
        rows.append(dict(node=label, policy="lead" if lead else "worker", **reading))
    return rows


def main():
    parser = SafeParser(description=__doc__, allow_abbrev=False, prog="context_monitor.py")
    parser.add_argument("--allow-local-logs", action="store_true",
                        help="Allow one local database and log read for the selected scope. "
                             "Logs can contain conversations. Requires explicit user permission.")
    parser.add_argument("--thread", default=os.environ.get("CODEX_THREAD_ID"),
                        help="Authorized root thread ID. Defaults to CODEX_THREAD_ID.")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--tree", action="store_true", help="Include descendants, even completed ones")
    group.add_argument("--agent", help="Select one exact agent path inside this tree")
    args = parser.parse_args()
    if not args.allow_local_logs:
        print(json.dumps(dict(error="consent_required", action="check_manually")))
        return 2
    try:
        home = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex")
        rows = collect(home, args.thread, args.tree, args.agent)
    except (OSError, sqlite3.Error, RuntimeError, ValueError) as exc:
        allowed = ("tree_limit", "missing_thread", "state_unavailable", "missing_thread_id",
                   "agent_not_unique_or_missing")
        reason = str(exc) if isinstance(exc, ValueError) and str(exc) in allowed else "unavailable"
        print(json.dumps(dict(error=reason, action="check_manually")))
        return 2
    print(json.dumps({"version": "0.3.0", "nodes": rows}, separators=(",", ":")))
    return 0 if all(r["used"] is not None for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
