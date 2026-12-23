# How the demo differs from the retail game

The demo is the in-store display build of Donkey Kong Country for the Game Boy Color (title `DKC DISPLAY`, game code `CGB-BDYE`). These notes compare it with the retail release (USA/Europe, En/Fr/De/Es/It, SHA-1 `32522dfce902d564e69348541348afc054307f65`). Each item says how it was found. Addresses are demo addresses unless marked "retail".

The retail project compares the two builds as well, mostly by playing them side by side in an emulator. Its [notes on other versions](https://github.com/GamingFanboy365/dkcgbc-disasm/blob/main/docs/versions.md) have the details and the tests behind the sections marked "seen in PyBoy" below.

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

One flow script (`Flow_0d_5fa9`, started by `Shop_Leave` (`$0F:44D8`) in bank `$0f`) ends with `FLOW_LOAD_LEVEL` followed by a jump to `$0000`. The retail scripts continue after loading a level.

The same bit is set on the entrances of Candy's challenges. Five of the bosses (Very Gnawty, Necky, Queen B., Really Gnawty and the second Necky) were beaten in PyBoy, brought to one hit from defeat by hand, and the game restarted after each. The boss is still marked in the save afterwards.

## What a player can reach

- **Only Kongo Jungle.** The marker list of the DK Isle map (`WorldMapMarkers_0`, `$05:437E`) has one entry, location `$2A`, Kongo Jungle. Retail's has 19: the six worlds, the ship and the steps between them. With nowhere to walk to, the marker stays put, even with a save that has every world open. The other five worlds are on the cartridge with their maps complete, and all their levels run when they are started by force (seen in PyBoy).
- **Candy's shack is locked.** In `WorldMapLocations` (`$05:4656`) a shop has type 4. Candy's in Kongo Jungle, location `$3F`, has `$84`, which the code for the A button does not know. Her shacks in the closed worlds have the plain 4.
- **Three menu items do nothing.** The main menu is `Ring_00` (`$F1:64C5`), three bytes per item: icon, action, label. Print, Link-Up and Bonus have the action `$FF`, none; in retail they open their menus. Link-Up is on show from the start, where retail hides it until it is unlocked.
- **No attract mode or time limit.** Left alone, the demo waits at the language select, the title, the map and in a level (5 to 10 minutes each, seen in PyBoy). It saves like the retail game, and nothing wipes the save.

The first three were read in the ROM and then seen in PyBoy.

## In the levels

- **The exit needs Right.** `LevelExit_Touch` (`$09:4049`) lets a Kong leave only while Right is held, unless it is riding a barrel or a mine cart, or swimming. Retail leaves at a touch.
- **KONG letters count.** A level is marked as fully explored when everything in its mask has been found. The demo's masks (`LevelBonusMasks`, `$0F:462D`) include the four KONG letters (bits 0–3) in every level, retail's (`$0F:46F0`) only the bonus rooms. Stop & Go Station and Vulture Culture also have one bonus bit more than in retail.
- **Light and mist.** Torchlight Trouble is fully lit and has no Squawks. Misty Mine has no mist. In Blackout Basement and Loopy Lights only the background goes dark, not the Kongs and enemies. (Seen in PyBoy.)
- **Level maps.** 84 of the 112 maps are identical and the other 28 differ very little. The places easy to see are a deeper pit in Orang-utan Gang and a ceiling over the first shaft of Bouncy Bonanza.

## Test code left in the ROM

Two routines look like the developers' own tools. Nothing in the demo reaches them, and neither is in the retail game or in the Japanese version. Both were switched on by hand in PyBoy and work.

**Free flight.** `Player_FreeFlight` (`$09:4900`) moves the Kong with the control pad, in any direction and through anything, at 7 pixels per frame. A drops it where it is and play goes on. On the ground and in the air the player's routine looks at `wFreeFlight` (`$C309`) first and flies when it is set. Only one piece of code sets it: five bytes at `$00:2838`, just before the ones that end a pause. They follow a `ret` and nothing jumps to them, so some button on the pause screen probably started the flight once. `State_LoadLevel` clears the flag. In PyBoy, with the flag set by hand in Jungle Hijinxs, Donkey Kong flew to the top of the level and along it, and pressing A dropped him there.

**Everything open.** `NewGame_EverythingOpen` (`$0F:46D4`) starts a game with 66 lives, marks every level of the save file as cleared and stores the file with a correct checksum. It has no caller. In PyBoy, with the call to `NewGame_Reset` pointed at it, the game started with 66 lives and a file with every level marked.

## The options do nothing

The Options screen has a Sound Test and four choices, SFX, Star Barrels, DK Barrels and TITLE. The choices can be switched on and off, but they only change four bytes of the menu's own RAM (`$C976`–`$C979`). Retail then stores the first three in `sOptions` (`$B0C6`), and the game reads that byte before it starts a sound effect and when it chooses barrels and stickers. The demo has no code that uses `$B0C6`, and nothing that copies the four bytes anywhere. So sound effects can't be turned off, and the harder modes don't exist. The switching was seen in PyBoy; the rest was read in the ROM.

## What was changed later

Nearly every routine that differs has a counterpart in retail. These are the differences that change how the game behaves. They were read in the code, not tried out.

| | Demo | Retail |
|---|---|---|
| Save files (`Save_WriteFile`, `$0F:469D`; `Save_CheckFiles`, `$0F:4681`) | one copy; a file with a wrong checksum is erased at start-up | three backup copies, and a damaged file is repaired from them |
| Fuel platforms (`FuelBarrel_Touch`, `$09:6D88`) | the tank holds `$500` frames at most, about 21 seconds | no limit |
| Swinging ropes (`SwingingRope_Touch`, `$00:3C2D`) | caught within 8 pixels sideways | within 16 |
| Start of a level (`Player_EnterLevel_Begin`, `$09:499B`) | no walk-in | entrances of kind 1 have the Kong walk in |
| Stickers (`IsStickerAvailable`, `$08:522C`) | there until collected | stickers 1–3 also depend on the Star Barrels and DK Barrels options |
| Terrain (`CollideWithTerrain`, `$08:40E3`) and moving platforms | up to 16 platforms, whole pixels | up to 14, with fractions of a pixel |

## Unfinished parts

- **View Items.** The screen works another way than retail's: two pages of five sprites that fly in and out in lines (`FE_ViewItems_Loop`, `$F1:5713`). Retail scrolls through the items. (Read in the code.)
- **A clock for Funky Fishing.** `Fishing_CountDownClock` (`$50:4C85`) counts down minutes and seconds and ends the game when they run out. Its switch, `wFishing_ClockOn` (`$DDB8`), is only ever cleared, so the clock never runs. Retail has no such routine. (Read in the code.)
- **Bonus menu.** With its action put back in a scratch copy of the ROM, the menu offers Funky Fishing, Hi-Score and Crosshair Cranky. Funky Fishing is only the link half of the retail game. Hi-Score has no score table: its action, `$8C`, starts an early Galleon Gunner that cannot be won. Crosshair Cranky has five games, chosen from a plain menu instead of a map.
- **Funky Bomber.** The Link-Up menu calls the fishing game by this name. No other trace of a bomber game was found, so it may be an older title or a dropped game.
- **Two teams.** Text group 12 (in each language's text bank) holds results for a race between a Red Team and a Yellow Team, "Great job, Red Team!" and so on. Nothing loads the group: `LoadTextString` is called from seven places, never with group 12.
- **Kredits.** The captions of King K. Rool's false ending are scrawled by hand (`$37:5A20`), with "Kolouring" spelt the British way. Retail prints them in a small font.
- **Spelling.** The Crosshair Cranky game that retail calls Buddies Beware is "Buddy's Beware" here.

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
| `$28` | `State_ClearBGMap`: empties the background map in both VRAM banks and goes on | |
| `$2E` | `State_Shop` | `$34` |
| `$31`, `$34` | `State_WorldMapWalk`, `State_WorldMapScroll` | `$37`, `$3A` |
| `$37` | `State_Title` | `$3D` |
| `$3A`, `$3D`, `$40` | `State_Level`, `State_Fading`, `State_RareLogo` | `$40`, `$43`, `$46` |
| `$43` | `State_WorldMapLook` | `$49` |
| `$46`, `$49`, `$4C` | `State_Wait`, `State_WaitForMusic`, `State_WaitForButton` | `$4C`, `$4F`, `$52` |

The flow script in bank `$0d` is a list of these state numbers, so its bytes differ too. For example, the wait is `$46` instead of `$4C`. `FLOW_*` in `include/macros.inc` holds the demo's numbers. State `$2E` was identified only by its place in the flow scripts. The handlers of `$25` and `$2B` are not fully understood.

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

The table that says which paths of a map are open (`WorldMapArrows`, `$05:4B07`; retail `$05:4DD3`) has two bytes per location in the demo and four in retail. Retail reads the third one while Funky's plane is flying (bit 7 of `wMapFlags`), so the plane has paths of its own there. In the demo his flight leaves the plane stuck over the sea when it is taken from a closed world (seen in PyBoy).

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

- `$F1:4130` has a `call $6692`, which lands in the 13th record of the thumbnail table (`ThumbnailTable`, `$F1:6632`). `$6692` is the address of `FE_LinkGameResults` in the next bank, `$F2`, so the call was probably written when the two were in one bank. It does no harm: `FE_Main` enters the routine after it (`FE_CrankyGameOver.show`).
- The header checksum and global checksum differ, as they must.
