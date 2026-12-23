"""The front end's menus, pictures and text (banks $F0-$F2, $F7, $F8 and $FF)
and the screens' pictures ($37, $40-$44)."""

CODE = [
    # The rules for hiding ring items, by FE_IsRingItemHidden: "jp hl" into a
    # table of jp instructions (three rules; the retail game has eight at $F1:4943)
    (0xF1, 0x47A9), (0xF1, 0x47AC), (0xF1, 0x47AF),
]

# The hand-lettered KREDITS captions in bank $37, in the order of the table at
# $0A:518D: word, tiles, end of tiles, sprite list, end of sprite list. The
# frame headers ($20:5D46, 6 bytes each) all say 10 tiles (5 sprites).
KREDITS = [
    ("Kredits", 0x5A20, 0x5AE0, 0x6853, 0x685F), ("Karacters", 0x5AE0, 0x5BE0, 0x685F, 0x686F),
    ("Koding", 0x5BE0, 0x5CA0, 0x686F, 0x687B), ("Kolouring", 0x5CA0, 0x5D80, 0x687B, 0x6889),
    ("Kommander", 0x5D80, 0x5EC0, 0x6889, 0x689D), ("Koncept", 0x5EC0, 0x5FC0, 0x689D, 0x68AD),
    ("KlapTrap", 0x5FC0, 0x6080, 0x68AD, 0x68B9), ("Klump", 0x6080, 0x6140, 0x68B9, 0x68C5),
    ("KingKRool", 0x6140, 0x6260, 0x68C5, 0x68D7), ("Kritter", 0x6260, 0x6300, 0x68D7, 0x68E1),
    ("Krusha", 0x6300, 0x63A0, 0x68E1, 0x68EB), ("TheEnd", 0x63A0, 0x64C0, 0x68EB, 0x68FD),
]

NAMES = {
    (0x0A, 0x518D): "KreditsCaptionFrames",  # no reader found
    (0xF1, 0x47B2): "FE_HideCopyErase",       # rule 0
    (0xF1, 0x47FD): "FE_HideItem",            # d = 1: hidden
    (0xF1, 0x4800): "FE_HideUnusedFile",      # rule 1
    (0xF1, 0x4813): "FE_HideUsedFile",        # rule 2
    # texts whose wording differs from the retail game's, or that had no name
    (0xFF, 0x40D2): "FEText_NoConnection",
    (0xFF, 0x411B): "FEText_PictureReceived",
    (0xFF, 0x43F1): "FEText_BuddysBeware",
    (0xFF, 0x461A): "FEText_BarrelOKremlings_English",
    (0xFF, 0x49A8): "FEText_PasDeConnexion",
    (0xFF, 0x4C1A): "FEText_KremlingsEtKongs",
    (0xFF, 0x4C6C): "FEText_TonneauxEtKremlings",
    (0xFF, 0x4CBF): "FEText_Recherche",
    (0xFF, 0x4D16): "FEText_ConseilDAmi",
    (0xFF, 0x5335): "FEText_WarteAufAufbau",
    (0xFF, 0x549E): "FEText_SpielerVerliert",
    (0xFF, 0x5505): "FEText_KremlingKongStop",
    (0xFF, 0x55AC): "FEText_Gesucht",
    (0xFF, 0x55F9): "FEText_GefaehrteInGefahr",
    (0xFF, 0x564D): "FEText_CrankyCrash",
    (0xFF, 0x56D3): "FEText_FunkyFischer",
    (0xFF, 0x5816): "FEText_BarrelOKremlings_German",   # in English
    (0xFF, 0x5D4C): "FEText_EnglishDraws_1",  # in the Spanish table
    (0xFF, 0x5D65): "FEText_EnglishDraws_2",  # same
    (0xFF, 0x5D7C): "FEText_JugadorGana",
    (0xFF, 0x5D91): "FEText_CpuGana",
    (0xFF, 0x5DA4): "FEText_EnglishLoses",    # in the Spanish table
    (0xFF, 0x5DBD): "FEText_CpuPierde",
    (0xFF, 0x5DD1): "FEText_TuGanas",
    (0xFF, 0x5DE4): "FEText_TuPierdes",
    (0xFF, 0x5DF7): "FEText_Empate",
    (0xFF, 0x5EA8): "FEText_SeBusca",
    (0xFF, 0x5EF3): "FEText_CuidadoAmigos",
    (0xFF, 0x60E1): "FEText_BarrelOKremlings_Spanish",  # in English
    (0xFF, 0x654F): "FEText_InAttesaDiCollegamento",
    (0xFF, 0x6694): "FEText_HaiPerso",
    (0xFF, 0x675A): "FEText_Ricercato",
    (0xFF, 0x69C4): "FEText_BarrelOKremlings_Italian",  # in English
    # ... and the ones claimed below, which nothing points to
    (0xFF, 0x42EA): "FETextUnused_GameOver_English",
    (0xFF, 0x468E): "FEWordsUnused_English",
    (0xFF, 0x4F12): "FEWordsUnused_French",
    (0xFF, 0x57BC): "FETextUnused_KremlingKontainer",
}
for _k, (_w, _t, _te, _s, _se) in enumerate(KREDITS):
    NAMES[0x20, 0x5D46 + 6 * _k] = "Frame_KreditsCaption_" + _w
    NAMES[0x37, _t] = "FrameTiles_KreditsCaption_" + _w
    NAMES[0x37, _s] = "FrameSprites_KreditsCaption_" + _w
    if _t + 160 < _te:
        NAMES[0x37, _t + 160] = "BGTiles_KreditsCaptionRest_" + _w
    if _s + 10 < _se:
        NAMES[0x37, _s + 10] = "FrameSpritesTail_KreditsCaption_" + _w

