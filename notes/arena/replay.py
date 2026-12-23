"""Replay one recorded match and a one-action edit. Python 3, standard library only."""
import csv
from pathlib import Path

WALLS = {(6, 1), (6, 2), (6, 4), (6, 6), (6, 7), (4, 3), (4, 5), (8, 3), (8, 5)}
DIRECTIONS = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}
SIDES = "AB"


def step(pos, direction):
    dx, dy = DIRECTIONS[direction]
    return pos[0] + dx, pos[1] + dy


def blocked(p):
    x, y = p
    return p in WALLS or not (0 <= x < 13 and 0 <= y < 9)


def resolve(pos, hp, actions):
    # Resolve the movement proposals together before tracing either shot.
    dest = list(pos)
    for i, (action, direction) in enumerate(actions):
        if action == "move":
            candidate = step(pos[i], direction)
            if not blocked(candidate):
                dest[i] = candidate
        elif action not in ("shoot", "wait"):
            raise ValueError(action)
    if dest[0] == dest[1] or dest == list(reversed(pos)):
        dest = list(pos)
    hits = [False, False]
    for i, (action, direction) in enumerate(actions):
        if action != "shoot":
            continue
        p = dest[i]
        for _ in range(6):
            p = step(p, direction)
            if blocked(p):
                break
            if p == dest[1 - i]:
                hits[i] = True
                break
    return dest, [hp[i] - int(hits[1 - i]) for i in range(2)], hits


def replay(rows, change=False):
    pos, hp = [(2, 4), (10, 4)], [3, 3]
    timeline = []
    for n, row in enumerate(rows, start=1):
        if int(row["round"]) != n or min(hp) <= 0:
            raise ValueError(f"Unexpected round {n}")
        actions = [(row[f"{s}_action"], row[f"{s}_direction"]) for s in SIDES]
        if change and n == 19:
            assert actions[1] == ("wait", "")
            actions[1] = ("shoot", "right")
        pos, hp, hits = resolve(pos, hp, actions)
        if not change:
            for i, side in enumerate(SIDES):
                recorded = tuple(int(row[f"{side}_{key}"]) for key in ("x", "y", "hp"))
                if (*pos[i], hp[i]) != recorded or str(hits[i]).lower() != row[f"{side}_hit"]:
                    raise ValueError(f"Mismatch at round {n}, side {side}")
        timeline.append((pos, hp))
    return timeline


if __name__ == "__main__":
    with Path(__file__).with_name("rounds.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    actual, variant = replay(rows), replay(rows, change=True)
    assert len(actual) == 20 and actual[:18] == variant[:18]
    assert actual[-1][1] == [1, 0] and variant[-1][1] == [0, 0]
    print("All 20 recorded rounds match. HP (A, B)")
    for n in (6, 7, 18, 19, 20):
        print(f"{n:02}   recorded {actual[n-1][1]}   edited {variant[n-1][1]}")
