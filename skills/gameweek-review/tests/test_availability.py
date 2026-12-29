import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import availability as A

rows = lambda s: [{"starts": int(c == "S")} for c in s]


def test_ever_present_is_near_certain():
    assert A.start_chance(rows("S" * 17)) > 0.9


def test_bench_player_is_not_treated_as_a_starter():
    assert A.start_chance(rows("S---S---b---S-b-b")) < 0.35


def test_recent_starts_count_more_than_old_ones():
    assert A.start_chance(rows("-----SSS")) > A.start_chance(rows("SSS-----"))


def test_no_history_is_zero():
    assert A.start_chance([]) == 0.0


def test_thin_record_moves_towards_average_and_long_one_barely_moves():
    thin, full = A.trust(7.3, 505, 4.0), A.trust(7.3, 1500, 4.0)
    assert thin < full < 7.3 and thin < 5.6


def test_match_not_yet_played_is_not_a_missed_start():
    r = [{"starts": 1, "fixture": n} for n in range(17)] + [{"starts": 0, "fixture": 17}]
    fx = [{"id": n, "finished_provisional": n < 17} for n in range(18)]
    assert A.start_chance(A.finished_only(r, fx)) > 0.9


def test_doubt_is_a_cost():
    assert A.expected(5.0, 0.5) < 4.0 < A.expected(5.0, 1.0)