# Tables the front end loads the address of ("ld hl/bc,nn"): bank -> addresses
POINTED = {
    0xF0: [0x4A86, 0x530B, 0x53A0, 0x5435, 0x5A07, 0x6B5E, 0x6C3B, 0x6D18, 0x6DD8],
    0xF1: [0x47A9, 0x5A26, 0x5A30, 0x5A3A, 0x61B1, 0x61B4, 0x626C, 0x6280, 0x62CE, 0x630E, 0x6328, 0x63DE, 0x6470,
           0x647A, 0x6490, 0x64A5, 0x658B, 0x6612, 0x6632, 0x66C2, 0x66CC, 0x66D6, 0x66E0, 0x66E8, 0x6701, 0x6710,
           0x6715, 0x6C30, 0x6CD0, 0x7C62],
    0xF2: [0x4A41, 0x4BA9, 0x51A9, 0x6662],
}


def put(t, b, a, n, kind, payload, label):
    """t._claim, and the label beats the ones in tools/datanames.py (guessed
    by comparing the data with the retail game's)."""
    if label[0] == "=" and label[1] != ".":
        NAMES[b, a] = label[1:]
    return t._claim(b, a, n, kind, payload, label)


def claim(t, rom):
    from tracer import off
    from run_trace import hexrow
    ref = lambda b, a, w=2: ("ref", b, a, w)  # noqa: E731
    get = lambda b, a, n: rom[off(b, a):off(b, a) + n]  # noqa: E731
    word = lambda b, a: rom[off(b, a)] | rom[off(b, a) + 1] << 8  # noqa: E731
    words = lambda b, a, n: [word(b, a + 2 * k) for k in range(n)]  # noqa: E731
    s8 = lambda v: v - 256 if v > 127 else v  # noqa: E731
    for bank, addrs in POINTED.items():
        for o, i in t.insns.items():
            if o // 0x4000 == bank and i.op in (0x01, 0x11, 0x21) and i.imm in addrs and i.dataref is None:
                i.dataref = (bank, i.imm)
    pictures_f0(t, rom, ref, get, hexrow)
    sprite_anims(t, rom, get, hexrow)
    printer(t, rom, ref, get, word, words, hexrow)
    rings(t, rom, ref, get, words, s8)
    stickers(t, rom, ref, get, word, words, hexrow)
    flag(t, get)
    text(t, rom, get)
    screens(t, get)


