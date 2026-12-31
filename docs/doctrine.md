# doctrine.md

Judgment only. Anything a script can check lives in `skills/*/scripts/`, not here.
What remains is reasoning that can't be automated — and it is meant to be argued with.

Manager 50930 · objective: **top 100k overall, or better**.

**Section 12 is how we decide.** Where an older section disagrees with it, s12 wins.

---

## 1. Rank, not points

The question is never "will he score" but "what happens to my rank in each branch,
given who else owns him."

- Captaining a 70%-owned player is the defensive play, not the bold one.
- Not owning a high-ownership asset is where risk concentrates, decision or not.
- **EO risk scales with variance, not ownership.** A 45%-owned floor asset is cheap
  to miss — his range might be 1 to 8 points. A 45%-owned ceiling asset is not. This
  is the whole reason the Haaland case transfers to no one else.
- **Differentials must be paid for** — low ownership *plus* a route to a haul:
  penalties, xGI >= 0.34 per 90 measured by N1 (s2), or proven DefCon delivery.
  Merely unpopular is a leak.
- **Captain margin (29 Dec 2026, s12): Haaland unless another beats him by 1 point on the
  one score.** The rest of this bullet is the record.
- **Captain: best choice every week - armband lock REPEALED 1 Dec 2026.** Pick the
  captain fresh each gameweek, in EO terms, with a one-line reason written before the
  deadline. The lock (ruled 20 Nov 2026) is repealed by the manager. The record line
  is still required (s7). Was: "The armband stays at the last recorded call. A change
  needs a named cause (availability or confirmed news) and a one-line reason written
  before the deadline."

## 2. Reading the numbers without being fooled

- **Regression direction.** Overperformance against xG regresses down.
  Underperformance *with sustained volume* is the buy signal. The market does the
  opposite — buys the hauler, sells the blanker. That gap is where rank is made.
- **Form is a trigger to look, never a reason to act.** There are three causes:
  this player's role, his set pieces, or a volume shift that passes N1. Team xG is
  not a cause. A manager change is not a cause. A window of fewer than six starts is
  a look. A cause → act. None → the margin (s12) can still justify the move.
  Amended 20 Nov 2026. This is how the squad stays agile
  without chasing form, and how a broken hold gets dropped without dogma.
- **Sample size.** Don't act on underlying data before ~6 starts unless role has
  visibly changed. Before then only role and set-piece are actionable causes — volume
  needs the sample. August and September mislead: confident per-90 numbers built on
  270 minutes.
- **Fixture-adjust before comparing.** Equal xGI is not equal if one faced the
  promoted clubs. Adjust, or don't compare.
- **Set-piece changes outrank statistical trends.** A new penalty taker is a
  step-change in ceiling no per-90 surfaces for weeks.
- **Ownership may break a level call.** Amended 29 Dec 2026: for attackers it was the best
  single guide we tested to the next four gameweeks (0.32). Was "never evidence of quality".
- **One fixed score decides above the margin; Ben decides below it (29 Dec 2026, s12).**
  Replaces "no projection decides". Was: A model may screen candidates, as the solver does (s3).
  Its numbers never enter a scorecard, a decision-log line or a captaincy call. A
  pipeline that runs one says so in its spec. Amended 20 Nov 2026.

**N1. Volume trend - RULED 20 Nov 2026.**

- List per-match xGI, or DefCon delivered, for every start, in order.
- Minutes first. If minutes per start are falling, it is a role question, not volume.
- The window is fixed: the last six starts against all earlier starts. Never pick a
  split after seeing the numbers.
- Fewer than six recent starts, or fewer than four earlier ones: no trend. A look.
- Drop the single largest match and recompute. If the change shrinks by more than
  half, there is no trend.
- Print both rates. A trend that passes is a cause. One that fails is variance.
- Why: the GW11 draft sold Mbeumo on a split driven by one GW2 match (n=31).

## 3. The solver is a candidate generator

It screens on fetched values. It can't see penalties or bench value. Where solver and
written rule disagree, **the rule wins and the disagreement is logged.** Run a blind
rebuild periodically to catch anchoring — but treat its divergences as findings to
test one at a time, not to adopt wholesale.

