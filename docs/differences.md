# How the demo differs from the retail game

The demo is the in-store display build of Donkey Kong Country for the Game Boy Color (title `DKC DISPLAY`, game code `CGB-BDYE`). These notes compare it with the retail release (USA/Europe, En/Fr/De/Es/It, SHA-1 `32522dfce902d564e69348541348afc054307f65`). Each item says how it was found. Addresses are demo addresses unless marked "retail".

## The cartridge

| | Demo | Retail |
|---|---|---|
| Title / game code | `DKC DISPLAY` / `BDYE` | `DK COUNTRY` / `BDDE` |
| Cartridge, ROM, SRAM | MBC5 + SRAM + battery, 4 MiB, 8 KiB | same |
| Banks identical to retail | 152 of 256 | |
| Banks that differ | 104, of which 21 are blank (all `$00`) | |

## Leaving a boss level restarts the game

After you finish Very Gnawty's Lair, the demo goes back to the Rare logo, as if the Game Boy had been switched on again. This comes from `Player_ExitToEntrance` (bank `$09`), which runs when the player leaves a level. Bit 5 of `wEntranceKind`, byte 2 of the level's entrance record, is set (`$21`) on all seven boss levels: Very Gnawty's Lair, Necky's Nuts, Bumble B Rumble, Really Gnawty Rampage, Boss Dumb Drum, Necky's Revenge and Gang-Plank Galleon.

```
; retail                                  ; demo
Player_ExitToEntrance:                    Player_ExitToEntrance:
    ld a, [wEntranceKind]                     ld a, [wEntranceKind]
    and $20                                   and $20
    jr nz, Player_BeginExit                   jr nz, .else
    ...                                       ...
                                          .else:
                                              jp Init.loop_0155
```

The retail game leaves a boss level like any other. The demo instead jumps into `Init` just after its Game Boy Color check, which resets the stack and the hardware and starts the game from the Rare logo. Very Gnawty's Lair is the first boss, so a player at a kiosk sees the game start over after it.

One flow script (`Flow_0d_5fa9`, started by `Func_0f_44d8` in bank `$0f`) ends with `FLOW_LOAD_LEVEL` followed by a jump to `$0000`. The retail scripts continue after loading a level.

## Content that was removed

These banks are blank in the demo. In the retail game they hold:

| Banks | Retail contents |
|---|---|
| `$46`–`$4F`, `$70`–`$73`, `$75` | the ending: cast screens, "The End", the hint screens shown after the credits (one per language) and the 101% screen |
| `$74` | the DK's Banana Hoard screen |
| `$3A` | Squawks's sprite tiles |
| `$53`, `$54`, `$56` | the eleven digitized sounds of Funky's Fishing |
| `$55` | the Hi-Score screen |

Other things not found anywhere in the demo:

- **Diddy's cap throw.** In the retail game Diddy's exit animation runs `Diddy_ThrowCap`, `Diddy_ThrowCapHigh` and `Diddy_RemoveCap` (bank `$04`, between the animation scripts and the level table), and the cap is an object with the handler `Coconut` (bank `$08`). The demo has only `Tire_SetBounceFlag` and `Tire_ClearBounceFlag` there, and none of the four routines matches anything in its code.
- **State `$31`, `State_ChooseEndingMessage`.** It picks the ending's hint screen by language, and the demo's state table has no counterpart (see below).

## Game states and the flow script

The main loop dispatches through a table of `jp` instructions at `$0301`. The demo's table has 26 entries; the retail game's has 33. Most handlers are the same routines in a different order:

