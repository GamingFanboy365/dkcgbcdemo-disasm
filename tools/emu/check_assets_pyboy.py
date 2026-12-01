#!/usr/bin/env python3
"""Check tools/extract_assets.py against the running game, in PyBoy.

  pip install pyboy
  python3 tools/emu/check_assets_pyboy.py [--level N] [--samples K] [baserom.gbc] [assets]
  python3 tools/emu/check_assets_pyboy.py --all [baserom.gbc] [assets]

Boots the demo headless, goes through the menus into Jungle Hijinxs (the
same button presses every time), then walks right, jumping now and then,
and once a second compares the screen with the exported graphics. With
--level N (a level number, as in LevelTable) the emulator runs a copy of
the ROM, made in memory and never saved, whose LevelTable entry for
Jungle Hijinxs points at level N's entrances, so the same button presses
lead into level N instead; --all checks every level, four at a time, and
prints a table; with --record it also writes the palette every frame
was drawn in to tools/emu/observed_palettes_demo.txt.

"sprites" counts pixels drawn in the exported palette; "drawing" in the
palette the game used, found by lining the frame up by its shape and
trying all 64 object palettes (objects such as Kritters come in several
colours with the same frames, and the export gives each frame one).

  tiles       every BG tile in both VRAM banks against the level's tileset
  background  the screen against the level map render at the camera position
              (assets/backgrounds is not needed: the map is drawn again here)
  sprites     each object on screen: its current frame (OBJ_FRAME) from
              assets/sprites/frames, flipped as its OAM attributes say,
              drawn at its position (OBJ_X/OBJ_Y minus the camera)

Colours are compared as the hardware's 5-bit values, because PyBoy turns
them into RGB a little differently from the extractor (x * 8 against
x * 8 + x / 4). Positions are allowed to be up to 6 pixels off, because the
RAM the script reads has moved on a frame from what is on screen. Samples
taken while the screen fades (after a death, say) are skipped. What stays
different is the HUD's digits (drawn outside the frame table) and objects
just off the edge of the screen.
"""
import csv
import os
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
import backgrounds as bg  # noqa: E402

JUNGLE_HIJINXS = 0x21
OBJECTS, OBJ_SIZE = 0xC800, 0x40
HCAMERA = 0xFF89


