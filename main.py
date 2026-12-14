"""Lock the Character, Lock the Look - make.fun program/v1 entry.

Writes one reusable AI video formula to /output/entry.txt.
Deterministic and offline: no network, no randomness, no timestamps.
"""

import os

ENTRY_TEXT = (
    "MINA LOCK (original 8yo).\n"
    "1 SHEET@1024: front,3/4,side,back,6 faces,3 poses. ANCHORS: round face, amber eyes 1/4W, 3 freckles L cheek, teal bob #1B7F7A chin+fringe, coat #F2C230, shorts #22304A, boots #C63A2E, skin #F3C9A5, 4 heads tall (head:body1:3). Paste verbatim always.\n"
    "2 SHOT: 'mina8[CHAR anchors][ACT][CAM MS/CU/WS 35mm eye][LIGHT 5500K soft][STYLE flat2D storybook]' NEG:'face/hair/outfit change, extra fingers, morph, text, blur'. Def MS 5s 16:9.\n"
    "3 LOCK: seed424242(retry+1); refs front+3/4+face wt.9; LoRA 24img r16 1200st sc.75; same clothes/props; 1 bg/place; cut on action, match eyeline/dir, 6f dissolve=time-jump.\n"
    "4 SOUND: 1 voice ID girl8 bright 150wpm(2.5w/s)+2st; <=12w/shot, 300ms pause; viseme sync<40ms; amb -28LUFS/place; music 90BPM -18LUFS duck6dB; SFX@contact.\n"
    "5 QC: 768p>2xESRGAN>RIFE24fps>deflicker.6>inpaint; reject face-match<.85; MP4 H264 1080p24 12Mbps AAC192k.\n"
    "6 FIX: drift>wt1.0+side ref; outfit>re-paste; lip>40ms shift; flicker>motion-.2; blur>regen."
)


def main():
    # Gate self-check: UTF-8 text, 1-1000 characters, not only whitespace.
    assert 1 <= len(ENTRY_TEXT) <= 1000, len(ENTRY_TEXT)
    assert ENTRY_TEXT.strip(), "entry text must not be only whitespace"
    ENTRY_TEXT.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
