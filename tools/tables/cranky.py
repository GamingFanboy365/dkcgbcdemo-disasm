"""Crosshair Cranky (banks $F4, $F5 and $FE).

The tables all sit at the end of bank $FE, in the order the retail game has
them ($FE:77E1-$7E87 there, plus CrankyBackgrounds from its bank $F5). Where a
comment gives a second address, it is the retail game's."""

BANK, TILES = 0xFE, 0xF5
GAMES = ["Buddies Beware", "Barrel O'Kremlings", "Wanted", "Kremling Krackdown", "Kremlings and Kongs", "Galleon Gunner"]
SHORT = [g.replace(" ", "").replace("'", "").replace("and", "And") for g in GAMES]

CODE = [
    (0xFE, 0x42C9),  # Cranky_SetUpLinkGame's jump for game 5
]

NAMES = {
    (0xFE, 0x42C9): "Cranky_SetUpLink_GalleonGunner",
    # retail $F5:4AF0, $4DF0, $4FF0, $63F0 and $77F0
    (0xF5, 0x4000): "BGTiles_CrankyAnim_BuddiesBeware",
    (0xF5, 0x4300): "BGTiles_CrankyAmmo",
    (0xF5, 0x4500): "BGTiles_CrankyAnim_KremlingsAndKongs",
    (0xF5, 0x5900): "BGTiles_CrankyAnim_KremlingKrackdown",
    (0xF5, 0x6D00): "BGTiles_CrankyAnim_GalleonGunner",
    # tools/datanames.py has names for these from before they were decoded
    (0xFE, 0x6406): "CrankyRecords_1",
    (0xFE, 0x6436): "CrankyRecords_2",
    (0xFE, 0x66B4): "BuddiesBeware_SpawnOrder",
}

# loads of addresses in other banks: instruction -> bank (a label shows where
# the bank has one at that address)
FAR = {
    0x4CF3: 0xF5,  # Cranky_DrawAmmo
    0x44CE: 0xFF, 0x44E9: 0xFF,  # Cranky_LoadFont
    0x456E: 0xFF,  # Cranky_LoadPauseFont
    0x5123: 0xF0,  # Cranky_DrawPauseText: letter to font tile
}