def check(rom_path, assets, level=JUNGLE_HIJINXS, nsamples=60, quiet=False):
    """Returns a dict of the results for one level."""
    import io
    from pyboy import PyBoy
    from PIL import Image
    say = (lambda *a: None) if quiet else print
    frames_dir = os.path.join(assets, "sprites", "frames")
    idx = {r["frame_header"]: r for r in csv.DictReader(open(os.path.join(frames_dir, "index.csv")))}
    rom = bytearray(open(rom_path, "rb").read())
    import hints
    lt = hints.LEVELS["table"][1]
    if level != JUNGLE_HIJINXS:
        src, dst = bg.off(4, lt + 4 * level), bg.off(4, lt + 4 * JUNGLE_HIJINXS)
        rom[dst:dst + 4] = rom[src:src + 4]
        if not rom[dst + 2] | rom[dst + 3]:  # one entrance only (boss levels): use it for both
            rom[dst + 2:dst + 4] = rom[dst:dst + 2]
    rom = bytes(rom)
    entrance = rom[bg.off(4, lt + 4 * JUNGLE_HIJINXS)] | rom[bg.off(4, lt + 4 * JUNGLE_HIJINXS + 1)] << 8
    desc = rom[bg.off(4, entrance)] | rom[bg.off(4, entrance + 1)] << 8
    hdr = next(v[0] for v in bg.map_headers(rom).values() if desc in v[1])
    d = rom[bg.off(4, desc):bg.off(4, desc) + 12]
    canvas, w, h = bg.render_level(rom, hdr, d[1] | d[2] << 8)
    res = {"level": level, "desc": desc}

    pb = PyBoy(io.BytesIO(rom), window="null", cgb=True, sound_emulated=False)
    pb.set_emulation_speed(0)
    m = pb.memory
    # Rare logo, language, title, Adventure, file 1, world map, into the level
    for step in range(10):
        pb.tick(300)
        if step >= 3:
            pb.button("start")
            pb.tick(5)
    pb.tick(300)
    if m[0xC30D] != JUNGLE_HIJINXS:
        say("did not reach the level (wLevel = $%02x)" % m[0xC30D])
        res["error"] = "not reached"
        return res

    # tiles
    vram = [bytes(m[b, 0x8000:0x9FFF]) + bytes([m[b, 0x9FFF]]) for b in (0, 1)]
    ts = bg.Tileset(rom, hdr["ts_bank"], hdr["ts"])
    same = 0
    for vb in (0, 1):
        for t in range(256):
            va = (0x1000 + t * 16) if t < 128 else (0x800 + (t - 128) * 16)
            ra = bg.off(hdr["ts_bank"], ts.tile_addr(vb, t))
            same += vram[vb][va:va + 16] == rom[ra:ra + 16]
    res["tiles"] = same
    say("tiles: %d of 512 in VRAM are the tileset's" % same)

    q = lambda c: tuple(x >> 3 for x in c[:3])  # noqa: E731
    pb_, pa_, _ = hints.PALETTES["bank"], hints.PALETTES["obj_palettes"][0], hints.PALETTES["obj_palettes"][1]
    objpals = [[q(c) for c in bg.palettes_at(rom, pb_, pa_ + 8 * k, 1)[0]] for k in range(64)]
    images = {}

    def frame_points(r, flip):
        """[(x, y, colour index in the PNG, 5-bit colour)] of the frame's drawn pixels."""
        key = (r["file"], flip)
        if key not in images:
            im = Image.open(os.path.join(frames_dir, r["file"]))
            pal = im.getpalette()
            ox, oy = int(r["origin_x"]), int(r["origin_y"])
            if flip:
                im = im.transpose(Image.FLIP_LEFT_RIGHT)
                ox = im.width - 1 - ox
            pts = []
            for yy in range(im.height):
                for xx in range(im.width):
                    v = im.getpixel((xx, yy))
                    if v % 4:
                        pts.append((xx - ox, yy - oy, v, q(pal[3 * v:3 * v + 3])))
            images[key] = pts
        return images[key]

    sprite_ex = []

    def add_points(fr, flip):
        """For frames whose sprites carry palette offsets: [(x, y, colour, offset)]."""
        key = ("add", fr, flip)
        if key not in images:
            if not sprite_ex:
                sys.path.insert(0, os.path.dirname(HERE))
                from extract_assets import SpriteExtractor
                sprite_ex.append(SpriteExtractor(rom))
            pts = []
            for sx, sy, px, add in sprite_ex[0].sprites(fr):
                for r_ in range(16):
                    for c_ in range(8):
                        if px[r_][c_]:
                            dxp = sx + c_
                            pts.append((-dxp if flip else dxp, sy + r_, px[r_][c_], add))
            images[key] = pts
        return images[key]

    seen_add = defaultdict(lambda: defaultdict(int))  # (frame, offset) -> palette -> times
    per_frame = defaultdict(lambda: [0, 0])     # exported palette: pixels the same, pixels
    drawing = defaultdict(lambda: [0, 0])       # best of the 64 palettes: pixels the same, pixels
    seen = defaultdict(lambda: defaultdict(int))  # frame header -> palette the game drew it in -> times
    bg_same = bg_all = samples = skipped = 0
    pb.button_press("right")
    for k in range(nsamples):
        if k % 3 == 0:
            pb.button("a")
        pb.tick(60)
        if m[0xC30D] != JUNGLE_HIJINXS:
            break
        shot = pb.screen.image.convert("RGB")
        scr = [[q(shot.getpixel((x, y))) for x in range(160)] for y in range(144)]
        cam = (m[HCAMERA] | m[HCAMERA + 1] << 8, m[HCAMERA + 2] | m[HCAMERA + 3] << 8)
        # line the map up with the screen first (sprites cover little of it)
        best = (-1, 0, 0)
        for dy in range(-6, 7):
            for dx in range(-6, 7):
                e = t = 0
                for yy in range(0, 144, 3):
                    for xx in range(0, 160, 3):
                        cy, cx = cam[1] + yy + dy, cam[0] + xx + dx
                        if 0 <= cy < len(canvas) and 0 <= cx < w:
                            t += 1
                            e += scr[yy][xx] == q(canvas[cy][cx])
                if t and e / t > best[0]:
                    best = (e / t, dx, dy)
        if best[0] < 0.5:  # fading, or another screen
            skipped += 1
            continue
        _, bdx, bdy = best

        def bg_at(sx, sy):
            cy, cx = cam[1] + sy + bdy, cam[0] + sx + bdx
            return q(canvas[cy][cx]) if 0 <= cy < len(canvas) and 0 <= cx < w else None
        sprite_px = set()
        for slot in range(32):
            o = OBJECTS + OBJ_SIZE * slot
            if not m[o]:
                continue
            fr = m[o + 0x20] | m[o + 0x21] << 8
            r = idx.get("$%04x" % fr)
            x = (m[o + 0x14] | m[o + 0x15] << 8) - cam[0]
            y = (m[o + 0x1D] | m[o + 0x1E] << 8) - cam[1]
            if not r or not (-48 < x < 208 and -48 < y < 192):
                continue
            pts = frame_points(r, bool(m[o + 0x1F] & 0x20))
            one_palette = r.get("palettes_in_file", "1") == "1"
            # 1. with the exported colours, allowing the position to be a few pixels off
            best = None
            for dy in range(-6, 7):
                for dx in range(-6, 7):
                    hit = tot = 0
                    for px, py, v, c in pts:
                        sx, sy = x + px + dx, y + py + dy
                        if 0 <= sx < 160 and 0 <= sy < 144:
                            tot += 1
                            hit += scr[sy][sx] == c
                    if tot and (best is None or hit / tot > best[0]):
                        best = (hit / tot, hit, tot, dx, dy)
            if best is None:
                continue
            _, hit, tot, dx, dy = best
            dhit, dtot, pid = hit, tot, None
            if hit < 0.9 * tot and not one_palette:
                # sprites with palette offsets: line up by shape, then fit each offset's palette
                apts = add_points(fr, bool(m[o + 0x1F] & 0x20))
                bestp = None
                for dy2 in range(-6, 7):
                    for dx2 in range(-6, 7):
                        n = t = 0
                        for px, py, v, a_ in apts:
                            sx, sy = x + px + dx2, y + py + dy2
                            if 0 <= sx < 160 and 0 <= sy < 144:
                                t += 1
                                n += scr[sy][sx] != bg_at(sx, sy)
                        if t and (bestp is None or n > bestp[0]):
                            bestp = (n, dx2, dy2)
                if bestp:
                    _, dx2, dy2 = bestp
                    on = [(px, py, v, a_) for px, py, v, a_ in apts
                          if 0 <= x + px + dx2 < 160 and 0 <= y + py + dy2 < 144]
                    n_all, fits = 0, {}
                    for a_ in sorted(set(t_[3] for t_ in on)):
                        grp = [t_ for t_ in on if t_[3] == a_]
                        bp = max(range(64), key=lambda p: sum(scr[y + py + dy2][x + px + dx2] == objpals[p][v]
                                                               for px, py, v, _ in grp))
                        nn = sum(scr[y + py + dy2][x + px + dx2] == objpals[bp][v] for px, py, v, _ in grp)
                        n_all += nn
                        if nn >= 0.9 * len(grp):
                            fits[a_] = bp
                    if on and n_all / len(on) > dhit / dtot:
                        dhit, dtot, dx, dy = n_all, len(on), dx2, dy2
                        for a_, bp in fits.items():
                            seen_add[(fr, a_)][bp] += 1
            if hit < 0.9 * tot and one_palette:
                # 2. by shape: where the screen is not the map, then the palette that fits best
                bestp = None
                for dy2 in range(-6, 7):
                    for dx2 in range(-6, 7):
                        n = t = 0
                        for px, py, v, c in pts:
                            sx, sy = x + px + dx2, y + py + dy2
                            if 0 <= sx < 160 and 0 <= sy < 144:
                                t += 1
                                n += scr[sy][sx] != bg_at(sx, sy)
                        if t and (bestp is None or n > bestp[0]):
                            bestp = (n, dx2, dy2)
                _, dx2, dy2 = bestp
                on = [(px, py, v) for px, py, v, c in pts if 0 <= x + px + dx2 < 160 and 0 <= y + py + dy2 < 144]
                for p in range(64):
                    n = sum(scr[y + py + dy2][x + px + dx2] == objpals[p][v % 4] for px, py, v in on)
                    if on and n / len(on) > dhit / dtot:
                        dhit, dtot, pid, dx, dy = n, len(on), p, dx2, dy2
            elif one_palette and hit >= 0.9 * tot and r["palette"] != "":
                pid = int(r["palette"])
            if pid is not None and dhit >= 0.9 * dtot:
                seen[fr][pid] += 1
            for px, py, v, c in pts:
                sx, sy = x + px + dx, y + py + dy
                if 0 <= sx < 160 and 0 <= sy < 144:
                    sprite_px.add((sx, sy))
            per_frame[r["file"]][0] += hit
            per_frame[r["file"]][1] += tot
            drawing[r["file"]][0] += dhit
            drawing[r["file"]][1] += dtot
        for yy in range(144):
            for xx in range(160):
                b_ = bg_at(xx, yy)
                if (xx, yy) not in sprite_px and b_ is not None:
                    bg_all += 1
                    bg_same += scr[yy][xx] == b_
        samples += 1
    hit = sum(v[0] for v in per_frame.values())
    tot = sum(v[1] for v in per_frame.values())
    dh = sum(v[0] for v in drawing.values())
    dt = sum(v[1] for v in drawing.values())
    res.update(samples=samples, skipped=skipped, bg=(bg_same, bg_all), sprites=(hit, tot), drawing=(dh, dt),
               frames=len(per_frame), seen={f: dict(v) for f, v in seen.items()},
               seen_add={f: dict(v) for f, v in seen_add.items()},
               worst=sorted(((a / b, f, a, b) for f, (a, b) in drawing.items() if a < 0.9 * b))[:5])
    say("samples: %d (%d skipped while fading)" % (samples, skipped))
    say("background: %d of %d pixels the same (%.2f%%)" % (bg_same, bg_all, 100 * bg_same / max(bg_all, 1)))
    say("sprites in the exported palettes: %d of %d pixels the same (%.2f%%), %d frames seen" % (
        hit, tot, 100 * hit / max(tot, 1), len(per_frame)))
    say("sprites in the palette the game used: %d of %d pixels the same (%.2f%%)" % (dh, dt, 100 * dh / max(dt, 1)))
    for f, (a, b) in sorted(drawing.items(), key=lambda kv: kv[1][0] / kv[1][1]):
        if a < 0.9 * b:
            say("  %-40s %d of %d" % (f, a, b))
    return res


