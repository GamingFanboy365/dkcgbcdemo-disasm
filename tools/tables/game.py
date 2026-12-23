"""The levels, bosses, world map, title and flow script (banks $00-$0D)."""
import struct

CODE = [
    (0x00, 0x00F8),  # jp Save_EraseFile_Far, beside the two sound vectors; the retail front end calls its own
    (0x00, 0x2ED8),  # its target
    (0x00, 0x0385),  # waits a frames; no caller found
]

NAMES = {
    (0x00, 0x00F8): "Vector_00f8",
    (0x00, 0x0385): "WaitFrames_Unused",
    (0x00, 0x20B7): "WorldMapAnimTileSources",
    (0x00, 0x2271): "ByteTable_UpdateWorldMapScroll",
    (0x00, 0x2ED8): "Save_EraseFile_Far",   # file d; then falls into Save_ComputeSummaries
    (0x00, 0x36C1): "NoiseNotes",
    # the names their counterparts have in the retail game
    (0x04, 0x6C96): "MapPatch_Unused_1",
    (0x04, 0x6CCB): "MapPatch_Unused_2",
    (0x04, 0x6CDF): "MapPatch_Unused_3",
    (0x04, 0x6E57): "MapPatch_Unused_4",
    (0x04, 0x6E67): "MapPatch_Unused_5",
    (0x04, 0x6E77): "MapPatch_Unused_6",
    (0x04, 0x6E87): "MapPatch_Unused_7",
    (0x04, 0x6EC6): "MapPatch_Unused_8",
    (0x05, 0x404A): "WorldMapMetasprite_DKHead",
    (0x05, 0x4053): "WorldMapMetasprite_DiddyHead",
    (0x05, 0x405C): "WorldMapMetasprite_DKWalk",
    (0x05, 0x4065): "WorldMapMetasprite_DiddyWalk",
    (0x05, 0x406E): "WorldMapMetasprite_CrankyHead",
    (0x05, 0x4077): "WorldMapMetasprite_FunkyHead",
    (0x05, 0x4088): "WorldMapMetasprite_CandyHead",
    (0x05, 0x4099): "WorldMapMetasprite_KremlingHead",
    (0x05, 0x40A6): "WorldMapMetasprite_DKWalkFlipped",
    (0x05, 0x40AF): "WorldMapMetasprite_DiddyWalkFlipped",
    (0x05, 0x40B8): "WorldMapMetasprite_BarrelPlaneFlipped",
    (0x05, 0x40C5): "WorldMapMetasprite_BarrelPlane",
    (0x05, 0x40D2): "WorldMapMetasprite_Galleon5",
    (0x05, 0x40FB): "WorldMapMetasprite_Galleon4",
    (0x05, 0x4118): "WorldMapMetasprite_Galleon3",
    (0x05, 0x4135): "WorldMapMetasprite_Galleon2",
    (0x05, 0x4152): "WorldMapMetasprite_Galleon1",
    (0x07, 0x4297): "TitleSpriteFrame_0",
    (0x07, 0x42BF): "TitleSpriteFrame_1",
    (0x07, 0x42E7): "TitleSpriteFrame_2",
    (0x07, 0x430F): "TitleSpriteFrame_3",
    (0x07, 0x4337): "TitleSpriteFrame_4",
    (0x07, 0x435F): "TitleSpriteFrame_5",
    (0x07, 0x4387): "TitleSpriteFrame_6",
    (0x07, 0x442B): "TitlePalettes_Underwater",
    (0x07, 0x452B): "TitlePalettesExtra_Underwater",
    (0x07, 0x462B): "TitleMap_Underwater",
    (0x07, 0x4BCB): "TitlePalettes_Jungle",
    (0x07, 0x4CCB): "TitlePalettesExtra_Jungle",
    (0x07, 0x4DCB): "TitleMap_Jungle",
    (0x07, 0x536B): "TitlePalettes_Mines",
    (0x07, 0x546B): "TitlePalettesExtra_Mines",
    (0x07, 0x556B): "TitleMap_Mines",
    (0x08, 0x4E0C): "SpellWord_Donkey",
    (0x08, 0x4E1E): "SpellWord_Kong_1",
    (0x08, 0x4E2A): "SpellWord_Country",
    (0x08, 0x4E3F): "SpellWord_Kong_2",
    (0x08, 0x4E4F): "SpellWord_Rareware_Unused",
    (0x08, 0x4E67): "SpellWord_Nintendo",
    (0x08, 0x4E7F): "SpellWord_Rare",
    (0x08, 0x4E8F): "SpellWord_Expresso",
    (0x08, 0x4EA7): "SpellWord_Enguarde",
    (0x08, 0x4EBF): "SpellWord_Rambi",
    (0x08, 0x4ECE): "SpellWord_Winky",
    (0x08, 0x4EDD): "SpellWord_Diddy",
    (0x08, 0x4EF1): "SpellWord_Candy",
    (0x08, 0x4F02): "SpellWord_Funky",
    (0x08, 0x4F14): "SpellWord_Cranky",
    (0x08, 0x583E): "AnimalMask_Unused",
    (0x0B, 0x7037): "LevelObjects_OilDrumAlley",
}