| Demo state | Handler | Retail state |
|---|---|---|
| `$01`–`$1C` | `State_LoadLevel` … `State_BeginFade` | same numbers |
| `$1F` | `State_LoadScreen`: loads a whole screen (palettes, map, tiles) | `$1F` `State_ResetLCD`, then `$55`/`$58`/`$5B`/`$5E` load the parts one per frame |
| `$22` | `State_EnterShop` | `$22` |
| `$25`, `$2B` | `State_FrontEndMainMenu`, `State_FrontEndLanguageSelect` (`FE_Enter` with d = 0 and 1) | `$25`, `$28` |
| `$28` | `Func_00_3989`, not identified | |
| `$2E` | `State_Shop` | `$34` |
| `$31`, `$34` | `State_WorldMapWalk`, `State_WorldMapScroll` | `$37`, `$3A` |
| `$37` | `State_Title` | `$3D` |
| `$3A`, `$3D`, `$40` | `State_Level`, `State_Fading`, `State_RareLogo` | `$40`, `$43`, `$46` |
| `$43` | `State_WorldMapLook` | `$49` |
| `$46`, `$49`, `$4C` | `State_Wait`, `State_WaitForMusic`, `State_WaitForButton` | `$4C`, `$4F`, `$52` |

The flow script in bank `$0d` is a list of these state numbers, so its bytes differ too. For example, the wait is `$46` instead of `$4C`. `FLOW_*` in `include/macros.inc` holds the demo's numbers. State `$2E` was identified only by its place in the flow scripts. `$28` (`Func_00_3989`, which draws something and returns to the flow script) is not identified yet, and the handlers of `$25` and `$2B` are not fully understood.

## Data tables

| Table | Demo | Retail |
|---|---|---|
| Level table (bank `$04`) | `$56B9`, 42 levels, the same 41 names | `$57B4` |
| Entrance records | 234 (`$5761`–`$5EB1`) | 237 |
| Level descriptors | 125 (`$5EB1`–`$648D`) | 128 |
| World maps (bank `$05`) | 7 records at `$47E1` | 8 at `$4AA9` |
| Sprite frame headers (bank `$20`) | 1,394 | 1,415 |
| Animation scripts (bank `$04`) | `$4001`–`$56AB` | `$4001`–`$5747` |
| Object initialiser lists by `InitKongLetter` (bank `$08`) | 12 | 13 |
| BG palette sets (bank `$80`) | 112 at `$4000` | 55 at `$4257` |
| Front-end sprite animations (bank `$F0`) | 45 | 47 |
| Front-end text, tables 1 and 3 (per language) | 5 and 20 entries | 6 and 21 |

The world maps' tile maps and palettes are in bank `$05` (`WORLD_MAP_DATA_BANK`), where the retail game keeps them in bank `$0F`. Code moved between banks in other places too: most of the retail bank `$0F` data sits in demo bank `$05`, and Crosshair Cranky's code from retail bank `$F5` is in demo banks `$F4` and `$FE`.

The demo has twice as many BG palette sets, many of them duplicates. The retail game seems to have merged them later.

## Palettes in save RAM

`PreloadObjPalettes` copies all 64 object palettes from bank `$80` (`$5C57`) into SRAM at `$B800`, and keeps its slot table at `$B700`. The retail game reads the palettes straight from the ROM and keeps the slot tables in WRAM bank 4 (`wObjPaletteSlots`, `$D600`).

## RAM

Most WRAM variables are where the retail game has them, but a few runs moved. Shown as retail → demo:

| Retail | Demo | Variables |
|---|---|---|
| `$C309`–`$C30C` | `$C30A`–`$C30D` | `wSaveFile`, `wWorld`, `wMapLocation`, `wLevel` |
| `$C30F`, `$C310` | `$C30E`, `$C30F` | `wKongs`, `wMapFlags` |
| `$C313`–`$C31F` | `$C310`–`$C31C` | animal tokens, bananas, lives |
| `$C321`–`$C339` | `$C31D`–`$C335` | music state, interrupt trampolines, frame counter, play time |
| `$C450`–`$C479` | `$C44F`–`$C478` | camera |
| `$FFBB`–`$FFBF` | `$FFBD`–`$FFC1` | terrain scratch, free palette count |
| `$FFC2`–`$FFC7` | `$FFC6`–`$FFCB` | text box split, raster position |

The front end's RAM (`wFE_…`, `wCranky_…`) moved in several places too, and Funky's Fishing's RAM has been mapped only in part. `include/ram.inc` lists what is known.

## Smaller things

- `$F1:4130` has a `call $6692`, which lands in the 13th record of the thumbnail table (`ThumbnailTable`, `$F1:6632`). It looks like a leftover from a moved routine.
- The header checksum and global checksum differ, as they must.