def pictures_f0(t, rom, ref, get, hexrow):
    # A 20x32 map in which every position has its own tile, so code can draw
    # into the tiles; copied by FE_CopyPictureMap.copy_unique_map (retail $F0:4A9D)
    um = get(0xF0, 0x4A86, 1280)
    put(t, 0xF0, 0x4A86, 1280, "rows", [("db", ["$%02x" % v for v in um[k:k + 20]],
                                          "attributes" if k == 0 else "tile numbers" if k == 640 else None)
                                         for k in range(0, 1280, 20)], "=UniqueTileMap")
    # three bytes per front-end picture, 149 pictures (retail $F0:5328)
    for a, name in ((0x530B, "PictureMapKinds"), (0x53A0, "PictureHeights"), (0x5435, "PictureWidths")):
        put(t, 0xF0, a, 149, "rows", hexrow("db", get(0xF0, a, 149)), "=" + name)
    # character - $20 -> tile (FE_DrawText's two loops) or letter piece record (FE_DrawBigLetter); retail $F0:6CA7
    for a, n, name in ((0x6B5E, 221, "FontMapA"), (0x6C3B, 221, "FontMapB"), (0x6D18, 192, "FontMapC")):
        put(t, 0xF0, a, n, "rows", hexrow("db", get(0xF0, a, n)), "=" + name)


def sprite_anims(t, rom, get, hexrow):
    # FE_DrawSpriteAnim's table, records, layouts, attribute lists and tiles
    # (tools/feanim.py; 47 animations at $F0:5A24 in the retail game, 45 here)
    import feanim
    fa = feanim.decode(rom)
    langs = ["English", "German", "French", "Italian", "Spanish"]
    # the tiles are the same as the retail game's under these names (checked by rendering them)
    anim = {k: "SpriteAnim%02d" % k + {2: "_FunkyBomberTitle", 3: "_CandyKlashTitle", 7: "_ComingSoon",
                                             # 11-18: nothing draws them; the dropped game Funky Bomber's
                                             11: "_Plane", 12: "_PlaneShadow", 13: "_FallingBarrel", 14: "_Ships", 15: "_Parachute",
                                             16: "_Smoke", 17: "_Splash"}.get(k, "")
            for k, _, _ in fa["entries"]}
    tname, lnames, anames = {}, {}, {}
    for k, ty, p in fa["entries"]:
        rs = fa["records"][k]
        for v, (a, r) in enumerate(rs):
            key = (r[1], r[2] << 8 | r[3])
            if key not in tname:
                tname[key] = feanim.TILE_NAMES.get(key) or "FESprites_SpriteAnim%02d%s" % (
                    k, "" if len(rs) == 1 else ("_%d" if len(rs) <= 10 else "_%02d") % v)
            lnames.setdefault(r[4] << 8 | r[5], []).append(k)
            if ty >= 2:
                anames.setdefault(r[6] << 8 | r[7], []).append(k)

    def number(d, prefix):  # one name per list; numbered when an animation has several
        out, per = {}, {}
        for a in sorted(d):
            per.setdefault(d[a][0], []).append(a)
        for k, addrs in per.items():
            for n, a in enumerate(addrs):
                out[a] = "%s_%s" % (prefix, anim[k]) + ("_%d" % (n + 1) if len(addrs) > 1 else "")
        return out
    lnames, anames = number(lnames, "SpriteLayout"), number(anames, "SpriteAttrs")
    for (b, a), ln in sorted(fa["tiles"].items()):
        put(t, b, a, ln, "tiles", None, "=" + tname[b, a])
    for la, (n, ty) in sorted(fa["layouts"].items()):
        bs = get(0xF0, la, 2 * n)
        rel = ty in (0, 2, 4)
        put(t, 0xF0, la, 2 * n, "rows", [("db", ["%d" % (x - 256 if rel and x >= 128 else x) for x in bs[k:k + 2]],
                                           ("dx, dy from the previous sprite" if rel else "x, y") if k == 0 else None)
                                          for k in range(0, 2 * n, 2)], "=" + lnames[la])
    for aa, n in sorted(fa["attrs"].items()):
        put(t, 0xF0, aa, n, "rows", hexrow("db", get(0xF0, aa, n)), "=" + anames[aa])
    # 4 more steps after a 2-sprite layout; no record uses them (retail $F0:5C82)
    put(t, 0xF0, 0x5C5D, 8, "rows", hexrow("db", get(0xF0, 0x5C5D, 8), 2), "=SpriteLayoutUnused_SpriteAnim01")
    for k, ty, p in fa["entries"]:
        rows = []
        for v, (a, r) in enumerate(fa["records"][k]):
            tn, ln = tname[r[1], r[2] << 8 | r[3]], lnames[r[4] << 8 | r[5]]
            toks = ["%d" % r[0], "BANK(%s)" % tn, "HIGH(%s)" % tn, "LOW(%s)" % tn, "HIGH(%s)" % ln, "LOW(%s)" % ln]
            if ty >= 2:
                an = anames[r[6] << 8 | r[7]]
                toks += ["HIGH(%s)" % an, "LOW(%s)" % an]
            com = "variant %d" % v + (" (%s)" % langs[v] if k in (2, 3) else "")
            if v == 0:
                com = "sprites, tiles, layout%s; %s" % (", attributes" if ty >= 2 else "", com)
            rows.append(("db", toks, com))
        put(t, 0xF0, p, len(rows) * (6 if ty < 2 else 8), "rows", rows, "=" + anim[k])
    put(t, 0xF0, feanim.TABLE, 4 * feanim.COUNT, "rows",
             [r for k, ty, p in fa["entries"] for r in (("db", ["%d" % ty, "0"], "%d: %s" % (k, feanim.TYPE_NAMES[ty])),
                                                        ("dw", [anim[k]], None))], "=SpriteAnimTable")


