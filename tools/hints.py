"""Manually-identified code entry points and tables (bank, address)."""

CODE = [
    # Code banks begin with their own bank number followed by code.
    (5, 0x4001), (7, 0x4001), (8, 0x4001), (9, 0x4001), (10, 0x4001), (15, 0x4001),
    (0, 0x0000), (0, 0x004B), (0, 0x025C), (0, 0x3FD5), (0, 0x00BC),
    (0, 0x06AA), (0, 0x1D8E), (0, 0x25BC),  # interrupt handlers installed at runtime
    (0, 0x39AD),
    (0x50, 0x4000),  # Funky's Fishing, far-jumped to from the front end
    (0, 0x36E3),  # sound hardware reset falling into LoadWavePattern; no caller found
    # code the tracer missed (ported from the retail disassembly)
    (0xA, 0x5060), (0xA, 0x4888), (9, 0x705F),
    (0xF, 0x44D8),
    (0, 0x1DB8), (0, 0x25D9),  # interrupt handlers (push af/hl, read LY), installed at runtime
    (0xF1, 0x4A9A),  # ring action $82: ret
    (0xF2, 0x6A72),  # the wait for a link partner; no caller found
    (0xF2, 0x63A0),  # infrared port routine (writes rRP)
    (0xF0, 0x46F0),  # line-stepping routines; no caller found
    (0x50, 0x49B3), (0x50, 0x4D50),  # return points pushed before far calls through $cb99
    # object handlers set by init lists the tracer doesn't parse yet, or by byte stores
    (9, 0x6949), (9, 0x6B5F), (9, 0x6D88), (9, 0x71D2),
    (0, 0x001B), (0, 0x0023), (0, 0x002C), (0, 0x0040), (0, 0x0048),
    (0, 0x0050), (0, 0x0058), (0, 0x0060), (0, 0x0063), (0, 0x00A1), (0, 0x0100),
]

# (bank, first entry, count, stride) of tables made of "jp nnnn" instructions
JP_TABLES = [
    (0, 0x0301, 26, 3),  # game state handlers, dispatched by the main loop (33 in the retail game)
    # front end and Crosshair Cranky: "ld b,a / add a,a / add a,b / ld hl,X / ... / jp hl"
    (0xFE, 0x42BA, 5, 3),
    (0xFE, 0x46FF, 6, 3), (0xFE, 0x4979, 6, 3), (0xFE, 0x49F9, 6, 3),
    (0xFE, 0x51E2, 17, 3), (0xFE, 0x59C2, 6, 3),
    # "add a,a / ld hl,X / ... / jp hl" into tables of "jr" instructions
    (0xFE, 0x4A40, 8, 2), (0xFE, 0x4A7B, 8, 2), (0xFE, 0x4AB6, 8, 2), (0xFE, 0x4E57, 6, 2), (0xFE, 0x58AB, 8, 2),
    (0xF1, 0x4A94, 2, 3), (0xF1, 0x4A9D, 10, 3),  # ring actions $80-$81 and $83-$8c ($82 is a ret)
    (0xF1, 0x530D, 9, 3), (0xF1, 0x6E62, 5, 3), (0xF1, 0x7570, 8, 2), (0xF1, 0x75AA, 8, 2),
    (0xF2, 0x66E2, 4, 3),
]

# (bank, start, count) of tables of 16-bit code pointers
PTR_TABLES = [
    (0, 0x3F00, 87),  # music sequence command handlers (UpdateMusicChannel indexes from $3F0A)
]

# Bank-0 routines that call a = bank, hl = address in another bank
FARCALL_HL_A = [0x3FC0]

