#!/usr/bin/env python3
"""Extract the demo's graphics as ordinary PNG files, in their game colours.

  python3 tools/extract_assets.py [baserom.gbc] [outdir]     (make assets)
  python3 tools/extract_assets.py --tools OTHER/tools ROM OUT  (with another project's tools)

Writes into outdir (default assets/, not part of the build):

  sprites/frames/NAME.png    every sprite frame of the main game (bank $20 frame
                             table), assembled from its 8x16 sprites at the
                             Game Boy's own resolution (1 pixel = 1 pixel), in
                             the object palette it is drawn with. The PNG is
                             indexed: index 4p + c is colour c of palette p
                             (one palette, or one per sprite palette for large
                             frames), colour 0 transparent
  sprites/palettes/frames/NAME.pal, .png
                             that frame's palette(s) on their own: JASC-PAL
                             text (most pixel editors load it) and swatches
  sprites/frames/index.csv   per frame: file, frame header, size, where the
                             object's origin is in the image, palette, and how
                             the palette was found
  sprites/variants/NAME__palNN.png
                             frames the game draws in more than one palette (Kritters,
                             Klumps... come in several colours): the same frame in
                             each other palette seen in the running game, with
                             sprites/palettes/variants/ and an index.csv
  sprites/anims/NAME.png     every animation script (bank $04) as a strip of
                             equal cells, one per step, with the object's origin
                             at the same place in each cell
  sprites/palettes/anims/    the palettes of each strip, the same way
  sprites/anims/index.csv    per strip: frames in order, frames per step, cell
                             size and origin, and whether the script loops
  palettes/obj_palettes.png  the 64 object palettes (one row each)
  backgrounds/...            level maps, full screens, world maps, title
                             screens, front-end pictures and the Funky's Fishing
                             screen (tools/backgrounds.py)
  tilesets/GROUP/NAME/       one folder per BG tileset, named after the first
                             picture that uses it (GROUP: levels, world_maps,
                             title, screens, pictures, fishing):
      vram.png               tile numbers 0-255 of VRAM bank 0 (left) and bank 1
                             (right), 16 to a row, as the maps number them; each
                             tile in the palette it is drawn with most often
                             (tiles no picture uses are left faint grey)
      vram_raw.png           the same tiles in the four greys
      palettes.png           the palettes the tileset is drawn with, most used first
      blocks.png             level tilesets: the 32x32 blocks (4x4 tiles) the way
                             the game holds them: 8 sets by attribute (0-7) of 128
                             blocks in block-number order, 16 to a row; blocks no
                             level uses are faded
  tilesets/index.csv         where each tileset is and what uses it

Palettes come from tools/frame_palettes.py, in this order: the palette the
demo was seen drawing the frame in (tools/emu/observed_palettes_demo.txt, from
tools/emu/check_assets_pyboy.py), the palette seen in the running retail game
for the same graphics (tools/emu/observed_palettes.txt),
the one the demo's code gives the object, the one the retail disassembly's
tools give the same graphics (tools/emu/retail_frame_palettes.txt), or one
inferred from the scripts next to it. index.csv says which ("demo",
"observed", "object", "retail", "inferred"). Frames no object is known to
use are drawn in the four greys and marked "none".

Frames whose sprites carry their own palette offset (large frames, 3-byte
sprite lists) get the right palette per sprite, as the hardware does.
"""
import csv
import os
import struct
import sys
import zlib

# --tools DIR runs this with another copy of the project's tools (the retail
# disassembly's, for tools/compare_assets.py); the default is this directory.
if "--tools" in sys.argv:
    _k = sys.argv.index("--tools")
    TOOLS = os.path.abspath(sys.argv[_k + 1])
    del sys.argv[_k:_k + 2]
else:
    TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
import hints  # noqa: E402
from gfx import frames, sprite_positions, tiles_to_rows  # noqa: E402
from tracer import off  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GREYS = [(255, 255, 255), (170, 170, 170), (85, 85, 85), (0, 0, 0)]


