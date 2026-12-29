# How the FPL project plans and decides - design

Approved by Ben, 29 Dec 2026, 00:15 UTC: "I would certainly prefer option A. I would like to get it locked in now." Evidence: `docs/case_study_gw17.md`.

**Why.** Top 100k or better, without evenings where the pick changes four times. Ben wants the setup repeatable and consistent, plans he can look back at, short planning blocks with a re-evaluation, and an advisor whose own judgement drives the work.

**Goals.** Any new session reaches the same answer from the same facts. A plan several weeks deep that moves only for good reasons. A clear view given first, then his decision.
**Not goals.** Automatic transfers. A better prediction model. More rules.
**Failure looks like.** A plan nobody reads, holding by default, agreeing because he pushed, or method changes mid-week.

**Approaches.** A, plan first (picked). B, follow the top score each week: keeps switching between level options. C, Ben picks and the review checks: no protection on captaincy.

**Parts.**
| Part | Where |
|---|---|
| The plan, one page | `docs/plan_rolling.md` |
| Past plans, block reviews, advice record, projections | `plans/` |
| How we decide: blocks, score, margin, captain, advisor's job | `docs/doctrine.md` s12 |
| The five jobs and the brief's format | `skills/gameweek-review/SKILL.md` |
| Shared facts, the score, legality, grading | `fpl_state.py`, `planner.py`, `check_squad.py`, `grade.py` |

**My calls, not Ben's.** Blocks of GW18-19, 20-23, 24-28, 29-33, 34-38. A path gap under 2 points is level. Level timing means make the planned move now. The plan keeps its old file name so the Project instructions still work. A second-opinion agent runs only for chips, Wildcards and the first gameweek of a block.

**Check after GW28.** Do the margins hold on the planner's own projections? Has the advice record earned its place?
