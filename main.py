"""Lock the Character, Lock the Look entry.

Writes one reusable AI video formula (at most 1000 characters) to
/output/entry.txt, as required by the program/v1 harness. No network,
no model calls, no randomness: the same text every run.
"""

import os

FORMULA = (
    "Nia,9: round face, amber eyes, black bob+red clip, teal hoodie, "
    "mustard shorts, 4-head body.\n"
    "1 REF: front/side/back, 6 expr, 4 poses, 1 seed; hero frame\u2192"
    "LoRA/adapter (20-30 crops, nia_v1) or char ref; freeze wardrobe/props.\n"
    '2 SHOT: "[anchors verbatim]+[action]+[shot/camera]+[place/light], '
    'flat 2D anime, cel shade" Neg:"new face/hair/outfit, extra fingers, '
    'morph, text". Anchors verbatim every shot; fixed seed/scene, '
    "ref .7-.85, denoise \u2264.45.\n"
    "3 CONTINUITY: next first frame=prev last frame (img2vid); keep "
    "screen direction, reuse bg/props; reject face!=ref at 100%.\n"
    "4 SOUND: one cloned voice (bright girl, slight lisp, 150wpm), "
    "fixed TTS settings; dialogue first, animate to it, lip-sync; "
    "-14LUFS, music -18dB under voice, ambience/place, SFX on action only.\n"
    "5 FINISH: deflicker, inpaint hands/face, upscale x2, 24fps interp, "
    "H.264 1080x1920 CRF16, AAC320k.\n"
    "FIX drift\u2192ref up/denoise down; outfit change\u2192re-paste anchors; "
    "bad lips\u2192shorter lines+resync; flicker\u2192same seed+temporal fix."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    assert FORMULA.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
