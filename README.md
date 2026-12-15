[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/23Cellos/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

[![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/23Cellos/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

[Competition](https://make.fun/c/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

# One Formula, Same Face: A Reusable AI Image Recipe

A small Python program that writes one reusable AI image formula to
`/output/entry.txt`. The formula locks a character's face, the style, and
the light first, then varies only scene variables — pose, wardrobe, camera,
and scene — through named slots with defaults.

## Files

- `main.py` — the entrypoint (Python 3.13, standard library only). It holds
  the formula text and writes it to `/output/entry.txt`, creating `/output`
  if needed. No network, input files, or environment secrets are used.
- `LICENSE` — MIT License.
- `README.md` — this file.
- `.makefun/owner.json` — ownership claim file, kept as provided; the
  program does not read it.

## How to run

```sh
python3 -P -s main.py
wc -m /output/entry.txt   # prints 989
cat /output/entry.txt
```

The `-P -s` flags match the grader (`python3 -P -s /bot/main.py`): the
program imports only the standard library, so it does not depend on its own
folder being on `sys.path`.

## The formula (989 characters)

The competition gate requires `/output/entry.txt` to be UTF-8 text of
1–1000 characters. The entry spends those characters in six lines:

1. **FACE LOCK** — checkable identity anchors for Mara Vale, 34: long-oval,
   soft jaw, wide cheeks, round chin; hazel almond eyes with 1-eye spacing
   and heavy lids; low straight dark brow; straight nose; full lower-lip
   mouth with width 1/3 face; warm fair skin with pores/freckles; a mole
   by the left eye and a deep left crease (asymmetry that stops drift
   toward a generic lookalike); auburn jaw-bob with centre-part hairline.
2. **STYLE/LIGHT LOCK** — pinned so a second person repeats it exactly:
   35mm photoreal; ivory/olive/rust palette; matte skin with ISO400
   grain; big-soft key at 45° left, 4800K; narrow rim at 6500K right;
   contrast 3:1; white balance locked at 4800K.
3. **TEMPLATE** — `{FACE}|{STYLE/LIGHT}` verbatim-only (never rewrite),
   then `{POSE=...}|{WARDROBE=...}|{CAMERA=chest-up 85mm f/2.8}|
   {SCENE=...}` with a default for every slot, plus a negative prompt
   (`NEG: lookalike/plastic/extra-mole/beauty-sym`). Wardrobe defaults
   stay inside the locked palette (rust knit).
4. **EXAMPLES** — lock unchanged, slots only: the same character in
   three scenes (market, café, gallery) written as P/W/C/S slot values,
   so the face and light blocks are never rewritten and the lock
   visibly holds.
5. **QA checklist** — pass only if eyes/brow/mole/hairline match a
   reference overlay, hands have 5 fingers if shown, key-left/rim-right
   light holds and palette/grain equal the reference, and there is no
   drift, palette creep, texture noise, or age change from 34. Any
   fail means regenerate.
6. **Reuse** — for a new face, replace the FACE block only; the
   style/light lock, slots, and checklist carry over unchanged.

## Verification

```sh
node /data/home/makefun/kits-20261215/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631-kit/cli/makefun.mjs check --kit /data/home/makefun/kits-20261215/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631-kit --repo .
```

This checks the repository locally (entrypoint, LICENSE, size caps). It is
not a submission; submission transcripts are handled separately by the
entrant.
