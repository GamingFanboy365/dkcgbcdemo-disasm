#!/usr/bin/env python3
"""Funky's Fishing's sprite animations (bank $52, drawn by Fishing_DrawAnimFrame).

FishingAnimTable ($52:4179, $41EE in the retail game) holds 17 pointers (21 in
the retail game). An animation starts with 4 bytes: the object palette
(Fishing_WriteSprites ORs it into the sprites' attributes), how many frames
each picture stays (8 or 12), the last picture's index and the bank ($52),
which nothing reads. Then come that many pictures + 1, each 6 bytes:

  sprite count, 0, tile pointer, layout pointer

The tiles are 32 bytes per 8x16 sprite, copied to VRAM when the picture is
shown. The layout has a (dx, dy) byte pair per sprite, like the main game's
sprite offset lists.

Animations 10 and 11 have nine pictures here and six in the retail game,
which dropped the first three from the lists but left their layouts and tiles
in the ROM ($52:54F0/$5528 and $58A8/$58E0 there: nine sprites, three a picture).

  python3 tools/fishanim.py [baserom.gbc]
"""
import sys

BANK, TABLE, COUNT = 0x52, 0x4179, 17  # $41EE and 21 in the retail game
UNREFERENCED = []  # (layout, tiles, sprites) that no animation points to


def off(bank, addr):
    return bank * 0x4000 + addr - 0x4000


def decode(rom):
    b = lambda a: rom[off(BANK, a)]  # noqa: E731
    w = lambda a: b(a) | b(a + 1) << 8  # noqa: E731
    table = [w(TABLE + 2 * k) for k in range(COUNT)]
    anims, layouts, tiles = {}, {}, {}
    for a in sorted(set(table)):
        hdr = [b(a + i) for i in range(4)]
        frames = []
        for f in range(hdr[2] + 1):
            p = a + 4 + 6 * f
            n, x, tp, lp = b(p), b(p + 1), w(p + 2), w(p + 4)
            frames.append((n, x, tp, lp))
            tiles[tp] = max(tiles.get(tp, 0), 32 * n)
            layouts[lp] = max(layouts.get(lp, 0), 2 * n)
        anims[a] = (hdr, frames)
    for lp, tp, n in UNREFERENCED:
        layouts[lp] = 2 * n
        tiles[tp] = 32 * n
    return {"table": table, "anims": anims, "layouts": layouts, "tiles": tiles}


def main():
    rom = open(sys.argv[1] if len(sys.argv) > 1 else "baserom.gbc", "rb").read()
    d = decode(rom)
    for k, a in enumerate(d["table"]):
        hdr, frames = d["anims"][a]
        print("%2d $%04x %s %d frames" % (k, a, hdr, len(frames)))
    print("layouts:", len(d["layouts"]), "tile blocks:", len(d["tiles"]), "bytes:", sum(d["tiles"].values()))


if __name__ == "__main__":
    main()
