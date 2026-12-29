# Case study, GW1 to GW17 - short version

Built 29 Dec 2026. Full version with charts: https://claude.ai/artifact/KFktdirXXDSTWJt83u35sS
Status: option A RULED by the manager, 29 Dec 2026 00:15 UTC. All points [live, 28-29 Dec]; decisions [repo].

## Where the points went

Sample: 300 managers, 50 at each rank level. Team = XI points without the armband. Captain = the extra points from the armband.

| Group | Total | Team | Captain | Hits | GW1-3 | Since GW4 |
|---|---|---|---|---|---|---|
| Ben | 1,120 | 1,000 | 111 | 0 | 204 | 916 |
| Top 1k | 1,205 | 1,058 | 138 | 0 | 234 | 971 |
| ~10k | 1,161 | 1,021 | 132 | 0 | 232 | 930 |
| ~50k | 1,134 | 996 | 129 | 1 | 220 | 914 |
| ~100k | 1,120 | 984 | 128 | 1 | 220 | 900 |

- Team points beat 46 of 50 managers around 100k. Captain points beat 2 of 50.
- Haaland every week = 126. The four departures (GW4 Palmer, GW11 and GW12 N.Jackson, GW14 Wirtz) cost 15. None gained.
- Free transfers gained 8.4 points each over four GWs (100k group 5.7, top 1k 7.5).

## What was missed

- B.Fernandes: +15, +21, +28 over four GWs from GW11, GW13, GW14 (overlapping windows). The blind builder proposed him in GW13 and GW14. No rejection reason was saved.
- `check_squad.py` tests now_cost against 100.0 and ignores team growth. It failed an affordable Fernandes squad in GW14 (100.4) and almost certainly in GW13. Logged 27 Nov, still live on main.
- Saka -> Mbeumo, GW8: 6 points v Tavernier 24, Odegaard 22.
- Calafiori held under "no cause, no sale": 7 points in GW14-17.
- Joao Pedro, GW17: 17 v Thiago 2.

## How much a projected edge is worth

81,000 same-position pairs of regular starters, four-GW windows from GW6 to GW14. Score = half shrunk points per 90, half expected-goals points, times fixtures.

| Edge, points a game | Preferred player scored more |
|---|---|
| under 0.5 | 50% |
| 0.5 to 1.0 | 57% |
| 1.0 to 1.5 | 64% |
| 1.5 and over | 65-67% |

GW18's four picks were about 0.2 points a game apart. That is a tie.

## Other tests

- Rank correlation with points over the next four GWs: attackers' ownership 0.32, blend 0.24; defenders' last four games 0.30; fixture rating alone 0.02.
- Bench points against a perfect XI: Ben 108, every group 100-108. Normal. Do not add rules for it.
- Holds: Ben 4 blank weeks outside the Wildcard; top 1k 5-6. He does not hold too often.
- One of 14 free-transfer signings was named as a target in the plan beforehand (Muharemovic).

## The three options (A ruled)

Option A, plan first (recommended). B: follow the top score each week. C: manager picks, review checks.

1. One plan page, rewritten weekly: target squad 4-6 GWs out, next 2-3 transfers by name, chip weeks, captain shortlist, what would change each.
2. One score: planner.py, frozen between set reviews (after GW19 and GW28).
3. One margin: new fact -> replan the slot. 1.0+ a game over four GWs -> change the plan. 0.5-1.0 -> only if it fits the target squad. Under 0.5 -> level, manager's call; no preference means the plan stands.
4. Captain by the same score each week. Haaland unless beaten by 1.0+. Manager can overrule; running cost shown.
5. Manager's player reads are taken before the pick and checked against the data.
6. Lessons become a code check or a rule, or are closed. The log tracks points lost.

## Limits

Groups are picked by today's rank, so part of the captaincy gap is luck. The margin test used a simpler score than the planner. Small samples: four captaincy changes, 14 transfers. Two XI-rule tests disagree, so leave that rule alone.