def printer(t, rom, ref, get, word, words, hexrow):
    put(t, 0xF1, 0x4A9B, 2, "rows", [("db", ["$00", "$00"], "pads the ret entry above to 3 bytes")], "=.jp_table_pad")
    # Game Boy Printer packets, copied to RAM by FE_Printer_InitPackets (retail $F1:5D0A)
    put(t, 0xF1, 0x5A26, 30, "rows", [("db", ["$%02x" % v for v in get(0xF1, 0x5A26 + 10 * k, 10)], c) for k, c in enumerate((
        "initialise: copied to wFE_PrinterInitPacket", "data, length 0: copied to wFE_PrinterEmptyDataPacket",
        "status request: copied to wFE_PrinterDataHeader"))], "=PrinterPacketTemplates")
    # retail $F1:64CB, where the values are $48, $24, $00
    put(t, 0xF1, 0x61B1, 3, "rows", [("db", ["$%02x" % v for v in get(0xF1, 0x61B1, 3)], "by the darkness picked in the menu")],
             "=PrintDarknessLevels")
    put(t, 0xF1, 0x61B4, 24, "rows", [("db", ["$%02x" % v for v in get(0xF1, 0x61B4, 12)], "FE_PrintStickerPage always reads the first"),
                                        ("db", ["$%02x" % v for v in get(0xF1, 0x61C0, 12)], None)], "=PrintPageDelays")
    # What FE_PrintStickerPage prints for a sticker: one or two pictures
    pages = words(0xF1, 0x626C, 10)
    for a in range(0x61CC, 0x626C, 10):
        r = get(0xF1, a, 10)
        lab = "PrintPage_%d" % pages.index(a) if a in pages else "PrintPage_%d_2" % pages.index(a - 10)
        put(t, 0xF1, a, 10, "rows", [
            ("db", ["%d" % r[0], "%d" % r[1], "$%02x" % r[2]], "rows of tiles, sheets, margins"),
            ("db", ["$%02x" % r[3], "%d" % r[4]], "picture; 0: print its tiles in order, 1: through its tile map"),
            ("db", ["%d" % r[5]], "1: another picture follows"),
            ("dw", [ref(0xF1, r[6] | r[7] << 8) if r[6] | r[7] else "0"], None),
            ("db", ["$%02x" % r[8], "$%02x" % r[9]], "not read")], "=" + lab)
    put(t, 0xF1, 0x626C, 20, "rows", [("dw", [ref(0xF1, x) for x in pages[k:k + 5]], "by StickerBytes_PrintMenu" if k == 0 else None)
                                        for k in (0, 5)], "=PrintPages")
    put(t, 0xF1, 0x6280, 80, "palette", 10, "=GradientPalettes")  # FE_LoadGradientColours (retail $F1:659A)
    # FE_LoadMenuOBJPalettes copies 64 bytes from $62CE; the first 2 are the end of the block above
    put(t, 0xF1, 0x62D0, 62, "rows", hexrow("db", get(0xF1, 0x62D0, 62), 8), "=FrontEndObjPalettesRest")