def off(b, a):
    return a if a < 0x4000 else b * 0x4000 + a - 0x4000


def signed(v):
    return v - 256 if v > 127 else v


def ref(b, a, w=2):
    return ("ref", b, a, w)


def hexrows(bs, per=16):
    return [("db", ["$%02x" % x for x in bs[k:k + per]], None) for k in range(0, len(bs), per)]


def first(rows, text):
    """The same rows with a comment on the first one."""
    d, toks, _ = rows[0]
    return [(d, toks, text)] + rows[1:]


def words(rom, b, a, n):
    return list(struct.unpack("<%dH" % n, rom[off(b, a):off(b, a) + 2 * n]))


def points_to(t, b, a, target):
    """Write the 16-bit constant loaded at (b, a) as a label."""
    i = t.insns.get(off(b, a))
    assert i is not None and i.imm == target, (hex(a), i and i.text)
    i.dataref = (b, target)


def split(t, b, lo, hi, target):
    """The same for an address added or loaded in two halves, at lo and hi."""
    i, j = t.insns.get(off(b, lo)), t.insns.get(off(b, hi))
    assert i is not None and j is not None and i.imm | j.imm << 8 == target, (hex(lo), hex(hi))
    t.lohi.append((off(b, lo), off(b, hi), b, target))


# instructions that load a table's address: (bank, address, table)
WHOLE = [
    (0x00, 0x0351, 0x04FF), (0x00, 0x314E, 0x37C5), (0x00, 0x3160, 0x3110),
    (0x00, 0x3171, 0x37E8), (0x00, 0x36F7, 0x3734), (0x08, 0x4B68, 0x4C04),
]
# (bank, address of the low half, of the high half, table)
HALVES = [
    (0x00, 0x2081, 0x2084, 0x20B7), (0x00, 0x2FE6, 0x2FE9, 0x3643),
    (0x00, 0x302A, 0x302D, 0x3F00), (0x00, 0x3283, 0x3286, 0x3F0A),
    (0x00, 0x329F, 0x32A2, 0x3643), (0x00, 0x33F4, 0x33F7, 0x33FF),
    (0x05, 0x422B, 0x422E, 0x4249), (0x08, 0x54AF, 0x54B2, 0x54CA),
    (0x08, 0x561B, 0x561E, 0x565E), (0x0D, 0x420B, 0x4210, 0x42E9),
]


def claim(t, rom):
    for b, a, target in WHOLE:
        points_to(t, b, a, target)
    for b, lo, hi, target in HALVES:
        split(t, b, lo, hi, target)
    home(t, rom)
    map_patches(t, rom)
    world_map(t, rom)
    title(t, rom)
    bonus_games(t, rom)
    player(t, rom)
    unused_level(t, rom)
    rare_logo(t, rom)


