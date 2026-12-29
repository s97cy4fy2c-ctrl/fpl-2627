"""fpl_state: the facts every script shares. No network."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import fpl_state as F

USED = {1:0,2:0,3:1,4:2,5:1,6:1,7:0,8:1,9:1,10:0,11:0,12:1,13:1,14:2,15:0,16:2,17:1}
CUR = [{"event": g, "event_transfers": n} for g, n in USED.items()]
CHIPS = [{"name": "3xc", "event": 3}, {"name": "wildcard", "event": 7}, {"name": "bboost", "event": 14}]

def test_free_transfers_match_every_count_ben_confirmed():
    for gw, want in {8: 1, 12: 3, 14: 3, 15: 2, 16: 3, 17: 2, 18: 2}.items():
        assert F.free_transfers(CUR, CHIPS, gw) == want

def test_free_hit_keeps_saved_transfers_and_adds_none():
    cur = CUR + [{"event": 18, "event_transfers": 1}, {"event": 19, "event_transfers": 0}]
    assert F.free_transfers(cur, CHIPS + [{"name": "freehit", "event": 19}], 20) == 2

def test_cap_is_five():
    assert F.free_transfers([{"event": g, "event_transfers": 0} for g in range(1, 12)], [], 12) == 5

def test_real_squad_is_the_week_before_a_free_hit():
    assert F.squad_event([{"name": "freehit", "event": 19}], 19) == 18
    assert F.squad_event([{"name": "freehit", "event": 19}], 20) == 20
    assert F.squad_event([], 17) == 17

def test_sell_price_keeps_half_the_rise_and_all_of_the_fall():
    assert F.sell_price(159, 155) == 157
    assert F.sell_price(158, 155) == 156
    assert F.sell_price(60, 65) == 60

def test_purchase_prices_ignore_free_hit_buys():
    tr = [{"event": 7, "time": "a", "element_in": 1, "element_in_cost": 50},
          {"event": 19, "time": "b", "element_in": 1, "element_in_cost": 70}]
    assert F.purchase_prices(tr, [{"name": "freehit", "event": 19}])[1] == 50

def test_budget_uses_selling_prices_and_bank_not_100m():
    # GW14: a legal Fernandes squad that the old check failed at 100.4 v 100.0
    now, sell = {1: 78, 2: 116, 3: 60}, {1: 77, 3: 58}
    assert F.over_budget(new=[2, 3], own=[1, 3], now=now, sell=sell, bank=41) <= 0
    assert F.over_budget(new=[2, 3], own=[1, 3], now=now, sell=sell, bank=30) == 9

def test_verdicts_follow_the_margin():
    assert F.verdict(0.2) == "LEVEL"
    assert F.verdict(-0.4) == "LEVEL"
    assert F.verdict(0.5) == "ONLY IF IT FITS THE TARGET SQUAD"
    assert F.verdict(1.0) == "CHANGE"
    assert F.verdict(-0.7) == "WORSE"

def test_captain_stays_with_haaland_unless_beaten_by_a_point():
    assert F.captain([("Haaland", 6.0), ("Thiago", 6.9)]) == "Haaland"
    assert F.captain([("Haaland", 6.0), ("Thiago", 7.0)]) == "Thiago"
    assert F.captain([("Thiago", 5.0), ("Barnes", 4.0)]) == "Thiago"

def test_status_doubt_is_a_warning_not_a_ban():
    assert F.availability("d", 75) == "warn"
    assert F.availability("i", 0) == "fail"
    assert F.availability("s", 0) == "fail"
    assert F.availability("a", None) == "ok"