def write_rgba_png(path, w, h, pixels):
    """pixels: rows of (r, g, b, a) tuples."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = b"".join(b"\0" + bytes(v for px in row for v in px) for row in pixels)

    def chunk(kind, data):
        c = kind + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def write_indexed_png(path, w, h, rows, palettes):
    """rows: colour indexes; palettes: list of 4-colour palettes. Index 4p + c is
    colour c of palette p; colour 0 of every palette is transparent."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    raw = b"".join(b"\0" + bytes(row) for row in rows)
    plte = b"".join(bytes(c) for p in palettes for c in p)
    trns = bytes(0 if i % 4 == 0 else 255 for i in range(4 * len(palettes)))

    def chunk(kind, data):
        c = kind + data
        return struct.pack(">I", len(data)) + c + struct.pack(">I", zlib.crc32(c) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 3, 0, 0, 0))
                + chunk(b"PLTE", plte) + chunk(b"tRNS", trns)
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


def write_palette_files(base, palettes):
    """base.pal (JASC-PAL, the format most pixel editors read) and base.png
    (one row of 4 swatches per palette) for a list of 4-colour palettes."""
    os.makedirs(os.path.dirname(base), exist_ok=True)
    cols = [c for p in palettes for c in p]
    with open(base + ".pal", "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n%d\n" % len(cols) + "".join("%d %d %d\n" % c for c in cols))
    sw = 8
    canvas = [[(0, 0, 0, 255)] * (4 * sw) for _ in range(len(palettes) * sw)]
    for i, p in enumerate(palettes):
        for c, col in enumerate(p):
            for y in range(sw):
                for x in range(sw):
                    canvas[i * sw + y][c * sw + x] = tuple(col) + (255,)
    write_rgba_png(base + ".png", 4 * sw, len(palettes) * sw, canvas)


class Slots:
    """The palettes used in one image, in the order they are first needed."""

    def __init__(self):
        self.palettes = []

    def __call__(self, cols):
        cols = tuple(tuple(c) for c in cols)
        if cols not in self.palettes:
            self.palettes.append(cols)
        return self.palettes.index(cols)


def label_names():
    """(bank, address) -> label name, from the same tables the generator uses."""
    import datanames
    import names
    out = dict(datanames.NAMES)
    out.update(names.NAMES)
    out.update(hints.NAMES)
    return out