def rings(t, rom, ref, get, words, s8):
    angles = words(0xF1, 0x630E, 6)  # retail $F1:6628
    put(t, 0xF1, 0x630E, 12, "rows", [("dw", [ref(0xF1, x) if x else "0" for x in angles], "by ring item count")], "=RingAngleLists")
    for a, n in ((0x631A, 5), (0x631F, 4), (0x6323, 3), (0x6326, 2)):
        put(t, 0xF1, a, n, "rows", [("db", ["%d" % v for v in get(0xF1, a, n)], None)], "=RingAngles_%d" % n)
    # x, y once around the ring: steps of 4 degrees, and of 5 degrees for a ring of four items (retail $F1:6642)
    for a, n, name in ((0x6328, 91, "RingCircle"), (0x63DE, 73, "RingCircle_4Items")):
        put(t, 0xF1, a, 2 * n, "rows", [("db", ["%d" % s8(v) for v in get(0xF1, a + 2 * k, 2)], "x, y" if k == 0 else None)
                                          for k in range(n)], "=" + name)
    # The older View Items screen (FE_ViewItems_SetUpPage). The retail game
    # still has the same 32 bytes at $F1:678A, where nothing uses them.
    put(t, 0xF1, 0x6470, 10, "rows", [("db", ["%d" % s8(v) for v in get(0xF1, 0x6470 + 2 * k, 2)], "x, y from the middle" if k == 0 else None)
                                        for k in range(5)], "=ViewItemsPositions")
    put(t, 0xF1, 0x647A, 4, "rows", [("dw", [ref(0xF1, x) for x in words(0xF1, 0x647A, 2)], None)], "=ViewItemsPages")
    for k, a in enumerate((0x647E, 0x6487)):
        r = get(0xF1, a, 9)
        put(t, 0xF1, a, 9, "rows", [
            ("db", ["$%02x" % r[0]], "steps to fly in"),
            ("db", ["%d" % r[1], "$%02x" % r[2], "$%02x" % r[3]], "title (SpriteAnimTable entry), position"),
            ("db", ["%d" % v for v in r[4:]], "items (variants of SpriteAnim01)")],
            "=ViewItemsPage_" + ("FunkyBomber", "CandyKlash")[k])
    put(t, 0xF1, 0x6490, 21, "rows", [("db", ["$%02x" % v for v in get(0xF1, 0x6490, 21)],
                                         "by wFE_Ring: number of the hiding rule, $ff for none")], "=RingRules")  # retail $F1:67AA


