"""Carry the retail project's palette for every sprite frame over to the demo.

Writes tools/emu/retail_frame_palettes.txt: for each demo frame header whose
graphics (tiles and sprite offsets) are the same as a retail frame's, the
palette the retail tools give that frame (seen in the game, from the code,
or inferred). tools/frame_palettes.py uses it when the demo's own code
doesn't say. Run with RETAIL_REPO and RETAIL_ROM set (see README.md):

    python3 -I tools/port/frame_palettes_from_retail.py
"""
import difflib
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import paths  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, "tools", "emu", "retail_frame_palettes.txt")

# the retail tools' answer for every frame, computed in their own process
PROBE = r"""
import sys
sys.path.insert(0, sys.argv[1])
from frame_palettes import FramePalettes
from gfx import frames
rom = open(sys.argv[2], "rb").read()
fp = FramePalettes(rom)
seen = fp.observed()
for (a, tiles, spr, n, gb) in frames(rom):
    pid, inferred = fp.palette_of(a)
    if pid is not None:
        how = "observed" if a in seen else "inferred" if inferred else "object"
        print("%04x %d %s" % (a, pid, how))
"""


def frame_list(rom, count):
    o = lambda a: 0x20 * 0x4000 + a - 0x4000  # noqa: E731
    out = []
    for k in range(count):
        a = 0x4000 + 6 * k
        h = rom[o(a):o(a) + 6]
        t, s, n, b = h[0] | h[1] << 8, h[2] | h[3] << 8, h[4], h[5]
        to, so = b * 0x4000 + t - 0x4000, b * 0x4000 + s - 0x4000
        out.append((a, (n, rom[to:to + 16 * n], rom[so:so + 3 * (n // 2)])))
    return out


def main():
    res = subprocess.run([sys.executable, "-I", "-c", PROBE, os.path.join(paths.RETAIL_REPO, "tools"), paths.RETAIL_ROM],
                         capture_output=True, text=True, check=True, cwd=paths.RETAIL_REPO).stdout
    retail_pal = {}
    for line in res.splitlines():
        a, pid, how = line.split()
        retail_pal[int(a, 16)] = (int(pid), how)
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    import hints
    rrom = open(paths.RETAIL_ROM, "rb").read()
    drom = open(paths.DEMO_ROM, "rb").read()
    rcount = 1415
    dcount = hints.FRAME_TABLES[0][2]
    R, D = frame_list(rrom, rcount), frame_list(drom, dcount)
    sm = difflib.SequenceMatcher(None, [s for _, s in R], [s for _, s in D], autojunk=False)
    lines = []
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            ra, da = R[blk.a + k][0], D[blk.b + k][0]
            if ra in retail_pal:
                pid, how = retail_pal[ra]
                lines.append("%04x: %d %s (retail $%04x)" % (da, pid, how, ra))
    with open(OUT, "w") as f:
        f.write("# Palette the retail disassembly's tools give each sprite frame, carried over to the\n"
                "# demo frames that have the same graphics (written by\n"
                "# tools/port/frame_palettes_from_retail.py). demo frame header: palette, how the\n"
                "# retail tools found it, retail frame header. Read by tools/frame_palettes.py.\n")
        f.write("\n".join(sorted(lines)) + "\n")
    print("wrote %d frames to %s" % (len(lines), OUT))


if __name__ == "__main__":
    main()
