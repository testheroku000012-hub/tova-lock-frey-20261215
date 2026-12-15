"""Write the Tova Lock continuity-ledger video formula to /output/entry.txt."""

import os
from pathlib import Path

FORMULA_LINES = (
    "TOVA LOCK — continuity ledger",
    "1 BIBLE(verbatim/shot): Tova,8, 3.5 heads, round face, copper bob, "
    "teal clip LEFT, R-cheek freckle triangle, mustard coat/red boots; "
    "#E8A33D/#14555A/#C93B2E. Sheet once: front/side/back, 6 expressions; "
    "freeze it.",
    "2 SHOT=[Bible]+action+camera(35mm, angle/move)+light+'flat gouache, "
    "ink'; negative: extra fingers, hair/outfit/age change, text. "
    "Vary action/camera/light only.",
    "3 LEDGER/shot: seed, refs(sheet+last good frame), LoRA/adapter@0.7 "
    "if avail., wardrobe/prop/background/eyeline/direction. Next starts "
    "on prev last frame, re-anchor sheet/scene; match-cut on action.",
    "4 VOICE: one preset/clone, bright 8yo, lisp, 150wpm. Lines first, "
    "≤12 words/shot, .3s pauses; lip-sync to waveform; check p/b/m "
    "closures. Ambience/music −28/−18dB; SFX on action frame.",
    "5 QC/export: reject if clip/freckles/coat/boots differ; deflicker, "
    "interpolate, upscale 2× last; 24fps, 16Mbps, −14 LUFS.",
    "FIX drift→ref↑ motion↓; morph→shorter shot, less head-turn; "
    "lip-slip→re-time, regen mouth.",
)


def build_formula() -> str:
    """Join the locked formula lines; the result stays within 1,000 chars."""
    text = "\n".join(FORMULA_LINES)
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"formula length {len(text)} outside 1..1000")
    return text


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(build_formula() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
