#!/usr/bin/env python3
"""Milo Animation Formula — writes the scene-locked prompt formula to /output/entry.txt.

Deterministic, no network, no model calls, no secrets.
"""

import os

FORMULA = (
    "LOCK Milo: orange tabby/white chest/green eyes/red scarf \u2014 repeat verbatim every shot; seed 42, 16:9, 24fps.\n"
    "S1 Rainy street: Milo: orange tabby/white chest/green eyes/red scarf under awning, wide, wet cobbles, blue dusk.\n"
    "S2 Alley market: Milo: orange tabby/white chest/green eyes/red scarf past stalls, tracking, warm lamps.\n"
    "S3 Lantern shop: Milo: orange tabby/white chest/green eyes/red scarf finds paper lantern, close-up, amber.\n"
    "S4 Lantern lit: Milo: orange tabby/white chest/green eyes/red scarf carries lantern in rain, low angle, halo.\n"
    "S5 Dawn glow: Milo: orange tabby/white chest/green eyes/red scarf sleeps by lantern, aerial, gold sunrise.\n"
    "SOUND: rain loop -18dB, lantern hum 220Hz, piano+strings, soft child voice, same mix all scenes.\n"
    "WORKFLOW: Midjourney v6 --ar 16:9 --seed 42 stills; Runway Gen-4 image-to-video, 24fps, CFG 7; Topaz 4K; DaVinci grade+mix.\n"
    "LOOK: teal rain vs amber lantern, volumetric light, 35mm, shallow depth, one grade throughout.\n"
    "NEG: no extra cats, no text."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print("wrote %s (%d chars, %d bytes)" % (path, len(FORMULA), len(FORMULA.encode("utf-8"))))


if __name__ == "__main__":
    main()
