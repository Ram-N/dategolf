# Validation report

| Severity | Check | Result |
|---|---|---:|
| error | SQLite integrity_check | pass |
| error | Foreign key violations | pass |
| error | Year 0 in an event | pass |
| error | Year 0 in a time span | pass |
| error | Time span starts after it ends | pass |
| error | Entity with no event or time-span facet | pass |
| error | Region label not in the regions table (add it there, with its lane) | pass |
| error | Event with no categories | pass |
| error | Period/empire with no categories | pass |
| error | Category row for a facet the entity doesn't have | pass |
| error | Milestone that is not an event | pass |
| error | DateLinks content for an entity that is not an event | pass |
| error | DateLinks group with no items | pass |
| error | Daily challenge date without exactly 5 years | pass |
| error | Empty event name or description | pass |
| error | Milestone or DateLinks content on a proposed (unexported) entity | pass |
| error | Significance on an era (eras have no card to show it) | pass |
| error | Significance with an unknown status or empty text | pass |
| warning | Event name contains a 4-digit year (gives the answer away) | pass |
| error | Link with an unknown status (use proposed or reviewed) | pass |
| error | Link stored as 'followed' (should be stored as the inverse 'preceded') | pass |
| error | Contradictory links (A→B and B→A of the same one-way type) | pass |
| error | Symmetric link not stored in id order | pass |
| warning | DateLinks 'Year of' label doesn't match the event's year (rename-memory-aid-group) | pass |
| warning | Link touches a proposed (unpublished) entity | 6 |
| warning | Time spans with the same normalised name | pass |
| warning | Event names that differ only in case or spacing | pass |
| warning | Event with no aliases (search falls back to name only) | pass |
| warning | Imported entity with no import record (provenance lost) | pass |
| review | Event + time span share one ID (identity decision needed) | pass |
| review | Legacy CSV rows with no accepted match and no triage outcome | pass |
| review | Proposed events awaiting approval (not exported; manage.py approve <id>) | 5 |
| review | CSV rows triaged as duplicate / not recommended (incl. date conflicts) | 39 |
| info | DateFlow-only events (excluded from DatePick and DateGolf) | 7 |
| warning | Approximate event with no range (set-event-date --display): students see "c." with nothing to explain it | pass |
| warning | Event with a range but not marked approximate (the range is then not exported) | pass |
| warning | Span with a date note but not marked approximate (the note is then not exported) | pass |
| warning | Published event or span with no country tag | pass |
| info | Entities with an actor but no location (e.g. events on the Moon or Mars) | 3 |
| review | Links awaiting review (dashboard Review → Links, or approve-links / reject-links) | 6 |
| warning | A span is part_of a person's life (a reign is its own span; only events go inside a life) | pass |
| review | Life-cycle phases awaiting approval (not exported; dashboard Review → Life cycles) | pass |
| warning | Life-cycle phases no longer cover their span (its years changed): fix with remove-phases + load-phases | pass |
| review | Journeys awaiting approval (not exported; dashboard Review → Journeys) | 1 |
| warning | Approved journey not exported: a stop shows an unpublished item (approve it) or none at all | pass |
| review | Event → state ties awaiting approval (not exported; dashboard Review → States) | pass |
| warning | Approved event → state tie not exported: its state is still proposed (approve the span) | pass |
| review | Memory aids awaiting approval (not exported; dashboard Review → Memory aids) | pass |
| review | Missing events and spans to decide (dashboard Review → Missing) | 24 |
| review | Shared ids flagged for a split (Step 3a; do the split with Claude) | pass |
| review | Country tags awaiting review (manage.py approve-countries) | 10 |
| info | Region labels in use, with their DateFlow lane | 13 |
| warning | Description mentions a year near the answer (DatePick shows it before the guess) | pass |
| warning | Alias mentions a year near the answer (DateGolf search would reveal it) | pass |
| warning | No tagged country fits the event's region lane (fix the tags, add an actor, or accept it) | pass |
| info | Accepted region exceptions (region deliberately differs from location) | 3 |
| warning | 'preceded' link between spans that overlap by over 25 years (a succession the bars contradict) | pass |
| warning | 'preceded' link that skips a step (A→C while A→B→…→C exists): remove it | pass |
| warning | Link runs backwards in time (cause or sequence after its target) | pass |
| warning | part_of link outside the target's years | pass |
| warning | began / ended link not at the start / end of its target | pass |
| info | Counts changed since the legacy import | 5 |

## Counts

- events: 526
- time_spans: 206
- eras: 5
- datelinks_keys: 28
- datelinks_groups: 91
- datelinks_items: 218
- milestones: 16
- daily_challenge_dates: 366
- csv_rows: 310
- significance_reviewed: 305
- significance_proposed: 10

## [warning] Link touches a proposed (unpublished) entity