def _one(args):
    rom_path, assets, level, n = args
    try:
        return check(rom_path, assets, level, n, quiet=True)
    except Exception as e:  # keep going with the other levels
        return {"level": level, "error": repr(e)}


def main():
    args = sys.argv[1:]
    level, n, every, record = JUNGLE_HIJINXS, 60, False, False
    if "--record" in args:
        record = True
        args.remove("--record")
    if "--all" in args:
        every = True
        args.remove("--all")
    for opt in ("--level", "--samples"):
        if opt in args:
            k = args.index(opt)
            v = int(args[k + 1], 0)
            del args[k:k + 2]
            if opt == "--level":
                level = v
            else:
                n = v
    rom_path = args[0] if args else os.path.join(ROOT, "baserom.gbc")
    assets = args[1] if len(args) > 1 else os.path.join(ROOT, "assets")
    if not every:
        res = check(rom_path, assets, level, n)
        return 1 if "error" in res else 0
    import levelnames
    from multiprocessing import Pool
    rom = open(rom_path, "rb").read()
    names = levelnames.tables(rom)[2]
    import hints
    lt = hints.LEVELS["table"][1]
    levels = [lv for lv in range(hints.LEVELS["table"][2])
              if rom[bg.off(4, lt + 4 * lv)] | rom[bg.off(4, lt + 4 * lv + 1)]]
    with Pool(4) as pool:
        results = pool.map(_one, [(rom_path, assets, lv, n) for lv in levels])
    print("%-5s %-24s %7s %8s %10s %10s %10s %7s" % ("level", "name", "tiles", "samples", "background",
                                                       "sprites", "drawing", "frames"))
    for r in results:
        name = names.get(r["level"], "?")
        if "error" in r:
            print("$%02x   %-24s %s" % (r["level"], name, r["error"]))
            continue
        b, s, dr = r["bg"], r["sprites"], r["drawing"]
        print("$%02x   %-24s %3d/512 %4d (%2d) %9.2f%% %9.2f%% %9.2f%% %7d" % (
            r["level"], name, r["tiles"], r["samples"], r["skipped"], 100 * b[0] / max(b[1], 1),
            100 * s[0] / max(s[1], 1), 100 * dr[0] / max(dr[1], 1), r["frames"]))
    for r in results:
        for q_, f, a, b in r.get("worst", []):
            print("  $%02x %-40s %d of %d sprite pixels" % (r["level"], f, a, b))
    if record:
        # the palettes each frame was drawn in, over all levels (for tools/frame_palettes.py)
        total = defaultdict(lambda: defaultdict(int))
        for r in results:
            for f, pals in r.get("seen", {}).items():
                for p_, n_ in pals.items():
                    total[f][p_] += n_
        with open(os.path.join(HERE, "observed_palettes_demo.txt"), "w") as f:
            f.write("# Object palettes the demo's sprite frames were drawn in, seen in PyBoy by\n"
                    "# tools/emu/check_assets_pyboy.py --all --record (each level, walking right).\n"
                    "# frame header: palette number x times seen, most seen first.\n")
            for fr in sorted(total):
                pals = sorted(total[fr].items(), key=lambda kv: -kv[1])
                f.write("%04x: %s\n" % (fr, " ".join("%d x%d" % pn for pn in pals)))
        print("wrote %d frames to tools/emu/observed_palettes_demo.txt" % len(total))
        total = defaultdict(lambda: defaultdict(int))
        for r in results:
            for fa, pals in r.get("seen_add", {}).items():
                for p_, n_ in pals.items():
                    total[fa][p_] += n_
        with open(os.path.join(HERE, "observed_sprite_palettes_demo.txt"), "w") as f:
            f.write("# For frames whose sprites add an offset to the object's palette slot (large\n"
                    "# frames): the palette the demo drew the sprites with each offset in, seen in\n"
                    "# PyBoy by tools/emu/check_assets_pyboy.py --all --record.\n"
                    "# frame header offset: palette number x times seen, most seen first.\n")
            for fr, a_ in sorted(total):
                pals = sorted(total[(fr, a_)].items(), key=lambda kv: -kv[1])
                f.write("%04x %d: %s\n" % (fr, a_, " ".join("%d x%d" % pn for pn in pals)))
        print("wrote %d frame offsets to tools/emu/observed_sprite_palettes_demo.txt" % len(total))
    return 0


if __name__ == "__main__":
    sys.exit(main())
