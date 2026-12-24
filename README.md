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
- only Kongo Jungle can be reached, Candy's shack is locked, and Print, Link-Up and Bonus do nothing
- a level's exit works only while Right is held
- the choices on the Options screen do nothing
- two test routines are still in the ROM, though nothing starts them: one lets the Kong fly anywhere, the other gives 66 lives and a save with every level cleared
- text for a race between a Red Team and a Yellow Team is on the cartridge, but nothing shows it
- so are the objects of a whole level that is not in the game, and pictures of a dropped game, Funky Bomber
- the ending, the DK's Banana Hoard screen, the Hi-Score screen, Funky's Fishing's digitized sounds, Squawks's tiles and Diddy's cap throw are missing
- the game states are numbered differently (26 instead of 33), and so are the flow script's bytes
- there are seven world maps instead of eight, and three fewer level descriptors
- several WRAM and HRAM variables moved

## Status

| Part | Done | Notes |
|---|---|---|
| Byte-for-byte rebuild | **100%** | `make` checks the SHA-1, and `make check` reassembles everything with the Python assembler (0 differing bytes) |
| Code traced and disassembled | **100%** of what the tracer reaches | 92,860 bytes of code in 13,106 labelled places |
| Routine names | **100%** | all 1,655 global code labels have real names; most are the retail project's, for the same routine or an earlier form of it |
| Data label names | **100%** | all 11,451; the names are the retail project's wherever retail has the same data |
| Main-game RAM names (WRAM, SRAM, HRAM) | **100%** | every address the code reads or writes directly has a name. 201 of the retail project's 219 names are used, and seven that only the demo has; the other 18 belong to things the demo lacks, such as the backup copies of the save |
| Front-end and Crosshair Cranky RAM names | **100%** | the same: 188 of retail's 219, and three of the demo's own. Most of the others are Crosshair Cranky's link play and shooting, which came later |
| Funky's Fishing RAM names | **100%** | the same: 70 of retail's 125, and ten that only the demo has. The demo has only the beginnings of the game |
| Object fields | **99%** | the bytes of an object that mean something else for each kind of object are named by kind, as in retail (`tools/objfields.py`); eight uses are left as `OBJ_VAR_xx`, which nothing explains in retail either |
| Local labels | **100%** | 2,535 of 2,667 say what the code there does; the other 132 are plain exits and jumps (`.done`, `.return`, `.jp_Name`) |
| Retail hand-chosen names carried over | **70%** | 1,316 of 1,888; the others don't match any demo code closely enough to trust (see below) |
| Data decoded | **100%** | no block of the ROM is left as plain bytes. Where no reader was found, the source says so; decoded does not always mean understood |
| Understanding the demo-only code | **~50%** (an estimate) | the boss reset, the locked parts, the level exit, the options and the leftover test code are explained, and the 224 routines that could not be matched automatically have been compared with retail's; routines matched by their first instructions may still differ further on |

The percentages are counts of labels and claims, so they say how much of the disassembly is named or decoded, not how well it is understood. A "real name" here is one carried over from the retail project, so some descriptions in `tools/names.py` and `tools/ramnames.py` still give retail addresses.

## Building

