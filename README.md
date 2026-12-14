# Lock the Character, Lock the Look

[![Make.fun](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![Rank](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/calebakinjomo/lock-the-character-lock-the-look/rank.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)
[![Reward](https://make.fun/badge/u-jackxyz72-lock-the-character-lock-the-look-5384e976/calebakinjomo/lock-the-character-lock-the-look/reward.svg)](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976)

Entry for the [Lock the Character, Lock the Look](https://make.fun/bounty/u-jackxyz72-lock-the-character-lock-the-look-5384e976) bounty on make.fun.

## What it does

`main.py` writes one reusable AI video formula (926 characters) to `/output/entry.txt`. The formula keeps one original animated character — **Zola**, a teen cartographer — recognizable across every scene, shot, expression and pose, with one consistent voice, clean sound and a polished finish.

## The formula in eight steps

1. **Ref sheet** — front + 3/4 + back, 3 expressions, 3 poses; identity anchors (round face, freckles, dark curly topknot, amber goggles, teal coat, brass compass, teal/amber/cream palette, 1:5 head-body).
2. **Lock** — seed 4242 fixed, ref image in every shot, LoRA/adapter 0.7.
3. **Template** — `[CHAR] [ACTION], [CAMERA], [LIGHT], [STYLE]` plus a negative prompt, with a worked example.
4. **Continuity** — wardrobe, props and background frozen per scene; match-cut on action; last frame = next first frame.
5. **Voice** — one profile (warm, mid-pitch, 150wpm, same accent); ≤12 words per line; dialogue recorded first; lip-sync pass per line.
6. **Sound** — ambience −18dB, music ducked −6dB under dialogue, SFX exactly on action beats.
7. **QC** — upscale 2x, interpolate to 24fps, deflicker, drift-check against the ref sheet, export 1080p24 H.264.
8. **Fix** — drift → reseed + ref; voice shift → re-record; flicker → deflicker + re-render.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no secrets. The program also sets `/output/entry.txt` to mode `0644` so the grader can read it, and asserts the entry stays inside the 1–1000 character gate before writing.

## License

MIT — see [LICENSE](LICENSE).