# ------------------------------------------------------------------ bank $00
def home(t, rom):
    rd = lambda a, n: rom[a:a + n]  # noqa: E731
    # retail has the same word at the same place ($c329, its wSFXQueue)
    t._claim(0, 0xF6, 2, "rows", [("dw", ["wSFXQueue"], "read by the front end (banks $f1, $fe) to start its sounds")], "=SFXQueuePointer")
    t._claim(0, 0xFB, 5, "rows", [("ds", ["5", "$00"], "padding between restart vectors")], "=Padding_00_00fb")
    # retail $042B. The accented letters $8d, $95 and $d4 (i grave, o grave, E
    # grave, used by the Italian text) point two tiles too low here, at the
    # font's dash, E grave and (R): the font is the same, retail has $7e, $7f, $7d.
    t._claim(0, 0x4FF, 224, "rows", [("db", ["$%02x" % v for v in rd(0x4FF + k, 16)], "characters $%02x-$%02x" % (0x20 + k, 0x2F + k))
                                     for k in range(0, 224, 16)], "=CharTileTable")
    t._claim(0, 0x5DF, 16, "palette", 2, "=UnusedPalettes_CharTileTable")  # no reader found, and not in the retail game
    t._claim(0, 0x4D7, 2, "rows", [("db", ["$18", "$ed"], "jr $04c6, never reached")], "=.unreached_04d7")
    t._claim(0, 0x1E7E, 1, "rows", [("db", ["$c9"], "ret, never reached")], "=.unreached_1e7e")
    t._claim(0, 0x2837, 5, "rows", [("db", ["$3e", "$01", "$ea", "$09", "$c3"],
                                     "ld a, $01 / ld [wFreeFlight], a, never reached (see Player_FreeFlight)")], "=.unreached_2837")
    # retail $1EFA and $20B5
    t._claim(0, 0x20B7, 16, "rows", [("dw", ["$%04x" % w for w in words(rom, 0, 0x20B7, 8)], None)], "WordTable")
    t._claim(0, 0x2271, 6, "rows", [("db", ["%d" % v for v in rd(0x2271, 6)], None)], "ByteTable")  # no reader found, here or in retail
    t._claim(0, 0x33FF, 4, "rows", [("db", ["$ee", "$dd", "$bb", "$77"], "NR51 masks per channel (GetChannelPanMask)")], "=ChannelPanMasks")
    # --- sound; the addresses come from hints.SOUND (retail $30CE, $3607, $36F8, $3789, $37AC, $3F00)
    import banks
    import hints
    from run_trace import music_rows
    import music
    c, s, md = hints.SOUND, banks.sound(rom), music.decode_all(rom)
    n = c["songs"]
    t._claim(0, c["song_banks"], n, "rows",
             [("db", ["$%02x" % b for b, _ in s["songs"][k:k + 8]], "songs $%02x-" % k) for k in range(0, n, 8)], "=SongBanks")
    t._claim(0, c["tempos"], n, "rows", hexrows(rd(c["tempos"], n), 8), "=SongTempos")
    t._claim(0, c["song_table"], 8 * n, "rows",
             [("dw", [ref(b if p >= 0x4000 else 0, p) for p in ptrs], "song $%02x" % k)
              for k, (b, ptrs) in enumerate(s["songs"])], "=SongChannels")
    # the noise channel's notes (NR43 values) are entries 63-79 of the same table
    for (a, cnt), name in ((c["note_periods"], "=NotePeriods"), (c["table_3685"], "=NoiseNotes")):
        ws = words(rom, 0, a, cnt)
        t._claim(0, a, 2 * cnt, "rows", [("dw", ["$%04x" % w for w in ws[k:k + 8]], None) for k in range(0, cnt, 8)], name)
    a, cnt = c["wave_patterns"]
    t._claim(0, a, 16 * cnt, "rows", hexrows(rd(a, 16 * cnt)), "=WavePatterns")
    for (b, a), name in sorted(s["streams"].items()):
        if not b:  # empty streams, a single end byte each
            t._claim(0, a, 1, "rows", music_rows(md, 0, a, a + 1), "=" + name)
    ws = words(rom, 0, 0x3F00, 87)
    t._claim(0, 0x3F00, 10, "rows", [("dw", [ref(0, w) for w in ws[:5]], "SFX commands $00-$08")], "=SFXCommandHandlers")
    t._claim(0, 0x3F0A, 164, "rows", [("dw", [ref(0, w) if w else "0" for w in ws[5 + k:5 + k + 4]], "music commands $%02x-" % k)
                                      for k in range(0, 82, 4)], "=MusicCommandHandlers")