# Human-chosen names for code labels: (bank, address) -> name
NAMES = {
    # game states found by their place in the demo's jump table at $0301 and their code
    (0, 0x264E): "State_LoadLevel",      # $01
    (0, 0x261F): "State_EnterLevel",     # $04
    (0, 0x25A6): "State_TitleInit",      # $07
    (0, 0x1B45): "State_WorldMapInit",   # $0d
    (0, 0x2E64): "State_BeginFade",      # $1c
    (0, 0x2C9A): "State_LoadScreen",     # $1f: flow record (palettes, map, tiles) loaded in one step; the
                                         # retail game splits this over five states ($1f, $55, $58, $5b, $5e)
    (0, 0x3D23): "State_FrontEndMainMenu",        # $25: FE_Enter with d = 0
    (0, 0x3CF3): "State_FrontEndLanguageSelect",  # $2b: d = 1
    (0, 0x27E7): "State_Level",          # $3a
    (0, 0x0698): "State_Shop",           # $2e ($34 in the retail game)
    (0x44, 0x5F66): "Screen_Init_1",     # same picture as the retail game's (Nintendo presents)
    (0x44, 0x5F6C): "Screen_Init_2",
    (0, 0x2CAB): "PreloadObjPalettes",   # hl = preload list (bank $80)
    (0x00, 0x0000): "OldFarCall",       # rst $00 far call with inline args (appears unused)
    (0x00, 0x001A): "CallHL",           # "call CallHL" = call [hl]
    (0x00, 0x001B): "OAMDMARoutine",    # copied to HRAM at $ffc8
    (0x00, 0x0023): "CopyBytes",        # copy bc bytes from de to hl
    (0x00, 0x002C): "FillMemory",       # fill bc bytes at hl with a
    (0x00, 0x0038): "Rst38",
    (0x00, 0x0040): "VBlankInterrupt",  # jumps to a RAM trampoline at $c32d
    (0x00, 0x0048): "LCDInterrupt",     # jumps to a RAM trampoline at $c330
    (0x00, 0x0050): "TimerInterrupt",
    (0x00, 0x0058): "SerialInterrupt",
    (0x00, 0x0060): "JoypadInterrupt",
    (0x00, 0x0063): "ReadJoypad",
    (0x00, 0x0100): "Start",
    (0x00, 0x0150): "Init",
    (0x00, 0x0262): "NotGBC",           # shows the "GBC only" screen on DMG
    (0x00, 0x3FC0): "FarCall_A_HL",     # call a:hl, used by the banks $f0+ program
    (0x00, 0x0DC9): "ApplyMapPatch",    # write a MapPatch (bank $04, at hl) into the level map
    (0xF1, 0x5116): "LoadLanguageWordTiles",  # LanguageWordTiles by [$c805]       # a = tile for character a (CharTileTable)
    (0x00, 0x176A): "InitObjectSlots",  # puts slots 1-31 on the free list
    (0x00, 0x191C): "InitObject",       # ApplyObjInit, then sets flags from field $2a
    (0x00, 0x1978): "ApplyObjInit",     # apply the initialiser list at hl to object bc
    (0x00, 0x19AD): "AllocObject",      # bc = free $40-byte slot offset; carry if full
    (0x00, 0x3992): "RunObjects",       # call OBJ_HANDLER (in OBJ_BANK) of each object
    (0x00, 0x39A7): "NextObject",       # handlers jump here when done; runs the next slot
    (0x00, 0x3133): "PlaySong",         # a = song id
    (0x00, 0x31A9): "UpdateSound",
    (0x00, 0x31F3): "UpdateMusic",      # steps the four channels at $d000-$d3ff
    (0x00, 0x325C): "UpdateMusicChannel",
    (0x00, 0x2D91): "LoadBGPalettesHL",
    (0x00, 0x2DA0): "UploadBGPalettes",
    (0x00, 0x2DC5): "LoadOBJPalettesHL",
    (0x00, 0x2DD3): "UploadOBJPalettes",
    (0x00, 0x2DF8): "FadePalettesToBlack",  # a = brightness; wBG/OBJPalettes -> ...Out
    (0x00, 0x2E2A): "FadePalettesToWhite",  # same, towards white
    # Front end (banks $F0-$FF)
    (0xF0, 0x6991): "FE_DrawText",           # b = text table, c = entry (table at $F0:6F21), de = position
    (0xF0, 0x6B37): "FE_GetTextPointer",     # [$c805] = language; -> [$c800] = bank, hl = text
    (0xF1, 0x48B3): "FE_LoadRing",           # ring [$c96e] from the table at $F1:67BF
    (0xF1, 0x4DA6): "FE_DrawRingLabel",      # label id [$c967 + cursor], (sheet, row) from text table 0
    # Crosshair Cranky (bank $FE)
    (0xFE, 0x4067): "CrankyModeToGame",      # [wCranky_Game] = {3,4,1,2,0,5}[[wCranky_Game]]; retail keeps this order in a routine nothing calls ($FE:40AE)
}

# Generated source files that have been edited by hand and must not be
# regenerated by tools/emit.py (paths relative to the repo root).
KEEP = set()

# Banks where unreached gaps may be traced speculatively (see tracer.Speculator).
SPECULATE_BANKS = [0, 4, 5, 7, 8, 9, 10, 15] + list(range(0x50, 0x57)) + list(range(0xF0, 0xFF))

