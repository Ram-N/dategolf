"""Edit an existing event or span (ids never change; they're stable keys for DateLinks, milestones and saves)."""

import sources
from common import connect, ensure_schema, log


def rename(entity_id, name, description=None, facet="event", via="cli"):
    """Rename an event or span, optionally with a new description.

    A renamed event keeps its old name as a search alias, so DateGolf still finds it.
    """
    name = name.strip()
    if not name:
        print("  ✗ the new name is empty")
        return 1
    table = {"event": "events", "span": "time_spans"}[facet]
    conn = connect()
    ensure_schema(conn)
    row = conn.execute(f"SELECT name, description FROM {table} WHERE entity_id = ?", (entity_id,)).fetchone()
    if row is None:
        print(f"  ✗ no {facet} with id {entity_id}")
        conn.close()
        return 1
    old = row["name"]
    if facet == "event" and conn.execute("SELECT 1 FROM events WHERE name = ? AND entity_id <> ?",
                                         (name, entity_id)).fetchone():
        print(f"  ✗ another event is already called {name!r}")
        conn.close()
        return 1
    conn.execute(f"UPDATE {table} SET name = ?, description = coalesce(?, description) WHERE entity_id = ?",
                 (name, description, entity_id))
    if facet == "span":
        conn.execute("UPDATE entities SET updated_at = datetime('now') WHERE id = ?", (entity_id,))
    if facet == "event" and old != name:
        aliases = {r[0].casefold() for r in conn.execute("SELECT alias FROM event_aliases WHERE entity_id = ?",
                                                         (entity_id,))}
        if old.casefold() not in aliases:
            conn.execute("INSERT INTO event_aliases VALUES (?, (SELECT coalesce(max(position), -1) + 1 "
                         "FROM event_aliases WHERE entity_id = ?), ?)", (entity_id, entity_id, old))
    detail = f"{old!r} → {name!r}" + ("; new description" if description else "")
    log(conn, f"rename-{facet}", entity_id, detail, via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {detail}")
    return 0


def set_span_years(entity_id, start, end, approximate=None, display=None, via="cli"):
    """Change a span's years. approximate: True marks it 'c.', False clears that, None leaves it.
    display: the historians' dates or the dispute ("" clears it, None leaves it)."""
    if 0 in (start, end) or start > end:
        print(f"  ✗ bad years {start} to {end} (no year 0; start must not be after end)")
        return 1
    conn = connect()
    ensure_schema(conn)
    row = conn.execute("SELECT start_year, end_year, approximate, date_display FROM time_spans WHERE entity_id = ?",
                       (entity_id,)).fetchone()
    if row is None:
        print(f"  ✗ no span with id {entity_id}")
        conn.close()
        return 1
    approx = row["approximate"] if approximate is None else (1 if approximate else None)
    shown = row["date_display"] if display is None else (display.strip() or None)
    conn.execute("UPDATE time_spans SET start_year = ?, end_year = ?, approximate = ?, date_display = ? "
                 "WHERE entity_id = ?", (start, end, approx, shown, entity_id))
    conn.execute("UPDATE entities SET updated_at = datetime('now') WHERE id = ?", (entity_id,))
    c = lambda a: "c. " if a else ""
    d = lambda s: f" ({s})" if s else ""
    detail = (f"{c(row['approximate'])}{row['start_year']} to {row['end_year']}{d(row['date_display'])} → "
              f"{c(approx)}{start} to {end}{d(shown)}")
    log(conn, "set-span-years", entity_id, detail, via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {detail}")
    return 0


def set_span_kind(entity_id, kind, via="cli"):
    """Make a span a state or a period (eras live in eras.json and aren't changed here)."""
    if kind not in ("state", "period"):
        print(f"  ✗ kind must be state or period, not {kind!r}")
        return 1
    conn = connect()
    ensure_schema(conn)
    row = conn.execute("SELECT kind FROM time_spans WHERE entity_id = ?", (entity_id,)).fetchone()
    if row is None or row["kind"] == "era":
        print(f"  ✗ no state or period span with id {entity_id}")
        conn.close()
        return 1
    old = row["kind"]
    if old == kind:
        print(f"  · {entity_id} is already {kind}")
        conn.close()
        return 0
    conn.execute("UPDATE time_spans SET kind = ? WHERE entity_id = ?", (kind, entity_id))
    # A span-only entity takes its type from the span; one shared with an event stays 'event'
    conn.execute("UPDATE entities SET primary_type = CASE WHEN primary_type = ? THEN ? ELSE primary_type END, "
                 "updated_at = datetime('now') WHERE id = ?", (old, kind, entity_id))
    log(conn, "set-span-kind", entity_id, f"{old} → {kind}", via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {old} → {kind}")
    return 0


def add_milestone(entity_id, label=None, order=None, via="cli"):
    """Make an event a DateFlow milestone (a section line through every lane).

    order is its rank when tags compete for space (0 first); by default it goes last.
    """
    conn = connect()
    ensure_schema(conn)
    event = conn.execute("SELECT name, year FROM events WHERE entity_id = ?", (entity_id,)).fetchone()
    if event is None:
        print(f"  ✗ no event with id {entity_id}")
        conn.close()
        return 1
    if conn.execute("SELECT 1 FROM milestone_designations WHERE milestone_set = 'legacy_default' "
                    "AND entity_id = ?", (entity_id,)).fetchone():
        print(f"  ✗ {entity_id} is already a milestone")
        conn.close()
        return 1
    if order is None:
        order = conn.execute("SELECT coalesce(max(display_order), -1) + 1 FROM milestone_designations "
                             "WHERE milestone_set = 'legacy_default'").fetchone()[0]
    elif conn.execute("SELECT 1 FROM milestone_designations WHERE milestone_set = 'legacy_default' "
                      "AND display_order = ?", (order,)).fetchone():
        print(f"  ✗ rank {order} is taken")
        conn.close()
        return 1
    label = (label or "").strip() or None
    conn.execute("INSERT INTO milestone_designations (entity_id, display_order, short_label) VALUES (?, ?, ?)",
                 (entity_id, order, label))
    detail = f"{event['name']!r} ({event['year']}) at rank {order}" + (f", tag {label!r}" if label else "")
    log(conn, "add-milestone", entity_id, detail, via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {detail}")
    return 0


def set_milestone_label(entity_id, label, via="cli"):
    """Give a milestone a short name for its DateFlow tag ("" clears it)."""
    conn = connect()
    ensure_schema(conn)
    row = conn.execute("SELECT short_label FROM milestone_designations WHERE milestone_set = 'legacy_default' "
                       "AND entity_id = ?", (entity_id,)).fetchone()
    if row is None:
        print(f"  ✗ {entity_id} is not a milestone")
        conn.close()
        return 1
    label = label.strip() or None
    conn.execute("UPDATE milestone_designations SET short_label = ? WHERE milestone_set = 'legacy_default' "
                 "AND entity_id = ?", (label, entity_id))
    log(conn, "set-milestone-label", entity_id, f"{row[0]} → {label}", via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {label}")
    return 0


def set_region(entity_ids, region, via="cli"):
    """Set the region of events and spans (both rows when an id is both). The region must be in the regions table."""
    conn = connect()
    ensure_schema(conn)
    if conn.execute("SELECT 1 FROM regions WHERE label = ?", (region,)).fetchone() is None:
        print(f"  ✗ unknown region {region!r} (see the regions table)")
        conn.close()
        return 1
    bad = 0
    for entity_id in entity_ids:
        rows = [(t, r[0]) for t in ("events", "time_spans")
                for r in conn.execute(f"SELECT region FROM {t} WHERE entity_id = ?", (entity_id,))]
        if not rows:
            print(f"  ✗ no event or span with id {entity_id}")
            bad += 1
            continue
        old = rows[0][1]
        if all(r == region for _, r in rows):
            print(f"  · {entity_id} is already {region}")
            continue
        for table, _ in rows:
            conn.execute(f"UPDATE {table} SET region = ? WHERE entity_id = ?", (region, entity_id))
        log(conn, "set-region", entity_id, f"{old} → {region}", via=via)
        print(f"  ✓ {entity_id}: {old} → {region}")
    conn.commit()
    conn.close()
    return 1 if bad else 0


def set_event_date(entity_id, year=None, approximate=None, display=None, via="cli"):
    """Change an event's year, its 'c.' flag and/or its date_display (the true range). None leaves a field."""
    if year == 0:
        print("  ✗ there is no year 0 (-1 = 1 BCE)")
        return 1
    conn = connect()
    ensure_schema(conn)
    row = conn.execute("SELECT year, is_approximate, date_display FROM events WHERE entity_id = ?",
                       (entity_id,)).fetchone()
    if row is None:
        print(f"  ✗ no event with id {entity_id}")
        conn.close()
        return 1
    new = (row["year"] if year is None else year,
           row["is_approximate"] if approximate is None else (1 if approximate else None),
           row["date_display"] if display is None else (display.strip() or None))
    conn.execute("UPDATE events SET year = ?, is_approximate = ?, date_display = ? WHERE entity_id = ?",
                 (*new, entity_id))
    show = lambda y, a, d: f"{'c. ' if a else ''}{y}" + (f" ({d})" if d else "")
    detail = f"{show(*row)} → {show(*new)}"
    log(conn, "set-event-date", entity_id, detail, via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {detail}")
    return 0


def set_disputed(entity_id, text, via="cli"):
    """Say what historians disagree about on an event or span ("" clears it)."""
    text = (text or "").strip()
    conn = connect()
    ensure_schema(conn)
    if not conn.execute("SELECT 1 FROM events WHERE entity_id = ? UNION SELECT 1 FROM time_spans "
                        "WHERE entity_id = ? AND kind <> 'era'", (entity_id, entity_id)).fetchone():
        print(f"  ✗ no event or span with id {entity_id}")
        conn.close()
        return 1
    if text:
        conn.execute("INSERT INTO entity_disputes (entity_id, text) VALUES (?, ?) "
                     "ON CONFLICT (entity_id) DO UPDATE SET text = excluded.text", (entity_id, text))
    else:
        conn.execute("DELETE FROM entity_disputes WHERE entity_id = ?", (entity_id,))
    detail = f"disputed: {text}" if text else "not disputed"
    log(conn, "set-disputed", entity_id, detail, via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {detail}")
    return 0


def set_current(ids, remove=False, via="cli"):
    """Mark spans as Historical Currents (DateFlow's background bands), or unmark them."""
    conn = connect()
    ensure_schema(conn)
    ok = True
    for entity_id in ids:
        if not conn.execute("SELECT 1 FROM time_spans WHERE entity_id = ? AND kind <> 'era'", (entity_id,)).fetchone():
            print(f"  ✗ no span with id {entity_id}")
            ok = False
            continue
        if remove:
            conn.execute("DELETE FROM historical_currents WHERE entity_id = ?", (entity_id,))
        else:
            conn.execute("INSERT OR IGNORE INTO historical_currents VALUES (?)", (entity_id,))
        detail = "not a current" if remove else "a Historical Current"
        log(conn, "current", entity_id, detail, via=via)
        print(f"  ✓ {entity_id}: {detail}")
    conn.commit()
    conn.close()
    return 0 if ok else 1


def set_person(ids, role=None, remove=False, via="cli"):
    """Mark spans as people's lives (Date Flow Phase 13), with an optional role, or unmark them."""
    conn = connect()
    ensure_schema(conn)
    ok = True
    for entity_id in ids:
        if not conn.execute("SELECT 1 FROM time_spans WHERE entity_id = ? AND kind <> 'era'", (entity_id,)).fetchone():
            print(f"  ✗ no span with id {entity_id}")
            ok = False
            continue
        if remove:
            conn.execute("DELETE FROM people WHERE entity_id = ?", (entity_id,))
            detail = "not a person"
        else:
            conn.execute("INSERT INTO people VALUES (?, ?) ON CONFLICT (entity_id) DO UPDATE SET "
                         "role = coalesce(excluded.role, role)", (entity_id, (role or "").strip() or None))
            detail = "a person" + (f" ({role.strip()})" if role and role.strip() else "")
        log(conn, "person", entity_id, detail, via=via)
        print(f"  ✓ {entity_id}: {detail}")
    conn.commit()
    conn.close()
    return 0 if ok else 1


def remove_event(entity_id, reason, via="cli"):
    """Delete a reviewed event and everything hanging off it (links, aliases, tags, sources, milestone).

    For an event that shouldn't exist at all, e.g. a gradual process pinned to one year whose span exists.
    Refused while the event carries content someone wrote around it: DateLinks, a journey stop, a phase opening.
    """
    if not (reason or "").strip():
        print("  ✗ a reason is required")
        return 1
    conn = connect()
    ensure_schema(conn)
    event = conn.execute("SELECT name, year FROM events WHERE entity_id = ?", (entity_id,)).fetchone()
    if event is None:
        print(f"  ✗ no event with id {entity_id}")
        conn.close()
        return 1
    blockers = [name for name, sql in (
        ("its id is shared with a span (use identity drop-event)", "SELECT 1 FROM time_spans WHERE entity_id = ?"),
        ("it has DateLinks content", "SELECT 1 FROM learning_content_groups WHERE entity_id = ?"),
        ("it is a journey stop", "SELECT 1 FROM journey_stop_items WHERE entity_id = ?"),
        ("it opens a life-cycle phase", "SELECT 1 FROM entity_phases WHERE start_event_id = ?"),
    ) if conn.execute(sql, (entity_id,)).fetchone()]
    if blockers:
        print(f"  ✗ {entity_id}: can't remove the event because {' and '.join(blockers)}. Move or remove that first.")
        conn.close()
        return 1
    links = conn.execute("SELECT count(*) FROM relationships WHERE ? IN (source_entity_id, target_entity_id)",
                         (entity_id,)).fetchone()[0]
    milestone = conn.execute("SELECT 1 FROM milestone_designations WHERE entity_id = ?", (entity_id,)).fetchone()
    conn.execute("DELETE FROM entities WHERE id = ?", (entity_id,))  # cascades to its rows
    sources.drop_orphans(conn)
    detail = (f"removed event {event['name']!r} ({event['year']}), {links} link(s)"
              + (", its milestone" if milestone else "") + f": {reason.strip()}")
    log(conn, "remove-event", entity_id, detail, via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {detail}")
    return 0


def set_importance(entity_id, importance, reason, facet="event", via="cli"):
    """Change an event's or span's importance (1–10), logged with the old value and a reason."""
    if not 1 <= importance <= 10:
        print("  ✗ importance must be 1 to 10")
        return 1
    if not (reason or "").strip():
        print("  ✗ a reason is required")
        return 1
    table = {"event": "events", "span": "time_spans"}[facet]
    conn = connect()
    ensure_schema(conn)
    row = conn.execute(f"SELECT name, importance FROM {table} WHERE entity_id = ?", (entity_id,)).fetchone()
    if row is None:
        print(f"  ✗ no {facet} with id {entity_id}")
        conn.close()
        return 1
    conn.execute(f"UPDATE {table} SET importance = ? WHERE entity_id = ?", (importance, entity_id))
    conn.execute("UPDATE entities SET updated_at = datetime('now') WHERE id = ?", (entity_id,))
    detail = f"{row['name']!r}: {row['importance']} → {importance}: {reason.strip()}"
    log(conn, f"set-importance-{facet}", entity_id, detail, via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {detail}")
    return 0


def set_dateflow_only(entity_id, reason=None, remove=False, via="cli"):
    """Show an event only in DateFlow (not DatePick or DateGolf): for dates too disputed to guess fairly."""
    conn = connect()
    ensure_schema(conn)
    if not conn.execute("SELECT 1 FROM events WHERE entity_id = ?", (entity_id,)).fetchone():
        print(f"  ✗ no event with id {entity_id}")
        conn.close()
        return 1
    if remove:
        conn.execute("DELETE FROM dateflow_only_events WHERE entity_id = ?", (entity_id,))
        detail = "back in DatePick and DateGolf"
    else:
        if not (reason or "").strip():
            print("  ✗ a reason is required")
            conn.close()
            return 1
        conn.execute("INSERT OR REPLACE INTO dateflow_only_events VALUES (?, ?)", (entity_id, reason.strip()))
        detail = f"DateFlow only: {reason.strip()}"
    log(conn, "dateflow-only", entity_id, detail, via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: {detail}")
    return 0


def set_memory_aid(item_id, body, via="cli"):
    """Replace one DateLinks memory-aid item's text (learning_content_items)."""
    if not body.strip():
        print("  ✗ the text is empty")
        return 1
    conn = connect()
    row = conn.execute("SELECT g.entity_id, i.body FROM learning_content_items i "
                       "JOIN learning_content_groups g ON g.id = i.group_id WHERE i.id = ?", (item_id,)).fetchone()
    if row is None:
        print(f"  ✗ no memory-aid item #{item_id}")
        conn.close()
        return 1
    conn.execute("UPDATE learning_content_items SET body = ? WHERE id = ?", (body.strip(), item_id))
    log(conn, "set-memory-aid", row["entity_id"], f"item #{item_id}: {row['body'][:60]}… → {body.strip()[:60]}…",
        via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ item #{item_id} ({row['entity_id']}) updated")
    return 0


def rename_memory_aid_group(entity_id, old_label, new_label, via="cli"):
    """Rename one of an entity's DateLinks groups, e.g. 'Year of 588 BCE' → 'Year of 587 BCE'."""
    conn = connect()
    cur = conn.execute("UPDATE learning_content_groups SET label = ? WHERE entity_id = ? AND label = ?",
                       (new_label.strip(), entity_id, old_label))
    if not cur.rowcount:
        print(f"  ✗ {entity_id} has no group {old_label!r}")
        conn.close()
        return 1
    log(conn, "rename-memory-aid-group", entity_id, f"{old_label!r} → {new_label.strip()!r}", via=via)
    conn.commit()
    conn.close()
    print(f"  ✓ {entity_id}: group {old_label!r} → {new_label.strip()!r}")
    return 0
