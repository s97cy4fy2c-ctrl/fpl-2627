#!/usr/bin/env python3
"""Where the points went. Run after each gameweek, and with --peers at a block review.

grade.py [--gw N] [--proj plans/proj_gwN.json] [--advice plans/advice.csv] [--peers]
Prints: the week, captaincy v Haaland (running), bench v a perfect XI, each transfer's gain, the
advice scoreboard, how well the planner's projections did, and (--peers) you v managers near 10k and 100k.
"""
import argparse
import csv
import json
import os
import random
import statistics as S
import sys
import unicodedata
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fpl_state as F


def perfect_xi(ids, pts, pos):
    by = {k: sorted((pts.get(i, 0) for i in ids if pos[i] == k), reverse=True) for k in (1, 2, 3, 4)}
    best = 0
    for d in range(3, 6):
        for m in range(2, 6):
            f = 10 - d - m
            if 1 <= f <= 3 and len(by[2]) >= d and len(by[3]) >= m and len(by[4]) >= f:
                best = max(best, by[1][0] + sum(by[2][:d]) + sum(by[3][:m]) + sum(by[4][:f]))
    return best


def gain(live, new, old, gw, last, n=4):
    return sum(live[g].get(new, 0) - live[g].get(old, 0) for g in range(gw, min(gw + n - 1, last) + 1))


def spearman(x, y):
    def rank(v):
        o, r = sorted(range(len(v)), key=lambda i: v[i]), [0] * len(v)
        j = 0
        while j < len(o):
            k = j
            while k < len(o) and v[o[k]] == v[o[j]]:
                k += 1
            for q in range(j, k):
                r[o[q]] = (j + k - 1) / 2
            j = k
        return r
    a, b = rank(x), rank(y)
    ma, mb = S.mean(a), S.mean(b)
    d = (sum((p - ma) ** 2 for p in a) * sum((q - mb) ** 2 for q in b)) ** .5
    return sum((p - ma) * (q - mb) for p, q in zip(a, b)) / d if d else 0


def split(picks, live, last):
    """(XI points without the armband, extra captain points) over the season."""
    xi = cap = 0
    for g in range(1, last + 1):
        for p in picks[g]["picks"]:
            v = live[g].get(p["element"], 0)
            xi += v if p["multiplier"] else 0
            cap += v if p["multiplier"] > 1 else 0
    return xi, cap