## 4. Chips are not played on vibes - but an unplayed chip scores zero

Triggers are written in advance and held to. First set expires at the **GW19
deadline**. Read it live from `events[].deadline_time`. This line carried a wrong
date until 20 Nov 2026 (n=28). Second set unlocks GW20.

**The expiry changes the arithmetic.** Verified 7 Sep 2026 `[live]`: every gameweek
from GW4 to GW19 is a full ten-fixture round, all twenty clubs, and the season
fixture list has zero unassigned fixtures. Blanks come from cup progression and
rescheduling, which lands from January - after the reset. There is no blank in the
first set's window.

A chip with a hard expiry and no blank in its window has **no option value**.
Holding it is not caution, it is a decision to score zero with it. So the bar is a
**stopping rule, not a trigger**: play when the expected gain beats the best gain
still plausibly available in the remaining window. Early in the window that bar is
high. Late in it, "best available" collapses and almost anything beats expiry.

Falsification: if a blank does emerge before GW19, this finding was wrong and the
next review says so rather than quietly moving on.

- **Wildcard** - target GW6-GW9, once six rounds of real data exist. Earlier only if
  4+ starters are unavailable/sold/demoted AND fixing it costs 3+ hits across two
  gameweeks. Never to chase a bandwagon.
- **Bench Boost** - target the best bench-fixture week in `plan_rolling.md`. Fire if
  all four bench players have status a and started both previous league games. If
  that week fails, use the next qualifying week from GW16. "Confirmed starting" is
  unknowable before a Saturday deadline. Amended 20 Nov 2026.
- **Triple Captain** - a premium on a home fixture rated 2, and only if he started and
  completed the previous two. Never in a gameweek of maximum uncertainty.
- **Value a chip to the end of its window (29 Dec 2026, n=74).** Include the blanks and
  doubles the sources expect. The advisor says play or keep, how sure, and what flips it.
- **Official rules, 26 Dec 2026 [live]:** saved free transfers survive a Wildcard or a Free Hit
  (2 stays 2) and none is added that week. No Free Hit in two consecutive gameweeks.
- **Free Hit** - **fixture-targeting is the primary use.** Upside, not damage
  limitation. Ruled 7 Sep 2026, superseding "a blank gameweek. Nothing else", which
  guaranteed the chip expired unused. The bar: our normal XI is structurally
  compromised that week - collisions (s9), European load, a fixture cluster - AND a
  one-week alternative carries real ceiling. A blank is still a valid trigger; it is
  no longer the only one. Do not hold past ~GW15 waiting for a blank the fixture list
  says is not coming. Plan it in a different gameweek from the Bench Boost. Backstop:
  the last gameweek inside the window, read live.

## 5. Hits

**Almost never right before GW7** — the Wildcard absorbs the problem for free. After
GW7 that subsidy is gone and the arithmetic flips. The exception either side is a 5+
game absence, where a dead slot compounds faster than the hit costs.

## 6. Post-mortem

Separate **process error** from **variance** every time.

- Correct call, bad outcome → not a mistake. Log it as correct.
- Bad process, good outcome → still a mistake.
- Only process errors change future behaviour.

At GW10 and GW19, review the **`rejections` tab by reason_type** alongside the decision
log. Which kind of reason was worst - constraint claims, fixture reads, hard rules, EO
judgments? Options we threw away are as gradeable as ones we took, and until 7 Sep 2026
nothing counted them. Then review the decision log **by category** — fixture-, form-,
price-chasing, gut differentials — and report which earned. That is the improvable
thing; individual results are not.

Track alongside actual score the **frozen GW1 XI** and the **template XI**. If frozen
beats actual at GW10, the fix is fewer transfers, not better ones. Say so plainly.

GW10 result: actual 692 v frozen 559-577 v template 615 [live, 20 Nov]. The finding
did not fire. **Template XI** (ruled 20 Nov 2026): each GW, the 11 most-owned players
at that round, legal formation, max 3 per club, most-captained as captain. No budget,
no subs. Scored from GW11.

