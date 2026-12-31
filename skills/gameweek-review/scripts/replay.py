"""replay.py - play the planner back over past gameweeks, using only what was known at the time.

replay.py [--from 6] [--to N]
Run it before and after any change to the score. A change that doesn't help here doesn't go in.
Prints, for three versions of the score: rank correlation, what the top 20 a week was predicted and returned,
and how often the higher-scored of two players in one position really scored more, by size of gap.
Not known here: injuries, predicted line-ups and prices as they stood that week.
"""
import argparse, json, math, os, statistics as S, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_a = sys.argv[1:]; sys.argv = ["planner.py", "--pool", "4"]
import planner as PL
import availability as AV
ap = argparse.ArgumentParser(); ap.add_argument("--from", dest="a", type=int, default=6); ap.add_argument("--to", type=int, default=0); ap.add_argument("--save", default="")
A = ap.parse_args(_a); E = PL.E; H = {i: PL.D["h"][str(i)] for i in E}
last = A.to or max(x["round"] for h in H.values() for x in h)


def week(t):
    seen = {i: [x for x in h if x["round"] < t] for i, h in H.items()}; xc, xf = {}, {}
    for i, h in seen.items():
        for x in h:
            if x["minutes"] >= 90: xc.setdefault(E[i]["team"], {})[x["round"]] = float(x["expected_goals_conceded"])
    for (tm, g), l in PL.FX.items():
        for o, _, _ in l:
            if g < t and g in xc.get(o, {}): xf.setdefault(tm, {})[g] = xc[o][g]
    DE, mx = PL.mix(xc); AT, _ = PL.mix(xf); R = []
    for i, h in seen.items():
        now = [x for x in H[i] if x["round"] == t]; st = [x for x in h if x["starts"]]; k = E[i]["element_type"]
        if not now or len(st) < 3 or sum(x["minutes"] for x in h[-3:]) < 90: continue
        def r(L):
            w = sum(x["minutes"] / 90 * DE.get(x["opponent_team"], 1) for x in L) or 1
            return sum(float(x["expected_goals"]) for x in L) / w, sum(float(x["expected_assists"]) for x in L) / w
        s, l = r(st), r(st[-6:]); m = min(1, S.mean(x["minutes"] for x in st[-6:]) / 90); M = sum(x["minutes"] for x in h)
        p90 = sum(x["total_points"] for x in h) / max(M, 1) * 90; w = len(st) / (len(st) + 10)
        dc = S.mean((x["defensive_contribution"] or 0) >= PL.DC.get(k, 99) for x in st); sv = S.mean(x["saves"] or 0 for x in st[-6:]) / 3 if k == 1 else 0
        sc = 0
        for x in now:
            o, home = x["opponent_team"], x["was_home"]; fd = next((q[2] for q in PL.FX.get((E[i]["team"], t), []) if q[0] == o), 3)
            d = DE.get(o, 1) * (1.09 if home else .91) * m; gp, a_ = PL.PG[k] * (s[0] + l[0]) / 2 * d, 3 * (s[1] + l[1]) / 2 * d
            lam = mx * DE.get(E[i]["team"], 1) * AT.get(o, 1) * (.91 if home else 1.09)
            v = 2 + gp + a_ + PL.CS[k] * math.exp(-lam) - (.4 * lam if k < 3 else 0) + 2 * dc + sv + .14 * (gp + a_)
            sc += .5 * v + .5 * (w * p90 * (1 + .15 * (3 - fd)) * .85 + (1 - w) * v)
        R.append(dict(t=t, i=i, k=k, raw=sc, mins=M, chance=AV.start_chance(h), pts=sum(x["total_points"] for x in now), started=sum(x["starts"] for x in now) > 0))
    for k in (1, 2, 3, 4):
        L = [x for x in R if x["k"] == k]; a = S.mean(x["raw"] for x in L) if L else 0
        for x in L:
            tr = AV.trust(x["raw"], x["mins"], a); x["score"] = AV.expected(tr, x["chance"]); x["known_xi"] = AV.expected(tr, .97 if x["started"] else .05)
    return R


def report(R, key):
    z, y, t = (np.array([x[q] for x in R], float) for q in (key, "pts", "t")); P, Q = [], []
    for g in sorted(set(t)):
        j = np.where(t == g)[0]; j = j[np.argsort(-z[j])][:20]; P += list(z[j]); Q += list(y[j])
    out = f"  {key:9s} corr {np.corrcoef(z, y)[0, 1]:.3f} | top 20 predicted {np.mean(P):.2f} returned {np.mean(Q):.2f} | higher score wins:"
    B = {(0, .3): [], (.3, .5): [], (.5, 1): [], (1, 9): []}
    for g in set(t):
        for k in (2, 3, 4):
            L = sorted((x for x in R if x["t"] == g and x["k"] == k), key=lambda x: -x[key])[:40]
            for a in range(len(L)):
                for b in range(a + 1, len(L)):
                    d = L[a][key] - L[b][key]; v = L[a]["pts"] - L[b]["pts"]
                    for (lo, hi), c in B.items():
                        if lo <= d < hi: c.append((1 if v > 0 else .5 if v == 0 else 0, v))
    return out + "".join(f" gap {lo}-{hi} {np.mean([c[0] for c in v]):.0%} ({np.mean([c[1] for c in v]):+.1f})" for (lo, hi), v in B.items() if v)


if __name__ == "__main__":
    R = [x for t in range(A.a, last + 1) for x in week(t)]
    print(f"GW{A.a}-{last}, {len(R)} player-matches. known_xi = the same score if the line-ups had been known: the most that better start chances could add.")
    for key in ("raw", "score", "known_xi"): print(report(R, key))
    if A.save: json.dump(R, open(A.save, "w"))