# ------------------------------------------------------------------ bank $04
def map_patches(t, rom):
    """Map patches (retail $6CB4): objects keep a pointer to one and pass it to
    ApplyMapPatch, which writes a block of the level map (block number, block
    attribute, terrain byte per cell) at block x, y."""
    a = 0x6B7D
    while a < 0x6F24:
        x, y, w, h = rom[off(4, a):off(4, a) + 4]
        rows = [("db", ["$%02x" % x, "$%02x" % y, "%d" % w, "%d" % h],
                 "block x, y%s, width, height" % (" (second layer)" if y & 0x80 else ""))]
        for r in range(h):
            o = off(4, a + 4 + 3 * w * r)
            rows.append(("db", ["$%02x" % v for v in rom[o:o + 3 * w]], None))
        t._claim(4, a, 4 + 3 * w * h, "rows", rows, "MapPatch")
        for f in (0x2F, 0x30, 0x32):
            t.obj_ptr_refs[(f, a)] = 4
        a += 4 + 3 * w * h


# ------------------------------------------------------------------ bank $05
def world_map(t, rom):
    # metasprites for WorldMap_DrawMetasprite: 4-byte steps (dy, dx, tile,
    # attributes). Here $ff ends one, so a step of dy -1 ends it early;
    # retail (the same address, one more entry) uses $80.
    mps = words(rom, 5, 0x4022, 20)
    t._claim(5, 0x4022, 40, "rows", [("dw", [ref(5, x) if x else "0"], None) for x in mps], "=WorldMapMetasprites")
    starts = sorted(set(mps) - {0}) + [0x4167]
    for x, y in zip(starts, starts[1:]):
        rows, seen_end = [], False
        for q in range(x, y - 1, 4):
            v = rom[off(5, q):off(5, q) + 4]
            com = "dy, dx, tile, attributes" if q == x else None
            if v[0] == 0xFF and not seen_end:
                com, seen_end = "dy -1 is also the end mark: the drawing stops here", True
            rows.append(("db", ["%d" % signed(v[0]), "%d" % signed(v[1]), "$%02x" % v[2], "$%02x" % v[3]], com))
        assert rom[off(5, y - 1)] == 0xFF and (y - 1 - x) % 4 == 0
        t._claim(5, x, y - x, "rows", rows + [("db", ["$ff"], "end")], "WorldMapMetasprite")
    # the arrows around the player's marker, one per bit of the open paths (WorldMap_DrawCursor; retail $4254)
    t._claim(5, 0x4249, 32, "rows", first(hexrows(rom[off(5, 0x4249):off(5, 0x4269)], 4), "dy, dx, tile, attributes"), "=WorldMapSpriteOffsets")
    # galleon tiles in bank $1b by levels cleared, 1-6 (WorldMap_LoadGalleonTiles; retail $429A)
    t._claim(5, 0x428B, 12, "rows", [("dw", [ref(0x1B, w)], None) for w in words(rom, 5, 0x428B, 6)], "=WorldMapTileSources")
    # palettes: blocks of 128 bytes, of which the first 64 reach the screen; three belong to no map
    # (retail bank $0F, $4A9C-$4F9C, the same but for map 0's, which are other colours there)
    for a in range(0x4D81, 0x5281, 0x80):
        if off(5, a) in t.data:
            t._claim(5, a + 0x40, 64, "palette", 8, "WorldPalettesTail")
        else:
            t._claim(5, a, 128, "palette", 16, "=UnusedWorldPalettes_%04x" % a)


