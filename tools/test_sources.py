"""Tests for tools/sources.py, run against a temporary copy of the db (never the real one).

Offline: Wikipedia is replaced by a fake. Run: npm run data:test
"""

import contextlib
import io
import json
import os
import shutil
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
TMP = Path(tempfile.mkdtemp(prefix="dategolf-sources-"))
TEST_DB = TMP / "dategolf.db"
shutil.copy(HERE.parent / "data" / "dategolf.db", TEST_DB)
os.environ["DATEGOLF_DB"] = str(TEST_DB)  # must be set before the tools are imported
sys.path.insert(0, str(HERE))

import common  # noqa: E402
import drafts  # noqa: E402
import missing  # noqa: E402
import sources  # noqa: E402
import validate  # noqa: E402

FAKE_WIKI = {"Battle of Hastings": {"title": "Battle of Hastings", "fragment": None},
             "Fall of Rome": {"title": "Fall of the Western Roman Empire", "fragment": None},
             "Mercury": {"problem": "disambiguation page (Mercury)"}}


def fake_resolve(titles):
    return {t: FAKE_WIKI.get(t, {"problem": "no such article"}) for t in titles}


sources.resolve = fake_resolve


def quiet(fn, *args, **kwargs):
    with contextlib.redirect_stdout(io.StringIO()):
        return fn(*args, **kwargs)


def db():
    return sqlite3.connect(TEST_DB)


def entity_sources(entity_id):
    return db().execute("SELECT o.title, o.url, x.status, x.origin FROM entity_sources x "
                        "JOIN sources o ON o.id = x.source_id WHERE x.entity_id = ? ORDER BY o.url",
                        (entity_id,)).fetchall()


def some_event():
    """Two published events with no source yet (unsourcing the first two in this copy if needed:
    the real db sources nearly everything)."""
    conn = db()
    conn.execute("DELETE FROM entity_sources WHERE entity_id IN (SELECT e.entity_id FROM events e "
                 "JOIN entities n ON n.id = e.entity_id WHERE n.editorial_status <> 'proposed' "
                 "ORDER BY e.entity_id LIMIT 2)")
    conn.commit()
    return conn.execute("SELECT e.entity_id FROM events e JOIN entities n ON n.id = e.entity_id "
                        "WHERE n.editorial_status <> 'proposed' AND e.entity_id NOT IN "
                        "(SELECT entity_id FROM entity_sources) ORDER BY e.entity_id LIMIT 2").fetchall()


def batch(*rows, name="batch"):
    path = TMP / f"{name}.json"
    path.write_text(json.dumps({"sources": [
        {"id": i, "title": t, "url": sources.wiki_url(t), "origin": "ai_drafted", "confidence": "high"}
        for i, t in rows]}))
    return path


class TestHelpers(unittest.TestCase):
    def test_safety(self):
        self.assertEqual(common.DB_PATH, TEST_DB)

    def test_urls_round_trip(self):
        url = sources.wiki_url("Treaty of Versailles", "Reparations")
        self.assertEqual(url, "https://en.wikipedia.org/wiki/Treaty_of_Versailles#Reparations")
        self.assertEqual(sources.title_from_url(url), "Treaty of Versailles")
        self.assertEqual(sources.title_from_url("https://en.wikipedia.org/wiki/Ch%C3%A2teau_Gaillard"),
                         "Château Gaillard")


class TestCsvImport(unittest.TestCase):
    def test_import_is_reviewed_and_idempotent(self):
        conn = db()
        self.assertEqual(quiet(sources.import_csv), 0)
        n = conn.execute("SELECT count(*) FROM entity_sources WHERE origin = 'csv'").fetchone()[0]
        self.assertGreaterEqual(n, 50)
        self.assertEqual(conn.execute("SELECT count(*) FROM entity_sources WHERE origin = 'csv' "
                                      "AND status <> 'reviewed'").fetchone()[0], 0)
        quiet(sources.import_csv)
        self.assertEqual(conn.execute("SELECT count(*) FROM entity_sources WHERE origin = 'csv'").fetchone()[0], n)