def stickers(t, rom, ref, get, word, words, hexrow):
    # Sticker Book pages: (sticker count, list) per page (retail $F1:6893)
    mt = [(get(0xF1, 0x658B + 3 * k, 1)[0], word(0xF1, 0x658C + 3 * k)) for k in range(5)]
    put(t, 0xF1, 0x658B, 15, "rows", [("db", ["%d" % n, "LOW(StickerPage_%d)" % k, "HIGH(StickerPage_%d)" % k], "stickers, list" if k == 0 else None)
                                        for k, (n, p) in enumerate(mt)], "=StickerPages")
    for j, (n, p) in enumerate(mt):
        rows = []
        for k in range(n):
            r = get(0xF1, p + 12 * k, 12)
            rows.append(("db", ["$%02x" % v for v in r[:4]] + ["%d" % v for v in r[4:]],
                         "up, down, left, right; x, y, width, height of the cursor; sticker, not read; first piece, pieces" if k == 0 else None))
        put(t, 0xF1, p, 12 * n, "rows", rows, "=StickerPage_%d" % j)
    sl = words(0xF1, 0x6612, 4)  # by wFE_MenuChoice - 1 (FE_DrawSubMenu; retail $F1:691A)
    put(t, 0xF1, 0x6612, 8, "rows", [("dw", [ref(0xF1, v) for v in sl], "by wFE_MenuChoice - 1")], "=SubMenuSpriteLists")
    for v in sorted(set(sl)):
        n = get(0xF1, v, 1)[0]
        put(t, 0xF1, v, 1 + 3 * n, "rows", [("db", ["%d" % n], "count")] +
                 [("db", ["%d" % x for x in get(0xF1, v + 1 + 3 * k, 3)], "variant, y, x" if k == 0 else None) for k in range(n)],
                 "=SubMenuSpriteList_%d" % (sl.index(v) + 1))
    # by sticker (wFE_StickerSlot; retail $F1:69CA)
    for a, name, c in ((0x66C2, "StickerBytes_ScrollDown", "height of the sticker's picture in tiles"),
                       (0x66CC, "StickerBytes_ShowSticker", "picture number - 8"),
                       (0x66D6, "StickerBytes_PrintMenu", "PrintPages entry")):
        put(t, 0xF1, a, 10, "rows", [("db", ["%d" % v for v in get(0xF1, a, 10)], c)], "=" + name)
    put(t, 0xF1, 0x66E0, 8, "rows", [("dw", ["$%04x" % v for v in words(0xF1, 0x66E0, 4)], "RAM addresses, by option")], "=OptionVariables")
    rows = []
    for k in range(5):
        p, r = words(0xF1, 0x66E8 + 4 * k, 2)
        rows.append(("dw", [ref(0xF1, p) if p else "$0000", "$%04x" % r], "columns, variable; by option" if k == 0 else None))
    put(t, 0xF1, 0x66E8, 20, "rows", rows, "=OptionLabelColumns")  # FE_DrawRingExtras
    for a, name in ((0x66FC, "OptionColumns_SFX"), (0x6701, "SaveDigitColumns"), (0x6706, "OptionColumns_DKBarrels"),
                    (0x670B, "OptionColumns_StarBarrels"), (0x6710, "OptionColumns_Title")):
        put(t, 0xF1, a, 5, "rows", [("db", ["%d" % v for v in get(0xF1, a, 5)], "by language")], "=" + name)
    lw = words(0xF1, 0x6715, 10)
    put(t, 0xF1, 0x6715, 20, "rows", [("dw", ["BGTiles_LanguageWords + $%03x" % (x - 0x6730) for x in lw[2 * k:2 * k + 2]],
                                         ("English", "German", "French", "Italian", "Spanish")[k] + (": ON, OFF" if k == 0 else ""))
                                        for k in range(5)], "=LanguageWordTiles")  # LoadLanguageWordTiles
    put(t, 0xF1, 0x6729, 7, "rows", [("ds", ["7", "$00"], "padding")], "=.pad_6729")
    # FE_SoundTest_Play: the effect and the slot of wSFXQueue it is queued in; the test stops at 71 (retail $F1:6FE0)
    fx = get(0xF1, 0x6CD0, 154)
    put(t, 0xF1, 0x6CD0, 154, "rows", [("db", ["$%02x" % v for v in fx[k:k + 14]],
                                          "effect, wSFXQueue slot (1-4)" if k == 0 else None) for k in range(0, 154, 14)], "=SoundTestEffects")
    # FE_Alphabet_ShowLetter and FE_Alphabet_Print (retail $F2:4397)
    put(t, 0xF1, 0x7C62, 52, "rows", hexrow("db", get(0xF1, 0x7C62, 52), 13), "=PictureByItem")


