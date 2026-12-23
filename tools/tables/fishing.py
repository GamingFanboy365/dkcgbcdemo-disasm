"""Funky's Fishing (banks $50-$52)."""
import fishanim

CODE = [
    (0x50, 0x418B),  # Fishing_InstallRuntime, copied to $c800 by Fishing_Start and run there
    (0x50, 0x415F),  # Fishing_QuitGame, jumped to from RAM (Fishing_Quit)
]

NAMES = {
    (0x51, 0x4430): "BGTiles_Fishing_1",  # 124 tiles to $8000: letters and digits for the pause text, as 8x16 sprites
    (0x51, 0x4BF0): "BGTiles_Fishing_2",  # 128 tiles to $9000
    (0x51, 0x53F0): "BGTiles_Fishing_3",  # 128 tiles to $8800
    (0x51, 0x5BF0): "BGTiles_Fishing_4",  # 3 tiles to $9000, VRAM bank 1
    (0x51, 0x5C20): "BGTiles_Fishing_5",  # 28 tiles to $8E40, VRAM bank 1: the letters and digits of the top line
    (0x51, 0x5DE0): "FishingScreen",  # the only one; retail has FishingScreen_OnePlayer and FishingScreen_Link
    (0x51, 0x60B0): "FishingBox",
    (0x51, 0x6110): "FishingBGPalettes",
    (0x51, 0x6150): "FishingOBJPalettes",
    # the sprite animations' names are added by claim(), which reads them from the ROM
}

HOOK_Y_SPEEDS = (0x49B4, 29)
HOOK_X_SPEEDS = (0x4A74, 40)
CHAR_TILES = 0x56BA
RANDOM_SEED = 0x5CB1
SINE = (0x60B1, 1024)

# What the animations show (seen by drawing them). Fishing_Init and
# Fishing_Input use 8, 9, 12, 13 and 14; no code asks for the others.
ANIMS = ["brown fish, left", "the same, right", "purple fish, left", "the same, right", "red fish, left",
         "the same, right", "eel, left", "the same, right", "Enguarde, left", "the same, right",
         "Donkey Kong casts, left", "the same, right", "Donkey Kong, left", "the same, right", "hook", "boot",
         "round dark object with a red band (a bottle in the retail game)"]

# Instructions that load the address of a table: (bank, address of the
# instruction, bank of the table), checked against the ROM by claim()
POINTERS = [
    (0x50, 0x4039, 0x50),  # Fishing_Start: Fishing_InstallRuntime, copied to $c800 to run there
    (0x50, 0x419B, 0x51),  # Fishing_InstallRuntime: FishingRuntime
    (0x50, 0x4308, 0x50),  # Fishing_Init: FishingRandomSeed
    (0x50, 0x4A1C, 0x50), (0x50, 0x4A3D, 0x50),  # Fishing_HookPhysics
    (0x50, 0x4AEA, 0x50), (0x50, 0x4B11, 0x50),  # Fishing_ReelHook
    (0x50, 0x4E78, 0x50),  # Fishing_InitLCD: Fishing_OAMDMA_Code
    (0x51, 0x4004, 0x51), (0x51, 0x400E, 0x51), (0x51, 0x4024, 0x51),  # Fishing_LoadScreen: palettes
    (0x51, 0x402A, 0x51), (0x51, 0x4039, 0x51),  # the screen and the box
    (0x51, 0x4114, 0x51), (0x51, 0x4135, 0x51), (0x51, 0x4156, 0x51),  # Fishing_LoadTiles
    (0x51, 0x4177, 0x51), (0x51, 0x4198, 0x51),
    (0x52, 0x4001, 0x52),  # Fishing_SetAnimRecord: FishingAnimTable
]