- `552` — abolition-slavery-britain preceded britain-abolishes-colonial-slavery
- `551` — indian-ocean-slave-trade contributed_to zanj-rebellion
- `554` — league-of-nations-founded enabled slavery-convention
- `553` — russia-emancipates-serfs part_of russian-empire
- `549` — spartacus-revolt part_of roman-republic
- `550` — zanj-rebellion part_of abbasid-caliphate

## [review] Proposed events awaiting approval (not exported; manage.py approve <id>)

- `britain-abolishes-colonial-slavery` — 1833 · Britain Abolishes Slavery in Its Colonies — Passed 28 August 1833; in force 1 August 1834. It excluded the East India Company's territories, Ceylon and Saint Helena. Apprenticeship ended in 1838.
- `russia-emancipates-serfs` — 1861 · Russia Emancipates the Serfs — Manifesto of 3 March 1861 (19 February Old Style). State peasants were freed separately in 1866.
- `brazil-abolishes-slavery` — 1888 · Brazil Abolishes Slavery — Signed 13 May 1888. Brazil received about 4.9 million of the 10.7 million Africans landed in the Americas (SlaveVoyages). No good link target exists in the db (no Empire of Brazil span).
- `slavery-convention` — 1926 · League of Nations Adopts the Slavery Convention — Signed 25 September 1926; in force 1927. The 1956 Supplementary Convention covers debt bondage, serfdom, servile marriage and child exploitation.
- `mauritania-abolishes-slavery` — 1981 · Mauritania Abolishes Slavery — Slavery was criminalised in 2007, and the law strengthened in 2015. The ILO, Walk Free and IOM Global Estimates (2022) put modern slavery at 50 million in 2021.

## [review] CSV rows triaged as duplicate / not recommended (incl. date conflicts)

