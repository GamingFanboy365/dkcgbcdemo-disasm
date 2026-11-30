#!/usr/bin/env python3
"""Side-by-side pictures of the graphics that look different in the demo.

  python3 tools/compare_assets.py RETAIL_REPO RETAIL_ROM [baserom.gbc] [outdir]
                                         (make compare-retail RETAIL_REPO=... RETAIL_ROM=...)

RETAIL_REPO is a checkout of the retail disassembly
(github.com/GamingFanboy365/dkcgbc-disasm) and RETAIL_ROM its ROM. The retail
graphics are drawn by tools/extract_assets.py running on the retail project's
own tools, into outdir/retail/; the demo's by the same script on this
project's, into outdir itself (default assets/, as make assets does; an
existing export is reused). Then, for every pair that does not
come out pixel for pixel the same, compare/ gets one picture at the game's own
resolution:

    retail | demo | changes

The changes panel shows the demo greyed out, with every pixel that differs
in magenta. Sprites are lined up on the object's origin, so a frame that only
moved shows as moved. Pairs that differ only in colour (the same pixels drawn,
each retail colour always the same demo colour) go to compare/palette_only/;
for sprites that usually means a different palette was worked out for the
demo's frame, not that the game changed it. Very wide pictures (level maps) are stacked top to
bottom instead. Graphics found on one side only are copied into
compare/retail_only/ and compare/demo_only/. compare/index.csv lists every
pair with the number of pixels that differ.

How things are paired:
  sprite frames   by aligning the two frame tables by their graphics (the
                  demo's table is the retail one with a few frames changed or
                  missing), then by position inside a changed run
  animations      by the frames they show (through the frame pairing), else
                  by script name
  backgrounds     by file name (level maps by their level and area, the rest
                  by number or label); what is left, by size and likeness
                  (less than half of the drawn pixels different, best pairs first),
                  named retail__demo
"""
import csv
import difflib
import os
import shutil
import struct
import subprocess
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from extract_assets import write_rgba_png  # noqa: E402

MAGENTA = (255, 0, 255, 255)
GAP = 4


