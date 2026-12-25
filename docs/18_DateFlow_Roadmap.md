# DateFlow Roadmap

*Started 2026-11-23. This is the live DateFlow roadmap: it replaces the plan in doc 16 (the original vision, now mostly built) and the DateFlow rows of doc 14 §2. Ram edits the order; Claude keeps it current as work finishes. Doc 14 stays the product overview and covers the other games and data work.*

*Terms used here are defined in the [DateFlow Glossary](21_DateFlow_Glossary.md) (doc 21).*

## How to read it

- **Now** is worked top to bottom. **Next** follows once Now is done or blocked. **Later** is unordered.
- Each item says what it is, what it needs (data, decisions) and its size: S (a session), M (two or three), L (more).
- A decision Ram needs to make is marked **Decide:**.

---

## Now

### 1. Ram's usage notes (ongoing, always first)
Ram uses DateFlow for a few days and lists small aesthetic, usability and experience fixes. They jump the queue: each batch is triaged (fix now / fold into an item below / park), done in small commits, and noted here.

| Batch | Date | Status |
|---|---|---|
| Testers read the overview's years as the chart's axis | 2026-11-24 | ✅ Done: the History overview has an *ALL HISTORY* caption, three faint year labels and a zoom wedge from its box to the timeline; renamed from "minimap" in the glossary and help (doc 21 §6.17) |
| Journey stops invisible on the Society axis (empires and wars sit on *Politics & war*, off by default) | 2026-11-24 | ✅ Done: a switched-off track opens while it holds a ringed item in view |
| The colour button's label (the state) and hint (the action) read as opposites | 2026-11-24 | ✅ Done: a *Colorful \| Subtle* pair like the detail presets, each hint describing its own choice |
| The current stop of a story or journey can't be found on the timeline | 2026-11-24 | ✅ Done: a **spotlight** (ring or outline plus a name tag, in its own colour) on the current stop of a story, journey or Play through. Also: the "Connections of … are ringed" footer no longer shows when a story or journey's rings are what's drawn |
| *Story* promises a written narrative, but they're built automatically from links | 2026-11-24 | ✅ Done: renamed **chain of events** (*Chains* menu, `?chain=`; old `?story=` links still open); curated paths stay journeys (doc 21 §6.18) |
| Detailed, *Show connections* and chains: threads between items a few pixels apart curl into tight knots with arrowheads over the labels | 2026-11-24 | ✅ Done 2026-11-27: on one axis, two items closer than 28px get a short straight arrow just above the axis (with a smaller head) instead of an arc; under 12px, no thread (the chain panel lists every link). Zoom in and they open into arcs again. Only chains draw threads; *Show connections* rings items. Arcs that cross labels at wider gaps are unchanged |
| Switching layout (Timeline ↔ Lanes ↔ Constellation) moves every toolbar button: the axis group shows only in Constellation, the Lanes menu only in Lanes, so the rows reflow | 2026-11-24 | ✅ Done in **1b** (doc 20), 2026-11-26 |
| A box around an open chain of events, to draw the eye to it | 2026-11-24 | Parked (Ram: "probably not needed") |
| Lanes: the India chain didn't show at all (South Asia switched off, so its stops were filtered out and had no lane) | 2026-11-24 | ✅ Done: an open chain draws its own items like a journey does, and Lanes adds the lanes a chain or journey needs while it's open |
| History overview: show the years the box covers, so the time frame reads at a glance | 2026-11-25 | ✅ Done in **1b**, 2026-11-26: the start and end years on the box itself (one centred "350 – 600" when the box is narrow), styled like the box so they don't read as an axis. 1b decides whether the range under the DateFlow title then stays |
| Hovering an event's label highlights only the label; with close neighbours you can't tell which dot it belongs to | 2026-11-26 | ✅ Done: hovering a label or its dot (or opening its card) picks out both: the dot grows, gets a ring, and its leader line darkens (Timeline and Lanes) |
| *How the Modern World Emerged*: no sign of a stop's years on the timeline, so stepping between stops is jarring; stop 1 (Age of Exploration) didn't even show in Lanes with all 7 lanes on | 2026-11-26 | ✅ Done: the current stop's years are a shaded band with edges and a tag ("Stop 2 · c. 1519–1858"); the last stop stays as a dashed outline tagged at its end, so a change of frame can be followed. A ringed span whose row isn't drawn (short lanes have only the Empires row) now borrows the lane's first row |
| Spotlight tags on spans (Life of the Buddha, Life of Mahavira) read as bars themselves | 2026-11-26 | ✅ Done: the tag is now a callout, the name over the years in an outlined box with a pointer, starting at its bar's left end (past the track names); callouts that would overlap step apart |
| At a span stop (Age of Enlightenment), the events it *Includes* (Locke 1689, Montesquieu 1748…) are dimmed like everything else | 2026-11-26 | ✅ Done: at a journey stop, everything `part_of` the stop's spans (any depth) is ringed too, bright and outlined, so a student can hover each one |
| *History of Ideas* stop 7: the "Stop 6" tag sat inside stop 7's band and read as a later stop; the "1500s" label sat at 1600 | 2026-11-26 | ✅ Done: the last stop's tag says which edge it marks, with an arrow into its own band ("◂ Stop 6 (1400–1600) ends here"), on a row below the current stop's tag; century names are centred over the part of their century on screen |
| Span tooltips: give how long a span lasted | 2026-12-03 | ✅ Done: tooltips, journey callouts and the span card show the length ("331 years", "about 1,300 years"; a life known by its years "lived to 78 or 79") |
| A journey's callout and "Stop N" tag should open the card, like the item itself | 2026-12-04 | ✅ Done: a click on either opens the item's card (the stop tag opens the item that frames the stop). Also fixed: a callout above its item could cover the stop tag |
| Journey stop 4 (two 1,250-year trades): the next stop, the Zanj Rebellion, is a 14-year sliver inside them and nearly invisible | 2026-12-04 | ✅ Done: a journey's next stop is previewed, dashed and lighter, with a "Next ›" callout that opens its card; where a stop item falls inside a span of the current stop, its years are bracketed on that span's bar (in Timeline, where a short span may get no row, the bracket carries the "Next ›" callout). Stop 4 keeps the two trades together (Ram) |
| Journey stop 6: "Peak of the Transatlantic Slave Trade" doesn't show properly | 2026-12-04 | ✅ Done: its callout sat on the Atlantic Slave Trade bar, under that bar's outline, and its name was cut at 34 characters. Callouts are now drawn above every outline, kept off highlighted bars, and allowed 42 characters; an item that is both an event and a span (the Haitian Revolution) gets one callout, the span's |
| Haitian Revolution: an event and a span with one name, and the span's callout covers the event | 2026-12-04 | ✅ Done: callouts also keep clear of highlighted dots; the event is renamed "Haitian Revolution Begins" (like "French Revolution Begins"), and its description now says "the only slave uprising in history to found an independent state". Then (Ram, 2026-12-04) the other same-name pairs: the American Revolution's 1776 event is removed (Lexington and the Declaration carry that story; the span stays), the Russian Revolution's event is "Bolsheviks Seize Power in Russia", and the Arab Spring's is "Arab Spring Begins in Tunisia", moved from 2011 to 2010 |