# Bank-0 routines that apply an object initialiser list at hl to the object
# in bc (see ApplyObjInit).
OBJ_INIT_FUNCS = [0x1978, 0x191C]

# Runs of consecutive object initialiser lists: (bank, start, end).
# Bank $0e holds the lists that level data refers to (spawned by Func_00_17xx
# via InitObject with bank $0e mapped).
OBJ_LIST_RUNS = [
    (0x0E, 0x4000, 0x78B4),
]

# Tables of pointers to object initialiser lists: (bank, start, count)
OBJ_LIST_TABLES = [
    (0x0A, 0x4493, 4),
    (0x08, 0x526A, 12),  # picked by InitKongLetter and InitObject (13 in the retail game)
    (0x0A, 0x4A17, 10),  # spawned objects, indexed by a counter (DumbDrum_SpawnEnemies)
]

# Single object initialiser lists the tracer misses (applied after a branch)
OBJ_LISTS = [(0x09, 0x48F3), (0x09, 0x4868), (0x09, 0x47AB), (0x09, 0x47C4), (0x0F, 0x41DC), (0x0F, 0x4315)]

# Object slot layout. Objects are $40-byte slots at wObjects ($c800) + bc;
# slot 0 is the player (wPlayer). offset -> (name, size, description).
# Offsets not listed here are written as OBJ_VAR_xx: per-object-type
# variables whose meaning depends on the handler.
OBJ_FIELD_TABLE = {
    0x00: ("OBJ_FLAGS", 1, "bit 2: counted in a spawn group (see OBJ_SPAWN_GROUP); bit 5: flicker"),
    0x01: ("OBJ_BANK", 1, "ROM bank of OBJ_HANDLER"),
    0x02: ("OBJ_HANDLER", 2, "code run every frame by RunObjects"),
    0x04: ("OBJ_TOUCH_HANDLER", 2, "routine in bank 9 jumped to when the player touches the object"),
    0x06: ("OBJ_GROUND_Y", 2, "height of the terrain under the object (GetTerrainUnderObject)"),
    0x08: ("OBJ_TERRAIN_A", 1, "attribute of the tile under the object (GetTerrainUnderObject)"),
    0x09: ("OBJ_TERRAIN_B", 1, "second attribute of that tile (GetTerrainUnderObject)"),
    0x0A: ("OBJ_CONTACT", 1, "what CollideWithTerrain found: bit 0 on the ground, bit 1 blocked by a wall or ceiling, bit 2 the ground is a platform object; bit 3 (player): bounced off a tire"),
    0x0B: ("OBJ_GROUND_DIST", 2, "Y position minus OBJ_GROUND_Y, set by CollideWithTerrain; negative in the air"),
    0x0D: ("OBJ_TARGET_XVEL", 2, "X velocity that OBJ_XVEL accelerates towards"),
    0x0F: ("OBJ_XACCEL", 2, "per-frame step from OBJ_XVEL towards OBJ_TARGET_XVEL"),
    0x11: ("OBJ_XVEL", 2, "X velocity, 1/256 pixel per frame"),
    0x13: ("OBJ_XSUB", 1, "X position, fraction"),
    0x14: ("OBJ_X", 2, "X position in pixels"),
    0x16: ("OBJ_TARGET_YVEL", 2, "Y velocity that OBJ_YVEL accelerates towards (max fall speed)"),
    0x18: ("OBJ_YACCEL", 2, "per-frame step from OBJ_YVEL towards OBJ_TARGET_YVEL (gravity)"),
    0x1A: ("OBJ_YVEL", 2, "Y velocity, 1/256 pixel per frame"),
    0x1C: ("OBJ_YSUB", 1, "Y position, fraction"),
    0x1D: ("OBJ_Y", 2, "Y position in pixels"),
    0x1F: ("OBJ_OAM_ATTR", 1, "OAM attributes for every sprite of the object (palette, flip)"),
    0x20: ("OBJ_FRAME", 2, "current sprite frame pointer, set by the animation"),
    0x22: ("OBJ_ANIM", 2, "animation script pointer (bank $04), run by AnimateObject"),
    0x24: ("OBJ_ANIM_SPEED", 1, "frames per animation step"),
    0x25: ("OBJ_ANIM_TIMER", 1, "frames left in the current animation step"),
    0x26: ("OBJ_ANIM_FLAGS", 1, "bit 7: set by the handler when it starts an animation, cleared by the script's anim_clear_flag when it gets there; bits 0-6 belong to the object type (the player's animation state)"),
    0x27: ("OBJ_SPAWN_INDEX", 1, "index into the level object tables at $a8xx-$afxx; 0 = none"),
    0x28: ("OBJ_HITBOX", 1, "hitbox number, an index into Hitboxes; animation scripts set it with anim_hitbox"),
    0x29: ("OBJ_COLLISION", 1, "contact classes: CheckPlayerContact only considers objects that share a bit with its mask (hContactMask; the player checks $5e, the hand slap $84); 0 = never touched"),
    0x2A: ("OBJ_PALETTE", 1, "object palette slot, allocated by InitObject"),
    0x2B: ("OBJ_LAYER", 1, "sprite layer used when drawing (DrawObject)"),
    0x2C: ("OBJ_KIND", 1, "kind of object, for others that touch it: 1-$0a enemies (picks their turning and defeated animations), $0c barrel, $0d DK barrel being opened, $0e explosion; 0 none"),
    0x2D: ("OBJ_SPAWN_GROUP", 1, "group the object counts in (OBJ_FLAGS bit 2): DeleteObject decrements its counter at $af00 + group"),
    0x38: ("OBJ_ANIM_WORD", 2, "word the animation command anim_var38 sets; what it holds depends on the handler (a direction, an offset pair...)"),
}

