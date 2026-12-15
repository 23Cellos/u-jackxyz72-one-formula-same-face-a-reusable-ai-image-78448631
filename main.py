"""Write the reusable AI image formula to /output/entry.txt.

The formula locks identity anchors first (face, style, light), then varies
only scene variables through named slots with defaults. The entry text is
kept within the competition gate of 1 to 1000 characters.
"""

import os
from pathlib import Path

ENTRY = """SAME FACE — Mara Vale, 34
FACE LOCK: long-oval face shape, soft jaw, wide cheekbones; hazel almond eyes, eye spacing 1 eye-width, heavy lids; low straight dark brow; straight nose; full lower-lip mouth; warm fair skin texture, pores/freckles; left-eye mole; deeper left smile crease; auburn jaw-bob, centre-part hairline.
STYLE/LIGHT LOCK: 35mm photoreal film; ivory/olive/rust palette; matte skin/grain; key 45° left 4800K; cool rim 6500K right; low contrast.
TEMPLATE: {FACE}|{STYLE/LIGHT}|{POSE=seated gaze lens}|{WARDROBE=rust turtleneck}|{CAMERA=chest-up 85mm eye-level}|{SCENE=sunlit studio}. NEG: lookalike/plastic skin/extra moles/beauty symmetry.
EXAMPLES (slots only): 1 Market standing/oranges/rust coat; 2 Café mug/cream blouse/laughs; 3 Gallery glance-back/sketchbook/olive blazer.
QA PASS iff: eyes/brow/mole/hairline = ref; 5-finger hands if shown; key-left/rim-right, palette/grain intact; no drift/palette-creep/texture-noise/age-change. FAIL=regen. New character: swap FACE only."""


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