class TestSuggest(unittest.TestCase):
    def test_names_and_picks(self):
        (a,), (b,) = some_event()
        picks = TMP / "picks.json"
        picks.write_text(json.dumps({"picks": {a: "Fall of Rome", b: {"title": "Mercury"}}}))
        out = TMP / "suggestions.json"
        self.assertEqual(quiet(sources.suggest, picks, out), 0)
        result = json.loads(out.read_text())
        found = {s["id"]: s for s in result["sources"]}
        self.assertEqual(found[a]["title"], "Fall of the Western Roman Empire")  # followed the redirect
        self.assertEqual((found[a]["origin"], found[a]["confidence"]), ("ai_drafted", "medium"))
        bad = {u["id"]: u for u in result["unresolved"]}
        self.assertIn("disambiguation", bad[b]["problem"])
        self.assertTrue(all(u["problem"] for u in result["unresolved"]))

    def test_pick_with_section(self):
        (a,), (b,) = some_event()
        picks = TMP / "section.json"
        picks.write_text(json.dumps({"picks": {a: "Battle of Hastings#Aftermath", b: "Fall of Rome#Late empire"}}))
        out = TMP / "section_out.json"
        quiet(sources.suggest, picks, out)
        found = {s["id"]: s for s in json.loads(out.read_text())["sources"]}
        self.assertEqual(found[a]["url"], "https://en.wikipedia.org/wiki/Battle_of_Hastings#Aftermath")
        self.assertEqual((found[a]["title"], found[a]["confidence"]), ("Battle of Hastings", "high"))
        self.assertEqual(found[b]["url"], "https://en.wikipedia.org/wiki/Fall_of_the_Western_Roman_Empire#Late_empire")

    def test_null_pick_skips(self):
        (a,), _ = some_event()
        picks = TMP / "skip.json"
        picks.write_text(json.dumps({"picks": {a: None}}))
        out = TMP / "skip_out.json"
        quiet(sources.suggest, picks, out)
        result = json.loads(out.read_text())
        self.assertNotIn(a, {s["id"] for s in result["sources"] + result["unresolved"]})


class TestLoadAndReview(unittest.TestCase):
    def test_load_approve_reject(self):
        (a,), (b,) = some_event()
        self.assertEqual(quiet(sources.load, batch((a, "Battle of Hastings"), (b, "Fall of Rome"))), 0)
        self.assertEqual(entity_sources(a)[0][2:], ("proposed", "ai_drafted"))
        self.assertEqual(quiet(sources.approve, [a], "test"), 0)
        self.assertEqual(entity_sources(a)[0][2], "reviewed")
        self.assertEqual(quiet(sources.reject, [b], "wrong article", "test"), 0)
        self.assertEqual(entity_sources(b), [])
        self.assertIsNone(db().execute("SELECT 1 FROM sources WHERE title = 'Fall of Rome'").fetchone())  # orphan gone
        self.assertEqual(quiet(sources.reject, [a], "too late", "test"), 1)  # reviewed sources stay
        self.assertEqual(quiet(sources.reject, [a], " ", "test"), 1)

    def test_load_is_all_or_nothing(self):
        (a,), _ = some_event()
        path = batch((a, "Battle of Hastings"), ("no-such-id", "Battle of Hastings"), name="bad")
        self.assertEqual(quiet(sources.load, path), 1)
        self.assertEqual(entity_sources(a), [])

    def test_title_matches_bulk_approve(self):
        (a,), _ = some_event()
        conn = db()
        sources.attach(conn, a, "Battle of Hastings", sources.wiki_url("Battle of Hastings"), "proposed",
                       "title_match", "high")
        conn.commit()
        self.assertEqual(quiet(sources.approve, [], "test", True), 0)
        self.assertEqual(entity_sources(a)[0][2], "reviewed")


class TestDraftSources(unittest.TestCase):
    def draft(self, entity_id):
        path = TMP / f"{entity_id}.json"
        path.write_text(json.dumps({"origin": "test", "events": [{
            "id": entity_id, "name": f"Test {entity_id}", "year": 1234, "categories": ["Politics"],
            "region": "Europe", "aliases": ["test alias"], "description": "A test event.",
            "difficulty": "hard", "importance": 1, "source": "https://en.wikipedia.org/wiki/Test_" + entity_id}]}))
        quiet(drafts.load, path)

    def test_source_follows_its_draft(self):
        self.draft("source-test-a")
        self.assertEqual(entity_sources("source-test-a")[0][0], "Test source-test-a")
        self.assertEqual(entity_sources("source-test-a")[0][2], "proposed")
        quiet(drafts.approve, ["source-test-a"], "test")
        self.assertEqual(entity_sources("source-test-a")[0][2], "reviewed")
        self.draft("source-test-b")
        quiet(drafts.reject, ["source-test-b"], "test", "test")
        self.assertIsNone(db().execute("SELECT 1 FROM sources WHERE url LIKE '%source-test-b'").fetchone())


