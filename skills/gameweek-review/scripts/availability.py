"""availability.py - how likely a player is to start, and how far to trust a thin record.

Added 29 Dec 2026. The planner had assumed that everyone who had started three times would
start every match. Replayed over GW6-17 (2,866 player-matches, only earlier data used), its
top 20 a week was predicted 5.3 and returned 4.2. With these two steps it returned 4.7.
"""

NO_START = 2.2      # what a slot is worth when the player does not start: 45% come on for 1.3, else the first sub plays
TRUST_MINUTES = 450  # minutes at which a player's own record and the position average count equally


def finished_only(rows, fixtures):
    """Drop matches that are not over. Mid-gameweek the API lists them with 0 minutes and 0 starts."""
    over = {f["id"] for f in fixtures if f.get("finished_provisional") or f.get("finished")}
    return [x for x in rows if x["fixture"] in over]


def start_chance(rows):
    """rows: match history, oldest first, bench weeks included. Recent matches count most."""
    if not rows:
        return 0.0
    share = lambda r: sum(x["starts"] for x in r) / len(r)
    return min(0.97, 0.15 + 0.8 * (0.5 * share(rows[-3:]) + 0.3 * share(rows[-5:]) + 0.2 * share(rows)))


def trust(score, minutes, average):
    """Pull a score towards just below the position average when there are few minutes behind it."""
    w = minutes / (minutes + TRUST_MINUTES)
    return w * score + (1 - w) * (average - 0.5)


def expected(score, chance):
    return chance * score + (1 - chance) * NO_START