# ------------------------------------------------------------------ bank $07
def title(t, rom):
    # sprite animation: 16 steps -> 7 frames of 10 OAM entries (retail $427A)
    fr = words(rom, 7, 0x4277, 16)
    t._claim(7, 0x4277, 32, "rows", [("dw", [ref(7, x) for x in fr[k:k + 4]], None) for k in range(0, 16, 4)], "=TitleSpriteFrames")
    for x in sorted(set(fr)):
        t._claim(7, x, 40, "rows", [("db", ["%d" % v for v in rom[off(7, x + 4 * k):off(7, x + 4 * k) + 4]],
                                     "y, x, tile, attributes" if k == 0 else None) for k in range(10)], "TitleSpriteFrame")
    t._claim(7, 0x43FB, 48, "palette", 6, "=TitleObjPalettes")
    for a in (0x452B, 0x4CCB, 0x546B):  # second half of each picture's palettes, read during the title
        t._claim(7, a, 256, "palette", 32, "TitlePalettesExtra")


# ------------------------------------------------------------------ bank $08
LETTER_A = 0x4B82  # sprite frame of the letter A; the others follow, 6 bytes each


def bonus_games(t, rom):
    fb = t.frame_bank
    # objects that carry a second object (MatchBonus_Item_Cycle), by OBJ_VAR_2E:
    # sprite frame and palette of the carrier, then a y offset and an initialiser
    # list for the object it spawns. Retail ($4CA0) has 17 entries.
    rows = []
    for k in range(21):
        r = rom[off(8, 0x4C00 + 8 * k):off(8, 0x4C00 + 8 * k + 8)]
        fr, yo, il = r[0] | r[1] << 8, r[4] | r[5] << 8, r[6] | r[7] << 8
        if fr == 0:
            rows.append(("db", ["$%02x" % v for v in r], "%d: none" % k))
            continue
        rows.append(("dw", [ref(fb, fr)], "%d: sprite frame" % k))
        rows.append(("db", ["$%02x" % r[2], "$%02x" % r[3]], "palette, unused"))
        rows.append(("dw", ["$%04x" % yo, ref(8, il)], "y offset, spawned object"))
        t.parse_obj_list(8, il, 8)
    t._claim(8, 0x4C00, 8 * 21, "rows", rows, "=CarrierObjectTable")

    def obj_refs(field, lo, hi):
        """Pointers that the initialiser lists of banks $08 and $0E put in a field."""
        out = set()
        for b in (8, 0x0E):
            seg = rom[off(b, 0x4000):off(b, 0x4000) + 0x4000]
            for i in range(len(seg) - 2):
                v = seg[i + 1] | seg[i + 2] << 8
                if seg[i] == 0x40 | field and lo <= v < hi:
                    out.add(v)
        return out
    # words spelled in letter blocks by SpellBonus (pointer in OBJ_VAR_35, count
    # in OBJ_VAR_33; retail $4E6F): $80 and $81 are the two bananas, anything
    # else a letter's position in the word and its frame
    lo, hi = 0x4E0C, 0x4F2C
    refd = obj_refs(0x35, lo, hi)
    starts = sorted(refd | {lo, 0x4E4F}) + [hi]  # $4e4f (RAREWARE) follows KONG
    for x, y in zip(starts, starts[1:]):
        a, rows, letters = x, [], []
        while a < y:
            v = rom[off(8, a)]
            if v in (0x80, 0x81):
                rows.append(("db", ["$%02x" % v], "blue banana" if v == 0x80 else "green banana"))
                a += 1
            else:
                fr = words(rom, 8, a + 1, 1)[0]
                ch = chr(65 + (fr - LETTER_A) // 6)
                assert "A" <= ch <= "Z" and (fr - LETTER_A) % 6 == 0
                rows.append(("db", ["%d" % v], "position"))
                rows.append(("dw", [ref(fb, fr)], "letter %s" % ch))
                letters.append((v, ch))
                a += 3
        rows = first(rows, "spells %s%s" % ("".join(c for _, c in sorted(letters)), "" if x in refd else " (no object spawns this)"))
        t._claim(8, x, y - x, "rows", rows, "SpellWord")
        t.obj_ptr_refs[(0x35, x)] = 8
    # step patterns for MatchBonus rows (pointer in OBJ_VAR_33, length in OBJ_VAR_32;
    # retail $4F8F): frames to wait, then an index into CarrierObjectTable (0 = hidden)
    lo, hi = 0x4F2C, 0x4FBC
    starts = sorted(obj_refs(0x33, lo, hi) | {lo}) + [hi]
    for x, y in zip(starts, starts[1:]):
        d = rom[off(8, x):off(8, y)]
        t._claim(8, x, y - x, "rows", [("db", ["%d" % d[k], "%d" % d[k + 1]], "frames, picture" if k == 0 else None)
                                       for k in range(0, len(d), 2)], "MatchPattern")
        t.obj_ptr_refs[(0x33, x)] = 8
    for a in (0x4FBC, 0x4FD5, 0x4FEE, 0x5007, 0x5020, 0x5039, 0x5052):  # chained by OBJ_VAR_3B (retail $502F-$50C5)
        t.obj_ptr_refs[(0x3B, a)] = 8
    # x and y speed by OBJ_TERRAIN_B slope (MineCart_SetSlopeVelocity; retail $5AE3)
    ws = words(rom, 8, 0x54CA, 96)
    t._claim(8, 0x54CA, 0xC0, "rows", [("dw", ["$%04x" % ws[k], "$%04x" % ws[k + 1]], "x, y speed" if k == 0 else None)
                                       for k in range(0, 96, 2)], "=SlopeVelocities")
    # the shapes uncovered in the animal bonus levels (AnimalBonus_LoadMask; retail $5D93)
    masks = words(rom, 8, 0x565E, 4)
    t._claim(8, 0x565E, 8, "rows", [("dw", [ref(8, m) for m in masks], "by animal buddy, AnimalBonus_LoadMask")], "=AnimalMaskTable")
    for m in masks:
        w, h = rom[off(8, m)], rom[off(8, m + 1)]
        rows = [("db", ["%d" % w, "%d" % h], "bytes per row, rows")]
        for r in range(h):
            rows.append(("db", ["%" + format(v, "08b") for v in rom[off(8, m + 2 + w * r):off(8, m + 2 + w * (r + 1))]], None))
        t._claim(8, m, 2 + w * h, "rows", rows, "AnimalMask")
    t._claim(8, 0x583E, 5, "rows", hexrows(rom[off(8, 0x583E):off(8, 0x5843)]), "=AnimalMask_Unused")  # retail has them too ($5F73)
    t._claim(8, 0x5A03, 3, "rows", [("db", ["$fc", "$07", "$00"], "block, attribute, terrain (written by SetMapCell)")], "MapCell")
    # drawn one object per set bit by SpawnObjectDigits (retail $62B6)
    t._claim(8, 0x5B63, 20, "rows", [("db", ["%" + format(v, "08b") for v in rom[off(8, a):off(8, a + 5)]], c)
                                     for a, c in zip(range(0x5B63, 0x5B77, 5), ("x", "1", "2", "3"))], "=ObjectDigits")


# ------------------------------------------------------------------ bank $09
def player(t, rom):
    # contact boxes by OBJ_HITBOX (retail $429E, 83 entries)
    hb = rom[off(9, 0x42B9):off(9, 0x4401)]
    t._claim(9, 0x42B9, 328, "rows", [("db", ["%d" % hb[k], "%d" % hb[k + 1], "%d" % signed(hb[k + 2]), "%d" % signed(hb[k + 3])],
                                       "%d" % (k // 4)) for k in range(0, 328, 4)], "=Hitboxes")
    # King K. Rool's false defeat: sets the handler that has him recover
    t.parse_obj_list(9, 0x48E6, 9)
    t._claim(9, 0x4DC3, 2, "rows", [("db", ["$a7", "$39"], "with the list's end byte $c3: jp NextObject, never reached")],
             "=Unused_09_4dc3")
    # Player_ApplySlope: by slope (terrain attribute & 7), added to the target x
    # speed when the attribute's bit 3 is set and taken off when it is clear; the
    # second is for level kind 3 (retail $63C6, $63D6)
    for a in (0x62C3, 0x62D3):
        t._claim(9, a, 16, "rows", [("dw", ["$%04x" % w for w in words(rom, 9, a, 8)], None)], "TerrainTable")
    # barrel cannons (retail $08:5365)
    fl = rom[off(9, 0x741A):off(9, 0x742A)]
    t._claim(9, 0x741A, 16, "rows", [("db", ["%" + format(v, "08b") for v in fl[k:k + 8]], None) for k in (0, 8)], "=Flags_BarrelCannon_Fire")
# 64 * sin(2 * pi * k / 256), rounded towards 0 (the same address in retail);
    # its readers load only the high byte (SineLookup, SetOrbitPosition, Player_GetFacingOffset)
    sine = [signed(v) for v in rom[off(9, 0x7F00):off(9, 0x7F00) + 256]]
    t._claim(9, 0x7F00, 256, "rows", [("db", ["%d" % v for v in sine[k:k + 16]], None) for k in range(0, 256, 16)], "=SineTable")
    for a in (0x40F9, 0x414A, 0x42AF, 0x6751):
        assert t.insns[off(9, a)].imm == 0x7F
        t.lohi.append((off(9, a), off(9, a), 9, 0x7F00))


# ------------------------------------------------------------------ bank $0B
def unused_level(t, rom):
    """Level objects for a whole level that no descriptor uses (retail has a
    single zero byte, an empty list, in its place: $6C1F)."""
    a, rows = 0x6B86, []
    while rom[off(0x0B, a)]:
        i, fl, x, y, p = struct.unpack("<BBHHH", rom[off(0x0B, a):off(0x0B, a) + 8])
        assert fl & 0x30 in (0, 0x30)
        kind = fl & 0x30
        rows.append(("db", ["$%02x" % i, "$%02x" % fl], None))
        rows.append(("dw", ["$%04x" % x, "$%04x" % y, ref(0x0E if kind else 3, p)],
                     "x, y, object (bank $0E list)" if kind else "x, y, block in bank $03"))
        a += 8
    rows.append(("db", ["0"], "end"))
    assert a + 1 == 0x7037  # LevelObjects_OilDrumAlley
    t._claim(0x0B, 0x6B86, a + 1 - 0x6B86, "rows", first(rows, "no level uses this list"), "=LevelObjects_UnusedLevel")


# ------------------------------------------------------------------ bank $0D
def rare_logo(t, rom):
    """The Rare logo (RareLogo_Init, RareLogo_LoadAttributes,
    RareLogo_DecodeFrame): byte for byte the retail game's, at the same addresses."""
    b = 0x0D
    rd = lambda a, n: rom[off(b, a):off(b, a) + n]  # noqa: E731
    t._claim(b, 0x4000, 1, "rows", [("db", ["$0d"], "bank number")], "=Bank0D_Number")
    t._claim(b, 0x4001, 15, "rows", [("ds", ["15", "$00"], "padding")], "=Bank0D_Padding")
    t._claim(b, 0x4110, 32, "rows", [("db", ["$%02x" % x for x in rd(0x4110 + 4 * k, 4)],
                                      "y, x, tile, attributes" if k == 0 else None) for k in range(8)], "=RareLogoCornerOAM")
    t._claim(b, 0x42A9, 64, "palette", 8, "=RareLogoPalettes")
    # per frame, runs of n < $80 bytes to copy into the tile map buffer, or
    # $80 + n bytes to skip; 0 ends a frame
    d, i, rows, fr = rd(0x42E9, 0x5980 - 0x42E9), 0, [], 0
    while i < len(d):
        n = d[i]
        if n == 0:
            rows.append(("db", ["0"], "end of frame %d" % fr))
            fr += 1
            i += 1
        elif n < 0x80:
            rows.append(("db", ["%d" % n] + ["$%02x" % v for v in d[i + 1:i + 1 + n]], None))
            i += 1 + n
        else:
            rows.append(("db", ["$80 + %d" % (n - 0x80)], "skip"))
            i += 1
    t._claim(b, 0x42E9, 0x5980 - 0x42E9, "rows", rows, "=RareLogoAnimation")
    t._claim(b, 0x5F00, 88, "rows", hexrows(rd(0x5F00, 88), 8), "=RareLogoAttributes")
    t._claim(b, 0x5F88, 1, "rows", [("db", ["$0a"], "after the jump, never reached")], "=Flow_Unreached_5f88")