class TestChangeSource(unittest.TestCase):
    draft = TestDraftSources.draft
    HASTINGS = "https://en.wikipedia.org/wiki/Battle_of_Hastings"

    def test_draft_keeps_everything_but_its_source(self):
        self.draft("change-a")
        event = db().execute("SELECT * FROM events WHERE entity_id = 'change-a'").fetchone()
        self.assertEqual(quiet(sources.change, "change-a", self.HASTINGS.replace("en.", "en.m.") + "#Aftermath"), 0)
        self.assertEqual(entity_sources("change-a"), [
            ("Battle of Hastings", self.HASTINGS + "#Aftermath", "proposed", "hand_picked")])
        self.assertEqual(db().execute("SELECT * FROM events WHERE entity_id = 'change-a'").fetchone(), event)
        self.assertIsNone(db().execute("SELECT 1 FROM sources WHERE url LIKE '%change-a'").fetchone())  # orphan gone
        quiet(drafts.approve, ["change-a"], "test")
        self.assertEqual(entity_sources("change-a")[0][2], "reviewed")

    def test_bad_links_change_nothing(self):
        self.draft("change-b")
        before = entity_sources("change-b")
        for url in ("", "not a link", "https://en.wikipedia.org/wiki/Mercury", "https://en.wikipedia.org/wiki/Nope",
                    "https://example.com/no-title", before[0][1]):
            self.assertEqual(quiet(sources.change, "change-b", url), 1, url)
        self.assertEqual(quiet(sources.change, "no-such-id", self.HASTINGS), 1)
        self.assertEqual(entity_sources("change-b"), before)

    def test_several_sources_need_a_choice(self):
        self.draft("change-c")
        conn = db()
        sources.attach(conn, "change-c", "A Book", None, "proposed", "ai_drafted", kind="book")
        conn.commit()
        self.assertEqual(quiet(sources.change, "change-c", self.HASTINGS), 1)
        book = conn.execute("SELECT id FROM sources WHERE title = 'A Book'").fetchone()[0]
        self.assertEqual(quiet(sources.change, "change-c", "https://example.com/b", "B, ch. 2", True, book), 0)
        self.assertEqual({r[0] for r in entity_sources("change-c")}, {"Test change-c", "B, ch. 2"})

    def test_published_item_counts_as_reviewed(self):
        (a,), _ = some_event()
        self.assertEqual(quiet(sources.change, a, "https://en.wikipedia.org/wiki/Fall_of_Rome"), 0)
        self.assertEqual(entity_sources(a)[0][::2], ("Fall of the Western Roman Empire", "reviewed"))


class TestMissingUrls(unittest.TestCase):
    def test_links_are_checked_and_all_or_nothing(self):
        items = TMP / "missing_items.json"
        items.write_text(json.dumps({"items": [
            {"kind": "event", "name": "Test Gap Hastings", "year": 1066, "why": "test"},
            {"kind": "event", "name": "Test Gap Rome", "year": 476, "why": "test",
             "url": "https://en.wikipedia.org/wiki/Rome"}]}))
        self.assertEqual(quiet(missing.load, items), 0)
        url = lambda name: db().execute("SELECT url FROM missing_entities WHERE name = ?", (name,)).fetchone()[0]
        self.assertEqual(url("Test Gap Rome"), "https://en.wikipedia.org/wiki/Rome")  # given at load

        bad = TMP / "missing_bad.json"
        bad.write_text(json.dumps({"titles": {"Test Gap Hastings": "Battle of Hastings", "Test Gap Rome": "Mercury"}}))
        self.assertEqual(quiet(missing.set_urls, bad), 1)  # a disambiguation page: nothing changes
        self.assertIsNone(url("Test Gap Hastings"))

        good = TMP / "missing_good.json"
        good.write_text(json.dumps({"titles": {"Test Gap Hastings": "Battle of Hastings#Aftermath",
                                               "Test Gap Rome": "Fall of Rome"}}))
        self.assertEqual(quiet(missing.set_urls, good), 0)
        self.assertEqual(url("Test Gap Hastings"), "https://en.wikipedia.org/wiki/Battle_of_Hastings#Aftermath")
        self.assertEqual(url("Test Gap Rome"), "https://en.wikipedia.org/wiki/Fall_of_the_Western_Roman_Empire")

    def test_load_rejects_a_non_wikipedia_url(self):
        items = TMP / "missing_url.json"
        items.write_text(json.dumps({"items": [{"kind": "event", "name": "Test Gap Elsewhere", "why": "test",
                                                "url": "https://example.com/x"}]}))
        self.assertEqual(quiet(missing.load, items), 1)


class TestValidate(unittest.TestCase):
    def test_still_no_errors(self):
        quiet(sources.import_csv)
        quiet(validate.run)
        report = json.loads((common.REPORTS / "validate.json").read_text())
        errors = [c["check"] for c in report["checks"] if c.get("severity") == "error" and c["rows"]]
        self.assertEqual(errors, [])


if __name__ == "__main__":
    unittest.main(verbosity=1)
