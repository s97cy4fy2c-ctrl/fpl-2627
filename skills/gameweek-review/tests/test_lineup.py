import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import lineup as L

POS = {1: 1, 2: 1, **{i: 2 for i in range(3, 8)}, **{i: 3 for i in range(8, 13)}, **{i: 4 for i in range(13, 16)}}
IDS = list(POS)
S = {1: 4, 2: 3, 3: 4.7, 4: 4.6, 5: 4.3, 6: 4.1, 7: 2, 8: 5, 9: 4.8, 10: 4.7, 11: 4.4, 12: 4.3, 13: 6, 14: 4.9, 15: 4.7}


def test_best_xi_is_legal_and_leaves_out_the_lowest():
    xi = L.best(IDS, S, POS)
    assert len(xi) == 11 and L.legal(xi, POS) and 6 not in xi and 12 not in xi


def test_close_calls_cross_positions():
    xi = L.best(IDS, S, POS)
    pairs = {(a, b) for _, a, b in L.close(IDS, xi, S, POS)}
    assert (11, 12) in pairs and (11, 6) in pairs


def test_keeper_only_swaps_with_keeper():
    xi = L.best(IDS, S, POS)
    assert all((POS[a] == 1) == (POS[b] == 1) for _, a, b in L.close(IDS, xi, S, POS, 9))


def test_bench_has_keeper_first_then_best_outfielder():
    xi = L.best(IDS, S, POS)
    assert L.bench(IDS, xi, S, POS)[:2] == [2, 12]


def test_average_skips_missing():
    assert L.average(4, None, 5) == 4.5


def test_consensus_does_not_reward_a_missing_low_source():
    t = {"a": {"low": 4, "high": 6}, "b": {"low": 3, "high": 5}, "c": {"high": 5.5}}
    c = L.consensus(t)
    assert abs(c["a"] - 5) < .01 and abs(c["b"] - 4) < .01 and abs(c["c"] - 4.5) < .01
