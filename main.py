#!/usr/bin/env python3
"""Milo Animation Formula — writes the scene-locked prompt formula to /output/entry.txt.

Deterministic, no network, no model calls, no secrets.
"""

import os

FORMULA = (
    "FORMULA: [LOCK]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND] \u2014 fill every shot from this template.\n"
    "LOCK: Milo, orange tabby, white chest, green eyes, red scarf; seed 42, 16:9, 24fps; same still as --cref every shot.\n"
    "S1 Rainy street: [LOCK] under awning, wide, wet cobbles, blue dusk 6500K.\n"
    "S2 Alley market: [LOCK] past stalls, tracking, warm lamps 3200K.\n"
    "S3 Lantern shop: [LOCK] finds paper lantern, close-up, amber glow.\n"
    "S4 Lantern lit: [LOCK] carries lantern in rain, low angle, halo, hum +3dB.\n"
    "S5 Dawn glow: [LOCK] sleeps by lantern, aerial, gold sunrise, rain -24dB.\n"
    "SOUND: rain loop -18dB, lantern hum 220Hz, piano+strings 72bpm, child voice -12dB; same stems, levels per scene.\n"
    "WORKFLOW: 1 Midjourney v6 --ar 16:9 --seed 42 stills; 2 Runway Gen-4 image-to-video 4s/scene, CFG 7; 3 Topaz 4K; 4 DaVinci grade+mix, H.264 export; 5 QC: reject any frame drifting from LOCK.\n"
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
