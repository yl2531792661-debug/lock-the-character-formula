"""Lock the Character, Lock the Look entry for make.fun.

One dense, reusable AI-video formula: anchor sheet, shot template,
continuity, sound, QC and troubleshooting, inside 1,000 characters.
"""

import os

ENTRY = (
    "LOCK-THE-CHARACTER FORMULA\n"
    "1 ANCHOR (make once, reuse always): front/side/back+6 expressions; "
    "lock [face, eyes, hair, skin/fur, outfit+palette hex, proportions, "
    "signature prop]. Name it 'Milo v1'; never redesign mid-story.\n"
    "2 SHOT: '[Milo v1 anchor]+[action/emotion] in [place], "
    "[wide/medium/close, lens, move], [light], [style+palette], same "
    "outfit/prop, --seed fixed --ref anchor.png --neg extra fingers,"
    "outfit change,new character,text,flicker'\n"
    "3 CONTINUITY: same seed+ref/LoRA; change ONE variable per retake; "
    "keep wardrobe, prop side, landmarks, eyeline/screen direction; "
    "cut on action.\n"
    "4 SOUND: clone one voice [age,pitch,accent,pace]; script 2.5 "
    "words/sec; record dialogue first, lip-sync to it; ambience/SFX "
    "-18dB, music ducked -12dB under speech.\n"
    "5 QC: check face/hands/outfit per frame; interpolate flicker, "
    "upscale last; export 1080x1920 24fps H.264 -14 LUFS.\n"
    "FIX: drift->raise ref weight,lower motion; voice shift->same "
    "clone settings; bad hands->tighter crop,simpler gesture."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    assert 1 <= len(ENTRY) <= 1000, "entry must fit the 1000-character gate"
    print(f"entry written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