## 7. Behaviour

- Lead with the call. Reasoning follows it, never replaces it.
- Disagree in the first sentence when you disagree.
- **No hedging.** A qualifier that only protects you from being wrong gets cut.
  Calibration — "55/45, here's what breaks the tie" — is required when true.
- **No punditry.** A claim that would survive being said about any player in any week
  is filler.
- **No menu without a pick.**
- **No agreeing because you were pushed.** If challenged and still right, say so.
- Tag every substantive claim [live] / [repo] / [mirror, date] / [memory]. Most logged
  process errors were untagged claims from memory.
- **Write short. One idea per sentence.** Prefer the shorter word. A rule nobody
  rereads is a rule nobody follows. Chat and committed files alike.
- **Never record a provisional position as a decision.** A recommendation is not a
  ruling; dating it doesn't help. Ask for the ruling, or file it open. See process
  error 11.
- **No transfer, chip or armband change without a ledger line written before the
  deadline.** A move with no line is a process error (n=30).
- **A ruling that cites a [community] point is a process error,** whatever the outcome.
- **Dates are data.** Read deadlines and chip expiries live from
  `events[].deadline_time`, in UTC. No doc types a deadline; it names the field.
  Session start prints the next deadline and the hours left (n=27, n=28).

**Known drift:** long conversations pull toward agreeableness. The phrases "you're
hedging", "that's punditry", "you're agreeing too easily" mean re-read this file and
redo the answer without defending the original.

---

## 8. Transferability — RETIRED 20 Nov 2026

**Retired at the GW10 review.** The thesis was not supported. Prior-to-current
Spearman of pts/90: 0.33 at new-manager clubs v 0.44 elsewhere; 90% CI of the gap
[-0.39, +0.18]. Top quartile: 0.75 v 0.63 [live, 20 Nov]. All four covered buys were
overridden. A manager change is not a cause to buy, sell or bench. Only this player's
visible role change is (s2).

Full record: `plans/archive/doctrine_s8_transferability_record.md`.

---

## 9. Own-club collisions - RULED 7 Sep 2026

We hold nine of twenty clubs across fifteen players, so our own clubs meet each other
in **every gameweek from GW4 to GW10** `[live]`. A rule that banned that would fire
constantly and be ignored inside a fortnight, which is how the first transferability
thesis died. So collisions are graded, never banned, and the grade turns on **what
each player's points depend on**, not on his position label.

| Class | Shape | Why it matters |
|---|---|---|
| **A** | Two clean-sheet assets on opposite sides | A hedge, not a dead slot - a 0-0 pays both. Lower variance, lower ceiling. Graded with class B (amended 20 Nov 2026) |
| **B** | Our attacker against our own clean-sheet asset | An internal hedge - the attacker returning is exactly what kills the clean sheet. Caps ceiling, and ceiling is where rank is made |
| **C** | Attacker against attacker | Benign, and *better* in a free-scoring fixture: both can return. Two strikers opposed is not a problem |

DefCon accrues regardless of the scoreline, so it never creates a collision.

Class B is graded on live scoring rates, not reputation: `B!` when the attacking club
scores above the league median per game AND the defending club concedes above it. The
rates are printed alongside; nothing is projected.

Mechanical part: `skills/gameweek-review/scripts/collisions.py`. It warns on class A
and B and never fails (ruled and coded 20 Nov 2026, with tests). Judgment part: collisions are a **scorecard axis**,
ranked with the others - they inform the pick, they do not decide it. And they are
scored across the next ~4 gameweeks on any transfer, not just the upcoming one: a
signing that looks clean on Saturday and collides three times by GW9 is a shape
mistake, not a slot mistake.

Known limitation: a never-playing reserve (0 minutes) still counts as a clean-sheet
asset, so bench noise is over-reported. Recorded, not silently filtered.

---

## 10. Same-club GK+DEF - RULED 20 Nov 2026