# Bytes of the object slot whose meaning depends on the object type: the
# engine never reads them, and each handler uses them for its own purposes.
# tools/objfields.py names them type by type.
TYPE_SPECIFIC_FIELDS = [0x2E, 0x2F, 0x30, 0x31, 0x32, 0x33, 0x34, 0x35, 0x36, 0x37,
                        0x3A, 0x3B, 0x3C, 0x3D, 0x3E, 0x3F]

# Banks of the separate program that has its own memory map (stack at
# $cff6, different HRAM and WRAM use), so main-game RAM names don't apply.
SECOND_PROGRAM_BANKS = set(range(0xF0, 0xFF)) | set(range(0x50, 0x70))

# Main-game RAM variables are in tools/ramnames.py.

# Bank-0 code that only the front-end program runs (its far call), which
# uses the front end's HRAM: (start, end) addresses
FE_HOME_CODE = [(0x3FC0, 0x3FE2)]

# Animation scripts (see AnimateObject): runs of consecutive entries
# (bank, start, end).
ANIM_RUNS = [
    (0x04, 0x4001, 0x56AB),  # $4001-$5747 in the retail game
]

# Frame header tables (see DrawSpriteFrame): (bank, start, count)
FRAME_TABLES = [
    (0x20, 0x4000, 1394),  # 1415 in the retail game
]

# Palettes (bank $80). Object palette p (OBJ_PALETTE) is 4 colors at
# $4000 + 8p; InitObject copies colors 1-3 into a free hardware slot.
# BG palette sets are 8 palettes each, picked by the level descriptor.
# Preload lists (count, then palette IDs) fill the OBJ slots in order
# (PreloadObjPalettes).
PALETTES = {
    "bank": 0x80,
    "obj_palettes": (0x5C57, 64),       # copied to $b800 at start-up (PreloadObjPalettes)
    "preload_lists": (0x5C00, 0x5C57),
    "bg_palette_sets": (0x4000, 112),   # 55 sets at $4257 in the retail game
}
PRELOAD_FUNCS = [0x2CAB]

# Levels (bank $04): LevelTable has two entrance-record pointers per level
# number ([$c30c]); records point to 12-byte level descriptors.
LEVELS = {
    "table": (0x04, 0x56B9, 42),
    "entrances": (0x5761, 0x5EB1),    # 234 records (237 in the retail game)
    "descriptors": (0x5EB1, 0x648D),  # 125 descriptors (128 in the retail game)
}

# Banks searched for tables of frame header pointers (tracer.scan_frame_tables)
FRAME_TABLE_SCAN_BANKS = list(range(0x00, 0x10))

# Records that mix frame pointers with other words:
# (bank, start, count, words per record, columns that are frames)
FRAME_STRUCTS = [
    (0x0A, 0x5D22, 32, 4, (0, 2, 3)),  # rotating object: frame by angle; column 1 is a curve
]

# Flow script (bank $0d, RunFlowScript): entry points set by code
# (ld de, X / call SetFlowPointer) and the ending messages by language at $3976.
FLOW_ENTRIES = [0x5F58, 0x5F89, 0x5F8B, 0x5F8F, 0x5F92, 0x5F9B, 0x5FA9]