- `csv 3` — duplicate_of_existing → egyptian-pyramids-built — DATE CONFLICT: CSV says c. 3000 BC, the app says 2560 BCE (the span construction-great-pyramid is -2580..-2560).
- `csv 15` — duplicate_of_existing → birth-of-buddha — DATE CONFLICT: CSV says c. 576 BC, the app says 563 BCE. Row 20 gives a third date.
- `csv 20` — duplicate_of_existing → birth-of-buddha — DATE CONFLICT: CSV says 486 BC, row 15 says c. 576 BC, the app says 563 BCE. Scholarly estimates range from c. 563 to c. 480 BCE.
- `csv 5` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 22` — not_recommended → platos-academy-founded — 'The period of Aristotle and Plato' is an era, not a datable event. Could become a time span.
- `csv 23` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 25` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 36` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 47` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 80` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 93` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 96` — not_recommended → gunpowder-invented — 'Roger Bacon invents gunpowder' conflicts with gunpowder-invented (c. 850, China). Bacon described a recipe c. 1267 but did not invent it.
- `csv 100` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 101` — duplicate_of_existing → vijayanagara-empire-founded — Spelling variant (Vijayanagar). Missed by the matcher; worth adding 'Vijayanagar' as an alias.
- `csv 140` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 141` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 142` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 147` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 150` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 164` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 165` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 171` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 174` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 175` — not_recommended — Draft discarded at review: obscure, and the 'first internal combustion engine' framing is disputed (Lenoir 1860 / Otto 1876 are better milestones).
- `csv 209` — duplicate_of_existing → construction-eiffel-tower — Covered by the time span construction-eiffel-tower (1887..1889).
- `csv 247` — not_recommended — 'Military Aid Pact between China and Pakistan, 1954' looks wrong: the 1954 pact was between the US and Pakistan. Check before using.
- `csv 251` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 265` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 268` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 273` — not_recommended — Draft discarded at review: too minor for a world-history game.
- `csv 275` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 278` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 285` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 286` — not_recommended — Security Council presidency rotates monthly; too minor for the game.
- `csv 288` — not_recommended — Draft discarded at review: minor episode; Gaddafi's story is better told through other events.
- `csv 289` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 296` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 298` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).
- `csv 304` — not_recommended — Reviewed 2026-11-06: no matching event and not added for now (minor, vague, or covered by another event's description). Could be added later at low importance (1-2).

## [info] DateFlow-only events (excluded from DatePick and DateGolf)

- `birth-of-buddha` — -563 · Birth of Siddhartha Gautama — Birth date too disputed for a fair guess (CSV alone gives -576 and -486); user decision 2026-11-06.
- `battle-of-mahabharata` — -1000 · Battle of Kurukshetra — Dates differ by over 2,000 years (tradition 3102 BCE, scholars c. 1000 BCE); historicity debated. Precision batch 2026-11-09.
- `ironworking-spreads` — -670 · Ironworking Spreads Across the Old World — A process over seven centuries; no single year to guess. Precision batch 2026-11-09.
- `rigveda-composed` — -1400 · Rigveda Composed — Composed over centuries (c. 1500–1200 BCE); no single year to guess
- `lapita-voyagers-settle-remote-oceania` — -1000 · Lapita Voyagers Settle Remote Oceania — A process over two or three centuries (c. 1100–800 BCE)
- `stonehenge-sarsen-circle-raised` — -2500 · Stonehenge's Sarsen Circle Raised — Sarsen phase c. 2600–2400 BCE; no single year
- `polynesians-reach-rapa-nui` — 1200 · Polynesians Reach Rapa Nui — Radiocarbon range c. 1150–1250; no single year

## [info] Entities with an actor but no location (e.g. events on the Moon or Mars)

- `apollo-soyuz-test-project` — actors only
- `moon-landing` — actors only
- `viking-1-mars` — actors only

## [review] Links awaiting review (dashboard Review → Links, or approve-links / reject-links)

- `549` — spartacus-revolt part_of roman-republic — The revolt was fought in Italy against the armies of the late Republic.
- `550` — zanj-rebellion part_of abbasid-caliphate — The revolt held southern Iraq against the Abbasid caliphs for fourteen years.
- `551` — indian-ocean-slave-trade contributed_to zanj-rebellion — Many rebels were enslaved East Africans shipped to Iraq to clear the salt flats near Basra.
- `552` — abolition-slavery-britain preceded britain-abolishes-colonial-slavery — Britain banned the slave trade first, and slavery itself in its colonies twenty-six years later.
- `553` — russia-emancipates-serfs part_of russian-empire — The emancipation was Alexander II's reform within the Russian Empire.
- `554` — league-of-nations-founded enabled slavery-convention — The League's Temporary Slavery Commission prepared the treaty its members signed.

## [review] Journeys awaiting approval (not exported; dashboard Review → Journeys)

- `history-of-slavery` — The History of Slavery

## [review] Missing events and spans to decide (dashboard Review → Missing)

- `174` — event · Thera Eruption (-1600) · wanted
- `149` — event · Egyptian–Hittite Peace Treaty (-1259) · wanted
- `148` — event · Fall of Nineveh (-612) · wanted
- `154` — span · Hellenistic Kingdoms (-323) · wanted
- `175` — span · Plague of Justinian (541) · wanted
- `185` — span · Early Muslim Conquests (622) · wanted
- `186` — span · Reconquista (718) · wanted
- `187` — span · Albigensian Crusade (1209) · wanted
- `188` — span · Hussite Wars (1419) · wanted
- `176` — event · Shaanxi Earthquake (1556) · wanted
- `189` — span · French Wars of Religion (1562) · wanted
- `191` — span · Eighty Years' War (1568) · wanted
- `190` — event · St Bartholomew's Day Massacre (1572) · wanted
- `155` — event · Jamestown Founded (1607) · wanted
- `177` — event · Lisbon Earthquake (1755) · wanted
- `178` — span · Laki Eruption (1783) · wanted
- `179` — event · Mount Tambora Erupts (1815) · wanted
- `180` — event · The Year Without a Summer (1816) · wanted
- `181` — span · Great Irish Famine (1845) · wanted
- `192` — span · Taiping Rebellion (1850) · wanted
- `182` — event · China Floods (1931) · wanted
- `193` — span · The Troubles (1968) · wanted
- `183` — event · Bhola Cyclone (1970) · wanted
- `184` — event · Tōhoku Earthquake and Tsunami (2011) · wanted

## [review] Country tags awaiting review (manage.py approve-countries)

- `brazil-abolishes-slavery` — high
- `britain-abolishes-colonial-slavery` — high
- `indian-ocean-slave-trade` — high
- `mauritania-abolishes-slavery` — high
- `russia-emancipates-serfs` — high
- `slavery-convention` — high
- `slavery-greece-rome` — high
- `spartacus-revolt` — high
- `trans-saharan-slave-trade` — high
- `zanj-rebellion` — high

## [info] Region labels in use, with their DateFlow lane

- `Europe` — europe · 209 records
- `South Asia` — south-asia · 156 records
- `East Asia` — east-asia · 76 records
- `North America` — americas · 75 records
- `Middle East` — middle-east · 67 records
- `Africa` — africa · 61 records
- `Global` — global · 42 records
- `Southeast Asia` — east-asia · 21 records
- `Oceania` — global · 10 records
- `South America` — americas · 8 records
- `Americas` — americas · 4 records
- `Central Asia` — middle-east · 2 records
- `Antarctica` — global · 1 records

## [info] Accepted region exceptions (region deliberately differs from location)

- `babur-ruler-of-ferghana` — Happened in Ferghana (Central Asia), but filed under South Asia: Babur's story is the Mughal one.
- `colonial-africa-berlin` — Held in Berlin, but filed under Africa: it is about the partition of Africa.
- `nato-founded` — Signed in Washington, but filed under Europe: a mainly European alliance.

## [info] Counts changed since the legacy import

- `events` — 343 at import -> 526 now
- `time_spans` — 98 at import -> 206 now
- `datelinks_keys` — 26 at import -> 28 now
- `datelinks_groups` — 83 at import -> 91 now
- `datelinks_items` — 198 at import -> 218 now
