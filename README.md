# Milo Animation Formula

Scene-locked prompt formula for AI animation video of **Milo the Orange Cat and the Rain Lantern** — from the first rainy street to the lantern's glow.

`main.py` writes the formula to `/output/entry.txt` (994 characters, UTF-8).

## The formula

- **Character lock:** one verbatim cat description — `Milo: orange tabby/white chest/green eyes/red scarf` — repeated identically in every scene, with a fixed seed (42), 16:9, 24fps.
- **5 scenes:** rainy street, alley market, lantern shop, lantern lit, dawn glow — each a short clause carrying prompt, camera and light.
- **Sound lock:** rain loop at −18 dB, lantern hum at 220 Hz, piano + strings, soft child voice, same mix in every scene.
- **Workflow:** Midjourney v6 stills (`--ar 16:9 --seed 42`), Runway Gen-4 image-to-video (24fps, CFG 7), Topaz 4K upscale, DaVinci grade + mix.
- **Visual lock:** teal rain vs amber lantern, volumetric light, 35mm, shallow depth, one grade throughout; negative prompt blocks extra cats and text.

## Run

```sh
python3 main.py
# writes /output/entry.txt
```

## License

MIT — see `LICENSE`.
