# operating.md

How this project runs. Deliberately short — the one file that loads every session.
Anything longer lives behind a skill or script and loads on demand.

---

## Session start

```
curl -sfL https://raw.githubusercontent.com/s97cy4fy2c-ctrl/fpl-2627/main/bootstrap.sh -o bs.sh && bash bs.sh
```

Then read, in this order:
1. `docs/plan_rolling.md` — where we are and what's next. One page.
2. `docs/doctrine.md` — s12 first.
3. `config.json` — sheet ID, endpoints, European clubs. Don't re-derive it.
4. `skills/gameweek-review/SKILL.md` — for any gameweek, transfer, captain or chip question.

Ben never needs to paste a prompt. "GW19" or "what's the plan?" is enough. The ledger is
the record: open it only to look something up.

Run scripts in the Composio workbench. Run the same bootstrap there first. `fpl_state.py`
gives the real squad, bank, free transfers and chips. Never derive those by hand.

**Saving work.** The container can't push. Commit through Composio's GitHub connection
(`proxy_execute`, contents or git-trees API), then read back and compare SHA256. Update
MANIFEST whenever a file is added or moved; the bootstrap falls back to it if a clone fails.

---

## Access routes — verified 20 Aug 2026

| Route | Reaches | Notes |
|---|---|---|
| **Composio sandbox** | **Full FPL API** incl. `entry/`, `element-summary/`, `event/live` | PRIMARY. Free, unlimited, complete 1.58MB bootstrap |
| Container bash | `raw.githubusercontent.com` only | `api.github.com` is 60/hr per SHARED IP — treat as unavailable |
| web_fetch | URLs already in context | Schemed URLs in repo files qualify; bare hostnames don't |
| Composio reddit | search + comments | Direct fetch is SITE_BLOCKED. Works for team news |
| Composio zenrows | — | `plan.livefpl.net` returns 422 even with premium proxy. UNRESOLVED |

**Never write "don't retry" into a doc.** The old `data.md` declared four endpoints
permanently blocked and told future sessions not to retest. All four work. That
sentence cost a week. Write the date and the tool it applied to instead.

---

## Context discipline

Tool responses dominate context cost, not standing files. One Reddit search returned
21,778 tokens — double the entire project-file baseline.

1. **Any bulk-data call sets `sync_response_to_workbench: true`,** then distils in the
   sandbox. Never pull a payload in to look at it.
2. **Compute where the data lives.** `bootstrap-static` is 1.58MB. Print aggregates,
   never dataframes.
3. **Data files don't belong in project files.** The repo serves them on demand.
4. **Procedure belongs in skills.** A project file loads whether relevant or not; a
   skill body loads only when triggered, and its scripts run without entering context.

---

## Provenance — mandatory

Every substantive claim carries its source:

- **[live]** — fetched this session
- **[repo]** — a committed file, with its verification date
- **[mirror, DD Mon]** — the GitHub dump, with its date
- **[community, DD Mon]** — forums, blogs, expert sites. A HYPOTHESIS, never evidence.
  May not enter a scorecard, a decision-log line or a plan amendment until confirmed
  independently against live data, at which point it becomes [live] and the community
  claim is discarded. Distil it through `resolve_names.py`, never raw through an LLM.
- **[memory]** — not fetched. Say so, treat as hypothesis.

**Provenance is symmetric.** A claim that REMOVES an option carries a tag exactly like
a claim that supports one. And a claim that an option is impossible, illegal,
unaffordable or otherwise constrained must be **[live]-verified before it is used to
reject**, never asserted. Ruled 7 Sep 2026 after process error n=15: a GW4 Free Hit was
rejected on the ground that it meant not owning Haaland, which is not a constraint a
Free Hit imposes. Three of the four worst calls in this project - the blanket Free Hit
ban, the Szoboszlai sale, that n=15 claim - were untagged reasons for discarding an
option, while the reasons for the pick were tagged properly.

If you can't tag it, don't assert it. Most logged process errors were untagged claims
from memory. Where a raw API field and documented behaviour disagree, the
documentation wins until the field is understood (`price_change_deadlines` lists
calculation windows, not price changes).

---

## Dates — ruled 20 Nov 2026

Deadlines and chip expiries are read live from `events[].deadline_time`, in UTC,
every session. No doc types a deadline. Session start prints the next deadline and
the hours left. After n=27 (GW10 deadline missed) and n=28 (GW19 date wrong in five
places).

---

## Mechanical vs judgment

The governing failure of the first design: rules lived in prose, and prose doesn't
execute. Most process errors violated a rule already written down.

| In **code** — passes or fails loudly | In **`doctrine.md`** — needs judgment |
|---|---|
| minutes and starts thresholds | GK+DEF pairs and collision grades (scorecard axes) |
| promoted-club exclusion before GW7 | chip triggers |
| N1 volume trend (script pending) | what makes a differential *paid for* |
| deadlines read live from `events[]` | effective-ownership reasoning |
| DefCon as points DELIVERED, never a rate | when to override the solver |
| European load | form-as-trigger vs cause-to-act |
| staleness and set-piece diffing | tone, pushback, naming the pick |
| squad legality (£100.0m, 2/5/5/3, max 3/club) | |

If a rule can be checked, something that fails must check it.

---

## Files

- `config.json` — IDs, endpoints, verified season data. Read first.
- `docs/operating.md` — this file.
- `docs/doctrine.md` — judgment only. Short and arguable.
- `docs/ledger.md` — squad, decisions, process errors. Append-only.
- `docs/plan_rolling.md` — THE plan. One page, rewritten each gameweek.
- `plans/` — every past version, block reviews, projections and the advice record.
- `docs/case_study_gw17.md` — why the setup changed on 29 Dec 2026.
- `docs/review_gw10.md` — the GW10 review and its rulings.
- `skills/` — the mechanical rules, as code, plus the gameweek-review and squad-build
  loops. Load on trigger. **Read the skill body from the repo — the mounted `/mnt/skills` copy is an unsynced snapshot and lagged the 10-step redesign by a full loop version (process error n=14); the repo is authoritative.**
- `archive/2026-08-pre-redesign/` — the four original docs, verbatim. Not live.

The spreadsheet holds `decision_log`, `benchmarks`, `process_errors`, `watchlist`.
ID in `config.json`.
