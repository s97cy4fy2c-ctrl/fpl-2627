# GW18 ruling

- 2026-12-29 00:52 UTC - STATED INTENT, not yet done in the app. Ben: "I would prefer to try and fit in Pedro and Thiago both, though I know that's a risk." His reason: Coventry have leaked points to opposing strikers.
- Eye test checked [live]: Coventry have allowed 2.21 xG a match in the last six, second worst. Strikers scored against them in GW10, 11, 12, 15 (N.Jackson 3) and 17 (João Pedro 3). Evanilson blanked in GW16. Supported.
- Best way to fund it [live, planner, no Wildcard, to GW26]: N.Jackson -> João Pedro and Tavernier -> Hinshelwood. Bank 0.0. Against no transfer: -0.8 at a 50% start chance, -0.2 at 75%, +0.4 if fit. LEVEL. Calafiori -> Elvedi as the second move costs 2.9.
- Team: Trafford; De Cuyper, Silva, Muharemović; Barnes, Ødegaard, Groß, Hinshelwood; Haaland (C), João Pedro, Thiago. Bench Leno; 1 Wirtz, 2 Calafiori, 3 Hall. Vice Barnes. No chip.
- Condition: wait for João Pedro's news. If he is ruled out or unlikely, make no transfer and play N.Jackson and Tavernier. Prices next move after the deadline [live], so waiting costs nothing.
- Risks: João Pedro's knee (scan reported clear, rest needed, doubt for Ipswich [community, 28 Dec]). Hinshelwood: one preview starts him, one benches him [community, 28-29 Dec], and Spurs v Brighton kicks off after the deadline.
- 2026-12-29 15:40 UTC - FINAL CALL, RECOMMENDATION ONLY. Ben has not confirmed. GO on his plan: N.Jackson -> João Pedro, Tavernier -> Hinshelwood. Team, bench order, captain and vice as above.
  - João Pedro still 75% [live 15:31]. Scan reported clear; whether he plays is unclear, and no further Alonso update is coming before the deadline [community, 29 Dec]. Not ruled out, so the "no transfer" condition is not met. Both moves v no transfer: -0.2 at 75%, -0.8 at 55%. LEVEL, so Ben's preference decides.
  - Haaland: Maresca hinted at resting him at Everton [community, 28 Dec]. All seven predicted line-ups checked today start him [community]. At a 65% start chance he scores 5.3 v Barnes 5.2. Captain stays Haaland; vice Barnes matters more than usual.
  - No other flags on the 15 [live 15:31].
- 2026-12-29 15:55 UTC - RECOMMENDATION CHANGED, NOT RULED. At 15:46 Ben said he is unsure and asked what to do; his preference for both had decided a level call. New recommendation: ONE move, Tavernier -> Hinshelwood. Keep N.Jackson and Thiago. Bank 0.9. Carry 1 free transfer, so 2 in GW20: Thiago -> João Pedro then, once he has shown he is fit.
  - Planner at a 50% start chance, against no transfer [live 15:50]: Hinshelwood only +0.4; João Pedro and Hinshelwood -0.9; Maddison for Tavernier -0.5; Van Hecke for Calafiori 0.0; Calvert-Lewin for Thiago -1.9.
  - João Pedro is projected to rise tonight [live]; the 0.9 in the bank covers it. He can also go in the GW19 Free Hit, because Chelsea play before that deadline.
  - Team: Trafford; De Cuyper, Silva, Muharemović; Barnes, Ødegaard, Groß, Hinshelwood; Haaland (C), N.Jackson, Thiago. Bench Leno; Wirtz, Calafiori, Hall. Vice Barnes.
- 2026-12-29 16:00 UTC - RECOMMENDATION: NO TRANSFER. NOT RULED. At 15:51 Ben challenged Hinshelwood: 16 points last week and little since GW7. Checked [live]: he is right. 5 starts all season; GW8-16 gave 1,1,1,1,0,3,1,2,2. Recent chances are good (0.71 xGI/90 over his last four starts, Tavernier 0.28), but against weak sides. The planner's +0.4 depends on full trust in 505 minutes: cut his rate by 20% and it is -1.9.
  - Team: Trafford; De Cuyper, Silva, Muharemović; Barnes, Tavernier, Ødegaard, Groß; Haaland (C), N.Jackson, Thiago. Bench Leno; Wirtz, Hall, Calafiori. Vice Barnes. 3 free transfers in GW20.
  - For the next method review: the planner over-trusts players with few starts. Every named buy needs a "20% worse" rerun until then.


## 15:57 UTC, 29 Dec - full-market check (Ben asked whether all reasonable options were explored). STILL NOT RULED.
Before this only about a dozen named players had been tested. Now tested: all 886 legal affordable single swaps, 45,542 two-player combinations (top 25 per slot plus cheapest 3), each scored raw and with small samples pulled towards the position average.
- Best single swap tonight +0.5 raw / +0.4 cautious (Calvert-Lewin in). Best pair +1.0 / +0.7.
- To GW26 v no transfer (raw / cautious): Thiago>Joao Pedro +0.6 / +0.2 (at 50% start), Calafiori>Van Hecke 0.0 / 0.0, Hinshelwood +0.4 / -0.2, Bogle for Calafiori -0.4 / -0.4, Calvert-Lewin for Thiago -1.9 / -0.7, Wirtz>Mbeumo -3.4 / -3.0.
- Nothing clears the 0.5 pt/game margin. RECOMMENDATION UNCHANGED: NO TRANSFER.
- Process error to log: a name was recommended before the market was swept and before a small-sample test. Method review: make both automatic in planner.py.