class SpriteExtractor:
    def __init__(self, rom):
        from frame_palettes import FramePalettes
        self.rom = rom
        self.fp = FramePalettes(rom)
        self.t = self.fp.t
        self.names = label_names()
        self.fbank = self.t.frame_bank
        self.headers = {a: (tiles, spr, n, gb) for (a, tiles, spr, n, gb) in frames(rom)}

    def palette(self, header):
        pid, inferred = self.fp.palette_of(header)
        if pid is None:
            return None, "none"
        if header in getattr(self.fp, "observed_demo", dict)():
            return pid, "demo"
        if header in self.fp.observed():
            return pid, "observed"
        if not inferred and off(self.fbank, header) not in self.fp.votes and \
                header in getattr(self.fp, "retail", dict)():
            return pid, "retail"
        return pid, "inferred" if inferred else "object"

    def colours(self, pid, add=0, header=None):
        if pid is None:
            return GREYS
        p = self.fp.sprite_palette(header, pid, add) if add else pid
        return self.fp.colors(p & 0x3F)

    def sprites(self, header):
        """[(x, y, 8x16 colour indexes, palette add)] relative to the object's origin."""
        tiles, spr, n, gb = self.headers[header]
        if n == 0:
            return []
        o = off(gb, tiles)
        _, strip = tiles_to_rows(self.rom[o:o + n * 16])
        out = []
        for k, (x, y, add) in enumerate(sprite_positions(self.rom, gb, spr, n // 2)):
            out.append((x, y, [row[k * 8:k * 8 + 8] for row in strip], add & 3))
        return out

    def bbox(self, header):
        sp = self.sprites(header)
        if not sp:
            return None
        return (min(s[0] for s in sp), min(s[1] for s in sp),
                max(s[0] for s in sp) + 8, max(s[1] for s in sp) + 16)

    def draw(self, canvas, header, ox, oy, slots):
        """Draw the frame's colour indexes with the object's origin at (ox, oy)
        of canvas; slots (a Slots) gives each palette its place."""
        pid, _ = self.palette(header)
        for x, y, px, add in self.sprites(header):
            base = 4 * slots(self.colours(pid, add, header))
            for r in range(16):
                for c in range(8):
                    v = px[r][c]
                    if v:
                        canvas[oy + y + r][ox + x + c] = base + v

    def frame_name(self, header):
        n = self.names.get((self.fbank, header))
        return n or "Frame_%02x_%04x" % (self.fbank, header)

    def write_frames(self, outdir, paldir):
        rows, count, seen = [], 0, {}
        for header in sorted(self.headers):
            bb = self.bbox(header)
            if bb is None:
                continue
            x0, y0, x1, y1 = bb
            w, h = x1 - x0, y1 - y0
            canvas = [[0] * w for _ in range(h)]
            slots = Slots()
            self.draw(canvas, header, -x0, -y0, slots)
            name = self.frame_name(header)
            seen[name] = seen.get(name, 0) + 1
            if seen[name] > 1:
                name += "_%d" % seen[name]
            write_indexed_png(os.path.join(outdir, name + ".png"), w, h, canvas, slots.palettes)
            write_palette_files(os.path.join(paldir, name), slots.palettes)
            pid, how = self.palette(header)
            tiles, spr, n, gb = self.headers[header]
            rows.append([name + ".png", "$%04x" % header, "$%02x:%04x" % (gb, tiles), w, h, -x0, -y0,
                         "" if pid is None else pid, how, len(slots.palettes)])
            count += 1
        with open(os.path.join(outdir, "index.csv"), "w", newline="") as f:
            wr = csv.writer(f)
            wr.writerow(["file", "frame_header", "tiles", "width", "height", "origin_x", "origin_y",
                         "palette", "palette_source", "palettes_in_file"])
            wr.writerows(rows)
        return count, rows

    def write_variants(self, outdir, paldir):
        """Frames the game draws in more than one palette (Kritters, Klumps and
        the like come in several colours with the same frames): one more
        indexed PNG per extra palette seen in the running game, NAME__palNN.png,
        and its palette files. Frames whose sprites carry their own palette
        offsets are left out."""
        rows = []
        names = {}
        for header in sorted(self.headers):
            seen = self.fp.observed().get(header, [])
            if len(seen) < 2 or self.bbox(header) is None:
                continue
            if any(add for _, _, _, add in self.sprites(header)):
                continue
            x0, y0, x1, y1 = self.bbox(header)
            w, h = x1 - x0, y1 - y0
            name = self.frame_name(header)
            names[name] = names.get(name, 0) + 1
            if names[name] > 1:
                name += "_%d" % names[name]
            for pid in seen[1:]:
                canvas = [[0] * w for _ in range(h)]
                for x, y, px, add in self.sprites(header):
                    for r in range(16):
                        for c in range(8):
                            if px[r][c]:
                                canvas[y - y0 + r][x - x0 + c] = px[r][c]
                cols = [tuple(self.fp.colors(pid))]
                fname = "%s__pal%02d" % (name, pid)
                write_indexed_png(os.path.join(outdir, fname + ".png"), w, h, canvas, cols)
                write_palette_files(os.path.join(paldir, fname), cols)
                rows.append([fname + ".png", "$%04x" % header, w, h, -x0, -y0, pid])
        if rows:
            with open(os.path.join(outdir, "index.csv"), "w", newline="") as f:
                wr = csv.writer(f)
                wr.writerow(["file", "frame_header", "width", "height", "origin_x", "origin_y", "palette"])
                wr.writerows(rows)
        return len(rows)

    # ------------------------------------------------------------ animations
    def scripts(self):
        """{script address: (name, [(frame header, frames per step)], loops)} for bank $04."""
        b = 0x04
        entries = []
        for o, item in self.t.data.items():
            if item[0] == "anim" and item[1] == b:
                entries += item[2]
        entries.sort()
        by_addr = {e[0]: i for i, e in enumerate(entries)}
        starts = sorted(set(a for (bb, a) in self.names if bb == b and a in by_addr
                            and self.names[(bb, a)].startswith("Anim")) |
                        {entries[i + 1][0] for i, e in enumerate(entries[:-1])
                         if e[1] == "cmd" and e[2] == 0})
        out = {}
        for s in starts:
            i, speed, steps, loops = by_addr[s], None, [], False
            while i < len(entries):
                e = entries[i]
                if e[1] == "frame":
                    steps.append((e[2], speed))
                elif e[2] == 1:
                    speed = e[3]
                elif e[2] == 0:
                    loops = e[4] is not None and 0x4000 <= e[4] < 0x8000
                    break
                i += 1
                if i < len(entries) and entries[i][0] in starts and steps:
                    break  # runs on into the next script
            if steps:
                out[s] = (self.names.get((b, s)) or "Anim_04_%04x" % s, steps, loops)
        return out

    def write_anims(self, outdir, paldir):
        rows, count = [], 0
        for s, (name, steps, loops) in sorted(self.scripts().items()):
            boxes = [self.bbox(h) for h, _ in steps if h in self.headers]
            boxes = [bb for bb in boxes if bb]
            if not boxes:
                continue
            x0, y0 = min(bb[0] for bb in boxes), min(bb[1] for bb in boxes)
            x1, y1 = max(bb[2] for bb in boxes), max(bb[3] for bb in boxes)
            cw, ch = x1 - x0, y1 - y0
            canvas = [[0] * (cw * len(steps)) for _ in range(ch)]
            slots = Slots()
            for k, (h, _) in enumerate(steps):
                if h in self.headers and self.bbox(h):
                    self.draw(canvas, h, k * cw - x0, -y0, slots)
            if len(slots.palettes) > 64:  # more than an indexed PNG holds: plain colours
                write_rgba_png(os.path.join(outdir, name + ".png"), cw * len(steps), ch,
                               [[(0, 0, 0, 0) if v % 4 == 0 else slots.palettes[v // 4][v % 4] + (255,) for v in row]
                                for row in canvas])
            else:
                write_indexed_png(os.path.join(outdir, name + ".png"), cw * len(steps), ch, canvas, slots.palettes)
            write_palette_files(os.path.join(paldir, name), slots.palettes)
            rows.append([name + ".png", "$%04x" % s, cw, ch, -x0, -y0, "yes" if loops else "no",
                         " ".join(self.frame_name(h) for h, _ in steps),
                         " ".join("" if sp is None else str(sp) for _, sp in steps)])
            count += 1
        with open(os.path.join(outdir, "index.csv"), "w", newline="") as f:
            wr = csv.writer(f)
            wr.writerow(["file", "script", "cell_width", "cell_height", "origin_x", "origin_y", "loops",
                         "frames", "frames_per_step"])
            wr.writerows(rows)
        return count

    def write_palettes(self, path):
        sw = 8
        canvas = [[(0, 0, 0, 255)] * (4 * sw) for _ in range(64 * sw)]
        for p in range(64):
            for c, col in enumerate(self.fp.colors(p)):
                for y in range(sw):
                    for x in range(sw):
                        canvas[p * sw + y][c * sw + x] = col + (255,)
        write_rgba_png(path, 4 * sw, 64 * sw, canvas)


def write_backgrounds(rom, outdir, use=None):
    """Draws every background picture; with use (a TileUse), each tileset
    is credited to the first picture drawn with it."""
    import backgrounds as bg
    import levelnames
    descnames = levelnames.tables(rom)[0]
    labels = label_names()
    n, used = 0, set()

    def draw(group, name, render):
        nonlocal n
        if use is not None:
            use.context = (group, name)
        canvas = render()
        if canvas:
            bg.save(os.path.join(outdir, group, name + ".png"), canvas)
            n += 1

    for h, (hdr, descs) in sorted(bg.map_headers(rom).items()):
        d = rom[off(0x04, descs[0]):off(0x04, descs[0]) + 12]
        # named after the first level area that uses the map
        name = next((descnames[x].replace("LevelDesc_", "") for x in descs if x in descnames), None) \
            or "map_%04x" % h
        if name in used:
            name += "_map_%04x" % h
        used.add(name)
        draw("levels", name, lambda: bg.render_level(rom, hdr, d[1] | d[2] << 8)[0])
    for (bk, p) in sorted(bg.screens_in_flow(rom)):
        draw("screens", labels.get((bk, p)) or "screen_%02x_%04x" % (bk, p),
             lambda: bg.render_screen(rom, bg.screen_record(rom, bk, p)))
    for wm in bg.world_maps(rom):
        draw("world_maps", "world_%d" % wm["index"], lambda: bg.render_world_map(rom, wm))
    for k, scr in enumerate(hints.FISHING["screens"]):
        draw("fishing", ("fishing_1p", "fishing_link")[k], lambda: bg.render_fishing(rom, scr))
    for tv in bg.titles(rom):
        draw("title", "title_slot%d" % tv["slot"], lambda: bg.render_title(rom, tv))
    for r in bg.pictures(rom):
        if r["tile_bytes"] == 0:
            continue
        draw("pictures", "picture_%03d" % r["index"], lambda: bg.render_picture(rom, r))
    if use is not None:
        use.context = None
    return n


# ------------------------------------------------------------------ tilesets
class TileUse:
    """Records, while the background renderers draw, which tiles of which
    tileset are drawn with which palette (by hooking backgrounds.draw_tile)."""

    def __init__(self, bg):
        self.bg, self.orig = bg, bg.draw_tile
        self.uses = {}      # (bank, addr) -> {(vbank, tile): Counter(palette colours)}
        self.users = {}     # (bank, addr) -> [(group, name)] in the order they were drawn
        self.palettes = {}  # (bank, addr) -> {palette colours: count}
        self.objs = {}      # key -> the tileset object, to draw its tiles later
        self.context = None

    def __enter__(self):
        from collections import Counter

        def hook(canvas, x0, y0, tileset, t, attr, pals):
            # a tileset in ROM is known by its address; tiles assembled in VRAM
            # from several pieces (Funky's Fishing) by the picture drawing them
            key = (tileset.bank, tileset.addr) if hasattr(tileset, "bank") else ("vram",) + tuple(self.context or ())
            self.objs.setdefault(key, tileset)
            pal = tuple(pals[attr & 7])
            self.uses.setdefault(key, {}).setdefault(((attr >> 3) & 1, t), Counter())[pal] += 1
            self.palettes.setdefault(key, Counter())[pal] += 1
            if self.context and self.context not in self.users.setdefault(key, []):
                self.users[key].append(self.context)
            return self.orig(canvas, x0, y0, tileset, t, attr, pals)
        self.bg.draw_tile = hook
        return self

    def __exit__(self, *a):
        self.bg.draw_tile = self.orig


def rgb_to_rgba(canvas):
    return [[px + (255,) for px in row] for row in canvas]


def write_tilesets(rom, outdir, use, extents):
    """One folder per tileset: vram.png (tile numbers 0-255 of VRAM bank 0,
    then bank 1, 16 to a row, each tile in the palette it is drawn with
    most), vram_raw.png (the same in four greys), palettes.png (every
    palette its pictures draw it with, most used first) and, for level
    tilesets, blocks.png (see write_blocks)."""
    rows = []
    grey = [g for g in GREYS]
    for key in sorted(use.users, key=str):
        group, name = use.users[key][0]
        folder = os.path.join(outdir, group, name)
        ts = use.objs[key]
        n = extents.get(key, 512)
        sheet = [[(0, 0, 0, 0)] * 256 for _ in range(128)]
        raw = [[(0, 0, 0, 0)] * 256 for _ in range(128)]
        for k in range(min(n, 512)):
            vb, t = k // 256, k % 256
            x0, y0 = vb * 128 + (t % 16) * 8, (t // 16) * 8
            px = ts.tile(vb, t)
            c = use.uses[key].get((vb, t))
            pal = c.most_common(1)[0][0] if c else None
            for y in range(8):
                for x in range(8):
                    v = px[y][x]
                    raw[y0 + y][x0 + x] = grey[v] + (255,)
                    sheet[y0 + y][x0 + x] = (pal[v] + (255,)) if pal else (grey[v][:3] + (96,))
        write_rgba_png(os.path.join(folder, "vram.png"), 256, 128, sheet)
        write_rgba_png(os.path.join(folder, "vram_raw.png"), 256, 128, raw)
        pals = [p for p, _ in use.palettes[key].most_common()]
        sw = 8
        canvas = [[(0, 0, 0, 255)] * (4 * sw) for _ in range(len(pals) * sw)]
        for i, p in enumerate(pals):
            for c, col in enumerate(p):
                for y in range(sw):
                    for x in range(sw):
                        canvas[i * sw + y][c * sw + x] = col + (255,)
        write_rgba_png(os.path.join(folder, "palettes.png"), 4 * sw, len(pals) * sw, canvas)
        where = "$%02x:%04x" % key if key[0] != "vram" else "assembled in VRAM from several pieces"
        rows.append([os.path.join(group, name), where, min(n, 512), len(use.uses[key]),
                     len(pals), " ".join("%s/%s" % u for u in use.users[key])])
    with open(os.path.join(outdir, "index.csv"), "w", newline="") as f:
        wr = csv.writer(f)
        wr.writerow(["folder", "tiles_at", "tiles", "tiles_drawn", "palettes", "used_by"])
        wr.writerows(rows)
    return len(rows)


def write_blocks(rom, outdir, use):
    """The level blocks (32x32, 4x4 tiles) as the game holds them, for each
    level tileset: LoadMapColumn finds block n with attribute a in ROM bank
    (map header's block bank + bit 2 of a), at 16 pages ((a & 3) + $40 + 4k)
    of tile numbers at n and tile attributes at n + 1, so there are 8 sets
    (a = 0-7) of 128 blocks (n even). blocks.png shows set a as rows 8a to
    8a + 7, 16 blocks to a row in order of n, drawn with the tileset and the
    palette set of the first level that uses it. Blocks no level map uses
    are faded. With more than one block bank, blocks_BB.png per bank."""
    import backgrounds as bg
    sets = {}
    for h, (hdr, descs) in sorted(bg.map_headers(rom).items()):
        d = rom[off(0x04, descs[0]):off(0x04, descs[0]) + 12]
        key = (hdr["ts_bank"], hdr["ts"])
        ent = sets.setdefault(key, {}).setdefault(hdr["blocks"], {"used": set(), "pal": d[1] | d[2] << 8})
        for half in range(2 if hdr["flags"] & 2 else 1):
            num = bg.decompress(rom, hdr["map_bank"], hdr["layers"][3 * half])[0]
            att = bg.decompress(rom, hdr["map_bank"], hdr["layers"][3 * half + 1])[0]
            for i in range(min(len(num), len(att))):
                if num[i] or att[i]:
                    ent["used"].add((att[i] & 7, num[i] & 0xFE))
    n = 0
    for key, banks in sets.items():
        if key not in use.users:
            continue
        group, name = use.users[key][0]
        ts = bg.Tileset(rom, *key)
        for blocks, ent in sorted(banks.items()):
            pals = bg.palettes_at(rom, 0x80, ent["pal"])
            canvas = [[(0, 0, 0)] * 512 for _ in range(8 * 8 * 32)]
            faded = []
            for a in range(8):
                bbank = blocks + (a >> 2)
                hi = (a & 3) | 0x40
                for k in range(128):
                    num = 2 * k
                    x0, y0 = (k % 16) * 32, (a * 8 + k // 16) * 32
                    for ty in range(4):
                        for tx in range(4):
                            page = (hi + 4 * (4 * ty + tx)) & 0xFF
                            t = rom[off(bbank, page << 8 | num)]
                            at = rom[off(bbank, page << 8 | (num + 1))]
                            use.orig(canvas, x0 + tx * 8, y0 + ty * 8, ts, t, at, pals)
                    if (a, num) not in ent["used"]:
                        faded.append((x0, y0))
            rows = rgb_to_rgba(canvas)
            for x0, y0 in faded:
                for y in range(y0, y0 + 32):
                    for x in range(x0, x0 + 32):
                        r, g, b_, _ = rows[y][x]
                        rows[y][x] = (r, g, b_, 70)
            fname = "blocks.png" if len(banks) == 1 else "blocks_%02x.png" % blocks
            write_rgba_png(os.path.join(outdir, group, name, fname), 512, len(rows), rows)
            n += 1
    return n


def main():
    args = [a for a in sys.argv[1:]]
    rom_path = args[0] if args else os.path.join(ROOT, "baserom.gbc")
    out = args[1] if len(args) > 1 else os.path.join(ROOT, "assets")
    rom = open(rom_path, "rb").read()
    ex = SpriteExtractor(rom)
    nf, rows = ex.write_frames(os.path.join(out, "sprites", "frames"), os.path.join(out, "sprites", "palettes", "frames"))
    known = sum(1 for r in rows if r[-2] != "none")
    print("sprite frames: %d (%d with their palette)" % (nf, known))
    print("palette variants: %d" % ex.write_variants(os.path.join(out, "sprites", "variants"),
                                                      os.path.join(out, "sprites", "palettes", "variants")))
    print("animations: %d" % ex.write_anims(os.path.join(out, "sprites", "anims"),
                                            os.path.join(out, "sprites", "palettes", "anims")))
    ex.write_palettes(os.path.join(out, "palettes", "obj_palettes.png"))
    import backgrounds as bg
    with TileUse(bg) as use:
        print("backgrounds: %d" % write_backgrounds(rom, os.path.join(out, "backgrounds"), use))
    extents = {}
    for (b, a), pieces in bg.bg_tile_pieces(rom).items():
        extents[(b, a)] = sum(p[2] for p in pieces)
    print("tilesets: %d" % write_tilesets(rom, os.path.join(out, "tilesets"), use, extents))
    print("level block sets: %d" % write_blocks(rom, os.path.join(out, "tilesets"), use))
    print("written to %s" % out)


if __name__ == "__main__":
    main()
