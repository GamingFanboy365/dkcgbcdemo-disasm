; RAM variables (generated from tools/ramnames.py).
; The main game, the front end (banks $F0-$FE) and Funky's Fishing
; (banks $50+) each have their own memory map: w/h names are the main
; game's, wFE_/hFE_ the front end's, wCranky_/hCranky_ Crosshair
; Cranky's and wFishing_/hFishing_ Funky's Fishing's. Save RAM (s)
; means the same to all of them.

IF !DEF(RAM_INC)
DEF RAM_INC EQU 1

; WRAM
DEF wShadowOAM             EQU $c000 ; (160 bytes) sprite attributes, copied to OAM by DMA
DEF wShadowOAMEnd          EQU $c0a0 ; end of wShadowOAM
DEF wBGPalettes            EQU $c100 ; (128 bytes) 8 BG palettes as the level or screen defines them
DEF wOBJPalettes           EQU $c180 ; (128 bytes) 8 OBJ palettes (slots handed out by AllocObjPalette)
DEF wBGPalettesOut         EQU $c200 ; (128 bytes) wBGPalettes after brightness, uploaded to the LCD
DEF wOBJPalettesOut        EQU $c280 ; (128 bytes) wOBJPalettes after brightness
DEF wRandomState           EQU $c300 ; (3 bytes) Random's seed, $ff $ff $f8 at power-on
DEF wFlowPointer           EQU $c303 ; (2 bytes) next command of the flow script (bank $0d), RunFlowScript
DEF wFlowArg1              EQU $c305 ; first argument of the current state: fade flags, song, wait timer (low)
DEF wFlowArg2              EQU $c306 ; second argument: fade brightness, wait timer (high)
DEF wFlowArg3              EQU $c307 ; third argument
DEF wFreeFlight            EQU $c309 ; test mode, never switched on: not 0 = Player_FreeFlight moves the Kong
DEF wSaveFile              EQU $c30a ; save file in use (0-2; 3 = the system record); its record is at sSaveFile0 + $40 * n
DEF wWorld                 EQU $c30b ; current world map (0-7), from the location table at $05:491e
DEF wMapLocation           EQU $c30c ; current location on the world map
DEF wLevel                 EQU $c30d ; current level number; also the location type at a shop
DEF wKongs                 EQU $c30e ; bit 0: Diddy leads (else DK), bit 1: the partner Kong is along, bit 3: riding an animal, bits 4-5: which (Rambi, Expresso, Enguarde, Winky)
DEF wMapFlags              EQU $c30f ; bits 0-2: set by the first visit to each shop: 0 Cranky (cleared again at a level clear), 1 Candy, 2 Funky, bit 3: King K. Rool's fake defeat has happened, bit 4: King K. Rool beaten (leaving the level plays Flow_Ending), bit 5: the file is at 101% (Cranky's Cabin then gives a special message), bit 6: a level was newly cleared, bit 7: flying with Funky's Flights (double speed, the barrel plane's sprite)
DEF wAnimalTokens          EQU $c310 ; (4 bytes) animal tokens held, one byte per animal; three start an animal bonus
DEF wAnimalTokensPending   EQU $c314 ; (4 bytes) animal tokens collected in this level, added to wAnimalTokens when it ends
DEF wBananas               EQU $c318 ; banana count (BCD); 100 give an extra life
DEF wBananasPending        EQU $c319 ; bananas collected but still flying to the counter
DEF wLives                 EQU $c31a ; lives (BCD); LoseLife takes it from 0 to $ff when the last one is lost: game over
DEF wLivesOver99           EQU $c31b ; extra lives beyond 99
DEF wLivesPending          EQU $c31c ; extra lives collected but not yet added
DEF wMusicTempoCounter     EQU $c31d ; music tempo accumulator; a carry is a music tick
DEF wMusicTempo            EQU $c31e ; added to wMusicTempoCounter every frame (from the song's tempo)
DEF wMusicTick             EQU $c31f ; bit 7 set on frames the music advances
DEF wMusicSweep            EQU $c320 ; NR10 value for the music (MusCmd_Sweep)
DEF wMusicBank             EQU $c323 ; ROM bank of the song playing
DEF wSong                  EQU $c324 ; song playing; PlaySong ignores a request for it
DEF wSFXQueue              EQU $c325 ; (4 bytes) sound effect to start on each of the four SFX slots, 0 = none (StartQueuedSFX)
DEF wVBlankTrampoline      EQU $c329 ; (3 bytes) jp to the VBlank handler of the current state
DEF wLCDTrampoline         EQU $c32c ; (3 bytes) jp to the LCD (STAT) handler
DEF wOldFarCallTrampoline  EQU $c32f ; (3 bytes) jp used by OldFarCall
DEF wFrameCounter          EQU $c332 ; (2 bytes) counts frames; wraps at $0e00 (one minute) into wPlayTimeMinutes
DEF wPlayTimeMinutes       EQU $c334 ; play time minutes (BCD)
DEF wPlayTimeHours         EQU $c335 ; play time hours (BCD)
DEF wMapColumnBuffer       EQU $c380 ; (64 bytes) tile and attribute pairs of the BG column to write (WriteScrollEdges)
DEF wMapRowBuffer          EQU $c3c0 ; (64 bytes) tile and attribute pairs of the BG row to write
DEF wObjectFreeList        EQU $c400 ; (64 bytes) stack of free object slot offsets (words)
DEF wObjectFreeCount       EQU $c440 ; number of entries in wObjectFreeList
DEF wHUDFlags              EQU $c441 ; panels to show: bit 0 lives, bit 1 bananas, bit 2 the item panel, bits 4-7 which item ($4x KONG letter, $5x bonus coin, $6x sticker, else the animal token); a collected item waits while bit 2 is still set
DEF wHUDState              EQU $c442 ; bit 0 lives, bit 1 bananas, bit 2 item panel: set while that panel is on screen
DEF wLevelFlags            EQU $c443 ; bit 0: paused, bit 1: leave the level, bit 2: game over, bit 3: on to another area (State_LoadLevel), bit 6: restart (State_EnterLevel), bit 4: pausing allowed, bit 5: leaving from the pause screen allowed, bit 7: three animal tokens collected
DEF wEntranceKind          EQU $c444 ; last byte of the entrance record; low nibble 2 = arrived by mine cart
DEF wLevelKind             EQU $c445 ; first byte of the level descriptor; bits 0-2 the level type (4 Stop & Go, 5 Loopy Lights, 6 flickering lights, 7 snowflakes), bits 4-6 the animal bonus
DEF wLevelTimer            EQU $c446 ; (2 bytes) per-level counter: Stop & Go and lights timers, mine cart fuel, animal bonus tokens, the text timer in shops
DEF wItemsInFlight         EQU $c448 ; collected items still flying to the HUD
DEF wLevelEntrance         EQU $c449 ; (2 bytes) pointer to the current LevelEntrance record (bank $04)
DEF wReturnEntrance        EQU $c44b ; (2 bytes) entrance to go back to when leaving a bonus level
DEF wShopExit              EQU $c44d ; shop result: $ff leave, $fe fly away (Funky's Flights); until then the step the talk has reached (Shop_Update)
DEF wShopState             EQU $c44e ; per shop: Candy's, 1 if this world's bonus coin is taken; Cranky's, hints given (5-8 pick the closing ones); Funky's, 0 = take the flight (Shop_Leave)
DEF wCameraPlayerX         EQU $c44f ; where the camera keeps the player across the screen
DEF wCameraPlayerY         EQU $c450 ; where the camera keeps the player down the screen
DEF wCameraShiftX          EQU $c451 ; (2 bytes) extra camera X offset, eased back to 0
DEF wCameraShiftY          EQU $c453 ; (2 bytes) extra camera Y offset, eased back to 0
DEF wCameraGroundY         EQU $c455 ; (2 bytes) height of the ground the player last stood on, followed by the camera
DEF wMapRowDest            EQU $c457 ; (2 bytes) BG map address of the row in wMapRowBuffer
DEF wMapColumnDest         EQU $c459 ; low byte of the BG map address of the column in wMapColumnBuffer; $ff = none
DEF wCameraRegion          EQU $c45b ; (16 bytes) camera region record (bank $06): left, right, top, bottom edges; while a map loads, its first word points to the map's regions
DEF wSpawnRangeX           EQU $c46b ; (4 bytes) left and right edge of the area objects spawn in
DEF wSpawnRangeY           EQU $c46f ; (4 bytes) top and bottom edge of the spawn area
DEF wDespawnRangeX         EQU $c473 ; (4 bytes) left and right edge of the area objects stay alive in
DEF wDespawnRangeY         EQU $c477 ; (4 bytes) top and bottom edge of that area
DEF wSnowflakes            EQU $c480 ; (128 bytes) snowflake positions (Snowflakes)
DEF wRasterTable           EQU $c500 ; (256 bytes) LYC and scroll values per screen split (world map)
DEF wMapKongFlags          EQU $c600 ; bit 1: the Kong faces left
DEF wMapScrollX            EQU $c601 ; world map scroll, in columns
DEF wMapScrollMax          EQU $c602 ; rightmost scroll of this world map
DEF wMapUnused_c603        EQU $c603 ; copied from the world map record, never read
DEF wMapNodes              EQU $c604 ; (2 bytes) pointer to the world map's node table (4 bytes a node: x, y, ...)
DEF wMapColumnToDraw       EQU $c606 ; next BG column DrawWorldMapColumn draws
DEF wMapLevelsCleared      EQU $c607 ; cleared levels counted by WorldMap_SetUpMarkers; picks the sign tiles
DEF wMapNode               EQU $c608 ; node the Kong stands at or walks to
DEF wMapKongXVel           EQU $c609 ; (2 bytes) X step per frame while walking (AddSignedWordTo24 onto wMapKongX)
DEF wMapKongX              EQU $c60b ; (3 bytes) Kong's X: fraction, then pixels (word)
DEF wMapKongYVel           EQU $c60e ; (2 bytes) Y step per frame while walking
DEF wMapKongY              EQU $c610 ; (3 bytes) Kong's Y: fraction, then pixels
DEF wMapPath               EQU $c613 ; (2 bytes) next byte of the path being walked ($ff ends it)
DEF wMapStepFrames         EQU $c615 ; frames left in the current step
DEF wMapNodeSong           EQU $c616 ; song of the node last entered; $ff after loading the map
DEF wTitlePalettes         EQU $ce00 ; (64 bytes) title BG palettes with the swaps for the current scroll applied
DEF wTitlePaletteSwaps     EQU $cf00 ; (96 bytes) palette swap list (scroll line, source*8, $80 | slot*8), $ff-terminated
DEF wTitleScrollY          EQU $cf60 ; title picture scroll, copied to rSCY
DEF wTitleTimer            EQU $cf61 ; frames left in the current step
DEF wTitleStep             EQU $cf62 ; step of the title sequence: fade in, wait, scroll, fade out...
DEF wTitleSwapPos          EQU $cf63 ; next swap RasterLCDHandler applies this frame
DEF wTitleSwapStart        EQU $cf64 ; first swap below the top of the screen
DEF wTitleBrightness       EQU $cf65 ; fade level of the title
DEF wTimerTrampoline       EQU $cff7 ; (3 bytes) jp to the timer interrupt handler
DEF wSerialTrampoline      EQU $cffa ; (3 bytes) jp to the serial interrupt handler
DEF wJoypadTrampoline      EQU $cffd ; (3 bytes) jp to the joypad interrupt handler
DEF wWRAMX                 EQU $d000 ; start of the switchable WRAM bank: map data (banks 1-3, 5-7), sound channels (bank 4), screen maps being loaded
DEF wMusicChannelActive    EQU $d01f ; WRAM bank 4: nonzero while music channel 1 plays; channels 2-4 are $100 apart
DEF wTextBuffer            EQU $d020 ; LoadTextString's output
DEF wMusicSweepActive      EQU $d039 ; WRAM bank 4: nonzero while channel 1 uses its own sweep
DEF wBonusesFound          EQU $d400 ; (256 bytes) WRAM bank 4: per level two words, bonuses found and their union (compared with LevelBonusMasks)
DEF wPlatforms             EQU $d500 ; (126 bytes) WRAM bank 4: platforms objects can stand on this frame
DEF wPlatformsNext         EQU $d57e ; (126 bytes) WRAM bank 4: platforms registered during this frame
DEF wPlatformsNextSize     EQU $d5fc ; bytes in wPlatformsNext
DEF wPlatformsCount        EQU $d5fd ; entries in wPlatforms
DEF wPlatformsNextCount    EQU $d5fe ; entries in wPlatformsNext
DEF wTileAnimBuffer        EQU $d800 ; (1024 bytes) WRAM bank 4: the animal bonus mask, tiles of animated objects

; Other uses of the same WRAM (ld h, $c5 and the like)
DEF wSpriteLayer0          EQU $c500 ; (256 bytes) in levels: sprites of layer 0 (front), merged into wShadowOAM
DEF wSpriteLayer1          EQU $c600 ; (256 bytes) in levels: layer 1
DEF wSpriteLayer2          EQU $c700 ; (256 bytes) in levels: layer 2 (back)
DEF wFreeObjPaletteSlots   EQU $c7a0 ; (8 bytes) in levels: OBJ palette slots not taken by the preload list (retail: $d680)
DEF wMapNodeState          EQU $c800 ; (256 bytes) on the world map: a byte per node, the marker drawn on it (0 = none); $ff ends the list
DEF wRareLogoBuffer        EQU $c800 ; (2048 bytes) while the Rare logo shows: tiles and map being built (bank $0d)
DEF wMapNodeExits          EQU $c900 ; (256 bytes) on the world map: a byte per node. Bits 4-7: buttons that lead out of it (as in hJoyHeld)
DEF wMapNodePaths          EQU $ca00 ; (256 bytes) on the world map: a byte per node, the paths drawn from it (WorldMap_GetPathBits)
DEF wSoundChannel1         EQU $d000 ; (256 bytes) WRAM bank 4: state of sound channel 1, music and its sound effect; 2-4 follow, $100 bytes apart
DEF wSoundChannel2         EQU $d100 ; (256 bytes) 
DEF wSoundChannel3         EQU $d200 ; (256 bytes) 
DEF wSoundChannel4         EQU $d300 ; (256 bytes) 
DEF wLevelObjStrings       EQU $d800 ; (2048 bytes) WRAM bank 4, in levels: 16 bytes per level object, copied by LoadLevelObjects (a banana string's rows)

; Front end (banks $F0-$FE): shared by the menus and Crosshair Cranky
DEF wFE_ShadowOAM          EQU $c000 ; (160 bytes) front end's sprite attributes, copied to OAM by FE_OAMDMA
DEF wFileSummaries         EQU $c400 ; (12 bytes) left by the main game (Save_ComputeSummaries): per file completion (word; bit 7 of the high byte: file in use), hours, minutes
DEF wFE_FarBank            EQU $c800 ; ROM bank FE_FarCopy, FE_FarReadWord/Byte and the HDMA helpers read from
DEF wFE_SavedSP            EQU $c801 ; (2 bytes) stack pointer kept while FE_UploadPalettes pops colours off the palette buffers
DEF wFE_GameSP             EQU $c803 ; (2 bytes) the main game's stack pointer, saved by FE_Enter
DEF wFE_Language           EQU $c805 ; 0 English, 1 German, 2 French, 3 Italian, 4 Spanish
DEF wFE_BGPalettes         EQU $c806 ; (64 bytes) front end's BG palettes as uploaded
DEF wFE_OBJPalettes        EQU $c846 ; (64 bytes) front end's OBJ palettes as uploaded
DEF wFE_StackTop           EQU $cff6 ; the front end's stack (FE_Enter)
DEF wFE_FadePalettes       EQU $da00 ; (128 bytes) palette colours being faded, as R, G, B bytes (FE_FadePaletteStep)
DEF wFE_SavedHRAM          EQU $df00 ; (128 bytes) the main game's HRAM, kept while the front end runs (FE_SaveHRAM)
DEF hFE_VBlankFlag         EQU $ff80 ; set to 1 by the front end's VBlank handlers; loops wait for it
DEF hFE_ROMBank            EQU $ff81 ; current ROM bank (far calls push and restore it)
DEF hFE_Scratch            EQU $ff82 ; (5 bytes) scratch shared by most routines: counts, fade steps, sprite numbers
DEF hFE_JoyInput           EQU $ff91 ; buttons newly pressed (FE_ReadJoypadPressed) or held (FE_ReadJoypadHeld)
DEF hFE_JoyHeld            EQU $ff92 ; buttons held
DEF hFE_JoyPrevious        EQU $ff93 ; buttons held the frame before
DEF hFE_RandomState        EQU $ff94 ; (4 bytes) FE_Random's state (FE_SeedRandom)
DEF hFE_Scratch2           EQU $ff98 ; (2 bytes) scratch: sprite position and attributes while placing sprites, box sizes
DEF hFE_FrameCounter       EQU $ff9a ; counts menu frames; seeds FE_Random when a game starts
DEF hFE_FarCallBank        EQU $ff9b ; bank FarCall_A_HL was asked for

; Front end: the menus (banks $F0-$F4)
DEF wFE_RingSize           EQU $c960 ; items on the current ring (2-5)
DEF wFE_RingAngle          EQU $c961 ; the ring's rotation, in steps from 0 to wFE_RingSteps - 1
DEF wFE_RingIcons          EQU $c962 ; (5 bytes) picture of each item
DEF wFE_RingLabels         EQU $c967 ; (5 bytes) label of each item
DEF wFE_RingItem           EQU $c96c ; item in front
DEF wFE_RingSteps          EQU $c96d ; steps in a full turn of the ring (the last byte of its RingTable record: 90 or 72)
DEF wFE_Ring               EQU $c96e ; current ring (RingTable index)
DEF wFE_ChosenFile         EQU $c96f ; save file picked to erase or copy to
DEF wFE_RingActions        EQU $c970 ; (5 bytes) action byte of each item (see the README)
DEF wFE_ParentRing         EQU $c975 ; ring B goes back to
DEF wFE_OptionSFX          EQU $c976 ; SFX option, toggled by ring action $10: 1 = sound effects off (sOptions bit 2)
DEF wFE_OptionDKBarrels    EQU $c977 ; DK Barrels option, ring action $12 (sOptions bit 0)
DEF wFE_OptionStarBarrels  EQU $c978 ; Star Barrels option, ring action $11 (sOptions bit 1)
DEF wFE_RingExtra          EQU $c979 ; picks the extra picture FE_DrawRingExtras draws
DEF wFE_FileInfoDigits     EQU $c97a ; (7 bytes) digits shown for a save file: completion and play time (FE_ReadSaveFileStatus)
DEF wFE_EntryMode          EQU $c981 ; how the front end was entered (d): 0 main menu, 1 language select, 2 Crosshair Cranky, 3 Cranky unlocked message
DEF wFE_EntryArg           EQU $c982 ; second entry argument (e)
DEF wFE_CopySource         EQU $c983 ; save file copied from
DEF wFE_CopyDest           EQU $c984 ; save file copied to
DEF wFE_SoundTestEffect    EQU $c986 ; sound effect picked in the sound test (0-71, SoundTestEffects index)
DEF wFE_StickerPage        EQU $c988 ; Sticker Book page (0-4, wrapping around)
DEF wFE_MenuChoice         EQU $c989 ; option chosen in a menu (3 = Are you sure?)
DEF wFE_GridMoves          EQU $c98a ; (4 bytes) item reached by up, down, left and right ($ff = none): Sticker Book and Make Flag keyboard
DEF wFE_GridCursor         EQU $c98e ; (2 bytes) cursor sprite position (x, y)
DEF wFE_GridCursorSize     EQU $c990 ; (2 bytes) cursor's width and height
DEF wFE_Sticker            EQU $c992 ; sticker selected
DEF wFE_StickerSlot        EQU $c993 ; slot of the selected sticker on the page
DEF wFE_StickersFound      EQU $c994 ; (4 bytes) a bit per sticker. FE_StickerBook sets them all; retail reads sStickersFound instead
DEF wFE_MenuCursor         EQU $c998 ; highlighted option of a menu or yes/no box
DEF wFE_MenuSize           EQU $c999 ; options in that menu
DEF wFE_MapCell            EQU $c99a ; (2 bytes) tile and attribute read by FE_GetMapCell
DEF wFE_StickerScroll      EQU $c99c ; Sticker Book scroll
DEF wFE_StickerText        EQU $c99d ; text shown for the sticker
DEF wFE_FilesUsed          EQU $c99e ; (3 bytes) nonzero for each save file in use
DEF wFE_FlagKey            EQU $c9a2 ; Make Flag keyboard key selected
DEF wFE_FlagLine           EQU $c9a3 ; banner line being typed (0 or 1)
DEF wFE_FlagLengths        EQU $c9a4 ; (2 bytes) characters typed on each line
DEF wFE_FlagLine1Pointer   EQU $c9a6 ; (2 bytes) printing position in line 1
DEF wFE_FlagLine2Pointer   EQU $c9a8 ; (2 bytes) printing position in line 2
DEF wFE_BannerLine1        EQU $c9aa ; (2 bytes) banner buffer position of line 1
DEF wFE_BannerLine2        EQU $c9ac ; (2 bytes) banner buffer position of line 2
DEF wFE_FlagLine1Char      EQU $c9ae ; character being printed on line 1 ($87 = end, $88 = start)
DEF wFE_FlagLine2Char      EQU $c9af
DEF wFE_Choice             EQU $c9b0 ; choice on a sideways menu: language, print darkness...
DEF wFE_BannerBorder       EQU $c9b2 ; border picked for the banner
DEF wFE_FlagText1          EQU $c9b3 ; (19 bytes) Make Flag line 1, ending in $87
DEF wFE_FlagText2          EQU $c9c6 ; (19 bytes) Make Flag line 2
DEF wFE_Unused_c9d7        EQU $c9d9 ; (2 bytes) cleared by FE_Main, never read
DEF wFE_VBlankTimerActive  EQU $c9db ; nonzero while wFE_VBlankTimer counts down
DEF wFE_AttrPass           EQU $c9dc ; VRAM bank FE_WriteScreen is writing
DEF wFE_AttrSource         EQU $c9dd ; (2 bytes) 
DEF wFE_Product            EQU $c9de ; (3 bytes) FE_Multiply16's result
DEF wFE_Multiplier         EQU $c9e2 ; (2 bytes) FE_Multiply16's operand
DEF wFE_ProductSign        EQU $c9e4 ; bit 7: negative result
DEF wFE_VBlankTimer        EQU $c9e5 ; (2 bytes) frames counted down by the VBlank handler
DEF wFE_Letter             EQU $c9e7 ; letter shown in Alphabet (0-$33)
DEF wFE_PrinterInitPacket  EQU $c9e8 ; (10 bytes) Game Boy Printer packets, built by FE_Printer_InitPackets
DEF wFE_PrinterPrintPacket EQU $c9f2 ; (14 bytes) 
DEF wFE_PrinterEmptyDataPacket EQU $ca00 ; (10 bytes) data packet of length 0: end of the picture
DEF wFE_PrinterDataHeader  EQU $ca0a ; (10 bytes) header of a data packet; starts out as the status request
DEF wFE_PrinterData        EQU $ca14 ; (640 bytes) 640 bytes of tile data for one data packet
DEF wFE_PrinterStatus      EQU $cc9e ; (2 bytes) the two status bytes the printer answered
DEF wFE_PrinterBusy        EQU $cca0 ; set while a packet is being sent
DEF wFE_PrintPalette       EQU $cca1 ; palette byte of the print command
DEF wFE_PrintDarkness      EQU $cca2 ; exposure byte of the print command (Make Flag darkness menu)
DEF wFE_PrintRows          EQU $cca3 ; tile rows left to send ($12 to start with, two a packet)
DEF wFE_PrintSheets        EQU $cca4 ; (2 bytes) print command: number of sheets, then the margins
DEF wFE_PrintTiles         EQU $cca7 ; (3 bytes) bank and address of the tiles being printed
DEF wFE_StickerPageRecord  EQU $ccaa ; (3 bytes) sticker page being printed: three bytes of its record
DEF wFE_PrinterRetries     EQU $ccad
DEF wFE_PrinterSending     EQU $ccae ; nonzero while the serial handler sends a packet
DEF wFE_PrinterPacketPos   EQU $ccaf ; (2 bytes) next byte of the packet being sent
DEF wFE_PrinterPacketLeft  EQU $ccb1 ; (2 bytes) bytes left in it
DEF wFE_PrinterError       EQU $ccb3 ; error found in the status (FE_Printer_DecodeStatus)
DEF wFE_PrinterErrorText   EQU $ccb4 ; (2 bytes) message shown for it
DEF wFE_PrinterErrorText2  EQU $ccb6 ; (2 bytes) 
DEF wFE_PrinterTickOn      EQU $ccb9 ; while set, FE_VBlank_Link sets wFE_PrinterTick every frame
DEF wFE_PrinterTick        EQU $ccba ; set by the VBlank handler while wFE_PrinterTickOn is set; the print loops wait on it
DEF wFE_PrintDelay         EQU $ccbb ; frames to wait between bands
DEF wFE_LinkResults        EQU $cf80 ; results the two Game Boys exchange after link Funky's Fishing
DEF wFE_ScreenBuffer       EQU $d000 ; (2048 bytes) WRAMX: the screen being built (attributes, tile numbers at +$400), banner pieces, score digits
DEF wFE_SavedState         EQU $d700 ; (1920 bytes) copy of $c800-$cf7f kept while a game is played (FE_SaveState)
DEF wFE_SavedBGMap         EQU $d800 ; (2048 bytes) copy of wFE_ScreenBuffer (FE_SaveBGMap)
DEF wFE_GradientColours    EQU $db00 ; (80 bytes) WRAMX bank 1: a colour per screen line 0-$4f; FE_STAT_Gradient writes it into BG palettes 0 and 2
DEF wFE_TargetPalettes     EQU $db50 ; (192 bytes) palette colours a fade steps towards, as R, G, B bytes
DEF wFE_GradientRGB        EQU $dc10 ; (120 bytes) the gradient's colours as R, G, B bytes (FE_UnpackPalettes), which fades scale and step
DEF wFE_GradientRGBTarget  EQU $dc88 ; (128 bytes) gradient colours a colour fade steps towards, as R, G, B bytes
DEF wFE_IRRole             EQU $dd1e ; 2 when this Game Boy starts the infrared exchange
DEF wFE_IRStatus           EQU $dd1f ; $aa: packet received; other values are errors (FE_IR_SetError)
DEF wFE_IRTimings          EQU $dd20 ; (4 bytes) pulse lengths measured at start-up for this CPU speed (FE_IR_Init)
DEF wFE_IRThreshold        EQU $dd24 ; length that tells a 1 from a 0
DEF wFE_IRPacket           EQU $dd25 ; (4 bytes) packet received: $37, kind, check bytes
DEF wFE_IRHeader           EQU $de29 ; (5 bytes) header of the packet sent: $5a, length, checksum
DEF wFE_SavedHRAMState     EQU $de80 ; (128 bytes) copy of the front end's own HRAM (FE_SaveState)
DEF hFE_LinkBuffer         EQU $ff9d ; (12 bytes) bytes exchanged by link cable (menu choices, scores)
DEF hFE_LinkPos            EQU $ffa9 ; low byte of the next byte to send
DEF hFE_LinkCount          EQU $ffaa ; bytes exchanged so far
DEF hFE_LinkRetries        EQU $ffab
DEF hFE_LinkRole           EQU $ffac ; $66 or $bb: which side of the link this Game Boy is
DEF hFE_LinkPartnerRole    EQU $ffad
DEF hFE_LinkGotByte        EQU $ffaf ; set by the serial handler when a byte arrives
DEF hFE_SerialDone         EQU $ffb0 ; set by the serial handlers when a transfer ends
DEF hFE_LinkPartnerFound   EQU $ffb1

; Crosshair Cranky (banks $F4, $FE)
DEF wCranky_OAMBuffer      EQU $cb00 ; (160 bytes) sprites built during the frame (Cranky_CopyOAMBuffer)
DEF wCranky_Game           EQU $cbb0 ; 0 Buddies Beware, 1 Barrel O'Kremlings, 2 Wanted, 3 Kremling Krackdown, 4 Kremlings and Kongs, 5 Galleon Gunner
DEF wCranky_CrosshairTarget EQU $cbb1 ; number of the target the crosshair is on (index into the game's 6-byte target records)
DEF wCranky_CrosshairTarget2 EQU $cbb2 ; only cleared here (retail: the other player's crosshair in link play)
DEF wCranky_TileBuffer     EQU $cbb3 ; sprite tile buffer in use (double-buffered)
DEF wCranky_AmmoIcon       EQU $cbb4 ; ammunition icon of this game
DEF wCranky_Mode           EQU $cbb5 ; 1 one player, 2 link play
DEF wCranky_SavedSP        EQU $cbb6 ; (2 bytes) stack pointer to return to when the game ends
DEF wCranky_Time           EQU $cbb8 ; time left
DEF wCranky_Barrels        EQU $cbb9 ; barrels or waves left (Barrel O'Kremlings, Kremling games)
DEF wCranky_DimLevel       EQU $cbba ; background dimming while paused
DEF wCranky_PauseItem      EQU $cbbb ; pause menu option highlighted
DEF wCranky_PauseFirstSprite EQU $cbbc ; (4 bytes) per pause item: OAM offset of its first sprite
DEF wCranky_PauseSpriteCount EQU $cbc0 ; (4 bytes) per pause item: how many sprites it has
DEF wCranky_PauseItems     EQU $cbc4 ; options on the pause menu
DEF wCranky_KongShown      EQU $cbc5 ; a Kong is on screen (Kremlings and Kongs)
DEF wCranky_ShotMask       EQU $cbc6 ; bit per target already hit
DEF wCranky_TargetCount    EQU $cbc7 ; targets drawn by Cranky_DrawTargets
DEF wCranky_TargetHits     EQU $cbc8 ; (8 bytes) hits on each target; 4 knocks it down
DEF wCranky_TargetTimers   EQU $cbd0 ; (8 bytes) 
DEF wCranky_SpawnRate      EQU $cbd8 ; per-game speed of spawning; raised as the game goes on
DEF wCranky_SpawnRate2     EQU $cbd9 ; second spawn parameter
DEF wCranky_Ammo           EQU $cbda ; shots left; A fires, B reloads
DEF wCranky_AmmoPicture    EQU $cbdb ; ammunition picture shown: 0 full, one more with every shot
DEF wCranky_ActorsUp       EQU $cbdc ; actors on screen
DEF wCranky_Score          EQU $cbdd ; (3 bytes) score, one decimal digit a byte, highest first
DEF wCranky_ScoreFlash     EQU $cbe0 ; (3 bytes) frames each score digit flashes after a change
DEF wCranky_TargetsUp      EQU $cbe3 ; bit per target standing
DEF wCranky_AmmoTile       EQU $cbe4 ; first tile of the ammunition icon
DEF wCranky_LivesLeft      EQU $cbe5 ; how many misses are left; the game is lost at 0
DEF wCranky_BuddyCounts    EQU $cbe6 ; (2 bytes) Buddies Beware: buddies spawned
DEF wCranky_Wanted         EQU $cbe8 ; (12 bytes) Wanted: the suspect, poster and spawn state
DEF wCranky_WantedRange    EQU $cbf4 ; Wanted: how many kinds the random suspects are picked from
DEF wCranky_CrosshairBlink EQU $cbf5 ; frames the crosshair blinks after a hit
DEF wCranky_ScreenBuffer   EQU $d000 ; (2048 bytes) WRAMX: background being built
DEF wCranky_ActorType      EQU $db00 ; (32 bytes) routine in Cranky_RunActors' table; 0 = free
DEF wCranky_ActorX         EQU $db20 ; (32 bytes) 
DEF wCranky_ActorY         EQU $db40 ; (32 bytes) 
DEF wCranky_ActorAnimFlags EQU $db60 ; (32 bytes) bit 1: animation runs backwards
DEF wCranky_ActorAnimSpeed EQU $db80 ; (32 bytes) added to wCranky_ActorAnimTimer every frame
DEF wCranky_ActorFrames    EQU $dba0 ; (32 bytes) frames in the animation
DEF wCranky_ActorAnimTimer EQU $dbc0 ; (32 bytes) a carry moves to the next frame
DEF wCranky_ActorFrame     EQU $dbe0 ; (32 bytes) current frame
DEF wCranky_ActorSprite    EQU $dc00 ; (32 bytes) first sprite picture of the animation
DEF wCranky_ActorAttr      EQU $dc20 ; (32 bytes) OAM attributes the actor is drawn with (FE_DrawSpriteAnim); bit 5 flips it to face the other way
DEF wCranky_ActorSpeed     EQU $dc40 ; (32 bytes) added to wCranky_ActorMoveTimer; a carry is one more step
DEF wCranky_ActorMoveTimer EQU $dc60 ; (32 bytes) 
DEF wCranky_ActorSteps     EQU $dc80 ; (32 bytes) whole steps a frame
DEF wCranky_ActorDir       EQU $dca0 ; (32 bytes) direction of movement (Cranky_MoveActorStep)
DEF wCranky_ActorTimer     EQU $dcc0 ; (32 bytes) frames to wait
DEF wCranky_ActorTarget    EQU $dce0 ; (32 bytes) target slot the actor stands at
DEF wCranky_ActorLink      EQU $dd00 ; (32 bytes) index of another actor this one spawned (Cranky_FindFreeActor), whose fields it changes later
DEF wCranky_ActorVar       EQU $dd20 ; (32 bytes) per-game use (Galleon Gunner)
DEF wCranky_ActorID        EQU $dd40 ; (32 bytes) id shared with the other Game Boy (wCranky_NextActorID)
DEF hCranky_Actor          EQU $ff9c ; actor being run; index into the wCranky_Actor arrays
DEF hCranky_LinkOut        EQU $ff9d ; (16 bytes) state sent to the other Game Boy
DEF hCranky_LinkIn         EQU $ffad ; (16 bytes) state received
DEF hCranky_LinkIn2        EQU $ffbd ; (16 bytes) second receive buffer
DEF hCranky_LinkPos        EQU $ffcd ; low byte of the next byte to send
DEF hCranky_LinkCount      EQU $ffce ; bytes left to send
DEF hCranky_LinkTimer      EQU $ffcf
DEF hCranky_LinkSending    EQU $ffd0
DEF hCranky_LinkGotByte    EQU $ffd1 ; set by the serial handler
DEF hCranky_LinkRole       EQU $ffd3 ; $66 or $bb
DEF hCranky_LinkMode       EQU $ffd4 ; link role: $66 or $bb; $66 in a one-player game
DEF hCranky_LinkReceivePos EQU $ffd6 ; (2 bytes) where the next packet goes
DEF hCranky_LinkDelay      EQU $ffd8

; Funky's Fishing (banks $50-$52)
DEF wFishing_OAMBuffer     EQU $c800 ; (160 bytes) sprites built during the frame (Fishing_CopyOAM)
DEF wFishing_LinkReadPos   EQU $c8a0 ; offset in wFishing_LinkBuffer of the next packet to read
DEF wFishing_LinkWritePos  EQU $c8a1 ; offset in wFishing_LinkBuffer where the next packet is stored
DEF wFishing_LinkTimeout   EQU $c8a2 ; frames left to wait for the other Game Boy ($1e)
DEF wFishing_PacketApplied EQU $c8a3 ; set to 1 when a packet from the other Game Boy has been applied; nothing reads it
DEF wFishing_TileBufferHalf EQU $c8a4 ; which half of the sprite tile buffer is streamed to VRAM by HDMA
DEF wFishing_PausePage     EQU $c8a5 ; pause menu page: 0 CONTINUE / QUIT, 1 QUIT? YES / NO
DEF wFishing_PauseLine     EQU $c8a6 ; line selected on that page (0 or 1)
DEF wFishing_PartnerPaused EQU $c8a9 ; the other player has paused
DEF wFishing_BGRGB         EQU $c9a0 ; (96 bytes) BG palettes as R, G, B bytes, for fades (Fishing_UnpackPalettes)
DEF wFishing_LinkBuffer    EQU $ca00 ; (256 bytes) ring of the last 16 packets received (wFishing_LinkReadPos, wFishing_LinkWritePos)
DEF wSerialHandlerAddr     EQU $cffb ; address part of wSerialTrampoline: Funky's Fishing writes $CB00 (Fishing_SerialHandler) here; the jp opcode before it is written by FE_WriteJumpSlot while the link is set up
DEF wFishing_BGPalettes    EQU $d800 ; (128 bytes) palettes a fade goes to: BG, then OBJ at $d880
DEF wFishing_OBJPalettes   EQU $d880 ; (128 bytes) 
DEF wFishing_OBJRGB        EQU $d900 ; (96 bytes) OBJ palettes as R, G, B bytes, for fades
DEF wFishing_InitArg       EQU $d960 ; (2 bytes) bc given to Fishing_Init
DEF wFishing_SeedPointer   EQU $d962 ; (2 bytes) de given to Fishing_Start: the address of bytes Fishing_InitRandom mixes into the random state
DEF wFishing_Product       EQU $d964 ; (4 bytes) Fishing_MultiplySigned and Fishing_Multiply16's result
DEF wFishing_Multiplier    EQU $d968 ; (2 bytes) 
DEF wFishing_ProductSign   EQU $d96a ; bit 7: negative
DEF wFishing_FrameCounter  EQU $d96c
DEF wFishing_RodX          EQU $d96d ; tip of the rod
DEF wFishing_RodY          EQU $d96e
DEF wFishing_HookX         EQU $d96f
DEF wFishing_HookY         EQU $d970
DEF wFishing_HookTargetX   EQU $d971 ; x of the rod's tip: 10 pixels beside wFishing_RodX
DEF wFishing_HookXSpeed    EQU $d972 ; (2 bytes) 
DEF wFishing_HookYSpeed    EQU $d974 ; (2 bytes) 
DEF wFishing_HookGoingLeft EQU $d976 ; 1 while the hook moves left towards wFishing_HookTargetX, 0 right
DEF wFishing_HookGoingUp   EQU $d977 ; 1 while the hook goes up, 0 down
DEF wFishing_HookState     EQU $d978 ; 0 while the hook rides on the rod, 1 once the line is cast and the hook moves on its own
DEF wFishing_Scroll        EQU $d979 ; (9 bytes) scroll positions and speeds of the water (Fishing_InitScroll; in HRAM in the retail game)
DEF wFishing_KongAnim      EQU $d982 ; (12 bytes) Donkey Kong's animation (Fishing_SetAnim): +8 x, +$a y
DEF wFishing_EnguardeAnim  EQU $d98e ; (12 bytes) the animation of Enguarde, whom he rides
DEF wFishing_HookAnim      EQU $d99a ; (12 bytes) the hook's animation
DEF wFishing_RodMove       EQU $d9a6 ; (2 bytes) a word Fishing_MoveRod moves the rod by while it is nonzero
DEF wFishing_FacingLeft    EQU $d9a8 ; 1 while they face left (animations $0c and 8), 0 right ($0d and 9)
DEF wFishing_RandomState   EQU $d9a9 ; (3 bytes) Fishing_RandomRange's state
DEF wFishing_JoyHeld       EQU $ddab ; buttons held (Fishing_ReadJoypad)
DEF wFishing_JoyPressed    EQU $ddac ; buttons newly pressed
DEF wFishing_Unused_dd73   EQU $ddaf ; (2 bytes) cleared by Fishing_Init, never read
DEF wFishing_LinkPauseIn   EQU $ddb1 ; set by a packet that starts with $bd: the other player has paused
DEF wFishing_PauseFade     EQU $ddb3
DEF wFishing_PauseTextPalettes EQU $ddb4 ; (2 bytes) object palettes of the pause text: 7, and 6 for the line selected
DEF wFishing_Unused_ded3   EQU $ddb6 ; (2 bytes) set by Fishing_InitPause, never read
DEF wFishing_ClockOn       EQU $ddb8 ; time limit in use; only ever cleared, so Fishing_CountDownClock never runs
DEF wFishing_ClockFrames   EQU $ddb9 ; (2 bytes) frames left
DEF wFishing_ClockOver     EQU $ddbb ; time is up; the game ends half a second later
DEF wFishing_ClockSeconds  EQU $ddbc ; BCD
DEF wFishing_ClockMinutes  EQU $ddbd ; BCD
DEF wFishing_ClockFrame    EQU $ddbe ; 60 to 0, then a second is taken off
DEF wFishing_ClockSteps    EQU $ddbf ; starts at 16, one less every wFishing_ClockStepLength frames
DEF wFishing_ClockStepLength EQU $ddc0 ; (2 bytes) 
DEF wFishing_ClockStepTimer EQU $ddc2 ; (2 bytes) 
DEF wFishing_PartnerState  EQU $ddc4 ; link play: the other player's state
DEF hFishing_LinkIn        EQU $ff8a ; (16 bytes) bytes arriving from the other Game Boy; Fishing_LinkStoreReceived copies them to wFishing_LinkBuffer
DEF hFishing_LinkOutA      EQU $ff9a ; (16 bytes) packet to send (Fishing_LinkSendState); checksum in its last word
DEF hFishing_LinkOutB      EQU $ffaa ; (16 bytes) second packet to send: one is built while the other is sent
DEF hFishing_LinkLength    EQU $ffba ; bytes in a packet ($10)
DEF hFishing_LinkPos       EQU $ffbb ; low byte of the address of the next byte to send or store
DEF hFishing_LinkLeft      EQU $ffbc ; bytes left
DEF hFishing_LinkRetries   EQU $ffbd
DEF hFishing_LinkFlags     EQU $ffbe
DEF hFishing_LinkBuffer    EQU $ffbf ; send buffer in use: 0 hFishing_LinkOutA, 1 hFishing_LinkOutB
DEF hFishing_SerialDone    EQU $ffc0 ; set by Fishing_SerialHandler
DEF hFishing_LinkRole      EQU $ffc2 ; b given to Fishing_Start: $ff one player, else the link side
DEF hFishing_LinkRole2     EQU $ffc3 ; $bb on one side of the link
DEF hFishing_PacketOK      EQU $ffc4 ; Fishing_LinkCheckPacket's result
DEF hFishing_ROMBank       EQU $ffc5 ; current ROM bank (Fishing_FarJump keeps it)
DEF hFishing_VRAMBank      EQU $ffc6 ; rVBK as last set
DEF hFishing_VBlankDone    EQU $ffc7
DEF hFishing_Scratch       EQU $ffc8 ; (6 bytes) scratch: numbers being compared, fish records, text
DEF hFishing_FarA          EQU $ffce ; a kept across a far jump: Fishing_FarJump reloads it, the far returns keep a in it
DEF hFishing_FarHL         EQU $ffcf ; (2 bytes) hl kept across a far jump (Fishing_FarJump reloads it)
DEF hFishing_RuntimeTemp   EQU $ffd1
DEF hFishing_OAMPos        EQU $ffd2 ; (2 bytes) next free entry in wFishing_OAMBuffer
DEF hFishing_TileCount     EQU $ffd4 ; sprite tiles to stream this frame
DEF hFishing_TileBufferPos EQU $ffd5 ; (2 bytes) next free byte in the sprite tile buffer ($d000)
DEF hFishing_SavedSP       EQU $ffd7 ; (2 bytes) stack pointer at Fishing_Start, restored by Fishing_Quit
DEF hFishing_SerialHold    EQU $ffd9 ; cleared by Fishing_Init and never set; while nonzero the serial handler would skip its handshake
DEF hFishing_Language      EQU $ffda ; c given to Fishing_Start

; The Hi-Score screen (bank $55; it also uses Funky's Fishing's HRAM, joypad and palettes)
DEF wHiScore_Loader        EQU $c800 ; (34 bytes) HiScore_InstallRuntime_Code is copied here and run: it installs the runtime
DEF wHiScoreRecord         EQU $dd75 ; (39 bytes) the table as saved: signature $48 $08, five entries of three letters and a 4-byte score, then the checksum (sum of the first $25 bytes)
DEF wHiScoreNames          EQU $dd9c ; (15 bytes) the five names, three letters each
DEF wHiScoreScores         EQU $ddab ; (20 bytes) the five scores, four bytes each, best first
DEF wHiScoreMoveBuffer     EQU $ddbf ; (15 bytes) entries moved down by HiScore_InsertScore
DEF wHiScoreDigits         EQU $ddce ; (40 bytes) the scores as digit tiles (HiScore_ScoresToTiles)
DEF wHiScoreNewName        EQU $ddf6 ; (3 bytes) name being entered ($fd = blank)
DEF wHiScoreNewRank        EQU $ddf9 ; place of the new score
DEF wHiScoreLetter         EQU $ddfa ; letter of the name being entered (0-2)

; Front-end code copied to RAM (FE_RAM_CODE)
DEF Cranky_FarCopySprites  EQU $cbf6
DEF FE_VBlank_MenuBody     EQU $ccbc
DEF FE_VBlank_Plain        EQU $ccfd
DEF FE_VBlank_Link         EQU $cd05
DEF FE_STAT_Gradient       EQU $cd45
DEF FE_STAT_Sound          EQU $cdd8
DEF FE_Serial_Printer      EQU $cddd
DEF FE_Serial_Handshake    EQU $cded
DEF FE_Serial_WaitForPartner EQU $ce2c
DEF FE_Serial_Flag         EQU $ce7e
DEF FE_PrinterSerial       EQU $ce85
DEF FE_PrinterSendByte     EQU $ceb1
DEF FE_FarCopyBankSwitchingRAM EQU $cef5

; Save RAM (SRAM bank 0)
DEF sWorkRAM               EQU $a000 ; (2048 bytes) cleared at power-on
DEF sLevelObjState         EQU $a800 ; (256 bytes) a byte per object of the level: bit 0 it is out, bit 1 don't bring it back, bit 2 opened or used, bits 4-7 set by the level's list
DEF sLevelObjX             EQU $a900 ; (512 bytes) x: 256 low bytes, then 256 high bytes
DEF sLevelObjY             EQU $ab00 ; (512 bytes) y, likewise
DEF sLevelObjInit          EQU $ad00 ; (512 bytes) pointer to its ObjInit list, or to its slot in wLevelObjStrings
DEF sSpawnGroupCount       EQU $af00 ; (256 bytes) a count per object: objects still out that belong to it (OBJ_SPAWN_GROUP)
DEF sSaveFile0             EQU $b000 ; (64 bytes) save file 1 (layout: SAVE_* in include/ram.inc)
DEF sSaveFile1             EQU $b040 ; (64 bytes) save file 2
DEF sSaveFile2             EQU $b080 ; (64 bytes) save file 3
DEF sLanguage              EQU $b0c0 ; language; the text bank is $10 + sLanguage. First byte of the fourth record (retail keeps the language in WRAM)
DEF sOptions               EQU $b0c1 ; read by Save_MarkLevelCleared only (bit 2 DK Barrels, bit 3 Star Barrels mode); nothing writes it
DEF sTitlePicture          EQU $b0c2 ; title screen picture (0-3), advanced after the language select at every power-on; 2 and 3 are the same picture
DEF sObjPaletteSlots       EQU $b700 ; (128 bytes) OBJ palette slot of each preloaded palette (retail: wObjPaletteSlots)
DEF sObjPalettes           EQU $b800 ; (512 bytes) copy of the 64 object palettes, made by PreloadObjPalettes (retail reads them from ROM)

; Save file record fields (sSaveFile0-2, $40 bytes each)
DEF SAVE_LEVELS            EQU $00 ; a byte per level: bits 0-2 cleared (per wGameModeBit), bit 3 first cleared with Diddy leading, bit 4 every bonus found, bit 5 sticker taken; bit 6 of the byte numbered by a world: its bonus coin taken
DEF SAVE_HOURS             EQU $30 ; play time
DEF SAVE_MINUTES           EQU $31
DEF SAVE_WORLD             EQU $32 ; world reached, one byte per game mode
DEF SAVE_BONUS_COINS       EQU $35 ; bonus coins collected
DEF SAVE_CHECKSUM          EQU $3e ; word over bytes $00-$3d, seeded with $aa55 (Save_Checksum)

; HRAM
DEF hJoyHeld               EQU $ff80 ; buttons held (bit 0 A, 1 B, 2 Select, 3 Start, 4-7 Right Left Up Down)
DEF hJoyPressed            EQU $ff81 ; buttons pressed this frame
DEF hJoyUsed               EQU $ff82 ; buttons the player code has acted on; a bit clears when the button is let go
DEF hVBlankDone            EQU $ff83 ; set by DoOAMDMA; the main loop waits for it
DEF hGameState             EQU $ff84 ; low byte of the current state's entry in the jump table at $0301
DEF hMapBlockBank          EQU $ff85 ; ROM bank of the map's blocks (the next bank holds the rest)
DEF hMapTerrainBank        EQU $ff86 ; ROM bank of the map's terrain shapes (GetTerrainUnderObject)
DEF hMapBlockRow           EQU $ff87 ; offset of the tile row or column inside a block while drawing
DEF hMapFlags              EQU $ff88 ; bit 0: vertical level, bit 1: map has the extra layers in WRAM 5-7, bit 7: camera held still
DEF hCameraX               EQU $ff89 ; (2 bytes) camera position, copied to rSCX
DEF hCameraY               EQU $ff8b ; (2 bytes) copied to rSCY
DEF hCameraMinX            EQU $ff8d ; (2 bytes) camera region edges (SetCameraRegion)
DEF hCameraMinY            EQU $ff8f ; (2 bytes) 
DEF hCameraMaxX            EQU $ff91 ; (2 bytes) 
DEF hCameraMaxY            EQU $ff93 ; (2 bytes) 
DEF hScratch2              EQU $ff95 ; (2 bytes) scratch: HUD item bits, banana bunch positions
DEF hSpriteY               EQU $ff97 ; (2 bytes) screen position of the sprite frame being drawn
DEF hSpriteX               EQU $ff99 ; (2 bytes) 
DEF hSpriteAttr            EQU $ff9b ; OAM attributes of the frame being drawn; also scratch
DEF hScratch3              EQU $ff9c ; scratch
DEF hSpriteFrame           EQU $ff9d ; (2 bytes) frame being drawn
DEF hSpriteLayerPos        EQU $ff9f ; fill position in the sprite layer buffer
DEF hSpriteLayerHigh       EQU $ffa0 ; high byte of that buffer ($c5-$c7)
DEF hSpriteBufferPhase     EQU $ffa1 ; flips every frame: bit 0 picks the VRAM bank of sprite tiles
DEF hSpriteLayerFill       EQU $ffa2 ; (3 bytes) bytes used in each sprite layer buffer ($c500, $c600, $c700)
DEF hSpriteTileSpace       EQU $ffa5 ; sprite tile slots still free this frame, from $60 down; a frame's tiles go by HDMA to $8000 + 16 x the new value
DEF hObjectRunMask         EQU $ffa6 ; RunObjects runs the objects whose OBJ_FLAGS share a bit with this
DEF hContactMask           EQU $ffa7 ; mask of the contact check in progress (CheckPlayerContact's a); a touch handler that sets OBJ_COLLISION sets it too, and Enemy_HandleContact clears bit 2
DEF hScratch               EQU $ffa8 ; (8 bytes) scratch: contact and terrain checks, bonus games
DEF hContactObject         EQU $ffb0 ; (2 bytes) slot of the object touching the player
DEF hTempX                 EQU $ffb2 ; (2 bytes) scratch position, e.g. where SpawnObjectDigits puts digits
DEF hTempY                 EQU $ffb4 ; (2 bytes) 
DEF hTempX2                EQU $ffb6 ; (2 bytes) 
DEF hSavedSlot             EQU $ffb8 ; (2 bytes) object slot kept across a call
DEF hTerrainTemp           EQU $ffbd ; (3 bytes) GetTerrainUnderObject's scratch
DEF hFreeObjPalettes       EQU $ffc1 ; OBJ palette slots left (AllocObjPalette)
DEF hPlatformsCount        EQU $ffc2 ; platforms in wPlatforms
DEF hPlatformsNextCount    EQU $ffc3 ; platforms registered so far for the next frame
DEF hSplitTop              EQU $ffc4 ; screen line where the shop's text box starts ($ff = none)
DEF hSplitBottom           EQU $ffc5 ; line where it ends
DEF hSplitTarget           EQU $ffc6 ; line the box slides to
DEF hTextLines             EQU $ffc7 ; lines LoadTextString wrote
DEF hSplitSCY              EQU $ffc8 ; rSCY inside the text box
DEF hShopTextScroll        EQU $ffc9 ; pixels left to scroll the dialogue text up (8 a line); hSplitSCY follows
DEF hRasterPos             EQU $ffca ; next entry of wRasterTable (world map)
DEF hMapSCX                EQU $ffcb ; world map rSCX, set at VBlank
DEF hOAMDMA                EQU $ffcc ; (8 bytes) OAMDMARoutine, copied here at power-on; call with a = $c0

ENDC