# Constants that point into another bank, loaded where the tracer can't tell:
# (bank, address of the instruction, bank of the target)
FAR_CONSTANTS = [
    (0x09, 0x4A62, 0x04),   # Player_EnterLevel_Begin: ld de, Anim_PlayerRambi_1
    (0x09, 0x4A69, 0x04),   # Player_EnterLevel_Begin: ld de, Anim_PlayerExpresso_Start
    (0x09, 0x4A70, 0x04),   # Player_EnterLevel_Begin: ld de, Anim_PlayerEnguarde_1
    (0x09, 0x4A75, 0x04),   # Player_EnterLevel_Begin: ld de, Anim_PlayerWinky_1
    (0x09, 0x5D9B, 0x04),   # HurtPlayer: ld de, Anim_DK_Fall
    (0x09, 0x5DA0, 0x04),   # HurtPlayer: ld de, Anim_Diddy_Fall
    (0x09, 0x5E19, 0x04),   # HurtPlayer: ld de, Anim_DK_Hurt
    (0x09, 0x5E1E, 0x04),   # HurtPlayer: ld de, Anim_Diddy_Hurt
    (0x09, 0x6141, 0x04),   # Player_SwapKongs: ld de, Anim_DK_Fall
    (0x09, 0x6146, 0x04),   # Player_SwapKongs: ld de, Anim_Diddy_Fall
    (0x09, 0x61BF, 0x04),   # Player_SwapKongs: ld de, Anim_DK_Fall
    (0x09, 0x61C4, 0x04),   # Player_SwapKongs: ld de, Anim_Diddy_Fall
    (0x09, 0x73E3, 0x04),   # BarrelCannon_Fire: ld de, Anim_PlayerRambi_1
    (0x09, 0x73EA, 0x04),   # BarrelCannon_Fire: ld de, Anim_PlayerExpresso_Start
    (0x09, 0x73F1, 0x04),   # BarrelCannon_Fire: ld de, Anim_PlayerEnguarde_1
    (0x09, 0x73F6, 0x04),   # BarrelCannon_Fire: ld de, Anim_PlayerWinky_1
]

# Routines that start the flow script at de (bank $0d)
FLOW_FUNCS = [0x3903]

# World map records: (bank, pointer table, count). The table is indexed by
# [$c30a], which comes from the per-location table at $05:491e.
WORLD_MAPS = (0x05, 0x47E1, 7)  # 8 maps at $4AA9 in the retail game
# bank of the world maps' tile maps and palettes ($0f in the retail game)
WORLD_MAP_DATA_BANK = 0x05

# Far jump used by the extra programs: push the return address ($3fd5) and
# the target address a byte at a time ("ld a, n / push af / inc sp"), put
# the bank in a and jump here; it switches banks and returns into the target.
FARJUMP_STACK = [0x3FDC]

# Far jump of the program in banks $50+: its runtime (copied from $51:42c2
# to $cb00) jumps through $cb9a with the bank in a and the target pushed
# last (return address, bank and the cleanup routine $cba8 pushed before).
# $cb99 and $cba7 in the retail game.
FARJUMP_HL_STACK = [0xCB9A]

# Funky's Fishing (bank $51), loaded by Fishing_LoadTiles (tiles, HDMA) and
# Fishing_LoadScreen (palettes, screens, box). Tile pieces: (start, tiles,
# VRAM bank, destination).
FISHING = {
    "bank": 0x51,
    "tiles": [(0x4430, 0x7C, 0, 0x8000), (0x4BF0, 0x80, 0, 0x9000), (0x53F0, 0x80, 0, 0x8800),
              (0x5BF0, 0x03, 1, 0x9000), (0x5C20, 0x1C, 1, 0x8E40)],
    "screens": [0x5DE0],           # one player only (the retail game adds a link-play screen)
    "box": 0x60B0,                 # 12x4: 48 attributes, then 48 tiles, drawn at $98b4
    "bg_palettes": 0x6110,
    "obj_palettes": 0x6150,
}

# Title screen pictures (bank $07, Title_Init). [$b0c1] & 3 picks one of
# four slots; slot 3 repeats slot 2, so there are three pictures. Tables:
# map pointers, palette pointers (256 bytes = 32 palettes), tilesets (bank,
# address) and palette-swap lists ((scroll line, source palette*8, $80 |
# slot*8), ending with $ff; Title_UpdatePalettes applies them as the title scrolls).
TITLES = {"bank": 0x07, "maps": 0x4114, "palettes": 0x411C, "tilesets": 0x4124, "lists": 0x4130, "count": 4}

