import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import evidence as V


def row(gw, mins=90, xgi="0.5", home=True, pts=5, dc=12, fixture=None, xgc="1.0"):
    return dict(round=gw, minutes=mins, starts=1, total_points=pts, expected_goal_involvements=xgi, was_home=home,
                goals_scored=1, assists=0, defensive_contribution=dc, fixture=fixture or gw, expected_goals_conceded=xgc)


def test_player_line_splits_season_last_six_home_and_away():
    h = [row(g, xgi="0.2", home=False) for g in range(1, 5)] + [row(g, xgi="0.8") for g in range(5, 11)]
    p = V.player_line({"element_type": 3}, h)
    assert round(p["xgi6"], 2) == 0.80 and round(p["xgi"], 2) == 0.56
    assert round(p["xgi_h"], 2) == 0.80 and round(p["xgi_a"], 2) == 0.20
    assert p["defcon"] == 1 and p["returns"] == 10


def test_team_xg_for_is_the_opponents_xg_against():
    el = [{"id": 1, "team": 1}, {"id": 2, "team": 2}]
    h = {1: [row(1, fixture=7, xgc="0.4")], 2: [row(1, fixture=7, home=False, xgc="2.1")]}
    t = V.team_table(el, h, [{"id": 7, "team_h": 1, "team_a": 2}])
    assert V.avg(t[1]["for"]) == 2.1 and V.avg(t[1]["against"]) == 0.4
    assert V.avg(t[2]["for"], home=False) == 0.4


def test_no_minutes_is_zero_not_a_crash():
    assert V.per90([row(1, mins=0)], "total_points") == 0
