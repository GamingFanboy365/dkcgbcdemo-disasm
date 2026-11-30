# Donkey Kong Country (Game Boy Color) display demo disassembly

This is a disassembly of the in-store **display demo** of Donkey Kong Country for the Game Boy Color. RGBDS assembles it back into a byte-for-byte copy of the demo ROM. It is a port of the [retail disassembly](https://github.com/GamingFanboy365/dkcgbc-disasm): the same generator and tools, with their knowledge (routine, data and RAM names, entry points, table locations) carried over to the demo's addresses. The project's own work is in the public domain under CC0; the game itself is not.

| Field | Value |
|---|---|
| Title / game code | `DKC DISPLAY` / `CGB-BDYE` (retail: `DK COUNTRY` / `CGB-BDDE`) |
| Cartridge | MBC5 + SRAM + battery, 4 MiB ROM (256 banks), 8 KiB SRAM |
| CGB flag | `$C0` (Game Boy Color only) |
| SHA-1 | `38fedd71736d258e31d3062864d28449e7c3f1c5` |

How the demo differs from the retail game is written up in **[docs/differences.md](docs/differences.md)**. Some highlights:

- leaving a boss level restarts the game, so it goes back to the Rare logo after Very Gnawty's Lair
- the ending, the DK's Banana Hoard screen, the Hi-Score screen, Funky's Fishing's digitized sounds, Squawks's tiles and Diddy's cap throw are missing
- the game states are numbered differently (26 instead of 33), and so are the flow script's bytes
- there are seven world maps instead of eight, and three fewer level descriptors
- several WRAM and HRAM variables moved

## Status

| Part | Done | Notes |
|---|---|---|
| Byte-for-byte rebuild | **100%** | `make` checks the SHA-1, and `make check` reassembles everything with the Python assembler (0 differing bytes) |
| Code traced and disassembled | **100%** of what the tracer reaches | 91,429 bytes of code in 11,786 labelled places; everything else is data |
| Routine names | **86%** | 1,373 of 1,597 global code labels have real names, the other 224 are `Func_xx_xxxx` |
| Data label names | **88%** | 8,995 of 10,189; the rest are named by kind and address (`ObjInit_0a_4493`, `Frame_20_4b0a`, …) |
| Main-game RAM names (WRAM, SRAM, HRAM) | **87%** | 150 of the retail project's 173 variables placed; 98% of RAM operands in the code are written by name |
| Front-end and Crosshair Cranky RAM names | **86%** | 157 of 182 |
| Funky's Fishing RAM names | **48%** | 45 of 94; its RAM routines are not mapped yet |
| Retail hand-chosen names carried over | **70%** | 1,316 of 1,888; the others don't match any demo code closely enough to trust (see below) |
| Data decoders with retail addresses | **16%** | 243 of 1,487 claims apply. The rest are left as plain bytes until their tables are found in the demo (`Tracer.lclaim`) |
| Data decoders ported by hand | **~60%** | levels, animations, frames, palettes, flow script, world maps, title screen, sound tables, text, front-end text and sprite animations, thumbnails; still to do: object scripts (bank `$0A`), Crosshair Cranky's tables, Funky's Fishing's tables, the bank `$08` bonus tables, the world map's movement data |
| Understanding the demo-only code | **~10%** | the boss reset is explained; most code that differs from retail still has to be read |

The percentages are counts of labels and claims, so they say how much of the disassembly is named or decoded, not how well it is understood. A "real name" here is one carried over from the retail project, so some descriptions in `tools/names.py` and `tools/ramnames.py` still give retail addresses.

## Building

You need [RGBDS](https://rgbds.gbdev.io) (tested with 1.0.4), GNU Make and Python 3. The repository contains no ROM data. Put your own dump of the demo in the repository root and name it `baserom.gbc`. The first build runs `make extract`, which writes the graphics, level data and other binary assets from `baserom.gbc` as editable files (PNGs in `gfx/`, level maps, blocks and terrain in `data/`). Then run:

```bash
make
```

The ROM is built as `dkc_demo.gbc` and checked against `rom.sha1`. Set `RGBDS=/path/to/rgbds/` if the tools are not on your `PATH`.

`make check` reassembles every file with `tools/check_asm.py`, so you can check your changes without RGBDS. `make generate` rewrites `src/` from `baserom.gbc` with `tools/emit.py`.

## Extracting the graphics

To get the demo's graphics as ordinary PNG files, put your own `baserom.gbc` in place and run:

```bash
make assets
```

This needs only Python 3 and takes about two minutes. It writes `assets/`:

| Folder | What is in it |
|---|---|
| `sprites/frames/` | every sprite frame (1,393), at the Game Boy's own resolution. Each is an indexed-colour PNG with its game palette inside it (index = Game Boy colour number, colour 0 transparent; large frames whose sprites use several palettes get them all, 4 colours each). `index.csv` gives each frame's header, size, where the object's origin is in the image, its palette and how that palette was found |
| `sprites/palettes/frames/` | each frame's palette on its own: `NAME.pal` (JASC-PAL, which most pixel editors load) and `NAME.png` (swatches) |
| `sprites/anims/` | every animation script as a strip of equal cells with the origin at the same place in each, plus `index.csv` with the frames in order and frames per step. Their palettes are in `sprites/palettes/anims/` |
| `tilesets/<kind>/<name>/` | one folder per background tileset (levels, world maps, title, screens, pictures, Funky's Fishing): `vram.png` (tiles 0–255 of both VRAM banks as the maps number them, 16 to a row, each in the palette it is drawn with), `vram_raw.png` (the same in four greys), `palettes.png`, and for levels `blocks.png` (the 32×32 blocks as the game holds them: 8 sets by attribute, 128 blocks each in block-number order; blocks no level uses are faded) |
| `backgrounds/` | whole level maps, world maps, title screens, full screens, front-end pictures and the Funky's Fishing screen |
| `palettes/obj_palettes.png` | the 64 object palettes |

The palettes come from what was seen in the running game, from the code, or from the retail game's palette for the same graphics. 93 frames that nothing is known to use are drawn in grey and marked `none` in `index.csv`.

The export has been checked against the game running in an emulator. `tools/emu/check_assets_pyboy.py` (which needs `pip install pyboy`) boots the demo, plays into Jungle Hijinxs and compares the screen with the exported graphics once a second. All 512 tiles in VRAM are the exported tileset's, 99.1% of background pixels match (the rest are the HUD's digits), and the sprites on screen are the exported frames in the same colours. The only misses are objects partly off the edge of the screen.

With a checkout of the retail disassembly and the retail ROM you can also see what changed:

```bash
make compare-retail RETAIL_REPO=../dkcgbc-disasm RETAIL_ROM=../dkcgbc-disasm/baserom.gbc
```

This writes `assets/compare/`: for each sprite frame, animation, level map, screen, world map, title screen or picture that does not look the same in the demo, one picture `retail | demo | changes` at native resolution, with the changed pixels in magenta. Pictures found only in one game go to `retail_only/` and `demo_only/`. Pairs that differ only in colour go to `palette_only/`. `compare/index.csv` lists them all.

## How the sources were made

The generator is the retail project's own: `tools/emit.py` traces the code from entry points, follows bank switches and far calls, decodes the data it knows about and writes one `src/bank_XX.asm` per bank with code. The retail README explains the engine (objects, animation scripts, the flow script, the sound driver, level data). Most of it applies to the demo too.

What changed is the knowledge the generator works from:

1. **An address map from retail to demo** (`tools/port/rommap.py`). 152 banks are byte-identical. The others are aligned twice: byte by byte for data, and instruction by instruction with 16-bit operands ignored for code, so code whose call and jump targets moved still lines up. Operands of aligned instructions then vote on where each call target and RAM variable went.
2. **Names carried over with checks** (`tools/port/port_names.py`, `port_ram.py`). A routine name is kept only when the routine's first instructions match (at least six, or the whole routine if it is shorter). A data label is kept only when at least half of its first bytes match. When two retail names land on the same demo address, the better match wins. The names that failed are dropped rather than guessed.
3. **Tables found by hand** (`tools/hints.py`, `tools/run_trace.py`, `tools/levelnames.py`, `tools/feanim.py` and the like). The comments give the retail value next to the demo one.
4. **Decoders not ported yet stay safe.** Claims in `run_trace.py` that still use retail addresses go through `Tracer.lclaim`, which applies them only in banks identical to retail (`hints.RETAIL_IDENTICAL_BANKS`). Elsewhere those bytes are emitted as plain data.

To redo the port, for instance after the retail project names more things, see [tools/port/README.md](tools/port/README.md).

## License

The disassembly's own files (tools, generated sources, documentation) are released under [CC0 1.0](LICENSE). Donkey Kong Country is © Nintendo and Rare; no part of the game is included here, and you need your own copy of the demo to build it.