# The front end's picture table (bank $f0): 149 records of (map, palettes,
# tiles), each a (bank, address) pair, indexed by number. Maps of the
# first records are 720 bytes (360 attributes, then 360 tile numbers);
# the rest are 360 tile numbers with attribute 0. Tiles are laid out in
# VRAM like a level tileset (see backgrounds.Tileset); tile data runs on
# across bank boundaries.
PICTURES = {"bank": 0xF0, "table": 0x54CA, "count": 149, "full_maps": 6, "heights": 0x53A0, "widths": 0x5435}

# Sound driver tables (bank 0) and data (see tools/banks.py)
SOUND = {
    "songs": 35,
    "song_banks": 0x3110,    # db bank per song (PlaySong)
    "tempos": 0x37C5,        # db per song -> wMusicTempo
    "song_table": 0x37E8,    # 4 channel stream pointers per song
    "note_periods": (0x3643, 63),   # dw frequency register values
    "table_3685": (0x36C1, 17),     # dw, purpose unknown (follows the periods)
    "wave_patterns": (0x3734, 9),   # 16-byte wave RAM patterns (LoadWavePattern)
    "sfx_table": (0x02, 0x70E4),    # dw per effect, indexed by id & $fe (StartSFX)
}

CAMERA_BANK = 0x06   # camera regions, pointed to by map headers ($c45c)

# Funky's Fishing digitized samples, played through NR50 by its timer interrupt
SAMPLES = None  # the digitized samples (banks $53-$56 in the retail game) are not in the demo

# Full screens loaded by code rather than the flow script (LoadScreen with
# the bank in b): the world map's shops, picked by location type [$c30c]
EXTRA_SCREENS = [
    ((0x43, 0x6A20), "Candy's Challenge"),   # Shop_CandysChallenge
    ((0x43, 0x6A26), "Cranky's Cabin"),      # Shop_CrankysCabin
    ((0x42, 0x7760), "Funky's Flights"),     # Shop_FunkysFlights
]

# Tile data found by what loads it, outside the level/screen/picture tables:
# (bank, address, tile count, what it is)
EXTRA_TILES = [
    (0x40, 0x4000, 128, "dialogue font for the shops and maps (Shop_CandysChallenge etc., VRAM bank 1)"),
    (0x40, 0x4800, 9, "world map arrows and icons"),
    (0x40, 0x4A28, 256, "the DMG 'needs a Game Boy Color' screen (NotGBC copies $1000 bytes)"),
    (0x41, 0x4000, 312, "world map sprites (8x16 objects)"),
    (0x0D, 0x4010, 16, "Rare logo: rounded corner sprites"),
    (0x0D, 0x5980, 88, "Rare logo tiles (RareLogo_LoadAttributes copies $580 bytes)"),
    (0xFF, 0x6A90, 250, "front-end fonts"),
    # Crosshair Cranky animated background tiles (frames listed by $fe:79cf)
    (0xF5, 0x4000, 48, "Crosshair Cranky: Buddies Beware tile animation frames"),
    (0xF5, 0x4500, 320, "Crosshair Cranky: Kremlings and Kongs tile animation frames"),
    (0xF5, 0x5900, 320, "Crosshair Cranky: Kremling Krackdown tile animation frames"),
    (0xF5, 0x6D00, 44, "Crosshair Cranky: Galleon Gunner tile animation frames"),
    (0xF5, 0x4300, 32, "Crosshair Cranky: tiles copied by Cranky_DrawAmmo"),
    (0x07, 0x6000, 12, "title screen sprite tiles (copied to VRAM $81c0)"),
    (0x08, 0x7800, 128, "animal buddy icons (Rambi, Expresso, Enguarde, Winky), 8x16 sprites"),
    (0xF2, 0x53A0, 256, "front-end tiles after the letter piece records; no user found yet"),
    (0xF1, 0x6C30, 10, "digits 1-5 (8x16) of the save slots and the TITLE option, copied to VRAM $8e60 (LoadLanguageWordTiles)"),
    (0xF1, 0x6730, 80, "ON and OFF in five languages, 16 tiles each (8x16; LoadLanguageWordTiles)"),
    # the strip runs on from BGTiles_1b_4000 ($5fd0); WorldMap_LoadSignTiles copies a
    # 20-tile window of it to VRAM $8200, picked by [$c607] (WorldMapTileSources)
    (0x1B, 0x6000, 79, "world map animated tiles (rest of the $5fd0 strip)"),
    (0x31, 0x5CA0, 62, "sparkle sprite tiles (8x16) after the last frame tiles; no frame points here"),
    # the KREDITS captions' frame headers only cover the first 10 tiles of each word
    (0x37, 0x5AC0, 2, "rest of the KREDITS caption \"Kredits\" (8x16 sprites)"),
    (0x37, 0x5B80, 6, "rest of the KREDITS caption \"Karacters\" (8x16 sprites)"),
    (0x37, 0x5C80, 2, "rest of the KREDITS caption \"Koding\" (8x16 sprites)"),
    (0x37, 0x5D40, 4, "rest of the KREDITS caption \"Kolouring\" (8x16 sprites)"),
    (0x37, 0x5E20, 10, "rest of the KREDITS caption \"Kommander\" (8x16 sprites)"),
    (0x37, 0x5F60, 6, "rest of the KREDITS caption \"Koncept\" (8x16 sprites)"),
    (0x37, 0x6060, 2, "rest of the KREDITS caption \"Klap Trap\" (8x16 sprites)"),
    (0x37, 0x6120, 2, "rest of the KREDITS caption \"Klump\" (8x16 sprites)"),
    (0x37, 0x61E0, 8, "rest of the KREDITS caption \"King K.Rool\" (8x16 sprites)"),
    (0x37, 0x6440, 8, "rest of the KREDITS caption \"The End?\" (8x16 sprites)"),
    (0xF7, 0x7F60, 4, "cursor corner and arrow (FE_LoadStickerFrameTile, FE_LoadMenuFrameTiles)"),
]