def read_rgba(path):
    """(width, height, rows of (r, g, b, a)) from an 8-bit RGB, RGBA or indexed PNG."""
    d = open(path, "rb").read()
    w, h = struct.unpack(">II", d[16:24])
    ctype = d[25]
    i, idat, plte, trns = 8, b"", b"", b""
    while i < len(d):
        n = struct.unpack(">I", d[i:i + 4])[0]
        kind = d[i + 4:i + 8]
        if kind == b"IDAT":
            idat += d[i + 8:i + 8 + n]
        elif kind == b"PLTE":
            plte = d[i + 8:i + 8 + n]
        elif kind == b"tRNS":
            trns = d[i + 8:i + 8 + n]
        i += 12 + n
    raw = zlib.decompress(idat)
    bpp = {6: 4, 2: 3, 3: 1}[ctype]
    stride = w * bpp + 1
    rows, prev = [], bytearray(w * bpp)
    for y in range(h):
        f, line = raw[y * stride], bytearray(raw[y * stride + 1:(y + 1) * stride])
        for x in range(len(line)):
            a = line[x - bpp] if x >= bpp else 0
            b = prev[x]
            c = prev[x - bpp] if x >= bpp else 0
            if f == 1:
                line[x] = (line[x] + a) & 255
            elif f == 2:
                line[x] = (line[x] + b) & 255
            elif f == 3:
                line[x] = (line[x] + (a + b) // 2) & 255
            elif f == 4:
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                line[x] = (line[x] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        prev = line
        if bpp == 4:
            rows.append([tuple(line[4 * x:4 * x + 4]) for x in range(w)])
        elif bpp == 3:
            rows.append([tuple(line[3 * x:3 * x + 3]) + (255,) for x in range(w)])
        else:
            rows.append([tuple(plte[3 * v:3 * v + 3]) + (trns[v] if v < len(trns) else 255,) for v in line])
    # a transparent pixel is transparent whatever its colour
    return w, h, [[p if p[3] else (0, 0, 0, 0) for p in row] for row in rows]


def extract(tools, rom, out):
    if os.path.exists(os.path.join(out, "sprites", "frames", "index.csv")):
        return
    subprocess.run([sys.executable, "-I", os.path.join(HERE, "extract_assets.py"), "--tools", tools, rom, out],
                   check=True)


def read_index(path):
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def frame_signature(rom, header):
    """What a frame looks like: its tiles and sprite offsets (bank $20 header)."""
    o = 0x20 * 0x4000 + header - 0x4000
    h = rom[o:o + 6]
    t, s, n, b = h[0] | h[1] << 8, h[2] | h[3] << 8, h[4], h[5]
    to = b * 0x4000 + t - 0x4000
    so = b * 0x4000 + s - 0x4000
    return (n, rom[to:to + 16 * n], rom[so:so + 3 * (n // 2)])


def pair_frames(rrom, drom, rrows, drows):
    rh = [int(r["frame_header"][1:], 16) for r in rrows]
    dh = [int(r["frame_header"][1:], 16) for r in drows]
    rs = [frame_signature(rrom, a) for a in rh]
    ds = [frame_signature(drom, a) for a in dh]
    pairs, ronly, donly = [], [], []
    sm = difflib.SequenceMatcher(None, rs, ds, autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        n = min(i2 - i1, j2 - j1)
        for k in range(n):
            pairs.append((rrows[i1 + k], drows[j1 + k]))
        ronly += rrows[i1 + n:i2]
        donly += drows[j1 + n:j2]
    return pairs, ronly, donly


def canvas_of(w, h):
    return [[(0, 0, 0, 0)] * w for _ in range(h)]


def blit(dst, src, x0, y0):
    for y, row in enumerate(src):
        for x, p in enumerate(row):
            dst[y0 + y][x0 + x] = p


def side_by_side(a, b, ao=(0, 0), bo=(0, 0)):
    """a, b: (w, h, rows); ao, bo: origin of each (sprites). Returns (w, h, rows, pixels that differ)."""
    ax, ay = ao
    bx, by = bo
    ox, oy = max(ax, bx), max(ay, by)
    w = max(a[0] - ax, b[0] - bx) + ox
    h = max(a[1] - ay, b[1] - by) + oy
    ca, cb = canvas_of(w, h), canvas_of(w, h)
    blit(ca, a[2], ox - ax, oy - ay)
    blit(cb, b[2], ox - bx, oy - by)
    diff, changed = canvas_of(w, h), 0
    for y in range(h):
        for x in range(w):
            pa, pb = ca[y][x], cb[y][x]
            same = (pa[3] == 0 and pb[3] == 0) or pa == pb
            if not same:
                changed += 1
                diff[y][x] = MAGENTA
            elif pb[3]:
                g = (pb[0] * 30 + pb[1] * 59 + pb[2] * 11) // 100 // 3 + 40
                diff[y][x] = (g, g, g, 255)
    if changed == 0:
        return None
    # same picture in other colours: the same pixels are drawn and each retail
    # colour always becomes the same demo colour
    fwd, back, recolour = {}, {}, True
    for y in range(h):
        for x in range(w):
            pa, pb = ca[y][x], cb[y][x]
            if (pa[3] == 0) != (pb[3] == 0):
                recolour = False
                break
            if pa[3] and (fwd.setdefault(pa, pb) != pb or back.setdefault(pb, pa) != pa):
                recolour = False
                break
        if not recolour:
            break
    if w > 2 * h:  # wide: stack
        out = canvas_of(w, 3 * h + 2 * GAP)
        for k, c in enumerate((ca, cb, diff)):
            blit(out, c, 0, k * (h + GAP))
        return w, 3 * h + 2 * GAP, out, changed, recolour
    out = canvas_of(3 * w + 2 * GAP, h)
    for k, c in enumerate((ca, cb, diff)):
        blit(out, c, k * (w + GAP), 0)
    return 3 * w + 2 * GAP, h, out, changed, recolour


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        print(__doc__)
        sys.exit(1)
    retail_repo, retail_rom = args[0], args[1]
    demo_rom = args[2] if len(args) > 2 else os.path.join(ROOT, "baserom.gbc")
    out = args[3] if len(args) > 3 else os.path.join(ROOT, "assets")
    rdir, ddir, cdir = os.path.join(out, "retail"), out, os.path.join(out, "compare")
    extract(os.path.join(retail_repo, "tools"), retail_rom, rdir)
    extract(HERE, demo_rom, ddir)
    if os.path.exists(cdir):
        shutil.rmtree(cdir)
    rrom, drom = open(retail_rom, "rb").read(), open(demo_rom, "rb").read()
    index = []

    def compare(kind, rpath, dpath, name, ro=(0, 0), do=(0, 0)):
        res = side_by_side(read_rgba(rpath), read_rgba(dpath), ro, do)
        if res is None:
            return
        w, h, rows, changed, recolour = res
        sub = os.path.join("palette_only", kind) if recolour else kind
        write_rgba_png(os.path.join(cdir, sub, name), w, h, rows)
        index.append([kind, name, os.path.relpath(rpath, out), os.path.relpath(dpath, out), changed,
                      "colours only" if recolour else "drawing"])

    def only(side, kind, path):
        dst = os.path.join(cdir, side + "_only", kind, os.path.basename(path))
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(path, dst)
        index.append([kind, os.path.basename(path), os.path.relpath(path, out) if side == "retail" else "",
                      os.path.relpath(path, out) if side == "demo" else "", "", side + " only"])

    # sprite frames
    fr, fd = (os.path.join(x, "sprites", "frames") for x in (rdir, ddir))
    rrows, drows = read_index(os.path.join(fr, "index.csv")), read_index(os.path.join(fd, "index.csv"))
    pairs, ronly, donly = pair_frames(rrom, drom, rrows, drows)
    for r, d in pairs:
        compare("frames", os.path.join(fr, r["file"]), os.path.join(fd, d["file"]), d["file"],
                (int(r["origin_x"]), int(r["origin_y"])), (int(d["origin_x"]), int(d["origin_y"])))
    for r in ronly:
        only("retail", "frames", os.path.join(fr, r["file"]))
    for d in donly:
        only("demo", "frames", os.path.join(fd, d["file"]))
    # animations: by their frames (through the frame pairing), else by name
    ar, ad = (os.path.join(x, "sprites", "anims") for x in (rdir, ddir))
    ra = read_index(os.path.join(ar, "index.csv"))
    da = read_index(os.path.join(ad, "index.csv"))
    fmap = {r["file"][:-4]: d["file"][:-4] for r, d in pairs}
    by_frames = {}
    for d in da:
        by_frames.setdefault(tuple(d["frames"].split()), []).append(d)
    left_d = {d["file"]: d for d in da}
    apairs, left_r = [], []
    for r in ra:
        key = tuple(fmap.get(f, "?") for f in r["frames"].split())
        cands = [d for d in by_frames.get(key, []) if d["file"] in left_d]
        same = [d for d in cands if d["file"] == r["file"]]
        d = (same or cands or [left_d.get(r["file"])])[0]
        if d is not None and d["file"] in left_d:
            apairs.append((r, d))
            del left_d[d["file"]]
        else:
            left_r.append(r)
    for r, d in apairs:
        compare("anims", os.path.join(ar, r["file"]), os.path.join(ad, d["file"]), d["file"],
                (int(r["origin_x"]), int(r["origin_y"])), (int(d["origin_x"]), int(d["origin_y"])))
    for r in left_r:
        only("retail", "anims", os.path.join(ar, r["file"]))
    for d in left_d.values():
        only("demo", "anims", os.path.join(ad, d["file"]))
    # backgrounds, by file name
    br, bd = (os.path.join(x, "backgrounds") for x in (rdir, ddir))
    for sub in sorted(set(os.listdir(br)) | set(os.listdir(bd))):
        rf = set(os.listdir(os.path.join(br, sub))) if os.path.isdir(os.path.join(br, sub)) else set()
        df = set(os.listdir(os.path.join(bd, sub))) if os.path.isdir(os.path.join(bd, sub)) else set()
        for f in sorted(rf & df):
            compare(sub, os.path.join(br, sub, f), os.path.join(bd, sub, f), f)
        # the rest: same size and less than half the pixels different
        lr = {f: read_rgba(os.path.join(br, sub, f)) for f in sorted(rf - df)}
        ld = {f: read_rgba(os.path.join(bd, sub, f)) for f in sorted(df - rf)}
        cost = []
        for f, a in lr.items():
            for g, b in ld.items():
                if (a[0], a[1]) != (b[0], b[1]):
                    continue
                # likeness over the pixels that aren't black or empty in either picture
                inked = diff = 0
                for ra_, rb_ in zip(a[2], b[2]):
                    for pa, pb in zip(ra_, rb_):
                        if (pa[3] and pa[:3] != (0, 0, 0)) or (pb[3] and pb[:3] != (0, 0, 0)):
                            inked += 1
                            diff += pa != pb
                if inked and diff * 2 < inked:
                    cost.append((diff / inked, f, g))
        for _, f, g in sorted(cost):
            if f in lr and g in ld:
                compare(sub, os.path.join(br, sub, f), os.path.join(bd, sub, g), "%s__%s" % (f[:-4], g))
                del lr[f], ld[g]
        for f in lr:
            only("retail", sub, os.path.join(br, sub, f))
        for g in ld:
            only("demo", sub, os.path.join(bd, sub, g))
    os.makedirs(cdir, exist_ok=True)
    with open(os.path.join(cdir, "index.csv"), "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["kind", "name", "retail", "demo", "pixels_differing", "difference"])
        wr.writerows(index)
    from collections import Counter
    c = Counter((k, t) for k, _, _, _, _, t in index)
    for (k, t), n in sorted(c.items()):
        print("%-10s %-12s %d" % (k, t, n))
    print("written to %s" % cdir)


if __name__ == "__main__":
    main()
