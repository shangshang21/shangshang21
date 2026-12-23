"""Publish the diagram and two original case photographs as one offline HTML page."""

import argparse
import base64
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REVISION = "52b48c2d3afc999fed7087c20ce02af4c5fac299"


def case_material(source):
    # Read the public verification record only. No firmware or device is needed.
    report = json.loads((source / "docs/验证记录.json").read_text(encoding="utf-8"))
    if (
        report["checks"]["actual_changed_bytes"] != 72
        or not report["checks"]["configuration_bank_preserved"]
    ):
        raise ValueError(
            "This case requires the published 72-byte change and untouched bank C."
        )
    photos = {}
    for phase in ("before", "after"):
        raw = (source / f"assets/{phase}-local-dimming.jpg").read_bytes()
        if (
            hashlib.sha256(raw).hexdigest()
            != report["photo_sha256"][phase + "-local-dimming.jpg"]
        ):
            raise ValueError(f"Photo mismatch: {phase}")
        photos[phase] = "data:image/jpeg;base64," + base64.b64encode(raw).decode(
            "ascii"
        )
    return photos


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "source", type=Path, help=f"microglow-miniled checkout at {REVISION}"
    )
    parser.add_argument("--out", type=Path, default=ROOT / "build/index.html")
    args = parser.parse_args()
    photos = case_material(args.source)
    html = (ROOT / "viewer.html").read_text(encoding="utf-8")
    for tag, value in {
        "OPTICAL_ENGINE": (ROOT / "stack.js").read_text(encoding="utf-8"),
        "PHOTO_BEFORE": photos["before"],
        "PHOTO_AFTER": photos["after"],
    }.items():
        if html.count(tag) != 1:
            raise ValueError(f"Unexpected placeholder count: {tag}")
        html = html.replace(tag, value)
    args.out.parent.mkdir(exist_ok=True, parents=True)
    args.out.write_text(html, encoding="utf-8")
    print("Rebuilt the offline case with both verified photos.")
