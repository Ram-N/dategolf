"""The dashboard's only writes: thin wrappers around the data tools, so their rules always apply."""

import contextlib
import io
import json
import sqlite3
import subprocess
import sys
from datetime import datetime

from lib.db import ROOT

sys.path.insert(0, str(ROOT / "tools"))
import common  # noqa: E402  (tools/ is not a package)
import countries  # noqa: E402
import drafts  # noqa: E402
import exporter  # noqa: E402
import identity  # noqa: E402
import links  # noqa: E402
import memory_aids  # noqa: E402
import manage  # noqa: E402
import missing  # noqa: E402
import journeys  # noqa: E402
import phases  # noqa: E402
import significance  # noqa: E402
import sources  # noqa: E402
import states  # noqa: E402
import validate  # noqa: E402

LOCKED_HINT = ("The database is locked, probably by DB Browser holding unwritten changes. "
               "Click Write Changes (or Revert Changes) there, then try again.")


def _run(fn, *args):
    """Run a tool function, capturing what it prints. Returns (ok, output)."""
    buf = io.StringIO()
    try:
        with contextlib.redirect_stdout(buf):
            result = fn(*args)
        return (result in (None, 0)), buf.getvalue()
    except sqlite3.OperationalError as exc:
        return False, LOCKED_HINT if "locked" in str(exc) else f"{exc}\n{buf.getvalue()}"
    except SystemExit as exc:
        return False, f"{exc}\n{buf.getvalue()}"


def update_schema():
    """Bring the db's tables and views up to the code's schema.sql (additive; views are rebuilt)."""
    def apply():
        conn = common.connect()
        common.ensure_schema(conn)
        conn.commit()
        conn.close()
    return _run(apply)


def run_validate():
    return _run(validate.run)


def run_export():
    return _run(exporter.run)


def run_backup():
    return _run(manage.backup, None)


# ── Review decisions (v2): each calls the same tool function as the CLI ──────

def approve_drafts(ids):
    return _run(drafts.approve, ids, "dashboard")


def reject_drafts(ids, reason):
    return _run(drafts.reject, ids, reason, "dashboard")


def approve_country_tags(ids, high=False):
    return _run(countries.approve, ids, high, "dashboard")


def set_country_tags(entity_id, spec, note=None):
    return _run(countries.set_tags, entity_id, spec, note, "dashboard")


def decide_identity(ids, decision):
    return _run(identity.decide, ids, decision, "dashboard")


def approve_links(ids):
    return _run(links.approve, ids, "dashboard")


def reject_links(ids, reason):
    return _run(links.reject, ids, reason, "dashboard")


def set_missing_status(ids, status, note=None):
    return _run(missing.set_status, ids, status, note, "dashboard")


def approve_sources(ids, title_matches=False):
    return _run(sources.approve, ids, "dashboard", title_matches)


def reject_sources(ids, reason):
    return _run(sources.reject, ids, reason, "dashboard")


def change_source(entity_id, url, title, book, replace):
    return _run(sources.change, entity_id, url, title, book, replace, "dashboard")


def approve_significance(ids):
    return _run(significance.approve, ids, "dashboard")


def reject_significance(ids, reason):
    return _run(significance.reject, ids, reason, "dashboard")


def approve_phases(ids):
    return _run(phases.approve, ids, "dashboard")


def reject_phases(ids, reason):
    return _run(phases.reject, ids, reason, "dashboard")


def approve_journeys(ids):
    return _run(journeys.approve, ids, "dashboard")


def reject_journeys(ids, reason):
    return _run(journeys.reject, ids, reason, "dashboard")


def approve_states(keys):
    return _run(states.approve, keys, "dashboard")


def reject_states(keys, reason):
    return _run(states.reject, keys, reason, "dashboard")


def approve_memory_aids(ids):
    return _run(memory_aids.approve, ids, "dashboard")


def reject_memory_aids(ids, reason):
    return _run(memory_aids.reject, ids, reason, "dashboard")


def set_significance(entity_id, text, note=None):
    return _run(significance.set_text, entity_id, text, "ram", note, "dashboard")


# ── Status checks (read-only) ─────────────────────────────────────────────────

def export_needed() -> list[str]:
    """App files whose committed JSON differs from a fresh export (same check as compare-export)."""
    conn = common.connect()
    try:
        rendered = exporter.render_all(conn)
    finally:
        conn.close()
    return [common.APP_FILES[name] for name, text in rendered.items()
            if (ROOT / common.APP_FILES[name]).read_text(encoding="utf-8") != text]


def last_backup():
    """(file name, datetime) of the newest backup, or None."""
    files = sorted((ROOT / "data" / "backup").glob("dategolf_*.db"))
    if not files:
        return None
    return files[-1].name, datetime.fromtimestamp(files[-1].stat().st_mtime)


def validation_report():
    """The latest data/reports/validate.json and when it was written, or (None, None)."""
    path = common.REPORTS / "validate.json"
    if not path.exists():
        return None, None
    return json.loads(path.read_text(encoding="utf-8")), datetime.fromtimestamp(path.stat().st_mtime)


def uncommitted_changes() -> list[str]:
    out = subprocess.run(["git", "status", "--porcelain", "data", "src/data", "public/data"],
                         cwd=ROOT, capture_output=True, text=True)
    return [line for line in out.stdout.splitlines() if line.strip()]
