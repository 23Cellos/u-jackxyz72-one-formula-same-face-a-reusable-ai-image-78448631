![make.fun](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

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
wc -m /output/entry.txt   # prints 997
cat /output/entry.txt
```

The `-P -s` flags match the grader (`python3 -P -s /bot/main.py`): the
program imports only the standard library, so it does not depend on its own
folder being on `sys.path`.

## The formula (997 characters)

The competition gate requires `/output/entry.txt` to be UTF-8 text of
1–1000 characters. The entry spends those characters in six lines:

1. **FACE LOCK** — checkable identity anchors for Mara Vale, 34: long-oval
   face shape, soft jaw, wide cheekbones; hazel almond eyes with eye
   spacing of 1 eye-width and heavy lids; low straight dark brow; straight
   nose; full lower-lip mouth; warm fair skin texture with pores/freckles;
   a left-eye mole and a deeper left smile crease (asymmetry that stops
   drift toward a generic lookalike); auburn jaw-bob with centre-part
   hairline.
2. **STYLE/LIGHT LOCK** — pinned so a second person repeats it exactly:
   35mm photoreal film; ivory/olive/rust palette; matte skin/grain; soft
   key at 45° camera-left, 4800K; cool rim at 6500K camera-right; low
   contrast.
3. **TEMPLATE** — `{FACE}|{STYLE/LIGHT}|{POSE=...}|{WARDROBE=...}|
   {CAMERA=...}|{SCENE=...}` with a default for every slot, plus a negative
   prompt (`NEG: lookalike/plastic skin/extra moles/beauty symmetry`).
   Wardrobe defaults stay inside the locked palette (rust turtleneck).
4. **EXAMPLES** — the same character in three scenes (market, café,
   gallery) where only the slots change; the face and light blocks are
   never rewritten, so the lock visibly holds.
5. **QA checklist** — pass only if eyes/brow/mole/hairline match the
   reference, hands (if shown) have 5 fingers, key-left/rim-right light
   and palette/grain are intact, and there is no drift, palette creep,
   texture noise, or age change. Any fail means regenerate.
6. **Reuse** — for a new character, replace the FACE block only; the
   style/light lock, slots, and checklist carry over unchanged.

## Verification

```sh
node /data/home/makefun/kits-20261215/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631-kit/cli/makefun.mjs check --kit /data/home/makefun/kits-20261215/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631-kit --repo .
```

This checks the repository locally (entrypoint, LICENSE, size caps). It is
not a submission; submission transcripts are handled separately by the
entrant.
