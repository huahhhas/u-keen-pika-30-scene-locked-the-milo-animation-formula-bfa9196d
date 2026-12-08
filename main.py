#!/usr/bin/env python3
"""Milo the Orange Cat and the Rain Lantern - scene-locked animation formula.
Writes the formula to /output/entry.txt (gate: 1-1000 UTF-8 chars)."""
import os

ENTRY = (
    "MILO FORMULA: Milo the Orange Cat and the Rain Lantern\n"
    "LOCK (verbatim every scene): Milo, small orange tabby, round face, big amber eyes, pink nose, white chest patch, short tail, dark tip; seed 42 + ref sheet, no redesign.\n"
    "TEMPLATE: [LOCK]+[SCENE]+[ACTION]+[CAMERA]+[LIGHT]+[SOUND: rain -18dB, lantern hum 220Hz -24dB] + negative: no extra cats, no text, no morphing.\n"
    "SCENES: 1 Rainy street: Milo under awning, drizzle, wide. 2 Lantern found: close-up, amber glow on fur. 3 Lantern lit: medium, hum rises, rain softens. 4 Home: Milo carries lantern, window light, slow push-in.\n"
    "WORKFLOW: 1 Midjourney v6 ref sheet + storyboard (--ar 16:9 --s 250). 2 Runway Gen-4 img2vid, motion 5, fixed camera. 3 Topaz 4K upscale. 4 DaVinci: teal-blue shadows, amber highlights, LUT RainGlow. 5 Mix rain -18dB, hum -24dB, music box -30dB, -14 LUFS.\n"
    "LOOK: warm 3D Pixar-like, soft fur, 16:9, 24fps, amber-vs-blue, shallow depth of field. QC: freeze-frame eyes/nose/patch each cut; reject drift, re-render."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote /output/entry.txt ({len(ENTRY)} chars)")

if __name__ == "__main__":
    main()