def claim(t, rom):
    B = lambda a: rom[BANK * 0x4000 + a - 0x4000]  # noqa: E731
    W = lambda a: B(a) | B(a + 1) << 8  # noqa: E731
    ref = lambda a: ("ref", BANK, a, 2)  # noqa: E731
    hx = lambda a, n: ["$%02x" % B(a + k) for k in range(n)]  # noqa: E731
    dec = lambda a, n: ["%d" % B(a + k) for k in range(n)]  # noqa: E731
    done = set()

    def put(a, n, rows, label, kind="rows"):
        t._claim(BANK, a, n, kind, rows, "=" + label)
        done.add(a)

    # small tables between the routines
    put(0x4077, 6, [("db", dec(0x4077, 6), "game by menu entry")], "CrankyModeToGameTable")  # $40BE, unused there
    put(0x513C, 16, 2, "CrankyObjPalettes", "palette")  # $5934; Cranky_SetPausePalettes
    put(0x59D4, 18, [("db", dec(a, 1) + hx(a + 1, 2), "direction (2 right, 6 left), x, y" + ("" if k < 2 else " - unused"))
                     for k, a in enumerate(range(0x59D4, 0x59E6, 3))], "BuddiesBeware_Entrances")  # $6958
    put(0x5CEE, 7, [("db", dec(0x5CEE, 7), "by a random number 0-6: green, blue or red Kremling")],
        "BarrelOKremlings_KindOdds")  # $6CCE
    put(0x5E33, 1, [("db", ["$c9"], "ret, never reached")], ".unreached_5e33")

    # pause menu text ($7D11): a table of six strings per language, each x, y,
    # length, 0, the letters and $87 (Cranky_DrawPauseText)
    langs = [W(a) for a in range(0x516A, 0x5176, 2)]
    put(0x516A, 12, [("dw", [ref(p) for p in langs], "by language; all English")], "CrankyPauseText")
    strs = [W(0x5176 + 2 * j) for j in range(6)]
    put(0x5176, 12, [("dw", [ref(x) for x in strs], None)], "CrankyPauseStrings")
    for x, name in zip(strs, ("Paused", "Continue", "Quit_1", "Quit_2", "Yes", "No")):
        n = B(x + 2)
        put(x, 5 + n, [("db", hx(x, 2) + ["%d" % n, "0"], "x, y, length"),
                       ("db", ['"%s"' % "".join(chr(B(x + 4 + i)) for i in range(n)), "$87"], None)], "CrankyPauseString_" + name)

    put(0x6304, 22 * 8, 22, "CrankyObjPaletteSet", "palette")  # $77E1; Cranky_LoadPalettes

    # background picture and song per game ($F5:45FB; Cranky_LoadBackground)
    ps = [W(0x63B4 + 2 * g) for g in range(6)]
    put(0x63B4, 12, [("dw", [ref(p)], GAMES[g]) for g, p in enumerate(ps)], "CrankyBackgrounds")
    for g, p in enumerate(ps):
        put(p, 2, [("db", dec(p, 1) + hx(p + 1, 1), "picture, song")], "CrankyBackground_" + SHORT[g])
    put(0x63CC, 10, [("db", hx(0x63CC, 10), "no reader found")], "CrankyData_CrankyObjPaletteSet")  # $7891, the same bytes

    # targets ($789B; Cranky_GetTargetRecord): position, then the target the
    # crosshair moves to for each direction, $ff = none
    ps = [W(0x63D6 + 2 * g) for g in range(6)]
    put(0x63D6, 12, [("dw", [ref(p)], GAMES[g]) for g, p in enumerate(ps)], "CrankyRecordTable")
    cuts = sorted(set(ps)) + [0x648A]
    for k, (x, y) in enumerate(zip(cuts, cuts[1:])):
        put(x, y - x, [("db", hx(a, 6), "x, y; target above, below, left, right" if a == x else None) for a in range(x, y, 6)],
            "CrankyRecords_%d" % k)
    put(0x648A, 12, [("db", dec(0x648A + 2 * g, 2), GAMES[g]) for g in range(6)], "CrankyCoords")  # $794F; Cranky_DrawCrosshairAt

    # tiles that change as targets are hit: where they are on the screen
    # ($795B; Cranky_DrawTargets) and their pictures ($79CF; Cranky_AnimateBackgroundTiles)
    ps = [W(0x6496 + 2 * g) for g in range(6)]
    put(0x6496, 12, [("dw", [ref(p)], GAMES[g]) for g, p in enumerate(ps)], "CrankyTileAnimSetup")
    for k, x in enumerate(sorted(set(ps))):
        n = B(x + 1)
        put(x, 2 + 4 * (n + 1), [("db", hx(x, 1) + dec(x + 1, 1), "targets to draw first (wCranky_ShotMask), count")]
            + [("db", dec(x + 2 + 4 * j, 4), "column, row, width, height" if j == 0 and n else "ammunition" if j == n else None)
               for j in range(n + 1)], "CrankyTileAnimInit_%d" % k)
    rows, lists = [], []
    for g in range(6):
        a = 0x650A + 3 * g
        rows += [("db", ["$%02x" % B(a)], GAMES[g]), ("dw", [ref(W(a + 1)) if B(a) else "0"], None)]
        if B(a):
            lists.append((g, W(a + 1)))
    put(0x650A, 18, rows, "CrankyTileAnimTable")
    for i, (g, p) in enumerate(lists):
        first = W(p)
        slots = [W(a) for a in range(p, first, 2)]
        base = {0: 0x4000, 3: 0x5900, 4: 0x4500, 5: 0x6D00}[g]
        put(p, first - p, [("dw", [ref(x) for x in slots[j:j + 4]], None) for j in range(0, len(slots), 4)],
            "CrankyTileAnimSlots_" + SHORT[g])
        ends = slots[1:] + [lists[i + 1][1] if i + 1 < len(lists) else 0x6684]
        for k, (x, y) in enumerate(zip(slots, ends)):
            frames = ["%s + $%04x" % (NAMES[(TILES, base)], W(a) - base) if W(a) != base else NAMES[(TILES, base)]
                      for a in range(x + 3, y, 2)]
            put(x, y - x, [("db", dec(x, 1), "tiles per frame"), ("dw", ["$%04x" % W(x + 1)], "VRAM destination")]
                + [("dw", [f], "by wCranky_TargetHits" if j == 0 else None) for j, f in enumerate(frames)],
                "CrankyTileAnim_%s_%d" % (SHORT[g], k))

    put(0x6684, 48, [("db", dec(0x6684 + 8 * g, 8), GAMES[g]) for g in range(6)],
        "CrankyPaletteChoice")  # $7BA9; Cranky_LoadPalettes: which of CrankyObjPaletteSet each game loads
    put(0x66B4, 13, [("db", dec(a, 2), "entrance, target; by wCranky_ActorsUp" if a == 0x66B4 else None)
                     for a in range(0x66B4, 0x66C0, 2)] + [("db", ["$ff"], None)], "BuddiesBeware_SpawnOrder")  # $7BD9

    # Wanted ($7BE6; Cranky_Spawn_Wanted_Body): a level is a count of posters,
    # the frames its first poster stays up, and a list per poster. A list is
    # a count of waves, the highest colour number of the others, how many
    # wanted Kremlings a wave has, then per wave how many others and how many
    # frames they stay up. (The second and third poster of a level stay up as
    # long as the wave before them.)
    levels = [W(0x66C1 + 2 * k) for k in range(8)]
    put(0x66C1, 16, [("dw", [ref(p) for p in levels[:4]], "by wCranky_Wanted"), ("dw", [ref(p) for p in levels[4:]], None)],
        "CrankyLevelTable")
    for k, p in enumerate(levels):
        ls = [W(p + 2 + 2 * j) for j in range(B(p))]
        put(p, 2 + 2 * len(ls), [("db", dec(p, 2), "posters, frames the first is shown" + (" - never reached, the game ends after six levels" if k > 5 else "")),
                                 ("dw", [ref(x) for x in ls], None)], "CrankyLevel_%d" % k)
        for j, x in enumerate(ls):
            n = B(x)
            put(x, 3 + 2 * n, [("db", dec(x, 3), "waves, others drawn from colours 0-n, wanted Kremlings")]
                + [("db", dec(x + 3 + 2 * w, 2), "others, frames shown" if w == 0 else None) for w in range(n)],
                "CrankyLevelList_%d_%d" % (k, j + 1))

    # the code that loads these tables, as labels
    for i in t.insns.values():
        if i.bank == BANK and i.op in (0x21, 0x11) and i.dataref is None:
            if i.imm in done:
                i.dataref = (BANK, i.imm)
            elif i.addr in FAR:
                i.dataref = (FAR[i.addr], i.imm)
