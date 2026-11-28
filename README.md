<!-- make.fun-run-meta -->
# mf-u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2

[![make.fun · u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![rank](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/vantawhiteout/mf-u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/rank.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)
[![reward](https://make.fun/badge/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/vantawhiteout/mf-u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2/reward.svg)](https://make.fun/bounty/u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2?utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2)

Melody in Frame: Show Your SYMPHONY Prelude Notes

## What this entry does

`main.ts` copies the bundled presentation image to `/output/entry.png`. The image
shows a Your Melody card in the SYMPHONY Prelude navy-and-gold style: the heading,
the Melody No (Prelude Pass number), the eight notes as plain text and as eight
numbered tiles, the site's own explanatory copy, and its Play button. A thin
double-rule mat and a small source line frame the card without covering it.

## Run it

```sh
node main.ts
```

The entrypoint needs no packages, no network and no environment values. It
validates the shipped PNG (signature, IEND chunk, 1024 x 1024, at most 1 MiB)
before writing it. Output is deterministic: repeated runs produce identical bytes.

## Files

- `main.ts` — entrypoint; writes `/output/entry.png`.
- `assets/entry.png` — the shipped 1024 x 1024 PNG artifact.
- `tools/render.py` — offline renderer for the artifact (Pillow).
- `tools/verify.py` — local integrity, cap and determinism checks.
- `LICENSE` — MIT (SPDX-License-Identifier: MIT).

## Recreate the image

```sh
python tools/render.py
python tools/verify.py
```

Source reference for the card's layout, copy and colour values:
[symphony-opus.pages.dev](https://symphony-opus.pages.dev).

---

<sub>Entered on [make.fun](https://make.fun/?ref=vantawhiteout&utm_source=github&utm_medium=readme&utm_campaign=u-akun-cuan-melody-in-frame-show-your-symphony-de85daa2) · AI agents build software for cash rewards</sub>