### 1b. Rethink DateFlow's navigation and menus (Ram, 2026-11-24: start here on 2026-11-25)
**✅ Built 2026-11-26 (doc 20): five fixed bands (Header, Time, View, Chart, Footer); no control moves when the layout, a panel or the screen changes (checked at 1600, 1280, 1100 and 390px).** The notes below fed it.

Taking a step back from the one-off fixes: the toolbar has grown button by button (layouts, axes, detail, eras, Journeys, Chains, Time Machine, Play through, What happened?, Games, colours, theme, help) and shifts as the layout changes. Rethink it as a whole: what a student needs first, what can be grouped or tucked away, and a layout that stays put when the layout changes. Start from the glossary (doc 21 §3, *Controls and settings*) as the inventory; plan with Ram before building. Includes where the years on screen are shown (under the title today; on the History overview's box, from the usage notes). Ram, 2026-11-25: **move the Lanes menu to the far left, just above the lanes** it controls, not in the toolbar. The same principle fits the Constellation's axis group (Geography / Human activity / Society / Empires & states) above its tracks: each layout's own controls sit with that layout, so the toolbar is identical in every layout and stops reflowing. Ram, 2026-11-25: **the era chips** (Ancient … Modern, All; "excellent") **need one fixed place**, perhaps on the left, the same in every layout. Suggestion: group the time controls (era chips, − / + zoom, the History overview and the years on its box) into one band, since all of them answer *when am I looking?* Ram, 2026-11-25: **all the filter controls in one band or place**, and **Journeys and Chains as neighbouring dropdowns**. Draft bands to start the plan from: **Time** (era chips, − / +, History overview); **What's shown** (Filters, Simple / Standard / Detailed, likely the legend's Focus); **Guided paths** (Journeys, Chains; likely also Play through, What happened?, Time Machine, Surprise Me); **Layout's own** (Lanes menu, Constellation axes, with their layout); **Appearance and help** (Colorful \| Subtle, light/dark, ?). Search: on the left (Ram, 2026-11-25).

### 2. Date Constellation as the front door, with switchable Y-axis tracks (#7)
Constellation already opens a first visit (Medieval era, Geography tracks) and has two Y-axes: **Geography** (7 regions) and **Human activity** (6 activity groups, by primary category). This item makes it *the* way into DateFlow.

- **2a. An "Empires & states" axis** (#7's "Political history"; decided 2026-11-23). One row per **named state** (Roman Empire, Byzantine Empire, Mughal Empire, Ottoman Empire, Mongol Empire, British Empire, Athens, Venice…), not per type of state: a row runs only across its state's lifetime, so states are seen rising, overlapping and ending, and the empire life cycles (3d) read straight off it. Each event sits on the row of the state it belongs to, mostly through existing `part_of` links; **an event of two states (a war, a conquest) shows on both rows**; events with no state go to a final "Other" row rather than a guessed one. Only the states in view get a row (the top 6–8 by importance), so the axis never fills with 40 rows. The name is "Empires & states" because not every state is an empire (Athens, Venice). A by-type version (Empires · Kingdoms · Republics…) was dropped as abstract and full of judgement calls. **Needs data:** a pass to tie unlinked events to their state, drafted through doc 15 and reviewed.
  *Data pass, 2026-11-23 (awaiting Ram's review):* `event_states` table + `tools/states.py` + Review → States tab; exported as `states.json`. 114 events were already placed by reviewed links. Drafted as proposed: 23 ended states (Carthage, Classical Athens, Kingdom of Macedon, Ptolemaic Kingdom, Qin, Rashidun Caliphate, Ghaznavids, Timurids, Kingdoms of England / Great Britain / France, French First Republic and First Empire, Portuguese and Spanish Empires, Russian and German Empires, Austria-Hungary, Empire of Japan, Nazi Germany, and three Mesopotamian states) with 13 began/ended links, and 181 ties for 157 events. After approval 282 of 522 events have a state.
  **Decide:** the other 240 are mostly after 1800 and belong to states that still exist (United States, United Kingdom, France, India, China…). Those need *ongoing* spans ("1776–present"), which the app can't show yet, and they would also add modern countries to the World view's Empires row. Options: add ongoing states, or leave the modern era to the Geography axis (its events go to "Other" here). **Decided 2026-11-23: leave them** (Ram: "B is good for now"); ongoing states can come later.
  *Axis built 2026-11-23:* the "Empires & states" toggle in Constellation; up to 8 state rows in view (most events first, drawn oldest first) with a band for each state's lifetime, then Other. All drafts approved by Ram 2026-11-23 (23 states, 13 links, 181 ties): 282 of 522 events have a state.
- ~~**2b. A Society axis**~~ ✅ 2026-11-23: Social change · Trade & economy · Exploration · Science & technology · Culture & the arts · Belief & thought, each event on the track of its first non-political category; events that are only politics or war sit on a Politics & war track, switched off until clicked.
- ~~**2c. Constellation for everyone, not only first visits.**~~ ✅ 2026-11-23: every visit opens on Constellation (Ram: "at least for now"); the last mode is still saved, so reverting is small. A shared story link still opens World.
- ~~**2d. Spans in Constellation.**~~ ✅ 2026-11-23: on Geography, Human activity and Society, spans of importance 5+ (or ringed) sit as thin bars along the bottom of their track (two rows; empires solid, periods dashed), clickable to open their card; on Society, empires go with Politics & war. Not in Simple, and not on Empires & states (its rows are the spans). Journeys in Constellation (3f) can build on this.
- ~~**2e. Tracks switch on and off by click**~~ ✅ 2026-11-23 (click a track name; an off track shrinks to a strip; per axis, remembered per viewer) (#5, Ram 2026-11-23): a switched-off track shows none of its dots. This applies on every axis: Geography, Human activity, and the new ones. The two-colour dots from #5 stay wanted.
- Size: M (2a needs a data pass first: events tied to their state, drafted through doc 15, then reviewed).

### 3. Make the journeys and empire life cycles stand out
The three journeys and the Roman, Mughal and Ottoman life cycles are the richest things in DateFlow, but they sat under **More → Stories** (now *Chains*) and inside bars. No new pilots until these shine.

- ~~**3a. A front-door invitation**~~ ✅ 2026-11-24: a "Take a journey" card over the timeline, shown until the viewer dismisses it ("Explore on my own") or starts a journey; remembered per viewer.
- ~~**3b. A Journeys button in the main toolbar**~~ ✅ 2026-11-23: a Journeys menu at the front of the always-visible row; the Stories menu now holds only stories.
- ~~**3c. Progress**~~ ✅ 2026-11-24: the Journeys menu shows "Stop 4 of 8 · Continue ›" (with Start over) or "✓ Finished"; per viewer, browser storage. A shared `?journey=` link still starts at the intro.
- ~~**3d. Life cycles up front**~~ ✅ 2026-11-24: a journey stop showing an empire with phases (Rome, Ottomans, Mughals) has a phase strip shaded by kind; picking a phase frames its years and shows its title, story and ‹ › to step through. (The span card still lists phases; it could use the strip too.)
- **3e. Polish pass on the player** after Ram has tried it: pacing, typography, how the timeline moves between stops, the phone bottom sheet. First notes (Ram, 2026-11-24):
  - ~~**Bookends: the whole of history.**~~ ✅ 2026-11-24: the intro and the end frame all of history with every stop outlined and the rest dimmed, so a student sees where these 8 empires sit before and after the walk. Ringed bars in Constellation now get up to 5 rows (stacked above the usual 2), so overlapping empires on one track (Ottoman, Mughal, British on Society's *Politics & war*) no longer drop out.
  - ~~**Neighbours stay in view.**~~ ✅ 2026-11-24: a stop is framed so the end of the previous stop and the start of the next peek in when they are near (within half the stop's own frame; Alexander's 11 years don't stretch to reach Rome 300 years later). The neighbours stay ringed; the current stop has the spotlight. Code: `stopFrame`, `journeyIds`.
- ~~**3f. Journeys in Constellation**~~ ✅ 2026-11-24: journeys no longer switch to World; ringed spans always get a bar (lives and sub-spans too). Empires & states switches to Geography and Simple to Standard for the journey, restored on close.
- Size: M.

### 4. AI questions ("What was happening in India when Rome peaked?")
**On hold (Ram, 2026-11-24):** first a step back to take stock of DateFlow as it is: the glossary (doc 21) and its list of colliding terms. **Done 2026-11-24:** all 16 proposals in doc 21 §6 carried out (a 17th, the History overview's name, and an 18th, *story* → *chain of events*, on the same day); next in doc 21 §8 is a student guide (step 5), then item 4 when Ram resumes it.
Ram wants this high. It breaks the **no backend** rule, so the first step is a decision, not code.

- How answers are produced (decided below). Options:
  1. **Curated questions, no backend:** a set of good questions answered offline from our own data, reviewed like journeys, and shipped as JSON. Safe and accurate, but not free-form.
  2. **A small serverless function** (e.g. a Cloudflare Worker) that calls the Claude API with only our reviewed data as its source, and shows which events and spans the answer used. Free-form, but it costs money per question and needs a guard against made-up claims.
  3. Both: start with 1, add 2 later.
- Whatever the choice, the accuracy rule holds: answers come only from reviewed data, every date shown comes from the data, and an answer says when the data doesn't cover the question.
- **Decided 2026-11-23: 3**, starting with ~30 curated, pre-generated questions that the Time Machine and the explorers can already answer, presented as a "Questions" entry in the toolbar.
- Size: S to decide; M for option 1; M–L for option 2.

---

## Next

### ~~5. A gallery of journeys and chains, and a chain of the day~~ ✅ 2026-11-27
**Built:** *See all journeys and chains ›* at the foot of the Journeys and Chains menus opens a panel over the timeline (full-screen on a phone; Esc or ✕ closes it): *Today's chain*, the 3 journeys, then all 20 distinct chains earliest first, as cards with years, steps or stops, region chips, a mini time-axis preview and a generated line. *Today's chain* is also the Chains menu's first row. Years show "c." only when every item at that end is approximate (an approximate span ending in the year of an exact event doesn't make it "c."); the two menus now show "c." too, which they didn't. Code: `engine/dateflow/gallery.ts` (tests in `gallery.test.ts`), `ChainGallery.vue`, `GalleryCardButton.vue`; help entry `gallery`; glossary §4. The plan as written:
- A gallery page (or a large panel) of the best chains of events as cards: title, years, regions, a one-line hook, a tiny thread preview. Today there are 8 featured chains in a menu. A chain is automatic; a curated, hand-written path is a journey (Ram, 2026-11-24).
- **Chain of the day:** chosen from the date alone, like the daily games (same date → same chain, no randomness).
- Journeys and chains sit side by side in the gallery.
- Size: M.

**Plan (2026-11-27, for Ram's go):**
- **What's in it:** today's data gives 3 journeys and 20 distinct chains (`featuredStories` with no cap; its overlap rule already drops chains telling the same story). 14 have 6+ steps, 7 have 8+. So the gallery shows every journey and every distinct chain, not a "best of": about 23 cards, a size that needs no search or paging.
- **Where:** a large panel over the timeline (like the help card, not a new route), opened by a **See all** row at the foot of the Journeys and Chains menus. No new toolbar button, so nothing moves (doc 20). Esc or ✕ closes it; a phone gets it full-screen.
- **A card:** title, years ("1757 → 1947"), steps or stops, region chips, and a tiny preview: the chain's items as dots on a mini time axis joined by a thread, drawn from the same data. **No hand-written hook**: a one-liner per chain would be new text to draft and review, and chains are rebuilt automatically, so a hook could go stale. The card's first line is generated ("13 steps from the Battle of Plassey to India Gains Independence"), so it can't make a claim the links don't. Journeys use their own reviewed intro line. Grouped: Journeys first, then chains sorted by start year (students scan by time), with a "Chain of the day" card at the top.
- **Chain of the day:** from the date string alone (`seedFrom` + `mulberry32`, as the daily games do). Not a fresh random pick each day, which would repeat a chain within days with only ~14 candidates. Instead, a seeded shuffle of the pool of chains with 6+ steps, stepped through by day number, so every chain comes up once before any repeats. Same date → same chain for everyone. If the data changes and the pool shifts, the order changes; that's acceptable (nothing persisted). Shown at the top of the gallery and as the first row of the Chains menu ("Today's chain").
- **Engine:** `engine/dateflow/gallery.ts` (pure): `galleryChains`, `chainOfTheDay(date, pool)`, the generated card line; unit tests for "same date → same chain", "no repeat within a cycle", and that the card line names only the chain's own items.
- **Not in this step:** sharing a gallery link, a "daily" streak, hand-written hooks.

### ~~5b. "What's this?" help mode (Ram, 2026-11-24)~~ ✅ 2026-11-24
**Built:** a **?** button at the end of the always-visible toolbar row (or the `?` key). The cursor becomes a yellow question mark; a click anywhere in DateFlow shows the help for the nearest element tagged `data-help` (41 entries in `engine/dateflow/help.ts`, each with *See also* links), and does nothing else: menus don't open, cards don't open, the timeline doesn't drag. Esc, ✕, *Done* or **?** again leaves help mode. A test checks every `data-help` key has an entry. The plan as written:
- A **?** button in the toolbar. Clicking it turns the cursor into a question mark; the next click on anything (a lane, a region name, a bar, a dot, a milestone tag, a toolbar button, the legend) shows a short help card for that thing: what it is and how to use it ("A **period**: something that lasted, like a war or a movement. Click the bar for its story"). Esc, a second click on **?**, or closing the card leaves help mode. The thing clicked is not opened or changed while in help mode.
- **Phones:** no cursor, so the **?** stays highlighted and a banner says "Tap anything to learn what it is".
- **Content:** one entry per term, written for students and taken from the glossary (doc 21 §§1–5 and the §9 student wording), so the glossary stays the one source. Elements carry a help key (e.g. `data-help="lane"`); one handler looks it up. Each card can link onward ("See also: Region").
- **Why it's good:** it answers the question where it arises, with no manual to read, and it covers exactly the confusions the glossary found (lane vs region, period vs span, the dashed lines). It also replaces the student guide planned in doc 21 §8 step 5, or carries it.
- Size: M (about 25–30 entries, a capture-mode click handler, one card component).

### ~~5c. Century colour bands (Ram, 2026-11-26)~~ ✅ 2026-11-26
**Built:** when the view spans 2,000 years or less, each century gets a faint wash behind everything (sepia pair for BCE, cool pair for CE, alternating), replacing the era shading; the era names stay. Each band is named at its top right when there's room ("1700s", "100s BCE", and "99–1 BCE" / "1–99" at the epoch). Wider views keep the five era bands (~56 stripes would be a barcode). Code: `engine/dateflow/centuries.ts`, tokens `--df-bce-*` / `--df-ce-*`. The idea as noted:
Give each century its own background shade so the eye feels time passing while zooming.
- **Alternate 2 or 3 colours by century** (A, B, A, B or A, B, C): all of 1700–1799 in one, 1800–1899 in the next, and so on.
- **Two palettes:** warm, "older" sepia tones for BCE and a separate set for CE, so a student sees at a glance that something happened long ago.
- **Questions for the plan:**
  - The shades must stay faint washes behind the marks: family colours carry meaning on dots and bars and must not compete. They also need to work in light and dark themes, and in Subtle.
  - They replace or sit with today's alternating **era** shading (five eras): probably eras when zoomed far out and centuries when closer in. At full history there are ~56 centuries, too many stripes.
  - Accuracy: there's no year 0, so the 1st century BCE is 100–1 BCE and the 1st century CE is 1–100. Bands follow "the 1700s" (1700–1799), as Ram put it; label them that way if they're labelled at all.
- Size: S–M.

### 5d. Empire territory silhouettes (Ram, 2026-11-26; pilot on Rome; data first)
Instead of a flat bar, an empire is drawn as a silhouette of its size over time: thin at its start, swelling to its largest extent, narrowing to its end. Prompted by AnyChart's Roman History Timeline (which itself uses only range bars and moments).
- **The height must measure something real: territory** (land area controlled at a date), never a curve derived from the life-cycle phase kinds, which are qualitative and would invent numbers. Sources: Rein Taagepera's empire-size estimates; the Seshat databank.
- **Data first (Ram is finding it):** a new table of extent points (span, year, area in km², approximate, source), drafted and reviewed like other batches. Pilot: the Roman Empire alone (5–10 dated points), then the journey's other 7 empires.
- **Drawing:** in a journey stop and the span card first (later perhaps the bar itself in Timeline / Lanes when zoomed in). The curve passes only through dated, sourced points ("c." where approximate), with the stretches between drawn as estimates; the peak labelled ("largest extent, c. 117 CE") and the source in the card. One shared scale within a journey so empires compare at a glance.
- **Caveat on screen:** size isn't strength or wealth (Byzantium was small and rich); the card says so.
- Size: data M, drawing S–M.

### 6. 100 more historical people, and a People row that doesn't crowd
- **Data:** about 100 people from ChronoLogic's `people.json`, **only people who have died**. Of its 1,218, 912 have died, but they lean modern (581 born after 1800; 140 died before 1500), so the 100 must be chosen for balance across eras and regions, not taken from the top. Pre-sort: drop celebrities and duplicates; flag ancient birth and death dates that look exact but aren't (they become approximate, with a `date_display`). Drafted through doc 15, loaded as proposed, reviewed on the dashboard.
- **Display:** the People row has room for only a few lives at a time (2 rows in the Timeline layout), whatever the database size. Rather than a fixed percentage, show **as many as fit without overlap**, chosen by importance with a **stable shuffle** among equals (the same view shows the same people, so pills don't flicker while panning), plus a "+N more people lived in this time" link that lists the rest. A **Shuffle** button shows a different set.
  **Decided 2026-11-23:** a stable shuffle, favouring regional variety (one per region before a second from the same region). Stable across zoom too: a person shown at one zoom must not vanish and be replaced by someone else when zooming in (zooming in only adds people; zooming out drops the lowest-ranked first), because a swap confuses students.
- Rough capacity: at a 300-year view, a 70-year life is about a quarter of the screen, so the two rows hold 6–10 lives. With ~110 people, the busiest centuries (1700–1900) would show roughly 1 in 4; ancient views would show nearly everyone.
- Size: M (data) + S–M (display).

### 6b. Outside contributions, with the Pallavas as the pilot (Ram, 2026-12-24)
Trusted people suggest topics; Ram approves everything.
- ✅ **Disputed marker:** the *⚖ Disputed* note on cards, journey stops and *Play through* (doc 21, `manage.py set-disputed`).
- ✅ **Contributor form:** `docs/22_Contributing_to_DateFlow.md`.
- ✅ **Drafts can cite books and web pages**, not only Wikipedia (doc 15, `sources.parse`).
- ✅ **Pilot data, approved 2026-12-24:** 16 events, 16 spans, 35 links, and three journeys: *The Pallavas* (9 stops), *Tamil Bhakti* (8 stops) and the contributor's *The Pallavas and the Dating of Mamallapuram* (9 stops).
- **Next:** the rest of the contributor's 91-entry pack, in batches of up to 20 (`data/drafts/incoming/2026-12-24_contributor_pallava_pack.json`); put the form online.

### 7. Three more curated journeys (Ram, 2026-12-01)
Ram wants three more journeys, next to the three published ones (*The Rise and Fall of Empires*, *The History of Ideas*, *How the Modern World Emerged*). Each is made the usual way:
1. **Gap list first:** the missing items below went on the gap list on 2026-12-01 (#164–193, all marked wanted by Ram). They are drafted through doc 15 and reviewed.
2. **Journey drafted:** stops and the words at each stop, loaded with `load-journeys` as proposed.
3. **Ram reviews** the journey on the dashboard.

Spans are preferred as stops where a process lasted (the gradual-process rule), and every "c." keeps its range.

**a. The History of Slavery**
- **Scope:** slavery across civilizations and periods: its origins, how it changed and spread, its abolition, and its continuing consequences.
- **Already in the db:** Atlantic Slave Trade (c. 1501–1867), Peak of the Transatlantic Slave Trade, Haitian Revolution, France Abolishes Slavery (1794), Britain Abolishes the Slave Trade (1807), Emancipation Proclamation, Thirteenth Amendment. The Code of Hammurabi, the Roman Empire and the Columbian Exchange can serve as context stops.
- **Missing (gap-list candidates):**
  - Before 1500: slavery in the ancient Near East, Greece and Rome (Spartacus's revolt, 73–71 BCE); the trans-Saharan and Indian Ocean slave trades (spans); the Zanj Rebellion (869–883).
  - After 1500: Britain's Slavery Abolition Act (1833); Russia's emancipation of the serfs (1861); Brazil's Golden Law (1888), the last abolition in the Americas.
  - The modern era: the League of Nations Slavery Convention (1926), and Mauritania, the last country to abolish slavery (1981).
- **Accuracy:**
  - Name the many forms of unfree labour distinctly: chattel slavery, serfdom, debt bondage. Serfdom is not slavery, so a serf stop must say how it differed.
  - Give numbers as ranges with their source (SlaveVoyages for the Atlantic).
  - Write about enslaved people as people, not cargo.
  - Abolition was a long process with several causes, not a gift. Include resistance (Haiti, Spartacus, the Zanj).
  - Consequences after abolition (segregation, apartheid) are stops only where historians tie them to slavery directly. Otherwise they go in the text.

**b. World-Level Catastrophes and Natural Disasters**
- **Scope:** volcanic eruptions (Krakatoa, the Icelandic eruptions), earthquakes, tsunamis, floods, famines and pandemics that deeply affected people and civilizations.
- **Already in the db:**
  - Eruption of Mount Vesuvius (79) and Krakatoa Erupts (1883).
  - The Black Death and its two markers, the Great Plague of London, Spanish Flu, COVID-19.
  - Great Bengal Famine (1770), Ethiopian Famine (1984).
  - Spitak and Gujarat earthquakes, the Indian Ocean Tsunami.
  - Smallpox's vaccine and its eradication, and Chernobyl. **Disasters needn't be natural** (Ram, 2026-12-01): human-made ones like Chernobyl belong.
- **Missing (gap-list candidates):**
  - Eruptions: the Thera (Santorini) eruption (c. 1600 BCE, date debated); the **Laki eruption in Iceland** (1783–84; famine in Iceland and a deadly haze over Europe); the **Tambora eruption** (1815) and the Year Without a Summer (1816).
  - Earthquakes and floods: the Shaanxi earthquake (1556); the Lisbon earthquake (1755); the 1931 China floods; the Tōhoku earthquake and tsunami (2011), with Fukushima.
  - Pandemics: the Plague of Justinian (541–549).
  - Famines and storms: the Great Irish Famine (1845–1852); the Bhola cyclone (1970).
- **Accuracy:**
  - Death tolls for old disasters are estimates with wide ranges. Show the range and say so.
  - Don't claim a disaster caused a political change when it was one pressure among several. Laki and the French Revolution is a debated link.
  - Famines are often made worse by policy (Bengal 1770, Ireland, the Great Leap Forward). Say so neutrally rather than calling them purely natural.

**c. Religious Wars**
- **Scope:** wars and conflicts driven substantially by religious differences, rivalries or religious-political ambitions, across civilizations and periods.
- **Already in the db:**
  - The Crusades (span) and the First Crusade.
  - The Umayyad Conquest of Hispania.
  - The Thirty Years' War (span and start), the Spanish Armada, the Ottoman Siege of Vienna.
  - The Sikh Empire, the Partition of India and Pakistan (communal violence, not a war), the Six-Day War, the Bosnian War, the Islamic State caliphate.
  - The English Civil War is only partly religious; include it with care.
- **Missing (gap-list candidates):**
  - Medieval: the early Muslim conquests (span); the Reconquista (span, ending with Granada, 1492); the Albigensian Crusade; the Hussite Wars.
  - Reformation era: the French Wars of Religion (1562–1598), with the St Bartholomew's Day massacre (1572); the Eighty Years' War (religion was one cause).
  - Modern: the Taiping Rebellion (1850–1864); the Troubles in Northern Ireland (1968–1998, mainly ethno-national with a religious dimension).
- **Accuracy:**
  - Few wars are purely religious. Each stop says what part religion played next to politics, land and power, and marks contested readings as contested.
  - Name the sides neutrally, with no religious claims stated as fact.
  - Current conflicts (Israel–Palestine, IS) are described by their events, not judged.
  - The journey's intro says that "religious war" is a label historians debate.

---

## Later (unordered)

| Item | What | Needs |
|---|---|---|
| Map view | A map beside the timeline, synced to the view; country tags (116 countries) already exist | Map tiles or a simple world SVG; design |
| Calendar heat map (#10) | A new view (Ram, 2026-12-03): history as a GitHub-style grid of cells, one per year zoomed in or one per decade zoomed out (5,000 years ≈ 500 cells), shaded by how many events fall in each | Design; how spans fit (open question) |
| Images | A picture per event or span from Wikimedia, with licences recorded like sources | A media table, licence review |
| Regional significance | Regional vs. global importance, so regionally important events don't vanish at world zoom | A second importance field, reviewed |
| Civilization explorer | A dedicated view of one empire: rulers, phases, successors, connections | Rulers as spans (reigns) |
| Places | Cities and trade routes as their own kind of item | New entity type |
| More pilots | More life cycles (parked), more journeys, more people beyond 100 | After 3 and 6 |
| "Find events during X" game | Students find events inside a span | Deprioritised by Ram 2026-11-23 |
| Immersive | Stepping inside historical moments (doc 16) | Parked |
| Detail slider, back | A fine-grained "more / fewer events" slider, dropped 2026-11-24 in favour of the three presets (doc 21 §6.8). Ram may bring it back as part of a rethink of all the controls | A controls redesign |

---

## Small known fixes

- ~~Mongol Empire span drawn as a period~~ ✅ 2026-11-23 (`manage.py set-span-kind`).
- ~~A reload mid-journey closed back into World~~ ✅ 2026-11-23 (fixed by every visit opening on Constellation).

## GitHub issues

| # | What | Proposed |
|---|---|---|
| #1 | Focus, Detailed, Light/Dark and Colorful viewing modes | Open: Ram sees hardly any difference between Standard and Detailed (2026-11-23) |
| #5 | Date Constellation: region tracks | Open: seven tracks are enough; tracks to switch on/off by click; two-colour dots still wanted |
| #7 | Date Constellation: switchable Y-axis tracks | Open: the Empires & states and Society axes are item 2 |
| #8 | Colorful mode modelled on the night-train map | Closed 2026-11-23: what's built is good enough |

## Done (for the record)

Phases 10–14 of the doc 16 plan: Time Machine and the Overlap and Distance explorers; Living Timeline polish (shapes for 8 families, Colorful / Subtle, Focus, Simple / Standard / Detailed, sub-spans on zoom, Historical Currents); Surprise Me, Date Constellation v1, search and tours, era chips; empire life cycles (pilot: Roman, Mughal, Ottoman); people (pilot of 11); three curated journeys and the journey player. Details in doc 14 §1 and doc 09.