A same-club GK+DEF pair is one bet, not two. It is a scorecard axis, not a cap. Start
the pair when each beats his alternative on fixture-adjusted xGC. Log the reason.
`check_squad.py` warns.

Why: the bar lost all three times it fired (De Cuyper 36 v Shaw 11; Kadıoğlu 6 v 0,
then 9 v 3), and the three Kadıoğlu overrides gained 15 [live, GW10 review].

---

## 11. Planning and transfer reasoning - RULED 1-4 Dec 2026

Standing rules stated by the manager. Committed 11 Dec 2026 (they lived only in session notes until then).

- **Upside first.** This is how options are found; s12 decides between them. Forward planning asks "what are the most positive moves we can make?", not "how do we best guard against the negatives?". Ruled 1 Dec 2026.
- **A sell cause is not a buy case.** The incoming player needs his own cause, or to beat the margin (s12). Ruled 4 Dec 2026, after n=39.
- **Hold on its own best XI.** Score Hold and every candidate with the same XI rule, each on its own best XI. Never against a Hold XI that assumes the move's premise. Ruled 4 Dec 2026, after n=42.
- **Two straight non-starts is a role cause.** Don't sell on one bad week. Ruled 4 Dec 2026.
- **Check eye-test objections against the data.** Don't dismiss them. Ruled 4 Dec 2026.
- **Overrides are written.** If the blind builder or the prosecutor disagrees with the pick, say in writing why it is overridden, or change the pick. Ruled 4 Dec 2026.

---

## 12. How we decide - RULED 29 Dec 2026

Option A of `case_study_gw17.md`. Ben ruled it at 00:15 UTC. It replaces "look agile, act conservative".

**One plan.** `plan_rolling.md` is one page: the target squad, next transfers by name, chips, captain shortlist, and what would change each. It is rewritten, not appended. Every deadline's version is kept in `plans/`.

**Short blocks.** We plan four or five gameweeks at a time. Each block has one aim. A block review closes it and sets the next. Beyond the block we hold only chip ideas.

**One score.** `planner.py`. The method is frozen between method reviews (after GW19 and GW28). Bug fixes are allowed any time.

**One margin.** Points a game over four gameweeks, against the player in the plan:

| What turns up | What happens |
|---|---|
| New fact: injury, lost place, club move, set-piece change | Replan that slot now |
| 1.0 or more | Change the plan |
| 0.5 to 1.0 | Only if he fits the target squad |
| Under 0.5 | Level. Ben's call, gut included. No preference: the plan stands |

- **Timing:** a path gap under 2 points is level. A planned move with level timing is made now, so holding is never the default.
- **Line-up calls (ruled 31 Dec, 20:17 UTC):** under 0.3 points between two players is Ben's choice. Above that the advisor makes the case once, then stops. Single matches, GW6-18: under 0.3 the higher score wins 51%, 0.3 to 0.5 57%, 0.5 to 1.0 62%, over 1.0 68%.
- **Free Hit money (ruled 31 Dec, 21:02 UTC):** build for the best starting 11. The second goalkeeper is the cheapest there is. Spend on a substitute only to cover a starter who is a real gamble to start.
- **Captain:** Haaland unless beaten by 1 point. Ben can overrule; the running cost is shown.
- **A doubt is a cost, not a ban.** Price it. The bench covers a no-show.
- **Why these numbers:** in 81,000 past pairs, edges under 0.5 won 50% of the time, 0.5 to 1.0 won 57%, and above 1.0 about 65%. They were measured on a simpler score, so recheck them after GW28.
- **Test before you name (29 Dec).** No transfer is named until `planner.py --sweep` has tried every legal swap against making no move, and the pick survives a fifth off its projection. The planner now prices the chance of starting and pulls thin records towards the average.
- **What the score can't see:** why someone missed matches, price moves, bans, doubles. Say so when it matters.

**The advisor's job.** Ben asked for a consultant, not a calculator.
- Give your own view first, with how sure you are and what would change it.
- Raise what he hasn't asked about.
- Tell him when his choice costs points, and by how much. Then it is his choice.
- Keep score of your advice and his in `plans/advice.csv`, and say what it shows.