# Front-end text in bank $ff that the text tables don't reach: per language
# the Winner/Loser lines, menu words read by address and length ("PAUSED",
# "CONTINUE", ...), $87-separated label lists and the closing message.
FE_TEXT_RUNS = []  # not located in the demo yet

# Framed thumbnails in bank $f3, listed by an 18-record table in bank $f1
# (slot, x, y, bank, tiles little-endian, width, height in tiles); read while
# browsing stickers
# Letter pieces for FE_DrawBigLetter: (bank, table, count); 8 bytes each
# (picture, x, y, width, height, ...). $F2:5574 in the retail game.
LETTER_PIECES = (0xF2, 0x51A9, 61)

THUMBNAILS = {"table": (0xF1, 0x6632), "count": 18}  # $F1:693A in the retail game. The demo has a
# "call $6692" at $F1:4130 that lands in the 13th record (a leftover, it seems)


# Code the game copies to RAM and runs there (tools/ramcode.py): ROM bank and
# address, length, RAM address, the banks of the program that uses it (whose
# traced jumps and calls give entry points) and extra entry points (interrupt
# handlers installed by storing their address, and the like).
FE_BANKS = tuple(range(0xF0, 0x100))
FISHING_BANKS = tuple(range(0x50, 0x57))
# Routines the front-end program (banks $F0-$FE) copies from bank $F0 into
# RAM at start-up and then calls there: RAM address -> name. The ROM copies
# are named ..._Code in tools/names.py.
FE_RAM_NAMES = {
    0xC886: "FE_FarCopy",
    0xC8A3: "FE_FarReadWord",    # bc = word at hl in bank [$c800], hl += 2
    0xC8B9: "FE_FarReadByte",    # c = byte at hl in bank [$c800], hl += 1
    0xC8CD: "FE_HDMA",           # by FE_InstallRAMRoutines: bank a, hl -> bc, d blocks
    0xC8E7: "FE_FarCopySprites", # by FE_InstallSpriteCopy
    0xC930: "FE_UpdateSound",    # by FE_InstallSoundRoutines
    0xC94B: "FE_PlaySong",
    0xCCF7: "FE_VBlankMenuColours",  # 3 colours after FE_VBlank_MenuBody's code
    0xFF87: "FE_OAMDMA",         # (HRAM)
}