## 16:11 UTC, 29 Dec - Planner fixed, advice rerun. STILL NOT RULED.
- The planner had assumed every player starts. Fixed on main (1f58e70), replayed over GW6-17.
- Rerun over all 886 swaps: nothing survives the fifth-worse test. Thiago>Calvert-Lewin +0.6 / -1.7, Wirtz>Gibbs-White +0.3 / -3.1, Thiago>Joao Pedro -0.1 / -1.3. Hinshelwood is 29th for GW18.
- RECOMMENDATION UNCHANGED: NO TRANSFER. Same XI: Trafford; De Cuyper, Silva, Muharemovic; Barnes (V), Tavernier, Odegaard, Gross; Haaland (C), N.Jackson, Thiago. Bench: Leno; Wirtz, Hall, Calafiori.
- Palmer checked at 15:59: no route, -4 to -7 to GW26.
- Best squad for GW18-20 at our budget beats ours by about half a point in GW18.
- FPL Scout Selection GW18 read. Differs from our XI: B.Fernandes (C), Rogers, Rashford, Schade, Ajer, Hall.


## 16:23 UTC, 29 Dec - Hall v our three starting defenders. STILL NOT RULED.
FPL Scout starts Hall from every defender in the league. The advisor waved that away because Scout has a wider choice; Ben pointed out that makes it stronger evidence, not weaker. He is right. Settled with outside projections instead (planner / FPL Brain / Solio):
Muharemovic 4.3 / 4.66 / 5.00; Silva 4.6 / 4.60 / 4.62; De Cuyper 4.5 / 4.09 / 4.44; Hall 3.8 / 4.15 / 4.36.
Newcastle clean sheet: our 24% is low, outside 30-33%. Hall stays on the bench. Withdrawn: the advice that Muharemovic is the one to drop for him.
For the review: when a source disagrees, look for a third source. Don't explain it away.


## 16:27 UTC, 29 Dec - Hall v the midfielders and forwards (4-3-3 option). STILL NOT RULED.
Planner / FPL Brain / Solio, then average: Barnes 4.6/5.22/5.26 (5.0); Thiago 3.9/5.33/5.40 (4.9); Tavernier 4.2/5.48/4.76 (4.8); Odegaard 4.3/4.95/4.80 (4.7); N.Jackson 4.0/5.23/4.72 (4.7); Gross 4.1/4.81/4.14 (4.4); Hall 3.8/4.15/4.36 (4.1); Wirtz 3.7/3.44/4.34 (3.8).
XI unchanged. BENCH ORDER CHANGED: Hall first, then Wirtz, then Calafiori.
CURRENT RECOMMENDATION: no transfer. Trafford; De Cuyper, Silva, Muharemovic; Barnes (V), Tavernier, Odegaard, Gross; Haaland (C), N.Jackson, Thiago. Bench: Leno; Hall, Wirtz, Calafiori.


## 16:35 UTC, 29 Dec - BEN'S RULING: HALL STARTS OVER TAVERNIER (overrides the advice)
XI (4-3-3): Trafford; De Cuyper, Silva, Muharemovic, Hall; Barnes, Odegaard, Gross; Haaland, N.Jackson, Thiago.
Bench, advised order: Leno; Tavernier, Wirtz, Calafiori.
Ruled by Ben: Hall in, Tavernier out. Not yet confirmed by him: no transfer, Haaland (C), Barnes (V), bench order, and that it is set in the app.
Advice was Tavernier: average of three projections 4.8 v 4.1, so about 0.7 against. To log in plans/advice.csv after the deadline: Ben Hall, advisor Tavernier (xi).


## 17:45 UTC, 29 Dec - deadline minus 15 check
Hall over Tavernier: RULED by Ben, 16:35. Live status: no flags on our 15.
Everything else (no transfer, Haaland C, Barnes V, bench Tavernier, Wirtz, Calafiori): UNCONFIRMED - recommendation only. Ben has not said it is set in the app.


## 19:32 UTC, 29 Dec - AS PLAYED
**As played [live, read after the deadline].** No transfer, no chip. 4-3-3.
Trafford; De Cuyper, Silva, Muharemović, Hall; Barnes (V), Ødegaard, Wirtz; Haaland (C), N.Jackson, Thiago. Bench: Leno; Groß, Tavernier, Calafiori. Bank 0.0. 3 free transfers next.

**Ben's own calls.** Hall started over Tavernier (ruled 16:35 UTC, about 0.7 against on three projections). Wirtz started over Groß (not discussed; seen in the app after the deadline, about 0.5 against on the same three).
**Advice followed.** No transfer, Haaland captain, Barnes vice.
**Never happened.** The two moves in the plan below. They were dropped at 15:55 and 16:00 UTC.
Full trail: branch `run-gw18`, `runs/gw18/ruling_gw18.md`.
