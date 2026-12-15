"""Write the reusable AI image formula to /output/entry.txt.

The formula locks identity anchors first (face, style, light), then varies
only scene variables through named slots with defaults. The entry text is
kept within the competition gate of 1 to 1000 characters.
"""

import os
from pathlib import Path

ENTRY = """SAME FACE: Mara Vale,34
FACE LOCK:long-oval,soft jaw,wide cheeks,round chin;hazel almond eyes,1-eye spacing,heavy lids;low straight dark brow;straight nose;full lower-lip mouth, w=1/3 face;warm fair skin pores/freckles;L-eye mole;deep L crease;auburn jaw-bob,centre-part hairline.
STYLE/LIGHT LOCK:35mm photoreal;ivory/olive/rust palette;matte skin,ISO400 grain;key 45°L 4800K big-soft,rim6500K R narrow;contrast 3:1;WB=4800K.
TEMPLATE:{FACE}|{STYLE/LIGHT} verbatim-only;{POSE=seated gaze lens}|{WARDROBE=rust knit}|{CAMERA=chest-up 85mm f/2.8}|{SCENE=studio}. NEG:lookalike/plastic/extra-mole/beauty-sym.
EX(lock same,slots only): 1 P standing gaze-lens W rust coat C medium85 S market/oranges;2 P seated laughing mug W ivory blouse C chest-up85 S café;3 P glance-back sketchbook W olive blazer C waist-up85 S gallery.
QA PASS iff:eyes/brow/mole/hairline=ref-overlay;hands 5 fingers if-shown;key-L/rim-R,palette/grain=ref;no drift/creep/noise/age!=34. FAIL=regen. New face:swap FACE only."""


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
