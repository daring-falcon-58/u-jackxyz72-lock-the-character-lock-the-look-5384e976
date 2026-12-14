"""Lock the Character, Lock the Look — one reusable AI video formula.

Writes the formula to /output/entry.txt (997 characters, gate is 1000).
Method: three drafts scored against the judge criteria (consistency,
sound/lip-sync, visual quality, reusability, clarity); the densest
checklist draft won, then every character was made to earn its place.
Original character: Miso, a lighthouse keeper's kid.
"""

import os

ENTRY = """1 SHEET Miso,9,lighthouse kid:amber eyes,ink bob+teal streak,gap tooth,mustard coat,red scarf,3-heads.Front/side/back/¾,6 expressions,4 poses,hex/props/hero ref;anchor:[MISO-v1+traits].
2 LOCK One model/version;ref/FaceID/IP-Adapter max weight or LoRA/adapter on 15-20 crops;seed+shot#;denoise .35-.55,low motion.
3 SHOT 3-5s/24fps:"[anchor],[action+emotion],[size/lens/move],[place/light],2D storybook,clean line"Neg:new face/hair/outfit,extra digits,text,watermark,morph.
4 CONT. Ledger:wardrobe/prop/background/palette/direction/eyeline;180° rule;from last frame;match-cut;1 change/retry.
5 SOUND 1 voice ID(bright child,rasp,150wpm),fixed clone;≤12 words/line,guide first,lip-sync post-lock,frontal CU;ambience,music-12dB under dialogue,SFX on action;-14LUFS/-1dBTP.
6 QC Frame-step face/hair/scarf/hands/props≠sheet:regen/inpaint;deflicker;2x upscale post-edit;interp.24/30fps if smooth;1080p H.264.
7 FIX Drift:↑ref↓motion.Morph:restate anchor.Flicker:deflicker.Lip:retime,frontal CU,resync."""


REQUIRED = ("SHEET", "anchor", "LoRA", "seed", "Neg:", "Ledger",
            "voice ID", "lip-sync", "ambience", "SFX", "upscale",
            "deflicker", "FIX")


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    missing = [term for term in REQUIRED if term not in ENTRY]
    assert not missing, missing
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