def claim(t, rom):
    def at(bank, addr, n):
        o = bank * 0x4000 + addr - 0x4000
        return rom[o:o + n]

    def words(bank, addr, n):
        b = at(bank, addr, 2 * n)
        return [b[2 * k] | b[2 * k + 1] << 8 for k in range(n)]

    def wordrows(vals, note=lambda k: None, fmt="$%04x", width=8):
        return [("dw", [fmt % v for v in vals[k:k + width]], note(k)) for k in range(0, len(vals), width)]

    # Code never reached: "rst $38" is a trap (its vector is $ff bytes), put
    # where the link goes wrong and then cut off by a ret.
    t._claim(0x50, 0x448D, 4, "rows", [("db", ["$ff", "$c3", "$22", "$cc"],
             "rst $38 / jp Fishing_Quit, never reached: the partner has been silent for half a second")], "=.unreached_448d")
    t._claim(0x50, 0x44B1, 7, "rows", [("db", ["$fa", "$c4", "$dd", "$b7", "$c8", "$ff", "$c9"],
             "ld a, [wFishing_PartnerState] / or a / ret z / rst $38 / ret, never reached")], "=.unreached_44b1")

    # Bank $50
    a, n = HOOK_Y_SPEEDS
    t._claim(0x50, a, 2 * n, "rows", wordrows(words(0x50, a, n), lambda k:
             "1/256 pixels a frame by hook y - $10 while it is cast ($0219 from there on)" if k == 0 else None),
             "=FishingHookYSpeeds")  # $50:51F8 (FishingWordTable_51f8) in the retail game, 25 entries, then $01cc
    a, n = HOOK_X_SPEEDS
    t._claim(0x50, a, 2 * n, "rows", wordrows(words(0x50, a, n), lambda k:
             "1/256 pixels a frame by the distance to wFishing_HookTargetX ($00b3 from there on)" if k == 0 else None),
             "=FishingHookXSpeeds")  # $50:52DB (FishingWordTable_52db) in the retail game, the same
    ct = at(0x50, CHAR_TILES, 256)
    t._claim(0x50, CHAR_TILES, 256, "rows",
             [("db", ["$%02x" % v for v in ct[k:k + 16]], "characters $%02x-$%02x" % (k, k + 15) +
               (" -> BGTiles_Fishing_1; no reader found" if k == 0 else "")) for k in range(0, 256, 16)],
             "=CharTileTable_50")  # $50:6A58 in the retail game, every tile 2 higher; read by Fishing_TextToTiles there
    t._claim(0x50, RANDOM_SEED, 0x400, "rows", wordrows(words(0x50, RANDOM_SEED, 0x200), lambda k:
             "mixed with the bytes at wFishing_SeedPointer by Fishing_InitRandom" if k == 0 else None),
             "=FishingRandomSeed")  # $50:7885 (FishingWords) in the retail game, the same
    a, n = SINE
    t._claim(0x50, a, 2 * n, "rows", wordrows(words(0x50, a, n), lambda k:
             "256 * sin(2 pi k / 1024), read by Fishing_ReadSine" if k == 0 else None),
             "=FishingSineTable")  # $51:44F1 in the retail game, the same

    # Bank $51
    t._claim(0x51, 0x442F, 1, "rows", [("db", ["$00"], "padding")], "=Padding_FishingSineTable")
    t._claim(0x51, 0x6190, 16, "palette", 2, "=FishingUnusedPalettes")  # no reader found; zeros at this place in the retail game

    # Bank $52: sprite animations (tools/fishanim.py)
    fd = fishanim.decode(rom)
    fb = fishanim.BANK

    def ref(addr):
        return ("ref", fb, addr, 2)
    t._claim(fb, fishanim.TABLE, 2 * fishanim.COUNT, "rows",
             [("dw", [ref(a)], "%d: %s" % (k, ANIMS[k])) for k, a in enumerate(fd["table"])], "=FishingAnimTable")
    for k, a in enumerate(fd["table"]):  # named after the first animation that uses them
        NAMES.setdefault((fb, a), "FishingAnim_%02d" % k)
        for f, (_, _, tp, lp) in enumerate(fd["anims"][a][1]):
            NAMES.setdefault((fb, tp), "FishingTiles_%02d_%d" % (k, f))
            NAMES.setdefault((fb, lp), "FishingLayout_%02d_%d" % (k, f))
    for a, (hdr, frames) in sorted(fd["anims"].items()):
        rows = [("db", ["%d" % v for v in hdr[:3]] + ["$%02x" % hdr[3]],
                 "object palette, frames each is shown, last frame, bank")]
        for n, x, tp, lp in frames:
            rows.append(("db", ["%d" % n, "%d" % x], "sprites, 0"))
            rows.append(("dw", [ref(tp), ref(lp)], "tiles, layout"))
        t._claim(fb, a, 4 + 6 * len(frames), "rows", rows, "FishingAnim")
    for a, n in sorted(fd["layouts"].items()):
        t._claim(fb, a, n, "sprites", list(at(fb, a, n)), "FishingLayout")
    for a, n in sorted(fd["tiles"].items()):
        t._claim(fb, a, n, "tiles", None, "FishingTiles")

    for b, a, tb in POINTERS:
        i = t.insns[b * 0x4000 + a - 0x4000]
        assert i.op in (0x01, 0x11, 0x21), "no ld rr, n16 at $%02x:%04x" % (b, a)
        i.dataref = (tb, i.imm)