def plain(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--gw", type=int, default=0)
    ap.add_argument("--proj", default="")
    ap.add_argument("--advice", default="")
    ap.add_argument("--peers", action="store_true")
    a = ap.parse_args()
    b = F.get("bootstrap-static/")
    E = {e["id"]: e for e in b["elements"]}
    ev = {e["id"]: e for e in b["events"]}
    team = {t["id"]: t["short_name"] for t in b["teams"]}
    last = a.gw or max(e["id"] for e in b["events"] if e["finished"])
    if not ev[last]["data_checked"]:
        print(f"GW{last} IS NOT FINAL. Bonus or late changes may still move these numbers.")
    live = {g: {x["id"]: x["stats"]["total_points"] for x in F.get(f"event/{g}/live/")["elements"]} for g in range(1, last + 1)}
    pos = {i: e["element_type"] for i, e in E.items()}
    h = F.get(f"entry/{F.ENTRY}/history/")
    cur = {c["event"]: c for c in h["current"]}
    pk = {g: F.get(f"entry/{F.ENTRY}/event/{g}/picks/") for g in range(1, last + 1)}
    nm = lambda i: E[i]["web_name"]
    c = cur[last]
    print(f"GW{last}: {c['points']} v average {ev[last]['average_entry_score']} | total {c['total_points']} | overall rank "
          f"{c['overall_rank']:,} (was {cur[last-1]['overall_rank']:,}) | value {c['value']/10}")

    hid = next(i for i, e in E.items() if e["web_name"] == "Haaland")
    run, left = 0, []
    for g in range(1, last + 1):
        cp = next((p["element"] for p in pk[g]["picks"] if p["multiplier"] > 1), None)
        if cp and cp != hid:
            d = live[g].get(cp, 0) - live[g].get(hid, 0)
            run += d
            left.append(f"GW{g} {nm(cp)} {d:+d}")
    print(f"CAPTAIN: leaving Haaland {run:+d} this season ({'; '.join(left) or 'never'})")

    ids = [p["element"] for p in pk[last]["picks"]]
    got = sum(live[last].get(p["element"], 0) for p in pk[last]["picks"] if p["multiplier"])
    if pk[last]["active_chip"] != "bboost":
        print(f"LINE-UP: {got}, perfect was {perfect_xi(ids, live[last], pos)}. About 6 short a week is normal at every rank.")

    skip = F.chip_events(h["chips"], "wildcard", "freehit")
    print("TRANSFERS, gain over four gameweeks:")
    for t in sorted(F.get(f"entry/{F.ENTRY}/transfers/"), key=lambda t: t["time"]):
        g = t["event"]
        if g in skip or g < last - 5 or g > last:
            continue
        k = min(4, last - g + 1)
        print(f"  GW{g} {nm(t['element_out'])} -> {nm(t['element_in'])} {gain(live, t['element_in'], t['element_out'], g, last):+d}"
              + ("" if k == 4 else f" ({k} of 4 played)"))

    def find(s):
        n, _, cl = s.partition(":")
        r = [i for i, e in E.items() if plain(e["web_name"]) == plain(n) and (not cl or team[e["team"]] == cl)]
        return max(r, key=lambda i: E[i]["minutes"]) if r else None

    if a.advice and os.path.exists(a.advice):
        tot = {}
        print("ADVICE SCOREBOARD (points v the other option):")
        for r in csv.DictReader(open(a.advice, encoding="utf-8")):
            g, x, y = int(r["gw"]), find(r["call"]), find(r["over"])
            if g > last or x is None or y is None:
                continue
            d = gain(live, x, y, g, last, 4 if r["kind"] == "transfer" else 1)
            key = (r["by"], "taken" if r["taken"] == "yes" else "not taken")
            tot.setdefault(key, []).append(d)
            print(f"  GW{g} {r['kind']}: {r['by']} said {r['call']} over {r['over']} {d:+d} ({key[1]})")
        for k, v in sorted(tot.items()):
            print(f"  {k[0]}, {k[1]}: {sum(v):+d} over {len(v)}")

    if a.proj and os.path.exists(a.proj):
        p = json.load(open(a.proj, encoding="utf-8"))
        if p["gw"] > last:
            sys.exit(f"PLANNER: GW{p['gw']} is not played yet")
        r = [(x[2], live[p["gw"]].get(x[0], 0)) for x in p["next"] if x[2] > 0]
        print(f"PLANNER: GW{p['gw']} rank correlation {spearman(*zip(*r)):.2f} over {len(r)} players; projected mean "
              f"{S.mean(x for x, _ in r):.2f}, actual {S.mean(y for _, y in r):.2f}")

    if a.peers:
        random.seed(last)
        me = split(pk, live, last)
        print(f"PEERS: you XI {me[0]}, captain {me[1]}, total {c['total_points']}")
        for label, page in (("10k", 200), ("100k", 2000)):
            es = []
            for q in random.sample(range(page - page // 20, page + page // 20), 4):
                es += [x["entry"] for x in F.get(f"leagues-classic/314/standings/?page_standings={q}")["standings"]["results"]]
            es = random.sample(es, 40)
            jobs = [(e, g) for e in es for g in range(1, last + 1)]
            with ThreadPoolExecutor(14) as ex:
                got = dict(zip(jobs, ex.map(lambda j: F.get(f"entry/{j[0]}/event/{j[1]}/picks/"), jobs)))
            pks = [{g: got[e, g] for g in range(1, last + 1)} for e in es]
            r = [split(p, live, last) for p in pks]
            tt = [p[last]["entry_history"]["total_points"] for p in pks]
            print(f"  ~{label}: XI {S.mean(x for x, _ in r):.0f} (you {me[0]-S.mean(x for x, _ in r):+.0f}), captain "
                  f"{S.mean(y for _, y in r):.0f} (you {me[1]-S.mean(y for _, y in r):+.0f}), total {S.mean(tt):.0f}")


if __name__ == "__main__":
    main()