def flag(t, get):
    from run_trace import SAFE_TEXT
    # Make Flag's keyboard (FE_MakeFlag_LoadKey, FE_MakeFlag_TypeKey): 60 keys (retail $F2:4E0C)
    keys = get(0xF2, 0x4BA9, 60)

    def shown(c):
        return chr(c) if c < 0x80 and chr(c) in SAFE_TEXT and c > 0x20 else "$%02x" % c
    rows = []
    for k in range(60):
        r = get(0xF2, 0x4A41 + 6 * k, 6)
        rows.append(("db", ["$%02x" % r[0], "$%02x" % r[1]] + ["$ff" if v == 0xFF else "%d" % v for v in r[2:]],
                     "%d: %s" % (k, shown(keys[k])) + ("; x, y, key to go to on up, down, left, right" if k == 0 else "")
                     + ("; up skips a row (18 in the retail game)" if k == 28 else "")))
    put(t, 0xF2, 0x4A41, 360, "rows", rows, "=MenuItemRecords")
    put(t, 0xF2, 0x4BA9, 60, "rows", [("db", ["$%02x" % v for v in keys[k:k + 12]], None) for k in range(0, 60, 12)], "=MenuItemBytes")
    # FE_LinkGameResults: 14 records at $F2:6A22 in the retail game
    kinds = ("compare", "game over", "two scores", "zero")
    what = ["one-player Crosshair Cranky"] * 5 + ["Funky's Fishing, Hi-Score"] + ["link Crosshair Cranky"] * 5 + ["link Fishing"]
    rows = []
    for k in range(12):
        r = get(0xF2, 0x6662 + 4 * k, 4)
        rows.append(("db", ["$%02x" % r[0]] + ["%d" % v for v in r[1:]],
                     "%s; %s" % (what[k], kinds[r[1]]) + ("; picture, kind of result, 2 not read" if k == 0 else "")))
    put(t, 0xF2, 0x6662, 48, "rows", rows, "=PictureScreens")
    for a, c in ((0x466D, "ret"), (0x4682, "add a, $18"), (0x6944, "ret"), (0x69A5, "ret"), (0x69EE, "ret")):
        n = 2 if "add" in c else 1
        put(t, 0xF2, a, n, "rows", [("db", ["$%02x" % v for v in get(0xF2, a, n)], "%s, never reached" % c)], "=.unreached_%04x" % a)


# Text in bank $ff that no table points to; no reader found. "rec" is a record
# like the others (4 header bytes, text, $87), "txt" one without a header,
# "words" the words of the Crosshair Cranky screens (no ends), "list" label names.
UNUSED_TEXT = [
    (0x42EA, 0x42FE, "rec", "FETextUnused_GameOver_English"),
    (0x45A6, 0x461A, "rec", "FETextUnused_BarrelOKremlings"),  # the same as the next record, without the $87
    (0x468E, 0x46BE, "words", "FEWordsUnused_English"),
    (0x46BE, 0x4905, "list", "FELabelNames_French"),
    (0x4EB0, 0x4F05, "rec", "FETextUnused_TonneauxEtKremlings"),
    (0x4F05, 0x4F12, "txt", "FETextUnused_MeilleurScore"),
    (0x4F12, 0x4F42, "words", "FEWordsUnused_French"),  # in English
    (0x4F42, 0x4F56, "rec", "FETextUnused_GameOver_French"),
    (0x4F56, 0x51B3, "list", "FELabelNames_German"),
    (0x57BC, 0x580E, "rec", "FETextUnused_KremlingKontainer"),
    (0x580E, 0x5816, "txt", "FETextUnused_HiScore_German"),
    (0x588A, 0x58BA, "words", "FEWordsUnused_German"),
    (0x58BA, 0x58CE, "rec", "FETextUnused_GameOver_German"),
    (0x58CE, 0x5AF5, "list", "FELabelNames_Spanish"),
    (0x5D3E, 0x5D4C, "txt", "FETextUnused_FinDelJuego"),
    (0x5D54, 0x5D65, "txt", "FETextUnused_JugadorEmpata"),
    (0x5D6D, 0x5D7C, "txt", "FETextUnused_CpuEmpata"),
    (0x5DAC, 0x5DBD, "txt", "FETextUnused_JugadorPierde"),
    (0x608A, 0x60DB, "rec", "FETextUnused_BarrilKremlings"),
    (0x60DB, 0x60E1, "txt", "FETextUnused_Record_Spanish"),
    (0x6155, 0x6185, "words", "FEWordsUnused_Spanish"),
    (0x6185, 0x6197, "rec", "FETextUnused_GameOver_Spanish"),
    (0x6197, 0x63C8, "list", "FELabelNames_Italian"),
    (0x696C, 0x69BC, "rec", "FETextUnused_BarileDiKremling"),
    (0x69BC, 0x69C4, "txt", "FETextUnused_HiScore_Italian"),
    (0x6A38, 0x6A68, "words", "FEWordsUnused_Italian"),
    (0x6A68, 0x6A79, "rec", "FETextUnused_GameOver_Italian"),
]


