import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import grade as G

T = {i: t for i, t in zip(range(1, 16), [1, 1, 2, 2, 2, 2, 2, 3, 3, 3, 3, 3, 4, 4, 4])}

def test_perfect_xi_obeys_formation():
    pts = {i: 1 for i in T}; pts.update({1: 9, 2: 8, 13: 10, 14: 10, 15: 10})
    assert G.perfect_xi(list(T), pts, T) == 9 + 30 + 7      # one keeper only

def test_window_gain_stops_at_the_last_played_week():
    live = {3: {1: 2, 2: 5}, 4: {1: 1, 2: 6}}
    assert G.gain(live, 2, 1, 3, last=4) == 8

def test_rank_correlation():
    assert round(G.spearman([1, 2, 3], [10, 20, 30]), 3) == 1
    assert round(G.spearman([1, 2, 3], [30, 20, 10]), 3) == -1
