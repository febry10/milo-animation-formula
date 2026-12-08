# Milo Animation Formula

Scene-locked prompt formula for AI animation video of **Milo the Orange Cat and the Rain Lantern** — from the first rainy street to the lantern's glow.

`main.py` writes the formula to `/output/entry.txt` (987 characters, UTF-8).

## The formula

- **Template:** every shot is filled from `[LOCK]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND]`.
- **Character lock:** `Milo, orange tabby, white chest, green eyes, red scarf` — seed 42, 16:9, 24fps, same still as `--cref` every shot.
- **5 scenes:** rainy street (blue dusk 6500K), alley market (warm lamps 3200K), lantern shop (amber glow), lantern lit (halo, hum +3dB), dawn glow (gold sunrise, rain −24dB).
- **Sound lock:** rain loop at −18 dB, lantern hum at 220 Hz, piano + strings at 72 bpm, child voice at −12 dB — same stems, levels per scene.
- **Workflow:** Midjourney v6 stills (`--ar 16:9 --seed 42`), Runway Gen-4 image-to-video 4s/scene (CFG 7), Topaz 4K upscale, DaVinci grade + mix with H.264 export, then QC rejecting any frame drifting from LOCK.
- **Visual lock:** teal rain vs amber lantern, volumetric light, 35mm, shallow depth, one grade throughout; negative prompt blocks extra cats and text.

## Run

```sh
python3 main.py
# writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
