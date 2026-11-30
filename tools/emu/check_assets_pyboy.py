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
prints a table.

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
    per_frame = defaultdict(lambda: [0, 0])
    bg_same = bg_all = samples = skipped = 0
    pb.button_press("right")
    for k in range(nsamples):
        if k % 3 == 0:
            pb.button("a")
        pb.tick(60)
        if m[0xC30D] != JUNGLE_HIJINXS:
            break
        shot = pb.screen.image.convert("RGB")
        cam = (m[HCAMERA] | m[HCAMERA + 1] << 8, m[HCAMERA + 2] | m[HCAMERA + 3] << 8)
        sprite_px, pending = set(), []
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
            im = Image.open(os.path.join(frames_dir, r["file"])).convert("RGBA")
            ox, oy = int(r["origin_x"]), int(r["origin_y"])
            if m[o + 0x1F] & 0x20:
                im = im.transpose(Image.FLIP_LEFT_RIGHT)
                ox = im.width - 1 - ox
            pts = [(xx, yy, q(im.getpixel((xx, yy)))) for yy in range(im.height) for xx in range(im.width)
                   if im.getpixel((xx, yy))[3]]
            best = None
            for dy in range(-6, 7):
                for dx in range(-6, 7):
                    hit = tot = 0
                    for xx, yy, c in pts:
                        sx, sy = x - ox + xx + dx, y - oy + yy + dy
                        if 0 <= sx < 160 and 0 <= sy < 144:
                            tot += 1
                            hit += q(shot.getpixel((sx, sy))) == c
                    if tot and (best is None or hit / tot > best[0]):
                        best = (hit / tot, hit, tot, dx, dy)
            if best is None:
                continue
            _, hit, tot, dx, dy = best
            for xx, yy, c in pts:
                sx, sy = x - ox + xx + dx, y - oy + yy + dy
                if 0 <= sx < 160 and 0 <= sy < 144:
                    sprite_px.add((sx, sy))
            pending.append((r["file"], hit, tot))
        best = (-1, 0, 0)
        for dy in range(-6, 7):
            for dx in range(-6, 7):
                e = t = 0
                for yy in range(0, 144, 3):
                    for xx in range(0, 160, 3):
                        cy, cx = cam[1] + yy + dy, cam[0] + xx + dx
                        if (xx, yy) not in sprite_px and 0 <= cy < len(canvas) and 0 <= cx < w:
                            t += 1
                            e += q(shot.getpixel((xx, yy))) == q(canvas[cy][cx])
                if t and e / t > best[0]:
                    best = (e / t, dx, dy)
        if best[0] < 0.5:  # fading, or another screen
            skipped += 1
            continue
        _, bdx, bdy = best
        for f, hit, tot in pending:
            per_frame[f][0] += hit
            per_frame[f][1] += tot
        for yy in range(144):
            for xx in range(160):
                cy, cx = cam[1] + yy + bdy, cam[0] + xx + bdx
                if (xx, yy) not in sprite_px and 0 <= cy < len(canvas) and 0 <= cx < w:
                    bg_all += 1
                    bg_same += q(shot.getpixel((xx, yy))) == q(canvas[cy][cx])
        samples += 1
    hit = sum(v[0] for v in per_frame.values())
    tot = sum(v[1] for v in per_frame.values())
    res.update(samples=samples, skipped=skipped, bg=(bg_same, bg_all), sprites=(hit, tot),
               frames=len(per_frame), worst=sorted(((a / b, f, a, b) for f, (a, b) in per_frame.items() if a < b))[:5])
    say("samples: %d (%d skipped while fading)" % (samples, skipped))
    say("background: %d of %d pixels the same (%.2f%%)" % (bg_same, bg_all, 100 * bg_same / max(bg_all, 1)))
    say("sprites: %d of %d pixels the same (%.2f%%), %d frames seen" % (hit, tot, 100 * hit / max(tot, 1),
                                                                        len(per_frame)))
    for f, (a, b) in sorted(per_frame.items(), key=lambda kv: kv[1][0] / kv[1][1]):
        if a < b:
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
    level, n, every = JUNGLE_HIJINXS, 60, False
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
    print("%-5s %-24s %6s %8s %10s %10s %7s" % ("level", "name", "tiles", "samples", "background", "sprites", "frames"))
    for r in results:
        name = names.get(r["level"], "?")
        if "error" in r:
            print("$%02x   %-24s %s" % (r["level"], name, r["error"]))
            continue
        b, s = r["bg"], r["sprites"]
        print("$%02x   %-24s %3d/512 %4d (%2d) %9.2f%% %9.2f%% %7d" % (
            r["level"], name, r["tiles"], r["samples"], r["skipped"], 100 * b[0] / max(b[1], 1),
            100 * s[0] / max(s[1], 1), r["frames"]))
    for r in results:
        for q_, f, a, b in r.get("worst", []):
            print("  $%02x %-40s %d of %d sprite pixels" % (r["level"], f, a, b))
    return 0


if __name__ == "__main__":
    sys.exit(main())