def text(t, rom, get):
    from run_trace import text_tokens
    from tracer import off
    for a, e, kind, name in UNUSED_TEXT:
        rows, st = [], a
        if kind == "rec":
            rows.append(("db", ["$%02x" % x for x in get(0xFF, a, 4)], "header: position and box, tentative"))
            st = a + 4
        cuts = set()
        if kind == "words":  # after the two lines ended by $86: PAUSED, CONTINUE, QUIT?, QUIT, YES, NO
            x = e
            for n in (2, 3, 4, 5, 8, 6):
                x -= n
                cuts.add(x)
        for x in range(st, e):
            c = rom[off(0xFF, x)]
            nxt = get(0xFF, x + 1, 5)
            split = kind == "list" and c != 0x87 and nxt in (b"Temps", b"Zeitl", b"Kein ", b"Tiemp", b"Tempo", b"Funky", b"Pesca",
                                                             b"Kreml", b"La Pe") and x + 1 < e and rom[off(0xFF, x)] not in (0x20, 0x86)
            if c in (0x86, 0x87) or x == e - 1 or x + 1 in cuts or split:
                rows.append(("db", text_tokens(get(0xFF, st, x + 1 - st)), None))
                st = x + 1
        put(t, 0xFF, a, e - a, "rows", rows, "=" + name)


def screens(t, get):
    # the DMG "needs a Game Boy Color" screen: 18 rows of 20 tile numbers (NotGBC; the message is worded another way in the retail game)
    put(t, 0x40, 0x4890, 48, "rows", [("ds", ["48", "$00"], "padding")], "=Padding_BeforeNotGBC")
    m = get(0x40, 0x48C0, 360)
    put(t, 0x40, 0x48C0, 360, "rows", [("db", ["$%02x" % v for v in m[k:k + 20]], None) for k in range(0, 360, 20)], "=NotGBCMap")
    # 512 bytes of palettes, of which only the first 64 bytes are loaded
    # (to wOBJPalettes, by the world map's set-up). The rest is zero in the retail game.
    put(t, 0x41, 0x5380, 64, "palette", 8, "=WorldMapObjPalettes")
    put(t, 0x41, 0x53C0, 192, "palette", 24, "=PalettesUnused_WorldMap_1")   # no reader found
    put(t, 0x41, 0x5480, 256, "palette", 32, "=PalettesUnused_WorldMap_2")   # object palettes $00-$1F; the first differs
    # The shops' and full screens' palettes are 512 bytes each. LoadScreen
    # copies 96: 8 BG palettes and 4 object palettes. (128 are stored and copied in the retail game.)
    for b, a, name in ((0x42, 0x7290, "FunkysFlights"), (0x43, 0x6080, "CandysChallenge"), (0x43, 0x6550, "CrankysCabin"),
                       (0x44, 0x52F0, "State_Level"), (0x44, 0x57C0, "Init")):
        put(t, b, a + 64, 32, "palette", 4, "=ScreenPalettesTail_" + name)
        put(t, b, a + 96, 416, "palette", 52, "=ScreenPalettesUnused_" + name)  # no reader found
