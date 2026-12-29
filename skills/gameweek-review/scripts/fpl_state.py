"""The facts every script shares: real squad, free transfers, selling prices, margins.

Written 29 Dec 2026. Before this each session derived them by hand and got them wrong
(process errors n=24, n=38) and check_squad.py compared prices with 100.0m, which
failed an affordable B.Fernandes squad in GW14.
"""
import json
import urllib.request

try:
    import requests
    SESSION = requests.Session()    # one connection, about ten times faster in bulk
except ImportError:
    SESSION = None

API = "https://fantasy.premierleague.com/api/"
ENTRY = 50930
LEVEL, CLEAR = 0.5, 1.0     # points a game over four gameweeks; case_study_gw17.md
CAPTAIN_EDGE = 1.0          # single points needed to leave Haaland
KEEP = ("wildcard", "freehit")


def get(path):
    if SESSION:
        r = SESSION.get(API + path, timeout=45, headers={"User-Agent": "Mozilla/5.0"})
        r.raise_for_status()
        return r.json()
    req = urllib.request.Request(API + path, headers={"User-Agent": "Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(req, timeout=45).read())


def chip_events(chips, *names):
    return {c["event"] for c in chips if c["name"] in names}


def free_transfers(current, chips, gw):
    """Free transfers for `gw`. One a week from GW2, max 5. A Wildcard or Free Hit week keeps the saved ones and adds none."""
    used, keep, ft = {c["event"]: c["event_transfers"] for c in current}, chip_events(chips, *KEEP), 1
    for g in range(2, gw):
        ft = ft if g in keep else min(5, max(0, ft - used.get(g, 0)) + 1)
    return ft


def squad_event(chips, last):
    """The gameweek whose picks are the REAL squad. A Free Hit team lasts one week."""
    return last - 1 if last in chip_events(chips, "freehit") else last


def purchase_prices(transfers, chips):
    fh = chip_events(chips, "freehit")
    return {t["element_in"]: t["element_in_cost"]
            for t in sorted(transfers, key=lambda t: t["time"]) if t["event"] not in fh}


def sell_price(now, bought):
    return bought + (now - bought) // 2 if now > bought else now


def over_budget(new, own, now, sell, bank):
    """Tenths of a million over what we can spend. Zero or less is affordable."""
    return sum(now[i] for i in new if i not in own) - sum(sell[i] for i in own if i not in new) - bank


def verdict(edge):
    e = round(edge, 2)
    if e >= CLEAR:
        return "CHANGE"
    if e >= LEVEL:
        return "ONLY IF IT FITS THE TARGET SQUAD"
    return "LEVEL" if e > -LEVEL else "WORSE"


def captain(scores):
    """scores: [(name, points)]. Haaland keeps it unless beaten by CAPTAIN_EDGE."""
    best, h = max(scores, key=lambda s: s[1]), dict(scores).get("Haaland")
    return best[0] if h is None or round(best[1] - h, 2) >= CAPTAIN_EDGE else "Haaland"


def availability(status, chance):
    if status in "isun":
        return "fail"
    return "warn" if status == "d" or (chance is not None and chance < 100) else "ok"


def load():
    """Live state for the next deadline. Money in tenths."""
    b, h = get("bootstrap-static/"), get(f"entry/{ENTRY}/history/")
    gw = next((e["id"] for e in b["events"] if e["is_next"]), 39)
    last = max(c["event"] for c in h["current"])
    pk = get(f"entry/{ENTRY}/event/{squad_event(h['chips'], last)}/picks/")
    now = {e["id"]: e["now_cost"] for e in b["elements"]}
    start = {e["id"]: e["now_cost"] - e["cost_change_start"] for e in b["elements"]}
    tr = get(f"entry/{ENTRY}/transfers/")
    buy, own = purchase_prices(tr, h["chips"]), [p["element"] for p in pk["picks"]]
    return dict(b=b, gw=gw, own=own, now=now, history=h, transfers=tr, picks=pk,
                sell={i: sell_price(now[i], buy.get(i, start[i])) for i in own},
                bank=pk["entry_history"]["bank"], ft=free_transfers(h["current"], h["chips"], gw))


if __name__ == "__main__":
    s = load()
    n = {e["id"]: e for e in s["b"]["elements"]}
    ev = next(e for e in s["b"]["events"] if e["id"] == s["gw"])
    print(f"GW{s['gw']} | deadline {ev['deadline_time']} | bank {s['bank']/10} | free transfers {s['ft']} | "
          f"chips used {', '.join(c['name'] + ' GW' + str(c['event']) for c in s['history']['chips'])}")
    for i in s["own"]:
        e = n[i]
        print(f"  {e['web_name']:15s} sells {s['sell'][i]/10:<5} status {e['status']} "
              f"{e['chance_of_playing_next_round'] if e['chance_of_playing_next_round'] is not None else ''} "
              f"yellows {e['yellow_cards']} {e['news'][:60]}")
