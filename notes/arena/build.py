"""Build the self-contained replay from the public record. Requires only Python 3."""

import base64
import csv
import json
import sys
from pathlib import Path

from replay import DIRECTIONS, SIDES, WALLS, blocked, replay, resolve, step

ROOT = Path(__file__).resolve().parent


def adjudicate(pos, hp, actions):
    """Use the same referee as replay.py. Record beam endpoints for the artwork."""
    dest, after, hits = resolve(pos, hp, actions)
    rays = []
    for i, (verb, direction) in enumerate(actions):
        if verb != "shoot":
            rays.append(None)
            continue
        tile = dest[i]
        for _ in range(6):
            tile = step(tile, direction)
            if blocked(tile) or tile == dest[1 - i]:
                break
        assert hits[i] == (tile == dest[1 - i])
        rays.append(tile)
    return dict(pos=dest, hp=after, hits=hits, rays=rays, actions=actions)


def build():
    with (ROOT / "rounds.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    recorded, edited = replay(rows), replay(rows, change=True)
    if len(rows) != 20:
        raise ValueError("Expected exactly 20 recorded rounds")
    commands = [
        [(row[f"{s}_action"], row[f"{s}_direction"]) for s in SIDES] for row in rows
    ]
    assert commands[18][1] == ("wait", "")
    start = dict(
        pos=[(2, 4), (10, 4)],
        hp=[3, 3],
        hits=[False, False],
        rays=[None, None],
        actions=[],
    )
    prefix = [start]
    for turn in commands[:18]:
        prev = prefix[-1]
        prefix.append(adjudicate(prev["pos"], prev["hp"], turn))
    endings = {}
    variants = [("wait", "")] + [(v, d) for v in ("move", "shoot") for d in DIRECTIONS]
    for action in variants:
        a = adjudicate(*recorded[17], [commands[18][0], action])
        b = adjudicate(a["pos"], a["hp"], commands[19])
        endings["-".join(filter(None, action))] = [a, b]
    for key, reference in (("wait", recorded), ("shoot-right", edited)):
        assert [(s["pos"], s["hp"]) for s in (prefix[1:] + endings[key])] == reference
    assert endings["move-right"][-1]["hp"] == [2, 1]
    return dict(walls=sorted(WALLS), prefix=prefix, endings=endings)


if __name__ == "__main__":
    state = build()
    art = base64.b64encode((ROOT / "cover.svg").read_bytes()).decode("ascii")
    template = (ROOT / "viewer.html").read_text(encoding="utf-8")
    assert template.count("MATCH_DATA") == template.count("COVER_IMAGE") == 1
    html = template.replace("MATCH_DATA", json.dumps(state, separators=(",", ":")))
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "build" / "index.html"
    out.parent.mkdir(exist_ok=True, parents=True)
    out.write_text(
        html.replace("COVER_IMAGE", "data:image/svg+xml;base64," + art),
        encoding="utf-8",
    )
    print(
        f"Verified 20 recorded rounds. Built {len(state['endings'])} final sequences."
    )