# Funky's Fishing's runtime (FishingRuntime, $51:42C2 copied to $CB00; $51:42F4
# in the retail game): entry points it calls in RAM, used in banks $50-$52.
# Retail's has four more routines, for sounds: Fishing_PlaySample, _PlaySong,
# _VBlank and _STATSample.
FISHING_RAM_NAMES = {
    0xCB00: "Fishing_SerialHandler",     # link play: exchanges 16-byte packets ($44/$66/$bb)
    0xCB9A: "Fishing_FarJump",           # bank a; ret jumps to the target pushed last
    0xCBA8: "Fishing_FarReturn",         # pushed before a far jump: restores the caller's bank
    0xCBB3: "Fishing_FarReturnKeepFlags",  # no user found
    0xCBCC: "Fishing_CopyBytes",         # bc bytes de -> hl
    0xCBD5: "Fishing_CopyBytesShort",    # b bytes
    0xCBDC: "Fishing_FillBytes",         # de bytes of b; no user found
    0xCBE4: "Fishing_FillBytesShort",    # d bytes of b
    0xCBEA: "Fishing_LinkStoreReceived",
    0xCC00: "Fishing_LinkSendNext",
    0xCC22: "Fishing_Quit",              # resets the stack, on to Fishing_QuitGame ($50:415F); retail restarts the one-player game here
    0xCC33: "Fishing_ReadSine",          # bc = entry bc of FishingSineTable ($50:60B1); Fishing_ReadWordTable51 in the retail game
    0xCC4F: "Fishing_STATScroll",        # scroll split: the water below line $2b, back to 0 at $3f
}

RAM_CODE = [
    # Fishing_InstallRuntime copies $16d bytes; the byte after them is padding
    (0x51, 0x42C2, 0x16D, 0xCB00, FISHING_BANKS, (0xCBB3, 0xCBDC, 0xCC4F), "=FishingRuntime"),
    (0xF1, 0x5434, 65, 0xCCBC, FE_BANKS, (), None),
    (0xF1, 0x5475, 8, 0xCCFD, FE_BANKS, (), None),
    (0xF1, 0x547D, 64, 0xCD05, FE_BANKS, (), None),
    (0xF1, 0x54BD, 147, 0xCD45, FE_BANKS, (), None),
    (0xF1, 0x5550, 5, 0xCDD8, FE_BANKS, (), None),
    (0xF1, 0x5555, 16, 0xCDDD, FE_BANKS, (), None),
    (0xF1, 0x5565, 63, 0xCDED, FE_BANKS, (), None),
    (0xF1, 0x55A4, 7, 0xCE7E, FE_BANKS, (), None),
    (0xF1, 0x55AB, 82, 0xCE2C, FE_BANKS, (), None),
]


# Banks that are byte-for-byte the same as in the retail game (USA/Europe).
# The data decoders in tools/run_trace.py that still use retail addresses
# (Tracer.lclaim) only claim data in these banks; elsewhere the data is
# left as plain bytes until its decoder has been ported to the demo.
RETAIL_IDENTICAL_BANKS = {
    0x01, 0x02, 0x03, 0x15, 0x16, 0x17, 0x19, 0x1A, 0x1B, 0x1C, 0x1D, 0x1E, 0x1F, 0x21, 0x22, 0x24,
    0x25, 0x26, 0x27, 0x28, 0x29, 0x2A, 0x2B, 0x2C, 0x2D, 0x2E, 0x2F, 0x30, 0x31, 0x32, 0x33, 0x34,
    0x36, 0x38, 0x3B, 0x3C, 0x3D, 0x3E, 0x3F, 0x45, 0x57, 0x5C, 0x5D, 0x5E, 0x5F, 0x60, 0x76, 0x77,
    0x78, 0x79, 0x7A, 0x7B, 0x7C, 0x7D, 0x7E, 0x7F, 0x81, 0x82, 0x83, 0x84, 0x85, 0x86, 0x87, 0x88,
    0x89, 0x8B, 0x8C, 0x8D, 0x8E, 0x8F, 0x90, 0x91, 0x93, 0x94, 0x95, 0x96, 0x97, 0x98, 0x99, 0x9A,
    0x9F, 0xA0, 0xA2, 0xA3, 0xA4, 0xA5, 0xA6, 0xA7, 0xA8, 0xA9, 0xAB, 0xAC, 0xAD, 0xAE, 0xAF, 0xB0,
    0xB1, 0xB3, 0xB4, 0xB5, 0xB6, 0xB7, 0xB8, 0xBA, 0xBB, 0xBC, 0xBD, 0xBE, 0xBF, 0xC0, 0xC1, 0xC2,
    0xC3, 0xC4, 0xC5, 0xC6, 0xC7, 0xC8, 0xC9, 0xCA, 0xCB, 0xCC, 0xCD, 0xCE, 0xCF, 0xD0, 0xD1, 0xD2,
    0xD3, 0xD4, 0xD5, 0xD6, 0xD7, 0xD8, 0xD9, 0xDA, 0xDB, 0xDC, 0xDD, 0xDE, 0xDF, 0xE9, 0xED, 0xEE,
    0xEF, 0xF3, 0xF6, 0xF9, 0xFA, 0xFB, 0xFC, 0xFD,
}