You need [RGBDS](https://rgbds.gbdev.io) (tested with 1.0.4), GNU Make and Python 3. The repository contains no ROM data. Put your own dump of the demo in the repository root and name it `baserom.gbc`. The first build runs `make extract`, which writes the graphics, level data and other binary assets from `baserom.gbc` as editable files (PNGs in `gfx/`, level maps, blocks and terrain in `data/`). Then run:

```bash
make
```

The ROM is built as `dkc_demo.gbc` and checked against `rom.sha1`. Set `RGBDS=/path/to/rgbds/` if the tools are not on your `PATH`.

`make check` reassembles every file with `tools/check_asm.py`, so you can check your changes without RGBDS. `make generate` rewrites `src/` from `baserom.gbc` with `tools/emit.py`.

`make bugfix` builds `dkc_demo_bugfix.gbc`, the same demo with six bugs it shares with the retail game fixed (`tools/bugfixes.py`). It is optional and leaves `dkc_demo.gbc` alone. The bugs are described in the retail repository's [`docs/bugs.md`](https://github.com/GamingFanboy365/dkcgbc-disasm/blob/main/docs/bugs.md). Two more there do not apply: the fishing timer, because the demo's fishing has no levels, and the dropped points, because its Crosshair Cranky does not count up points at the end.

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
| `sprites/variants/` | frames the game draws in more than one palette (Kritters, Klumps and the like come in several colours): the frame once more in each other palette seen in the running game, `NAME__palNN.png`, with palette files in `sprites/palettes/variants/` |
| `sprites/anims/` | every animation script as a strip of equal cells with the origin at the same place in each, plus `index.csv` with the frames in order and frames per step. Their palettes are in `sprites/palettes/anims/` |
| `tilesets/<kind>/<name>/` | one folder per background tileset (levels, world maps, title, screens, pictures, Funky's Fishing): `vram.png` (tiles 0–255 of both VRAM banks as the maps number them, 16 to a row, each in the palette it is drawn with), `vram_raw.png` (the same in four greys), `palettes.png`, and for levels `blocks.png` (the 32×32 blocks as the game holds them: 8 sets by attribute, 128 blocks each in block-number order; blocks no level uses are faded) |
| `backgrounds/` | whole level maps, world maps, title screens, full screens, front-end pictures and the Funky's Fishing screen |
| `palettes/obj_palettes.png` | the 64 object palettes |

The palettes come from what was seen in the running game, from the code, or from the retail game's palette for the same graphics. 93 frames that nothing is known to use are drawn in grey and marked `none` in `index.csv`.

### Checked against the running game

`tools/emu/check_assets_pyboy.py` (it needs `pip install pyboy`) checks the export against the demo running in the PyBoy emulator. It boots the game and goes through the menus to the world map. There it runs a copy of the ROM, made in memory and never saved, in which the first level's entry in `LevelTable` points at the level being checked. Then it walks right, jumping now and then, and once a second compares the screen with the export:

- **VRAM tiles:** the 512 BG tiles in VRAM against the level's exported tileset.
- **Background:** the screen against the exported level map at the camera position.
- **Sprites (export):** each object on screen against its current frame's exported PNG, in the exported colours.
- **Sprites (game palette):** the same, but with the palette the game actually used. The frame is lined up by its shape, and all 64 object palettes are tried, separately for each palette offset in large frames.

The two sprite columns differ where an object type comes in several colours with the same frames (Kritters, Klumps, Klap Traps): the export gives each frame one palette, and `sprites/variants/` has the others. Colours are compared as the hardware's 5-bit values. Positions may be up to 6 pixels off, because the RAM the script reads is a frame ahead of the screen. Samples taken while the screen fades (after a death, say) are skipped; the number skipped is in brackets.

```bash
python3 tools/emu/check_assets_pyboy.py --all --samples 40
```

Results with 40 samples per level:

| Level | Name | VRAM tiles | Samples | Background | Sprites (export) | Sprites (game palette) |
|---|---|---|---|---|---|---|
| `$01` | Ropey Rampage | 512/512 | 30 | 98.79% | 90.96% | 90.96% |
| `$02` | Orang-utan Gang | 512/512 | 31 | 98.79% | 69.14% | 98.13% |
| `$03` | Barrel Cannon Canyon | 512/512 | 28 | 99.24% | 93.79% | 93.79% |
| `$04` | Reptile Rumble | 512/512 | 35 | 99.04% | 96.39% | 96.39% |
| `$05` | Bouncy Bonanza | 512/512 | 31 | 98.89% | 95.83% | 95.83% |
| `$06` | Manic Mincers | 512/512 | 27 | 99.19% | 100.00% | 100.00% |
| `$07` | Elevator Antics | 512/512 | 30 | 98.97% | 98.92% | 98.92% |
| `$08` | Platform Perils | 512/512 | 28 | 99.41% | 97.50% | 97.56% |
| `$09` | Trick Track Trek | 512/512 | 32 | 99.38% | 94.29% | 94.29% |
| `$0A` | Tanked Up Trouble | 512/512 | 29 | 89.86% | 74.59% | 77.87% |
| `$0B` | Mine Cart Madness | 512/512 | 32 | 97.38% | 86.50% | 89.15% |
| `$0C` | Winky's Walkway | 512/512 | 31 | 99.10% | 94.71% | 94.71% |
| `$0D` | Misty Mine | 512/512 | 32 | 99.49% | 98.40% | 98.42% |
| `$0E` | Stop & Go Station | 512/512 | 33 | 99.37% | 98.85% | 98.85% |
| `$0F` | Loopy Lights | 512/512 | 31 | 98.65% | 94.48% | 98.63% |
| `$10` | Mine Cart Carnage | 512/512 | 33 | 96.02% | 96.10% | 96.10% |
| `$11` | Poison Pond | 512/512 | 31 | 99.25% | 99.66% | 99.66% |
| `$12` | Croctopus Chase | 512/512 | 40 | 98.99% | 100.00% | 100.00% |
| `$13` | Coral Capers | 512/512 | 35 | 99.23% | 97.51% | 97.51% |
| `$14` | Clam City | 512/512 | 34 | 99.24% | 96.14% | 96.14% |
| `$15` | Millstone Mayhem | 512/512 | 40 | 99.90% | 94.73% | 94.77% |
| `$16` | Temple Tempest | 512/512 | 28 | 99.10% | 96.23% | 96.23% |
| `$17` | Snow Barrel Blast | 512/512 | 38 | 99.43% | 92.58% | 92.58% |
| `$18` | Ice Age Alley | 512/512 | 37 | 99.42% | 93.94% | 93.94% |
| `$19` | Tree Top Town | 512/512 | 27 | 99.38% | 96.83% | 96.83% |
| `$1A` | Rope Bridge Rumble | 512/512 | 29 | 98.15% | 99.34% | 99.34% |
| `$1B` | Vulture Culture | 512/512 | 31 | 99.04% | 94.46% | 94.46% |
| `$1C` | Forest Frenzy | 512/512 | 33 | 99.21% | 88.50% | 97.47% |
| `$1D` | Slipslide Ride | 512/512 | 36 | 99.45% | 99.11% | 99.11% |
| `$1E` | Torchlight Trouble | 512/512 | 36 | 98.51% | 99.22% | 99.22% |
| `$1F` | Oil Drum Alley | 512/512 | 31 | 98.89% | 97.76% | 97.76% |
| `$20` | Blackout Basement | 512/512 | 20 | 96.97% | 92.65% | 92.65% |
| `$21` | Jungle Hijinxs | 512/512 | 31 | 99.06% | 98.07% | 98.21% |
| `$22` | Necky Nutmare | 512/512 | 32 | 99.20% | 95.36% | 95.38% |
| `$23` | Very Gnawty's Lair | 512/512 | 34 | 99.48% | 50.26% | 82.68% |
| `$24` | Necky's Nuts | 512/512 | 34 | 99.32% | 88.40% | 89.68% |
| `$25` | Bumble B Rumble | 512/512 | 34 | 99.46% | 85.37% | 85.66% |
| `$26` | Really Gnawty Rampage | 512/512 | 32 | 99.28% | 76.67% | 78.31% |
| `$27` | Boss Dumb Drum | 512/512 | 32 | 99.18% | 63.11% | 79.01% |
| `$28` | Necky's Revenge | 512/512 | 34 | 99.32% | 61.01% | 91.20% |
| `$29` | Gang-Plank Galleon | 512/512 | 33 | 99.21% | 78.97% | 80.15% |

Averaged over the 41 levels: background 98.8%, sprites 90.6% in the exported colours and 93.8% in the palette the game used.

What is left:

- **HUD:** the banana and lives digits are drawn outside the frame table. They count against the background.
- **Off-screen and flickering objects:** objects partly off the screen edge, and objects blinking after a hit.
- **Bosses:** they flash when hit, and their large frames' second palettes were found only for the frames the run showed (`tools/emu/observed_sprite_palettes_demo.txt`).
- **Tanked Up Trouble:** both its background (89.9%) and its sprites score lower, and the moving fuel platform has not been matched yet.

`--record` writes the palettes the game was seen using to `tools/emu/observed_palettes_demo.txt` and `observed_sprite_palettes_demo.txt`. The export uses them before any other source.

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
3. **Names inside the routines** (`tools/objfields.py`, `tools/rampages.py`, `tools/locallabels.py`, `tools/localnames.py`). Object fields, pointer bytes and local labels were carried over by lining up each routine with its retail version, line by line, and the places where the code differs were read by hand.
4. **Tables found by hand** (`tools/hints.py`, `tools/run_trace.py`, `tools/levelnames.py`, `tools/feanim.py` and the like). The comments give the retail value next to the demo one.
5. **Decoders not ported yet stay safe.** Claims in `run_trace.py` that still use retail addresses go through `Tracer.lclaim`, which applies them only in banks identical to retail (`hints.RETAIL_IDENTICAL_BANKS`). Elsewhere those bytes are emitted as plain data.

To redo the port, for instance after the retail project names more things, see [tools/port/README.md](tools/port/README.md).

## License

The disassembly's own files (tools, generated sources, documentation) are released under [CC0 1.0](LICENSE). Donkey Kong Country is © Nintendo and Rare; no part of the game is included here, and you need your own copy of the demo to build it.
