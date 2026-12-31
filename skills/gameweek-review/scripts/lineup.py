"""lineup.py - the whole line-up decided once, in one table.

Pure functions, used by `planner.py --lineup`. Every projection for every one of the 15, the best legal
XI on their average, the bench order, and each call that is close enough to be Ben's.
Single-match gaps, replayed over GW6-18: under 0.3 the higher score wins 51% of the time, 0.3 to 0.5 57%,
0.5 to 1.0 62%, over 1.0 68%.
"""
import csv
import itertools

SHAPES = [(d, m, 10 - d - m) for d in range(3, 6) for m in range(2, 6) if 1 <= 10 - d - m <= 3]


def read_table(path):
    """csv with a player column ("Name:CLB") and one column a source. Blank cells are skipped."""
    out = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            out[r["player"].strip()] = {k: float(v) for k, v in r.items() if k != "player" and v and v.strip()}
    return out


def average(*values):
    v = [x for x in values if x is not None]
    return sum(v) / len(v)


def consensus(table, rounds=200):
    """table: {player: {source: points}}, gaps allowed. One number a player, after taking out each source's
    habit of scoring everyone high or low, so a player isn't marked up for being missing from a mean source."""
    src = {k for v in table.values() for k in v}
    p, b = {i: average(*v.values()) for i, v in table.items()}, dict.fromkeys(src, 0.0)
    for _ in range(rounds):
        for k in src:
            d = [v[k] - p[i] for i, v in table.items() if k in v]
            b[k] = sum(d) / len(d)
        m = sum(b.values()) / len(b)
        b = {k: x - m for k, x in b.items()}
        p = {i: average(*(x - b[k] for k, x in v.items())) for i, v in table.items()}
    return p


def legal(ids, pos):
    n = [sum(pos[i] == k for i in ids) for k in (1, 2, 3, 4)]
    return n[0] == 1 and tuple(n[1:]) in SHAPES


def best(ids, score, pos):
    by = {k: sorted((i for i in ids if pos[i] == k), key=lambda i: -score[i]) for k in (1, 2, 3, 4)}
    top = max((s for s in SHAPES if all(len(by[k + 2]) >= s[k] for k in range(3))),
              key=lambda s: sum(score[i] for k in range(3) for i in by[k + 2][:s[k]]))
    return by[1][:1] + [i for k in range(3) for i in by[k + 2][:top[k]]]


def bench(ids, xi, score, pos):
    rest = [i for i in ids if i not in xi]
    return sorted((i for i in rest if pos[i] == 1), key=lambda i: -score[i]) + sorted((i for i in rest if pos[i] != 1), key=lambda i: -score[i])


def close(ids, xi, score, pos, margin=0.5):
    """legal one-for-one swaps that cost less than the margin: (gap, starter, benched)"""
    out = [(score[a] - score[b], a, b) for a, b in itertools.product(xi, [i for i in ids if i not in xi])
           if legal([i for i in xi if i != a] + [b], pos)]
    return sorted(x for x in out if x[0] < margin)
