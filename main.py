#!/usr/bin/env python3
"""Best AI Shorts Formula entry: writes the 280-char-max formula text.

Gate: /output/entry.txt must be UTF-8, 1-280 characters. The text packs
hook (0-2s frame/line/open loop), caption system, second-by-second
retention beats with a re-hook and loop-back ending, exact tool chain,
the example Short applied beat by beat, and series carry-over.
"""
import os

ENTRY = (
    "H0-2 fullframe 06:00 alarm,wallet+;'AI farmed,I slept-profit?'"
    "loop:amt/fail.C1word Anton72@70%y,W/blk-stroke,yellow$/time/verb=scan."
    "R2-8:02claim,8-14:03:30swap,14-20:05stake,but=rehook,20-26fail,"
    "26-30bal,tmrw?->0.Veo3 9:16,11Labs1.1x,CapCut cap/cut,ffmpeg-14LUFS."
    "Lock H/C/R daily"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
