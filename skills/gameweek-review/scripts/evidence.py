#!/usr/bin/env python3
"""The evidence pack: raw player and team numbers for the brief. No opinions, no projection.

evidence.py [names...]      our 15 plus any names (Name or Name:CLUB)
evidence.py --pool 12       also the best unowned regular starters per position on last-six xGI
Every rate is shown for the season and the last six, so a trend is visible (n=67).
Home and away are shown for context. Tested 29 Dec 2026: a player's own split predicts his next
match slightly WORSE than his season rate with a standard home boost. Never use a split alone.
"""
import argparse
import os
import statistics as S
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fpl_state as F

DEFCON = {1: 999, 2: 10, 3: 12, 4: 12}


def per90(rows, key):
    m = sum(r["minutes"] for r in rows)
    return sum(float(r[key] or 0) for r in rows) / m * 90 if m else 0.0


def player_line(e, hist):
    """dict of season / last-six / home / away numbers from an element-summary history."""
    st = [h for h in hist if h["starts"]]
    l6 = hist[-6:]
    x = "expected_goal_involvements"
    return dict(starts=len(st), mins6=round(S.mean(h["minutes"] for h in l6)) if l6 else 0,
                pts=per90(hist, "total_points"), pts6=per90(l6, "total_points"),
                xgi=per90(hist, x), xgi6=per90(l6, x),
                xgi_h=per90([h for h in hist if h["was_home"]], x), xgi_a=per90([h for h in hist if not h["was_home"]], x),
                returns=sum(h["goals_scored"] + h["assists"] for h in hist), xgi_total=sum(float(h[x]) for h in hist),
                defcon=sum((h["defensive_contribution"] or 0) >= DEFCON[e["element_type"]] for h in st) / len(st) if st else 0)


def team_table(elements, hist, fixtures):
    """{team: {'for': [(gw, xg, home)], 'against': [...]}} from players who played 90."""
    against = {}
    for e in elements:
        for h in hist.get(e["id"], []):
            if h["minutes"] >= 90:
                against.setdefault(e["team"], {})[h["fixture"]] = (h["round"], float(h["expected_goals_conceded"]), h["was_home"])
    t = {e["team"]: {"for": [], "against": []} for e in elements}
    for f in fixtures:
        for me, opp, home in ((f["team_h"], f["team_a"], True), (f["team_a"], f["team_h"], False)):
            if f["id"] in against.get(me, {}):
                t[me]["against"].append(against[me][f["id"]])
            if f["id"] in against.get(opp, {}):
                g, xg, _ = against[opp][f["id"]]
                t[me]["for"].append((g, xg, home))
    return t


def avg(rows, last=0, home=None):
    r = sorted(x for x in rows if home is None or x[2] == home)[-last:]
    return S.mean(x[1] for x in r) if r else 0.0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*")
    ap.add_argument("--pool", type=int, default=0)
    a = ap.parse_args()
    s = F.load()
    E = {e["id"]: e for e in s["b"]["elements"]}
    T = {t["id"]: t["short_name"] for t in s["b"]["teams"]}
    fx = F.get("fixtures/")
    ids = {i for i, e in E.items() if e["starts"] >= 3} | set(s["own"])
    with ThreadPoolExecutor(12) as ex:
        H = dict(zip(ids, ex.map(lambda i: F.get(f"element-summary/{i}/")["history"], ids)))
    tt = team_table([E[i] for i in ids], H, fx)

    print("TEAMS, xG a match: for season/last six/home/away | against season/last six/home/away")
    for t in sorted(tt, key=lambda t: -avg(tt[t]["for"], 6)):
        f, g = tt[t]["for"], tt[t]["against"]
        print(f"  {T[t]}  {avg(f):.2f} {avg(f, 6):.2f} {avg(f, home=True):.2f} {avg(f, home=False):.2f} | "
              f"{avg(g):.2f} {avg(g, 6):.2f} {avg(g, home=True):.2f} {avg(g, home=False):.2f}")

    pick = list(s["own"])
    for n in a.names:
        w, _, c = n.partition(":")
        m = [i for i in ids if E[i]["web_name"] == w and (not c or T[E[i]["team"]] == c)]
        print(f"NOT FOUND or under 3 starts: {n}") if not m else pick.append(max(m, key=lambda i: E[i]["minutes"]))
    if a.pool:
        for k in (2, 3, 4):
            r = [i for i in ids if E[i]["element_type"] == k and i not in pick and E[i]["status"] in "ad"
                 and sum(h["starts"] for h in H[i][-4:]) >= 3]
            pick += sorted(r, key=lambda i: -per90(H[i][-6:], "expected_goal_involvements"))[:a.pool]

    print("\nPLAYERS: starts, mins last six | pts/90 season>last six | xGI/90 season>last six (home/away) | returns v xGI | DefCon a start | pens, corners | yellows | next 4: opponent, FDR, their xG against last six")
    for i in dict.fromkeys(pick):
        e, p = E[i], player_line(E[i], H[i])
        nx = []
        for f in sorted((f for f in fx if f["event"] and f["event"] >= s["gw"] and e["team"] in (f["team_h"], f["team_a"])), key=lambda f: f["event"])[:4]:
            home = f["team_h"] == e["team"]
            o = f["team_a"] if home else f["team_h"]
            nx.append(f"{T[o]}({'h' if home else 'a'}){f['team_h_difficulty'] if home else f['team_a_difficulty']} {avg(tt[o]['against'], 6):.1f}")
        print(f"  {'*' if i in s['own'] else ' '}{e['web_name']}[{T[e['team']]}] {e['now_cost']/10} {e['selected_by_percent']}% {e['status']}"
              f"{'' if e['chance_of_playing_next_round'] in (None, 100) else ' ' + str(e['chance_of_playing_next_round']) + '%'} | "
              f"{p['starts']}, {p['mins6']} | {p['pts']:.1f}>{p['pts6']:.1f} | {p['xgi']:.2f}>{p['xgi6']:.2f} ({p['xgi_h']:.2f}/{p['xgi_a']:.2f}) | "
              f"{p['returns']} v {p['xgi_total']:.1f} | {p['defcon']:.0%} | {e['penalties_order'] or '-'}, {e['corners_and_indirect_freekicks_order'] or '-'} | {e['yellow_cards']} | {'; '.join(nx)}")


if __name__ == "__main__":
    main()
