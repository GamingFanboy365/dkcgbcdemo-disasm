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
                                              jp Init.restart
```

The retail game leaves a boss level like any other. The demo instead jumps into `Init` just after its Game Boy Color check, which resets the stack and the hardware and starts the game from the Rare logo. Very Gnawty's Lair is the first boss, so a player at a kiosk sees the game start over after it.

One flow script (`Flow_CandysChallenge`, started by `Shop_Leave` (`$0F:44D8`) in bank `$0f`) ends with `FLOW_LOAD_LEVEL` followed by a jump to `$0000`. The retail scripts continue after loading a level.

The same bit is set on the entrances of Candy's challenges. Five of the bosses (Very Gnawty, Necky, Queen B., Really Gnawty and the second Necky) were beaten in PyBoy, brought to one hit from defeat by hand, and the game restarted after each. The boss is still marked in the save afterwards.

## What a player can reach

- **Only Kongo Jungle.** The marker list of the DK Isle map (`WorldMapMarkers_0`, `$05:437E`) has one entry, location `$2A`, Kongo Jungle. Retail's has 19: the six worlds, the ship and the steps between them. With nowhere to walk to, the marker stays put, even with a save that has every world open. The other five worlds are on the cartridge with their maps complete, and all their levels run when they are started by force (seen in PyBoy).
- **Candy's shack is locked.** In `WorldMapLocations` (`$05:4656`) a shop has type 4. Candy's in Kongo Jungle, location `$3F`, has `$84`, which the code for the A button does not know. Her shacks in the closed worlds have the plain 4, but the six of them share two challenges: `CandysChallengeEntrances` (`$0F:44FB`) leads to number 5 when the second challenge is the first one not won yet, and to number 4 in every other case. The entrance to number 6 is on the cartridge (`$04:5A19`), but the table does not use it. Retail has six different entrances here. (Read in the table.)
- **Three menu items do nothing.** The main menu is `Ring_00` (`$F1:64C5`), three bytes per item: icon, action, label. Print, Link-Up and Bonus have the action `$FF`, none; in retail they open their menus. Link-Up is on show from the start, where retail hides it until it is unlocked.
- **No attract mode or time limit.** Left alone, the demo waits at the language select, the title, the map and in a level (5 to 10 minutes each, seen in PyBoy). It saves like the retail game, and nothing wipes the save.
- **The language is saved, but not used.** The number of the language chosen at the start goes into save RAM (`sLanguage`, `$B0C0`); retail keeps it in WRAM only. The language select opens on English all the same, because `FE_LanguageSelect` sets the choice to 0 first. (Seen in PyBoy: after choosing Spanish the byte was 4, and after switching off and on the screen was back on English.)
- **The title picture changes at every power-on.** The demo moves on to the next picture right after the language select, and counts to four. The fourth is the jungle again, so the jungle comes twice as often as the other two. Retail counts to three and moves on when the main menu opens (`Save_ComputeSummaries`), so a visit that ends at the title does not change the picture. (Seen in PyBoy over several power-ons of each game.)

The first three were read in the ROM and then seen in PyBoy.

## In the levels

- **The exit needs Right.** `LevelExit_Touch` (`$09:4049`) lets a Kong leave only while Right is held, unless it is riding a barrel or a mine cart, or swimming. Retail leaves at a touch.
- **KONG letters count.** A level is marked as fully explored when everything in its mask has been found. The demo's masks (`LevelBonusMasks`, `$0F:462D`) include the four KONG letters (bits 0–3) in every level, retail's (`$0F:46F0`) only the bonus rooms. Stop & Go Station and Vulture Culture also have one bonus bit more than in retail.
- **Light and mist.** Torchlight Trouble is fully lit and has no Squawks. Misty Mine has no mist. In Blackout Basement and Loopy Lights only the background goes dark, not the Kongs and enemies. (Seen in PyBoy.)
- **Level maps.** 84 of the 112 maps are identical and the other 28 differ very little. The places easy to see are a deeper pit in Orang-utan Gang and a ceiling over the first shaft of Bouncy Bonanza.

## Test code left in the ROM

Two routines look like the developers' own tools. Nothing in the demo reaches them, and neither is in the retail game or in the Japanese version. Both were switched on by hand in PyBoy and work.

**Free flight.** `Player_FreeFlight` (`$09:4900`) moves the Kong with the control pad, in any direction and through anything, at 7 pixels per frame. A drops it where it is and play goes on. On the ground and in the air the player's routine looks at `wFreeFlight` (`$C309`) first and flies when it is set. Only one piece of code sets it: five bytes at `$00:2837`, just before the ones that end a pause. They follow a `ret` and nothing jumps to them, so some button on the pause screen probably started the flight once. `State_LoadLevel` clears the flag. In PyBoy, with the flag set by hand in Jungle Hijinxs, Donkey Kong flew to the top of the level and along it, and pressing A dropped him there.

**Everything open.** `NewGame_EverythingOpen` (`$0F:46D4`) starts a game with 66 lives, marks every level of the save file as cleared and stores the file with a correct checksum. It has no caller. In PyBoy, with the call to `NewGame_Reset` pointed at it, the game started with 66 lives and a file with every level marked.

## The options do nothing

The Options screen has a Sound Test and four choices, SFX, Star Barrels, DK Barrels and TITLE. The choices can be switched on and off, but they only change four bytes of the menu's own RAM (`$C976`–`$C979`). Retail then stores the first three in `sOptions` (`$B0C6`), and the game reads that byte before it starts a sound effect and when it chooses barrels and stickers. The demo has no code that uses `$B0C6`, and nothing that copies the four bytes anywhere. So sound effects can't be turned off, and the harder modes can't be played.

They had been started, though. `Save_MarkLevelCleared` (`$0F:4598`) looks at a byte of its own, `$B0C1`, when a level is finished: bit 2 marks it as cleared in the DK Barrels mode and bit 3 in the Star Barrels mode. Nothing in the demo ever sets those bits, and no other routine reads them. The switching was seen in PyBoy; the rest was read in the ROM.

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

Settings of single objects, found by comparing every level's object lists by position:

| Where | Demo | Retail |
|---|---|---|
| Temple Tempest, the barrel cannon at x `$24FB` | launch speed `$200`, times `$64` and `$64` | `$350`, `$32` and `$32` |
| Snow Barrel Blast, the barrel cannon at x `$7D5` | launch speed `$420`, lock time `$23` | `$380`, `$19` |
| Snow Barrel Blast, the barrel cannon at x `$1915` | launch speed `$400`, lock time `$32` | `$380`, `$19` |
| Reptile Rumble and Forest Frenzy, one moving Zinger each (x `$900`, `$149F`) | speed `$8E00`, acceleration `$18` | `$8C00`, `$16` |
| Snow Barrel Blast, the moving Zinger at x `$2626` | speed `$7800`, acceleration `$14` | `$4700`, `$15` |
| Necky Nutmare, the Krusha at x `$1798` | walks 27 and 93 pixels to either side | 37 and 75 |
| Elevator Antics, the ropes at x `$768` and `$7B6` | hang 49 and 50 pixels higher | |
| Slipslide Ride and Snow Barrel Blast | have stickers 2 and 3 | 3 and 2 |
| Tanked Up Trouble, prize of the shuffle game | an animal token | an extra life |
| Platform Perils, prize of the shuffle game | an extra life | an animal token |
| Ice Age Alley, the barrel at x `$13F8` | steel | wooden |
| Letter ring of the spelling games in Candy's Challenge 4 | radius 20 | 22 |
| Oil Drum Alley | seven of the drums patch the map with the same record | each has its own |
| Matching games of Trick Track Trek and Ice Age Alley | a pattern of 6 | 12 |
| Trick Track Trek, Vulture Culture and Slipslide Ride, one Zinger each | sets off the other way | |
| Sticker pads | solid from the start | not |

The scripts that move platforms, millstones, drums and Croctopus are the same in both games.

## Level by level

This compares the object lists of every level and room, matched by kind and position. Moves of a few pixels are left out: most levels have some, and so do most strings of bananas. All of it was read from the data, not seen in play.

| Level | Only in the demo | Only in retail |
|---|---|---|
| Jungle Hijinxs | a second exit | |
| Torchlight Trouble | | 4 Squawks crates |
| Misty Mine | | 36 brightness changes (the mist) |
| Manic Mincers, Poison Pond | | 4 strings of bananas each |
| Elevator Antics | | 2 strings of bananas |
| Tree Top Town | | 2 barrel cannons, 2 strings of bananas |
| Snow Barrel Blast | | a barrel cannon at x `$1923` |
| Platform Perils, Mine Cart Madness | | a string of bananas each |
| Tanked Up Trouble | a fuel barrel, 2 strings of bananas | |
| Barrel Cannon Canyon, bonus room | | 3 strings of bananas |
| Candy's Challenge 5 | a bunch of bananas as the reward | a bonus coin |
| `UnusedRoom1` | 8 strings of bananas, an animal crate, an extra life and an exit | nothing at all |

- **Boss arenas.** In all seven the Kong starts at x 64 instead of 32, standing instead of walking in, and the DK Barrel stands at x 92 instead of 71. Very Gnawty and Really Gnawty start in the middle, at x 160 instead of 240. (Seen in PyBoy in Very Gnawty's Lair: he is on the Kong within a second or two.)
- **Bonus rooms.** In four of them (Blackout Basement, Ice Age Alley and two in Stop & Go Station) the view starts 8 to 32 pixels lower than in retail; in one of Bouncy Bonanza's it starts 16 pixels higher. The cannons and prizes are placed to match.
- **Camera.** Apart from bonus rooms, only Slipslide Ride, Mine Cart Madness, Tree Top Town and Platform Perils have camera areas of a different shape, in one or two places each. Six lists end in areas of rooms that do not exist: 19 of them are the unused level's (see below), 10 stand after Misty Mine's first room.
- **Colours.** Torchlight Trouble uses the palette of its own lit bonus room. Loopy Lights has a palette to itself; retail uses Misty Mine's for both. All other levels have the same colours, but for a few shades in Candy's Challenge 6 and one room of Blackout Basement.
- **Sound.** Every song and every sound effect is identical, note for note.

## How the Kongs and enemies behave

Found by comparing the routines. Rows marked "yes" were then played in PyBoy in both games, with the same scene set up in each: one enemy put where it was needed, the Kong moved next to it, and the rest left to the game. In King K. Rool's fight the guard that makes touching him hurt was switched off by hand, and his crown was left out.

| | Demo | Retail | Seen |
|---|---|---|---|
| Hand slap on a Krusha (`Krusha_Touch`) | defeats him, the gray one too | he takes no harm | yes |
| Rolling into King K. Rool while he can be hit (`KingKRool_Touch`) | counts as a hit | the Kong bounces back | yes |
| Slapping him | counts as a hit | nothing happens | yes |
| Jumping on a boss that has just been hit | the Kong always bounces backwards, even into a wall | next to a wall he bounces away from it (`BouncePlayerOffBoss`) | yes, Very Gnawty |
| Bouncing back with a barrel in hand (`Player_Recoil`) | the barrel is dropped | it is thrown | yes |
| Rolling into a low passage, where the Kongs crawl (`Player_Roll`) | the roll goes on inside | the Kong stops at the mouth until the roll ends, then crawls | yes, Reptile Rumble's first bonus room |
| Turning round in a roll | keeps the speed (676 to 705) | always 718 to the left, 706 to the right; too close to notice | yes |
| Entrances (`Entrance_Touch`) | open at a touch or with a button | two of them, in Ropey Rampage and Barrel Cannon Canyon, only open to a Kong in his bounce animation (`$0A`: off an enemy, or shot from a cannon) | yes, Ropey Rampage |
| Coconuts knocked away (`BouncingCoconut_Touch`) | turn round at their own speed | fly off at a fixed speed, upwards | yes, with the routine put on another object |
| Matching games (`MatchBonus_Item_Touch`) | any picture can be the first, if the order is free | picture `$10` loses at once | yes, with the picture put in by hand |
| Stickers (`Sticker_Touch`) | marked in the save when touched, once per world | fly to the counter first, about half a second | yes, with the routine put on another object |
| Lights going out | the background goes dark, the Kongs, enemies and barrels stay bright | everything goes dark | yes, Loopy Lights |
| How long the lights stay on in Loopy Lights (`State_LoadLevel`) | counted by Stop & Go Station's timer (`StopGoTimer`) | by a timer of its own (`LightsTimer`) | read in the code |
| Flickering lights of Blackout Basement (`LightsFlicker`) | swaps two sets of background palettes every 64 frames | changes the brightness of everything every 64 frames | read in the code |
| Throwing a barrel at a boss (`StompBoss_Touch`, `KingKRool_Touch`) | the Kong is hurt, even from across the screen, and the boss is not | the barrel breaks and nobody is hurt | yes, Very Gnawty and King K. Rool, with a barrel put in the arena |
| Slapping the ground beside Very Gnawty | the Kong is thrown back | nothing happens | yes |
| Barrels thrown by Diddy (`Player_ThrowCarried`) | get the tall hitbox 8 (16 by 60), like Donkey Kong's | keep the ordinary one (24 by 24) | yes |
| Bonus coins (`BonusCoin_Count`) | six kinds, 0–5. Each sets bit 6 of save byte 0–5, and bit 6 of byte 8 + world. The same kind counts only once; nothing is added up | one kind. It sets bit 6 of the world's byte and adds one to the counter at `$35`, every time | yes, kinds 0, 1 and 5, and the coin in Candy's Challenge 6 |
| Link game results (`FE_LinkResult_TwoScoresBody`) | who won or lost, without scores | the same with both scores | yes, and in the demo after a linked game |
| Tune on the "You Win" and "You Lose" screens (`FE_LinkResult_CompareBody`) | song `$0A` for a win, `$09` for a loss | the other way round | yes, with the screen called by hand |

**Why the slap is so strong.** A slap puts an invisible object in front of Donkey Kong (`ObjInit_HandSlap_Hitbox`). The demo's Krusha is defeated by any object that is not the Kong himself, so the slap works on him like a thrown barrel. Retail tells the two apart. Thrown barrels defeat both kinds of Krusha in both games.

**The ledge in Ropey Rampage.** The bonus entrance at x `$8BD` is in the side of a pit. In the demo the Kong who simply walks off the ledge above it falls past the entrance and lands in the bonus room. In retail the same fall costs a life.

**Why a thrown barrel hurts the thrower.** The bosses' touch routines are called for anything that touches the boss, not just the Kong. Retail begins by asking which it was, and ignores the rest. The demo never asks: it looks at what the Kong is doing, sees that he is not jumping or rolling, and hurts him as if he had walked into the boss. It cannot normally be seen, because the only barrel in these arenas is the DK Barrel, which opens at a touch. The slap can, as it counts as an object too.

**What the link result screen is given.** Retail's games hand it both scores. The demo's Crosshair Cranky hands over only 1 and 0 for won and lost (`Cranky_CheckGameOver`, `$FE`), so the demo's screen has no scores to show. What that leads to is under [Linked play](#linked-play).

**Hitboxes** (`Hitboxes`, bank `$09`). The demo has 82, retail 83: the extra one, number 16, is for the fuel barrel, so later numbers are one higher in retail. Sixteen were changed. The table gives half width, half height, x and y. Each was tried in PyBoy by giving it to an object next to the Kong, or to the Kong himself, and moving him past a pixel at a time; the contact began and ended where the table says it should.

| No. | Whose | Demo | Retail | What it does |
|---|---|---|---|---|
| 6 | platforms, big animal tokens | 16, 8, 0, −8 | 16, 1, 0, −1 | touched from 14 pixels higher up in the demo |
| 16 | buried items, sticker pads | 8, 5, 0, −5 | 12, 5, 0, −5 | 4 pixels wider to each side in retail |
| 20, 33 | Diddy and Donkey Kong carrying a barrel | 8, 10, −7, −10 and 8, 16, −1, −16 | 8, 10, 0, −10 and 8, 16, 0, −16 | off centre in the demo, by 7 pixels for Diddy |
| 22, 35 | Diddy and Donkey Kong on a rope | 8, 10, −7, 1 and 8, 12, −7, −1 | 9, 10, −6, 1 and 9, 12, −6, −1 | 2 pixels wider in retail, on one side |
| 23, 36 | Diddy and Donkey Kong swimming | 12, 6, 0, −6 | 12, 8, 0, −4 | 4 pixels further down in retail |
| 24 | Diddy crawling | 8, 6, 0, −9 | 8, 6, 0, −6 | 3 pixels too high in the demo |
| 37 | no animation found | 8, 6, 0, −9 | 8, 6, 0, −6 | the same |
| 38 | Donkey Kong crouching and crawling | 8, 6, 0, −6 | 8, 7, 0, −7 | 2 pixels taller in retail |
| 46 | Winky | 10, 10, 0, −10 | 10, 16, 0, −16 | 12 pixels taller in retail |
| 55 | `ObjInit_Touch_Enemy` | 10, 8, 0, −8 | 10, 9, 0, −7 | 2 pixels taller in retail |
| 57 | Squidge | 8, 8, 0, −8 | 8, 8, 0, 0 | 8 pixels higher in the demo |
| 71, 72 | Croctopus | 20, 20 and 15, 15 | 16, 8 and 16, 16 | the first is much bigger in the demo |
| 75 | `ObjInit_Touch_Hurt_1` | 8, 10, 0, −5 | 10, 10, 0, 2 | narrower and 7 pixels higher in the demo |

## Linked play

Played with two copies of the demo joined by an emulated link cable. The code is all there, but each step needs something put back in a scratch copy of the ROM:

| Put back | What then works |
|---|---|
| the Link-Up action in the main menu (`$F1:64CD`, `$FF` → `$84`, as in retail) | "Press START to connect", the handshake, and the menu with Funky Bomber, Crosshair Cranky and Hi-Score. Funky Bomber starts |
| the Hi-Score action (`$F1:64FD`, `$FE` → `$FF`) | Hi-Score starts, but it is the same fishing as Funky Bomber |
| the five Crosshair Cranky actions (`Ring_15`, `$FE` → `$FF`) | nothing yet: see below |
| the `pop af` in `FE_LinkMenu` (`$F2:6EAF`) blanked | all five Crosshair Cranky games start on both sides |

In this menu the action `$FE` means "do nothing" and `$FF` "start", so with only Link-Up put back, Funky Bomber is the one item that works. Hi-Score and the Crosshair Cranky games are marked "do nothing".

**The lost return address.** `FE_LinkMenu` throws away its return address before it opens a submenu. A choice made there then returns one level too far, into the ordinary one-player menu, and the other Game Boy waits for ever at "Awaiting remote link." Retail calls `FE_LinkMenu_Select` there and has no `pop af`.

**Funky Bomber** starts Funky Fishing on both Game Boys. It is a test scene more than a game. Funky swims about on Enguarde with his hook, beside an empty boat. There are no fish, the score stays at 0 and the time bar stays full. It was still running after four minutes, and nothing was found that ends it but the reset with A, B, Start and Select (read in the code). The two keep sending each other data (474,000 bytes in that time), but neither player ever sees the other. Pulling the cable changes nothing: the check for a silent partner is there, and the jump that should quit is never reached.

**Hi-Score** has no game of its own here. After a choice the menu only looks at which ring it was made in, not at the item, and everything in the first ring leads to `Fishing_Start`. The same scene comes up, on both sides. With the action that Hi-Score has in the Bonus menu instead (`$8C`), player 1 alone gets the early Galleon Gunner, nothing is sent over the cable, and player 2 stays at "Awaiting remote link."

**Crosshair Cranky** agrees on the game over the cable, about a dozen bytes, and then never uses it again: `$F4` and `$FE` have no link code at all. The two play side by side, each alone, and with different Kremlings. Each decides by itself who won. If you lose, your screen says that the other player has won, so when both lost at "Wanted", one screen read "Player 1 Loses, Player 2 Wins" and the other "Player 1 Wins, Player 2 Loses". The first to lose goes back to the menu while the other plays on.

**The names on the menu are wrong.** Three of the five items have a name, and none starts the game it names:

| Item | Name shown | Game started |
|---|---|---|
| 1 | Buddy's Beware | Kremling Krackdown |
| 2 | Barrel O' Kremlings | Kremlings and Kongs |
| 3 | Wanted | Barrel O' Kremlings |
| 4 | none | Wanted |
| 5 | none | Buddy's Beware |

## Unfinished parts

- **View Items.** The screen works another way than retail's: two pages of five sprites that fly in and out in lines (`FE_ViewItems_Loop`, `$F1:5713`). Retail scrolls through the items. The pages are titled FUNKY BOMBER and CANDY KLASH, two games that were dropped, with five icons each (`ViewItemsPages`, `$F1:647A`). Retail still has this table, with nothing reading it. (Read in the code.)
- **A clock for Funky Fishing.** `Fishing_CountDownClock` (`$50:4C85`) counts down minutes and seconds and ends the game when they run out. Its switch, `wFishing_ClockOn` (`$DDB8`), is only ever cleared, so the clock never runs. Retail has no such routine. (Read in the code; in a linked game of four minutes the time never moved.)
- **Bonus menu.** With its action put back in a scratch copy of the ROM, the menu offers Funky Fishing, Hi-Score and Crosshair Cranky. Funky Fishing is only the link half of the retail game. Hi-Score has no score table: its action, `$8C`, starts an early Galleon Gunner that cannot be won. Crosshair Cranky has five games, chosen from a plain menu instead of a map.
- **Funky Bomber.** The Link-Up menu calls the fishing game by this name, but it was a game of its own. Sprites 11 to 18 of `SpriteAnimTable` (`$F0:5A07`) show Funky's barrel plane, falling barrels, parachutes, splashes, smoke and what look like ships of several lengths, and five more pictures go with them. Nothing draws any of it, here or in retail. The retail project's [notes on unused content](https://github.com/GamingFanboy365/dkcgbc-disasm/blob/main/docs/unused.md#what-funky-bomber-was) have the details.
- **The Sticker Book shows every sticker.** `FE_StickerBook` (`$F1:6D6A`) begins by marking all 32 stickers as found, whatever has been collected, which looks like a shortcut for testing. Retail opens the book with the stickers of the save. A player can't see it, since Print does nothing. (Seen in PyBoy with the book put on the main menu's first item in scratch copies of both games, and no stickers collected: the demo's pages were full, retail's empty.)
- **Two teams.** Text group 12 (in each language's text bank) holds results for a race between a Red Team and a Yellow Team, "Great job, Red Team!" and so on. Nothing loads the group: `LoadTextString` is called from seven places, never with group 12.
- **Kredits.** Twelve captions for King K. Rool's false ending are there, scrawled by hand (`KreditsCaptionFrames`, `$0A:518D`), with "Kolouring" spelt the British way. The scene is not: nothing reads the table, and none of retail's routines for the false ending are in the ROM. Every frame is set to 10 tiles, too few for nine of the twelve words. Retail has 16 captions in a small font.
- **Spelling.** The Crosshair Cranky game that retail calls Buddies Beware is "Buddy's Beware" here.

- **Funky's Fishing.** There is no code to make fish appear, move, bite or score, so the score stays at 0 and the time bar never moves. The pictures of three small fish, an eel, a boot and one more catch are on the cartridge (`FishingAnimTable`, `$52:4179`), unused. The cast has nine pictures where retail plays six. `Fishing_CheckPause` has no caller; with a call put in by hand, the pause menu shows "ABCDEFGH" and "ABCD" where Continue and Quit belong. (Moving, casting and the pause menu were seen in PyBoy with one console.)
- **Galleon on the world map.** The list of a metasprite ends at a byte `$FF`, which is also a step of -1, so two of the ship's pictures are cut short: 3 and 5 sprites are drawn where retail draws 7. It would take three cleared levels on that map to see it. (Seen in PyBoy by calling the routine directly.)
- **Italian letters.** `CharTileTable` (`$00:04FF`) points ì, ò and È at a dash, È and ®. The Italian text uses all three letters. (Read in the ROM, not seen on screen.)

## Crosshair Cranky

A player cannot reach these games. They were read in the code, and played in PyBoy from a copy patched to start them.

| Game | Demo | Retail |
|---|---|---|
| Buddies Beware | 50 to go, four lives | 25, five lives |
| Barrel O'Kremlings | kinds worth 1, 2 and 3 points; a miss costs nothing, so it cannot be lost | 1, 2 and 5; a miss costs a life |
| Wanted | six levels are played of eight in the table; clearing them wins | 70 hits win |
| Kremling Krackdown, Kremlings and Kongs | 128 spawns at full speed win | 70 and 50 hits |
| Galleon Gunner | shooting does nothing (302 shots, score 0) and it cannot be lost | a full game |

The score counts up in all but Buddies Beware; retail counts down.

**Kremlings and Kongs can freeze.** A Kong that is left alone never gives its target back (retail clears it in `Cranky_Actor_Kong_Sit`). When all eight targets are taken, `Cranky_Spawn_KremlingsAndKongs_Body` goes on picking targets at random until it finds a free one, for ever. In one game it stopped after eleven Kongs. After a Kong has been shot, no other appears in that game.

## Text in the front end

Bank `$FF` holds 27 pieces of text that nothing points to. The demo's instructions for Barrel O'Kremlings are a placeholder, shown in English in the German, Spanish and Italian versions too: "Hit the kremlings, / but miss too many / and your out. / Win 123 points / to pass." The proper translations are there, unused, among them "Triff genug Kremlings, sonst bist du draußen!" and "Pestali tutti o sarai fuori!". The words of the pause menu are in English in every language. Some names were changed later: "Gaffe à tes Potes" was "Conseil d'ami", "Kremling-Kontrolle" was "Kremling-Kong-Stop", and "Perseguido" was "Se busca".

In the text banks `$10`–`$14`, 55 messages are worded differently. Most are corrections:

| Language | Changed | For example (demo, then retail) |
|---|---|---|
| French | 25 | "je n'était pas" → "je n'étais pas"; "video" → "vidéo" |
| German | 13 | "Kreisel-Fass" → "'Kuschel-Fass'"; "Nimm endlich die alberne Krawatte ab!" → "Steh' nicht so affig hier herum!" |
| Spanish | 11 | "Estoy gastando saliva!" → "Estoy malgastando saliva!" |
| English | 4 | "Buddy's Beware" → "Buddies Beware"; "If I was playing, I'd have found everything!" also gained "There must be some bonus rooms you haven't found!" |
| Italian | 2 | the same added sentence |

## An unused level

`LevelObjects_UnusedLevel` (`$0B:6B86`) is the complete object list of a level that is not in the game: 150 entries over 7,280 pixels, with 38 elevator platforms, 15 Kritters, 27 Zingers, 13 DK Barrels, four barrel cannons, an animal crate, a Star Barrel, the four KONG letters and 45 strings of bananas. Retail has a single 0 byte in its place. No code or table in the demo points to it.

Its map is gone, but its camera areas are not. `CameraRegions_UnusedLevel` (`$06:4430`) is a list of 19 areas, `$1C80` pixels wide in all, that no map uses either. All 150 objects lie inside them; the same test against the demo's other long levels fits 88% of the objects at best. The path starts in a room at the lower left and reaches from the top of the map down to line 512.

The end of the level can be recognised: an arrow sign at x `$1ABA` and an EXIT sign at x `$1C1D`. There is nothing behind them, though. It is the only one of the long levels without a level exit object, and it has no bonus entrances and no stickers, so it was probably never finished. The areas are chained to each other like those of the other levels, and lead to the right, down a shaft at x `$A20`, on to the right, up, and down again at x `$1558`.

Both lists stand right after those of the last room of the Tree Top Town group (`TreeTopTown_Area1`), each in its own table, and these tables are sorted by scenery. So it was very probably a treetop level, a third one next to Tree Top Town and Rope Bridge Rumble. On none of the demo's maps long enough do more than 10 of the 15 Kritters stand on solid ground, so the map itself is not hiding under another name. What the level was called is not known: the list of level names has none to spare. All 33 levels of the Super Nintendo game are in the demo, so this would have been a new one, like Necky Nutmare.

The list still works. Loaded into Tree Top Town's place in a scratch copy, over a stand-in background, the objects appear where the list puts them and the level can be flown through from end to end with the free flight code. (Seen in PyBoy. The Kritters fall, as there is no ground.)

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
| `$FFC0`–`$FFC7` | `$FFC4`–`$FFCB` | text box split, raster position |

The front end's RAM (`wFE_…`, `wCranky_…`) moved in several places too, and so did Funky's Fishing's. `include/ram.inc` lists what is known.

## Smaller things

- `$F1:4130` has a `call $6692`, which lands in the 13th record of the thumbnail table (`ThumbnailTable`, `$F1:6632`). `$6692` is the address of `FE_LinkGameResults` in the next bank, `$F2`, so the call was probably written when the two were in one bank. It does no harm: `FE_Main` enters the routine after it (`FE_CrankyGameOver.show`).
- The header checksum and global checksum differ, as they must.
- Six mistakes in the retail code are already here: the halved cannon speeds (`BarrelCannon_Fire`), the uneven Klaptraps of the stomping bonus game (`StompBonus_Klaptrap_Stomped`), the wrong object number for opened walls (`BreakableWall`, `Entrance`), the unreported printer error (`FE_MakeFlag_PrintNextStrip`) the line break in `FE_DrawTextOnMap` and the letter ring that does not turn back (`SpellBonus_Letter_Touch`). All six were tested in the demo as well and do the same as in retail; for the printer, Print was turned on in a test copy (`$F1:64D0` from `$FF` to `$04`). They are written up in the retail repository's [`docs/bugs.md`](https://github.com/GamingFanboy365/dkcgbc-disasm/blob/main/docs/bugs.md). `make bugfix` builds a copy of the demo with all six fixed.
