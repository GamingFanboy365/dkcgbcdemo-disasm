"""Routine names (step 3 of the plan). (bank, address) -> name.

Added bank by bank after reading each routine; hints.NAMES (older names)
and the names tools/autonames.py derives from ROM tables are merged with
these by tools/emit.py (hints.NAMES wins, then this file).
"""

NAMES = {
    # bank $00
    (0x00, 0x004B): "EmptyInterrupt",
    (0x00, 0x00A1): "SetDoubleSpeed",
    (0x00, 0x00BC): "SetNormalSpeed",
    (0x00, 0x00F0): "Vector_UpdateSound",
    (0x00, 0x00F3): "Vector_PlaySong",
    (0x00, 0x0252): "DoOAMDMA",
    (0x00, 0x025C): "SimpleVBlankHandler",
    (0x00, 0x0395): "Random",
    (0x00, 0x03C2): "FarHDMACopy",
    (0x00, 0x03D2): "HDMACopy",
    (0x00, 0x04A0): "GetBitMask",
    (0x00, 0x04C6): "Decompress",
    (0x00, 0x06AA): "LCDSplitHandler",
    (0x00, 0x0720): "LoadTextString",
    (0x00, 0x078B): "WriteScrollEdges",
    (0x00, 0x07F3): "UpdateMapScroll",
    (0x00, 0x0834): "LoadMapColumn",
    (0x00, 0x0904): "LoadMapRow",
    (0x00, 0x09F1): "LoadMapColumn_Vertical",
    (0x00, 0x0ADC): "LoadMapRow_Vertical",
    (0x00, 0x0C39): "DrawMapScreen",
    (0x00, 0x0C79): "DrawMapArea",
    (0x00, 0x0D39): "DrawMapArea_Vertical",
    (0x00, 0x0DF2): "SetMapCell",
    (0x00, 0x0EE6): "LoadCommonSpriteTiles",
    (0x00, 0x0F37): "ResetOAMBuffers",
    (0x00, 0x0F43): "ClearOAM",
    (0x00, 0x0F57): "BuildOAM",
    (0x00, 0x0F76): "AnimateSpriteTiles",
    (0x00, 0x0FA7): "CopyOAMBuffersForward",
    (0x00, 0x1010): "CopyOAMBuffersBackward",
    (0x00, 0x108C): "DrawSpriteFrame",
    (0x00, 0x12C7): "AnimateObject",
    (0x00, 0x138B): "DrawObject",
    (0x00, 0x164E): "DrawRope",
    (0x00, 0x1719): "GetObjectScreenPos",
    (0x00, 0x1722): "GetObjectScreenPos_Camera",
    (0x00, 0x1751): "GetObjectScreenPos_Fixed",
    (0x00, 0x1802): "LoadLevelObjects",
    (0x00, 0x184E): "GetLevelObjStringSlot",
    (0x00, 0x1866): "SpawnLevelObjects",
    (0x00, 0x19D1): "MarkObjectSpawnDone",
    (0x00, 0x19DD): "DeleteObjectForGood",
    (0x00, 0x19E2): "DeleteObject",
    (0x00, 0x1A20): "UpdateSpawnWindow",
    (0x00, 0x1AD4): "SpawnObjectsOnScroll",
    (0x00, 0x1D69): "AddSignedWordTo24",
    (0x00, 0x1D7D): "WorldMapFrameTasks",
    (0x00, 0x1D8E): "WorldMapVBlankHandler",
    (0x00, 0x1DB8): "WorldMapLCDHandler",
    (0x00, 0x1EF8): "DrawWorldMapColumn",
    (0x00, 0x2040): "GetWorldMapColumnToDraw",
    (0x00, 0x2061): "InitWorldMapGraphics",
    (0x00, 0x2079): "AnimateWorldMapTiles",
    (0x00, 0x20C7): "DrawWorldMapScreen",
    (0x00, 0x2147): "CopyWorldTileMap",
    (0x00, 0x2164): "GetWorldMapScrollTarget",
    (0x00, 0x2186): "UpdateWorldMapScroll",
    (0x00, 0x2277): "UpdateWorldMapSprites",
    (0x00, 0x2299): "UpdateCameraRegion",
    (0x00, 0x2369): "GetCameraRegionEdge",
    (0x00, 0x237B): "SetCameraRegion",
    (0x00, 0x23D0): "GetTerrainUnderObject",
    (0x00, 0x25BC): "RasterVBlankHandler",
    (0x00, 0x25D9): "RasterLCDHandler",
    (0x00, 0x28F7): "InitPlayerObject",
    (0x00, 0x2B13): "InitCamera",
    (0x00, 0x2B34): "GetCameraTargetX",
    (0x00, 0x2B65): "GetCameraTargetY",
    (0x00, 0x035B): "CopyScreenTileMap",
    (0x00, 0x03E9): "LoadTileset",
    (0x00, 0x0442): "LoadScreen",
    (0x00, 0x2DD6): "LoadOBJPalettesInHBlank",
    (0x00, 0x2F50): "InitSound",
    (0x00, 0x2F7F): "IsMusicPlaying",
    (0x00, 0x2F8F): "CheckChannelSFX",
    (0x00, 0x2F9C): "StartSFX",
    (0x00, 0x2FCA): "UpdateSFXChannel",
    (0x00, 0x36E3): "ResetSoundHardware",
    (0x00, 0x36F4): "LoadWavePattern",
    (0x00, 0x390D): "RunFlowScript",
    (0x00, 0x39C3): "NegateObjectWord",
    (0x00, 0x39CC): "ApplyVelocity",
    (0x00, 0x39D2): "ApplyXVelocity",
    (0x00, 0x39EF): "UndoVelocity",
    (0x00, 0x39F5): "UndoXVelocity",
    (0x00, 0x39FA): "UndoYVelocity",
    (0x00, 0x3A12): "UpdateVelocity",
    (0x00, 0x3ACD): "DespawnIfOutOfRange",
    (0x00, 0x3B4B): "GetOffsetFromSpawnX",
    (0x00, 0x3B66): "GetOffsetFromSpawnY",
    (0x00, 0x3B81): "CheckRangeLimit",
    (0x00, 0x3B97): "TurnAtRangeLimit",
    (0x00, 0x3BB9): "TurnAtRangeLimitX",
    (0x00, 0x3BC8): "GetPlayerDistanceX",
    (0x00, 0x3BE1): "MoveTowardsX",
    (0x00, 0x3C07): "MoveTowardsY",
    (0x00, 0x3FD5): "RestoreBankAndReturn",
    # most-called helpers in the object banks
    (0x09, 0x4401): "CheckPlayerContact",      # object vs player, using Hitboxes; result in [$ffa7]
    (0x09, 0x67B2): "SetPlayerAnimation",      # a = animation number (+1 entry for the second Kong, [$c30f] bit 0)
    (0x0A, 0x4063): "SaveObjectPosition",      # x, y and two terrain bytes to [$ffb2]-[$ffb7]
    (0x0A, 0x4086): "MoveObjectToSavedPosition",
    # objects (banks $08-$0A): start handlers named after the object, identified
    # from their sprites; states by what the code does
    (0x08, 0x4028): "Obj_Idle",
    (0x08, 0x402E): "Obj_Animate",
    (0x08, 0x4034): "Obj_AnimateAndDespawn",
    (0x08, 0x403D): "Obj_MoveAndAnimate",
    (0x08, 0x4046): "Obj_FallThenIdle",
    (0x08, 0x4067): "Obj_FallThenAnimate",
    (0x09, 0x717E): "Obj_Patrol",
    (0x09, 0x5009): "PlayerRambi",
    (0x09, 0x51AF): "PlayerExpresso",
    (0x09, 0x536E): "PlayerEnguarde",
    (0x09, 0x5451): "PlayerWinky",
    (0x0A, 0x41E9): "VeryGnawty",              # also Really Gnawty (ReallyGnawty_Init)
    (0x0A, 0x47B4): "BossDefeated",            # a beaten boss falls; then the giant banana
    (0x0A, 0x4458): "MasterNecky",             # also Master Necky Snr (MasterNeckySnr_Init)
    (0x0A, 0x4659): "QueenB",
    (0x0A, 0x4B57): "KingKRool",
    (0x0A, 0x5529): "KongLetter",
    (0x0A, 0x561B): "DKBarrel_Wait",
    (0x0A, 0x5649): "DKBarrel2",
    (0x0A, 0x5791): "RunKritterScript",
    (0x0A, 0x5852): "Kritter_Walk",
    (0x0A, 0x5969): "Kritter_Jump_Loop",
    (0x0A, 0x59D2): "Zinger_Move_Loop",
    (0x0A, 0x5A0E): "Zinger_Move2_Loop",
    (0x0A, 0x5A46): "Zinger_Patrol",
    (0x0A, 0x5AA6): "RunNeckyScript",
    (0x0A, 0x5B11): "Necky_ThrowNuts",
    (0x0A, 0x5B2F): "Necky_Throw",
    (0x0A, 0x61A8): "Necky_Fly",
    (0x0A, 0x61B4): "Necky_FlyPatrol",
    (0x0A, 0x5EB5): "Army",
    (0x0A, 0x5FFE): "Bitesize_Wave_Loop",
    (0x0A, 0x60F5): "RunClamboScript",
    (0x0A, 0x6191): "Clambo",
    (0x0A, 0x66ED): "RunMankyKongScript",
    (0x0A, 0x67A0): "MankyKong",
    (0x0A, 0x6861): "RunCroctopusScript",
    (0x0A, 0x6909): "Croctopus",
    (0x0A, 0x6AAA): "Millstone_Roll",
    (0x0A, 0x6AC2): "Millstone_UpdateRider",
    (0x0A, 0x6AFE): "RunMillstoneScript",
    (0x0A, 0x6B9A): "Millstone_Wait",
    (0x0A, 0x6BC9): "Millstone_Move",
    (0x0A, 0x6DFA): "ExtraLifeBalloon",
    # bosses: the shared routines are named after the first fight that uses
    # them; each fight's initialiser list (spawned by its level) sets the
    # palette and how many hits are already counted
    (0x0E, 0x46F8): "VeryGnawty_Init",
    (0x0E, 0x4704): "ReallyGnawty_Init",
    (0x0E, 0x4710): "QueenB_Init",
    (0x0E, 0x4746): "MasterNecky_Init",
    (0x0E, 0x4752): "MasterNeckySnr_Init",
    (0x0E, 0x475E): "DumbDrum_Init",
    (0x0A, 0x4334): "VeryGnawty_Hit",
    (0x0A, 0x5166): "GiantBanana",
    (0x09, 0x47F9): "QueenB_Touch",              # counts barrel hits
    # identified with a set of labelled DKC GBC sprites
    (0x09, 0x400D): "GroundEnemy",
    (0x09, 0x4026): "DroppedEnemy",
    (0x0A, 0x5A75): "Klump_Recoil",
    (0x0A, 0x6566): "Krusha2",
    (0x0A, 0x60B2): "Squidge",
    (0x0A, 0x65F8): "MiniNecky",
    (0x0A, 0x67A9): "MankyKong_Throw",
    (0x09, 0x7CD8): "AnimalCrate",
    (0x0A, 0x620C): "Elevator",
    # object states
    (0x0A, 0x6C75): "RunBlackDrumScript",
    (0x0A, 0x6CFC): "BlackDrum_Wait",            # runs the spawn script once enemies are gone and the player is near
    (0x09, 0x401A): "GroundEnemy_Walk",
    (0x0A, 0x4B9C): "KingKRool_Wait",
    (0x0A, 0x4BC4): "KingKRool_Throw",
    (0x0A, 0x4C95): "KingKRool_WaitForCrown",
    (0x0A, 0x4CBE): "KingKRool_Animate",
    (0x0A, 0x5087): "Crownerang",                # flies out, then back (Crownerang_Return)
    (0x0A, 0x50A2): "Crownerang_Return",
    (0x0A, 0x61E0): "Klaptrap_Walk",             # jumps when the player presses A
    (0x0A, 0x44D3): "MasterNecky_Enter",
    (0x0A, 0x6840): "MankyBarrel_Rolling",
    (0x09, 0x609A): "PlayerEnguarde_UpDown",
    (0x0A, 0x4693): "QueenB_Fly",
    (0x0A, 0x47E3): "QueenB_SetSpeed",           # from ObjXVelTable_0a_481d
    (0x0A, 0x46CE): "QueenB_Hit",
    (0x0A, 0x470E): "QueenB_HitRise",
    (0x0A, 0x4310): "VeryGnawty_Recoil",
    (0x09, 0x7238): "BarrelCannon_Idle",
    (0x09, 0x75B3): "BarrelCannon_SetFrame",     # FrameTable_08_5522
    (0x09, 0x7617): "BarrelCannon_Move",
    (0x0A, 0x6972): "StopGoBarrel",              # STOP or GO frame and palette by the timer at $c446
    (0x0A, 0x69D9): "OnOffBarrel",               # ON or OFF frame by the same timer
    (0x09, 0x70ED): "Tire",
    (0x09, 0x76E9): "ClamboPearl",               # thrown by Clambo's script (ObjInit_0a_6542)
    (0x0A, 0x50B5): "Cannonball",
    (0x09, 0x6770): "SetPlayerPalette",          # a = palette number (1 DK, 2 Diddy, 3 Rambi, $0d Expresso, $12 Enguarde, $10 Winky)
    # states named with the emulator harvest (tools/emu/observed_handlers.txt gives the order)
    (0x0A, 0x421F): "VeryGnawty_Hop",  # waits, then jumps (height from ObjYVelTable by hits taken)
    (0x0A, 0x42C7): "VeryGnawty_Land",
    (0x0A, 0x4370): "VeryGnawty_AngryHop",  # after a hit: hops towards the player
    (0x0A, 0x43E3): "VeryGnawty_AngryLand",
    (0x0A, 0x44FC): "MasterNecky_Spit",  # throws a nut
    (0x0A, 0x4587): "MasterNecky_AfterSpit",
    (0x0A, 0x45D5): "MasterNecky_Pause",
    (0x0A, 0x45E7): "MasterNecky_Withdraw",  # the head pulls back (after spitting or being hit)
    (0x0A, 0x4727): "QueenB_Charge",  # after a hit: flies at the player
    (0x0A, 0x4864): "DumbDrum_BeginRound",  # drops to make = rounds done + 1
    (0x0A, 0x488B): "DumbDrum_AimAtPlayer",
    (0x0A, 0x48B7): "DumbDrum_Hover",
    (0x0A, 0x48E7): "DumbDrum_Pause",
    (0x0A, 0x48FD): "DumbDrum_Drop",
    (0x0A, 0x4927): "DumbDrum_Rise",  # back to AimAtPlayer until the drops are done
    (0x0A, 0x494C): "DumbDrum_BeginSpawn",
    (0x0A, 0x4971): "DumbDrum_Descend",
    (0x0A, 0x4993): "DumbDrum_SpawnEnemies",  # from ObjInitTable_0a_4a47
    (0x0A, 0x4AF5): "DumbDrum_Leave",
    (0x0A, 0x4B0B): "DumbDrum_WaitForEnemies",  # next round when they are beaten; destroyed after the fifth
    (0x0A, 0x4CD0): "KingKRool_BeginRuns",  # after a hit: number of runs by hits taken
    (0x0A, 0x4D36): "KingKRool_RunPause",
    (0x0A, 0x4D58): "KingKRool_Run",  # speeds from WordTable_0a_4e04
    (0x09, 0x724A): "BarrelCannon_Loaded",  # the player is inside: count down, then pick the next state by type
    (0x09, 0x727D): "BarrelCannon_TurnToAim",  # towards the direction in OBJ_VAR_32's low nibble
    (0x09, 0x72DC): "BarrelCannon_Fire",
    (0x09, 0x742A): "BarrelCannon_AfterFire",
    (0x09, 0x7456): "BarrelCannon_Cooldown",
    (0x09, 0x7476): "BarrelCannon_TurnBack",  # to the rest direction (OBJ_VAR_32's high nibble)
    (0x09, 0x74B5): "BarrelCannon_AutoRotate",  # OBJ_VAR_3C bit 5: keeps turning with the player inside
    (0x09, 0x750D): "BarrelCannon_SwingForward",  # OBJ_VAR_3C bit 6: swings until A is pressed
    (0x09, 0x754E): "BarrelCannon_SwingBack",
    (0x09, 0x7919): "Rockkroc_Run",  # while the Stop/Go timer runs, curls up
    (0x09, 0x7946): "Rockkroc_CurledUp",
    (0x09, 0x797A): "Rockkroc_Uncurl",
    (0x0A, 0x5551): "KongLetter_FlyUp",
    (0x0A, 0x5567): "KongLetter_Collected",
    (0x0A, 0x56D6): "DKBarrel_Open",
    (0x0A, 0x5873): "Kritter_WalkTimed",  # script command 2
    (0x0A, 0x5888): "Kritter_JumpStart",  # script command 3
    (0x0A, 0x58E6): "Kritter_Jumping",
    (0x0A, 0x5F2B): "Army_Idle",
    (0x0A, 0x5F81): "Army_Roll",
    (0x0A, 0x6559): "Krusha_Walk",
    (0x0A, 0x660D): "MiniNecky_Hover",
    (0x0A, 0x668C): "MiniNecky_Swoop",
    (0x0A, 0x662D): "MiniNecky_Spit",
    (0x0A, 0x6932): "Croctopus_WaitForPlayer",
    (0x0A, 0x6923): "Croctopus_Chase",
    (0x0A, 0x691A): "Croctopus_Stopped",
    (0x0A, 0x6E41): "ExtraLifeBalloon_FlyUp",
    (0x0A, 0x6E65): "ExtraLifeBalloon_Count",
    # the player's states (handler of object slot 0), checked with scripted input in mGBA
    (0x09, 0x494C): "Player_EnterLevel",
    (0x09, 0x4ACB): "Player_OnGround",  # stand, walk; A jumps, B rolls, Down crouches
    (0x09, 0x4CCD): "Player_InAir",
    (0x09, 0x4DE9): "Player_Roll",  # B; keeps rolling while B and a direction are held
    (0x09, 0x4EB1): "Player_Crawl",  # on terrain with OBJ_TERRAIN_B bit 4 (a low ceiling): walk on hands and knees (animation $1c)
    (0x09, 0x4F13): "Player_RollPause",  # a roll that ends within the roll cooldown (OBJ_VAR_36) stops the Kong for 10 frames
    (0x09, 0x4F5F): "Player_Swim",
    (0x09, 0x5655): "Player_Launched",  # shot from a barrel cannon; levels also start in this state
    (0x09, 0x5B23): "Player_InBarrelCannon",  # follows the cannon object in OBJ_VAR_33
    (0x09, 0x590C): "Player_OnRope",
    (0x09, 0x6398): "Player_MineCartJump",
    (0x09, 0x55DE): "Player_Defeated_Fall",  # waits to land and for the jingle to end
    (0x09, 0x563A): "Player_Defeated_Exit",  # the other Kong takes over, or the level ends
    (0x09, 0x6600): "Player_ExitAfterJingle",  # warps to the entrance in [$c44b]
    (0x09, 0x5118): "PlayerRambi_InAir",
    (0x09, 0x52B7): "PlayerExpresso_InAir",
    (0x09, 0x52FE): "PlayerExpresso_Flap",
    (0x09, 0x5559): "PlayerWinky_InAir",
    (0x09, 0x4D1B): "Player_Crouch",  # Down
    (0x09, 0x4D62): "Player_HandSlap",  # Down + B
    # --- bonus room games (bank 8) and their touch handlers (bank 9)
    (0x08, 0x442D): "SpellBonus_Main",
    (0x08, 0x44E4): "SpellBonus_Item_Circle",
    (0x08, 0x452B): "SpellBonus_Item_WinPause",
    (0x08, 0x4549): "SpellBonus_Item_Gather",  # back to the centre, then removed
    (0x09, 0x4520): "SpellBonus_CheckTouch",
    (0x09, 0x453A): "SpellBonus_Letter_Touch",
    (0x09, 0x457B): "SpellBonus_BlueBanana_Touch",  # reverses the direction of the circle
    (0x09, 0x458E): "SpellBonus_GreenBanana_Touch",  # speeds the circle up
    (0x08, 0x4643): "MatchBonus_Item_Cycle",
    (0x08, 0x46BE): "MatchBonus_Item_Stopped",
    (0x08, 0x470F): "MatchBonus_Item_FlyTogether",
    (0x09, 0x45A8): "MatchBonus_Item_Touch",
    (0x08, 0x47DD): "ShuffleBonus_Shuffle",
    (0x08, 0x4453): "ShuffleBonus_WaitForChoice",
    (0x08, 0x484D): "ShuffleBonus_Spot",
    (0x09, 0x4636): "ShuffleBonus_Spot_Touch",
    (0x08, 0x4925): "StompBonus_Main",
    (0x08, 0x4965): "StompBonus_Klaptrap_Walk",
    (0x08, 0x4AA3): "StompBonus_Bananas",
    (0x09, 0x4674): "StompBonus_Klaptrap_Touch",
    (0x09, 0x46C6): "StompBonus_Bananas_Touch",
    (0x08, 0x4B09): "SetObjectPalette",
    (0x08, 0x4BA3): "BonusCoin_FlyToHUD",
    (0x08, 0x4BC5): "BonusCoin_Count",
    (0x09, 0x46E5): "BonusCoin_Touch",
    # --- walls, entrances and exits
    (0x08, 0x506B): "OpenedWall",  # applies its map patch when the level flag in OBJ_VAR_35 is set
    (0x08, 0x509F): "BreakableWall",  # opened by a thrown barrel; then an Entrance
    (0x09, 0x7784): "BreakableWall_Touch",
    (0x08, 0x50F9): "Entrance",  # doorway to another area (OBJ_VAR_2E-31: entrance to use)
    (0x08, 0x5147): "Entrance_WaitForSound",
    (0x08, 0x5164): "Entrance_BananaHoard",  # doorway at the start of Jungle Hijinxs: once Gang-Plank Galleon (level $29) is cleared, it leads to DK's banana hoard (LevelEntrance_BananaHoard)
    (0x09, 0x782C): "Entrance_Blast_Touch",  # barrel that shoots the player to another area
    (0x09, 0x408A): "ReturnExit_Touch",  # back to the entrance the player came from
    (0x08, 0x518B): "WinLine",  # the player walking past it wins (victory jingle, leave)
    (0x08, 0x51A1): "LoseLine",
    (0x08, 0x5242): "SetLevelFlag",
    # --- stickers
    (0x08, 0x51B7): "StickerBananaBunch",  # banana bunch, green while the sticker of this place is not found
    (0x08, 0x51F6): "Sticker_Appear",
    (0x09, 0x7863): "StickerPad_Touch",
    # --- mine carts
    (0x08, 0x53D9): "MineCart",
    (0x08, 0x53F8): "MineCart_JumpedOut",
    (0x08, 0x5487): "MineCartKrash_Parked_Main",
    (0x08, 0x544A): "MineCartKrash_Main",
    (0x08, 0x54A1): "MineCart_SetSlopeVelocity",
    (0x08, 0x558A): "MineCart_SetSlopeAnim",
    (0x08, 0x55DC): "MineCartKrash_SetSlopeFrame",
    (0x09, 0x7BE1): "MineCartKrash_Parked_Touch",
    (0x09, 0x7BD5): "MineCartKrash_Touch",
    # --- Squawks, animal tokens
    (0x09, 0x7C82): "SquawksCrate_Touch",
    (0x08, 0x5AA6): "MiniAnimalToken",  # animal bonus levels
    (0x08, 0x5A51): "MiniAnimalToken_Collected",
    (0x09, 0x7E5B): "MiniAnimalToken_Touch",
    (0x08, 0x5A78): "BigAnimalToken_Count",
    (0x09, 0x7E23): "BigAnimalToken_Touch",
    (0x0A, 0x5596): "AnimalToken_FlyToHUD",
    (0x0A, 0x55AF): "AnimalToken_Count",  # three of a kind: off to that animal's bonus level
    (0x09, 0x68D0): "AnimalToken_Touch",
    # --- common touch handlers and helpers (bank 9)
    (0x09, 0x4001): "Touch_Hurt",
    (0x09, 0x4007): "Touch_Enemy",
    (0x09, 0x4194): "Enemy_HandleContact",  # carry set: the enemy was defeated
    (0x09, 0x40F3): "SetOrbitPosition",
    (0x09, 0x40B0): "GiveExtraLife",
    (0x09, 0x41E8): "DefeatObject",
    (0x09, 0x4218): "Obj_FallOffScreen",
    (0x09, 0x425E): "Obj_MoveOnTerrain",
    (0x09, 0x4269): "Obj_TurnAround",
    (0x09, 0x5C24): "CheckPlayerAttack",  # carry set: the player's stomp or roll beats the object; else the player is hurt
    (0x09, 0x60B7): "Player_DropCarried",
    (0x09, 0x586E): "Player_ThrowCarried",
    (0x09, 0x58D2): "Player_PickUp",
    (0x09, 0x6511): "Player_WinAndExit",
    (0x09, 0x6560): "Player_LoseAndExit",
    (0x09, 0x4049): "LevelExit_Touch",  # retail's, with a test for Right held added
    (0x09, 0x65AF): "Player_ExitToEntrance",
    (0x09, 0x65C0): "Player_BeginExit",
    (0x09, 0x685F): "KongLetter_Touch",
    (0x09, 0x6949): "Bananas_Touch",
    (0x09, 0x69F9): "BananaBunch_Touch",
    (0x09, 0x6A37): "BananaBunch_Count",
    (0x09, 0x6A8F): "Obj_ToScreenCoords",
    (0x09, 0x6AC8): "SpawnCollectedBanana",
    (0x09, 0x6A6C): "CollectedBanana_Fly",
    (0x09, 0x6B5F): "Barrel_Touch",  # picked up with B
    (0x09, 0x6BEF): "Barrel_Carried",
    (0x09, 0x6D27): "DKBarrel_Touch",
    (0x09, 0x6DB3): "BreakBarrel",
    (0x09, 0x6E7C): "SpawnBarrelDebris",
    (0x09, 0x6F8C): "Klump_Touch",
    (0x09, 0x6FE7): "BouncingCoconut_Touch",
    (0x09, 0x7028): "TireHalf_Touch",
    (0x09, 0x705F): "Tire_PushDown_Touch",
    (0x09, 0x706E): "Tire_SmallBounce_Touch",
    (0x09, 0x7091): "Tire_Touch",
    (0x09, 0x7143): "Tire_Top_Touch",
    (0x09, 0x7190): "Tire_BouncePlayer",
    (0x09, 0x76BE): "Fish_HandleContact",
    (0x09, 0x78C7): "Klaptrap_Touch",
    (0x09, 0x79B6): "BlackDrum_Touch",
    (0x09, 0x7B5E): "Nut_Touch",
    (0x09, 0x7B7F): "Nut",
    (0x09, 0x7B8B): "MankyKong_Touch",
    (0x09, 0x7BA9): "MankyBarrel_Touch",
    (0x09, 0x7C6D): "AnimalCrate_Touch",
    (0x09, 0x7D02): "AnimalCrate_Open",
    (0x09, 0x7D99): "SwitchBarrel_Touch",
    (0x09, 0x7DDC): "ExtraLifeBalloon_Touch",
    # --- player
    (0x09, 0x56E1): "Player_Hurt",
    (0x09, 0x5B55): "Player_OnSwingingRope",
    (0x09, 0x5B9C): "HurtKong_RunAway",  # the Kong that was hit leaves; then the other takes over
    # --- bank $0A objects
    (0x0A, 0x4606): "MasterNecky_Nut",
    (0x0A, 0x4759): "QueenB_Wave",
    (0x0A, 0x5B85): "BouncingCoconut_Bounce",
    (0x0A, 0x5BA8): "BouncingCoconut_Fall",
    (0x0A, 0x570F): "StarBarrel",  # one per level; a DK barrel when OBJ_VAR_2E is 0
    (0x0A, 0x560A): "StarBarrel_Sparkle",
    (0x0A, 0x56B8): "BarrelSupply_Wait",
    (0x0A, 0x5C14): "Rope",
    (0x0A, 0x5BF5): "Rope_Held",
    (0x0A, 0x5CC3): "Rope_Released",
    (0x0A, 0x5E22): "SwingingRope",
    (0x0A, 0x5E34): "SwingingRope_Held",
    (0x0A, 0x5E80): "SwingingRope_Released",
    (0x0A, 0x51A5): "HUD_Bananas_Hidden",
    (0x0A, 0x51C7): "HUD_Bananas_SlideIn",
    (0x0A, 0x51E1): "HUD_Bananas_Shown",
    (0x0A, 0x5205): "HUD_Bananas_SlideOut",
    (0x0A, 0x5224): "HUD_Lives_Hidden",
    (0x0A, 0x5255): "HUD_Lives_SlideIn",
    (0x0A, 0x526F): "HUD_Lives_Shown",
    (0x0A, 0x5293): "HUD_Lives_SlideOut",
    (0x0A, 0x52D6): "HUD_Items_Hidden",
    (0x0A, 0x5354): "HUD_Items_SlideIn",
    (0x0A, 0x5370): "HUD_Items_Shown",
    (0x0A, 0x53D3): "HUD_Items_SlideOut",
    (0x0A, 0x6819): "MankyKong_Wait",
    (0x0A, 0x6DD4): "OilDrum",
    (0x0A, 0x6DD7): "OilDrum_Wait",
    (0x0A, 0x6DE8): "OilDrum_Burn",
    (0x08, 0x4338): "SpellBonus",  # letters circle a centre; touch them in order to spell the word (SpellWord_08_... rows)
    (0x08, 0x44B0): "SpellBonus_Item_Spread",  # letters and bananas move out from the centre
    (0x08, 0x460B): "MatchBonus_Main",
    (0x0A, 0x63BE): "TrackPlatform_Wait",  # Trick Track Trek: starts when stood on, then follows its script
    (0x0A, 0x633A): "Platform_RunScript",
    (0x0A, 0x64BB): "ArrowPlatform_Wait",  # Platform Perils
    (0x09, 0x7ACC): "ArrowPlatform_Move",
    (0x0A, 0x64F0): "ArrowPlatform_Fall",
    (0x0A, 0x6297): "LoopElevator",  # Elevator Antics: wraps around between two heights
    (0x0A, 0x6C0C): "Snowflakes_Init",
    (0x0A, 0x6C25): "Snowflakes",
    (0x0A, 0x6BE4): "Snowflake_Randomise",
    (0x0A, 0x6D24): "OilDrum_RunScript",
    (0x08, 0x4001): "Obj_ReleaseSpawnGroup",
    (0x08, 0x40D6): "Obj_SetIdle",
    (0x09, 0x75A8): "BarrelCannon_SnapAngle",
    (0x08, 0x58B1): "TileAnimator",  # copies the next frame of a tile animation into VRAM
    (0x08, 0x5A10): "AnimalBonus_CountTokens",  # counts the tokens down; an extra life for every 100
    (0x08, 0x5AB2): "BigAnimalToken_SpawnDigits",
    (0x08, 0x5AF3): "SpawnObjectDigits",
    (0x08, 0x5B77): "MiniAnimalToken_Draw",
    (0x08, 0x5BAF): "AnimalBonus_DrawCount",
    (0x0A, 0x50F0): "KingKRool_AimCamera",
    (0x0A, 0x5523): "Obj_Move",
    (0x0A, 0x59A1): "Obj_ReverseX",
    (0x0A, 0x5C9E): "Rope_Slide",
    (0x0A, 0x5CF2): "SwingingRope_SetFrame",
    (0x0A, 0x5EA3): "SwingingRope_Advance",
    (0x0A, 0x66D0): "Obj_FacePlayer",
    (0x0A, 0x682F): "MankyKong_RemoveBarrel",
    (0x0A, 0x53F4): "HUD_Items_Draw",
    (0x0A, 0x543B): "HUD_Items_Reward",  # all KONG letters, a set of animal tokens...: the prize
    (0x0A, 0x5862): "Kritter_Scripted",
    (0x09, 0x40D1): "LoseLife",
    (0x09, 0x422D): "Obj_FaceMovement",
    (0x09, 0x4242): "Obj_PatrolOnTerrain",
    (0x09, 0x42AF): "SineLookup",
    (0x09, 0x49A0): "Player_EnterLevel_Begin",
    (0x09, 0x4A80): "Player_SetKongOnLand",
    (0x09, 0x4F30): "Player_SetKongSwimming",
    (0x09, 0x4FE1): "Player_SetRambi",
    (0x09, 0x5184): "Player_SetExpresso",
    (0x09, 0x533A): "Player_SetEnguarde",
    (0x09, 0x5423): "Player_SetWinky",
    (0x09, 0x53FC): "PlayerEnguarde_Stab",
    (0x09, 0x55B8): "Player_LeaveAnimal",
    (0x09, 0x56F3): "Player_HoldBarrel",
    (0x09, 0x57CD): "Player_HoldBarrel_InAir",
    (0x09, 0x58AF): "Player_PutDownBarrel",
    (0x09, 0x5AB7): "Player_LetGoOfRope",
    (0x09, 0x5C13): "Player_UpdateBlink",
    (0x09, 0x5FCB): "Player_Jump",
    (0x09, 0x6069): "Player_SteerX",
    (0x09, 0x60D6): "Player_SetGravity",  # lower while A is held
    (0x09, 0x60E9): "Player_SwapKongs",
    (0x09, 0x6229): "Obj_MoveForTime",
    (0x09, 0x63C7): "Player_SetMineCartFrame",
    (0x09, 0x642A): "Player_DrawMineCart",
    (0x09, 0x661E): "Player_EnterInBarrel",
    (0x09, 0x6642): "Player_ClampToLevel",
    (0x09, 0x6851): "Player_Move",
    (0x09, 0x6AB0): "AddBanana",  # 100 bananas: an extra life
    (0x09, 0x6BFA): "Barrel_PutDown",
    (0x09, 0x6C35): "Barrel_Thrown",
    (0x09, 0x6CC6): "Barrel_Rolling",
    (0x09, 0x6ED7): "InitBarrelDebris",
    (0x09, 0x6F0F): "Barrel_BreakAfterDelay",
    (0x09, 0x6F24): "Zinger_Touch",
    # --- front-end library, bank $F0
    (0xF0, 0x4000): "FE_InstallRAMRoutines",  # copies FE_HDMA_Code to $c8cd and FE_OAMDMA_Code to $ff87
    (0xF0, 0x4016): "FE_OAMDMA_Code",  # runs at $ff87 (FE_OAMDMA)
    (0xF0, 0x4020): "FE_HDMA_Code",  # runs at $c8cd (FE_HDMA): bank a, source hl, destination bc, d+1 blocks of 16 bytes
    (0xF0, 0x403A): "FE_StartHBlankDMA",
    (0xF0, 0x404C): "FE_HDMAAcrossBanks",  # like FE_HDMA, split in two where the source runs past $7FFF into the next bank
    (0xF0, 0x40D0): "FE_AdvanceFarPointer",  # hl += bc; past $7FFF wraps to $4000 of the next bank ([$c800])
    (0xF0, 0x40E0): "FE_InstallFarCopy",  # copies FE_FarCopy_Code and the two read routines to $c886
    (0xF0, 0x40EB): "FE_FarCopy_Code",  # runs at $c886 (FE_FarCopy)
    (0xF0, 0x4108): "FE_FarReadWord_Code",  # runs at $c8a3
    (0xF0, 0x411E): "FE_FarReadByte_Code",  # runs at $c8b9
    (0xF0, 0x4132): "FE_CopyBytesShort",  # d bytes hl -> bc
    (0xF0, 0x4139): "FE_CopyBytes",  # de bytes hl -> bc
    (0xF0, 0x4145): "FE_SetDoubleSpeed",
    (0xF0, 0x4159): "FE_SaveHRAM",  # $ff80-$fffe -> WRAM bank 6 $df00
    (0xF0, 0x416D): "FE_SaveState",  # $c800-$cf7f -> $d700 and HRAM -> $de80, WRAM bank 6
    (0xF0, 0x418D): "FE_RestoreHRAM",
    (0xF0, 0x41A1): "FE_RestoreState",
    (0xF0, 0x41C7): "FE_ClearPalettes",
    (0xF0, 0x41EA): "FE_FadeToTargetPalettes",  # steps the palettes in $c806 towards $da00 until they match
    (0xF0, 0x420C): "FE_FadeIn",  # from black, brightness rising in steps of 8
    (0xF0, 0x423F): "FE_FadeOut",
    (0xF0, 0x426C): "FE_UnpackPalettes",  # RGB555 words -> one byte per channel
    (0xF0, 0x4296): "FE_ReadPalettesFromHW",  # BG and OBJ palette RAM -> $c806/$c846
    (0xF0, 0x42D2): "FE_PackColor",
    (0xF0, 0x42EF): "FE_StepChannelTowards",
    (0xF0, 0x430F): "FE_FadePaletteStep",
    (0xF0, 0x437D): "FE_ScalePalettes",  # multiplies every channel by the brightness in [$ff82]
    (0xF0, 0x4422): "FE_UploadPalettes",  # $c806 -> BG and OBJ palette RAM
    (0xF0, 0x4503): "FE_ReadJoypadPressed",  # [$ff92] held, [$ff91] newly pressed; A+B+Select+Start resets
    (0xF0, 0x4530): "FE_ReadJoypadPressed_Link",  # the same; the reset first tells the other Game Boy (sends $ef)
    (0xF0, 0x457F): "FE_ReadJoypadHeld_Link",  # [$ff91] held, [$ff93] previous; reset as FE_ReadJoypadPressed_Link
    (0xF0, 0x45A5): "FE_WaitForButton",  # until a newly pressed A, B, Select or Start
    (0xF0, 0x45C3): "FE_ReadJoypadHeld",  # [$ff91] held, [$ff93] previous; A+B+Select+Start resets
    (0xF0, 0x45F1): "FE_RandomBelow",  # b = random number below b+1
    (0xF0, 0x4609): "FE_Random",
    (0xF0, 0x462B): "FE_SeedRandom",
    (0xF0, 0x4640): "FE_Multiply",  # hl = b * c
    (0xF0, 0x468E): "FE_Divide",  # c / b
    (0xF0, 0x46CD): "FE_WaitFrames",  # d frames, reading the joypad
    (0xF0, 0x46DF): "FE_WaitSeconds",  # d times 60 frames
    (0xF0, 0x46F0): "FE_InitLineStep",  # sets up a record (at de) that steps along a line by (b, c)
    (0xF0, 0x474A): "FE_LineStep",  # next (dx, dy) step of a FE_InitLineStep record
    (0xF0, 0x478E): "FE_LoadPictureMap",  # by its kind in PictureMapKinds: 0 plain, 1 UniqueTileMap, 2 attributes in the second half
    (0xF0, 0x47C1): "FE_CopyPictureMap",  # PictureHeights rows of 32 bytes, PictureWidths bytes apart in the source
    (0xF0, 0x486B): "FE_LoadPicture",  # picture b of PictureTable: map, palettes and tiles
    (0xF0, 0x49AC): "FE_SaveBGMap",  # $d000 -> $d800, WRAM bank 2
    (0xF0, 0x49C1): "FE_RestoreBGMap",
    (0xF0, 0x49D5): "FE_UploadBGMap",  # WRAM bank 2 -> $9800 (attributes, then tiles)
    (0xF0, 0x49FF): "FE_UploadBGMap9C00",
    (0xF0, 0x4A29): "FE_GetPictureMapKind",
    (0xF0, 0x4A32): "FE_GetPictureWidth",
    (0xF0, 0x4A3B): "FE_GetPictureHeight",
    (0xF0, 0x4A44): "FE_GetPictureMapPointer",
    (0xF0, 0x4A5A): "FE_GetPictureTilesPointer",
    (0xF0, 0x4A70): "FE_GetPicturePalettesPointer",
    (0xF0, 0x4F86): "FE_InstallSpriteCopy",  # copies FE_FarCopySprites_Code to $c8e7
    (0xF0, 0x4F91): "FE_DrawSpriteAnim",  # entry d of SpriteAnimTable, variant [$ff82]
    (0xF0, 0x50E0): "FE_PlaceSpritesFixed",  # record types 1 and 3: offsets from the anchor
    (0xF0, 0x5124): "FE_PlaceSpritesStepped",  # type 4: each sprite steps from the last
    (0xF0, 0x5168): "FE_AddSpriteAttributes",  # types 2-4: one attribute byte per sprite
    (0xF0, 0x5183): "FE_PlaceSpritesSteppedFlip",  # types 0 and 2, mirrored as the attributes in [$ff99] ask
    (0xF0, 0x5274): "FE_FarCopySprites_Code",  # runs at $c8e7
    (0xF0, 0x52BD): "FE_ClearOAM",
    (0xF0, 0x52CB): "FE_InstallSoundRoutines",
    (0xF0, 0x52E1): "FE_UpdateSound_Code",  # runs at $c930
    (0xF0, 0x698C): "FE_DrawTextFromPointer",
    (0xF0, 0x69FB): "FE_DrawTextOnMap",  # text into the BG map copy in WRAM bank 2
    (0xF0, 0x6A6D): "FE_DrawBox",  # a frame of tiles $7d-... around the text area
    (0xF0, 0x6B17): "FE_DrawTextInBox",
    # --- front end, bank $F1: entry, menus (rings), save files, sound test, printer, sticker book
    (0xF1, 0x41D5): "FE_LoadGradientColours",  # $659a -> $db00: the colours FE_VBlank_Menu/FE_STAT_Gradient draw down the screen
    (0xF1, 0x41E4): "FE_ClearGradientColours",
    (0xF1, 0x41EF): "FE_SetGradientColoursWhite",
    (0xF1, 0x41FB): "FE_SetBGPalettesWhite",
    (0xF1, 0x4207): "FE_LoadMenuOBJPalettes",  # $65e8 -> $c846
    (0xF1, 0x4216): "FE_InitMenuState",
    (0xF1, 0x422E): "FE_ReadSaveFilesUsed",  # bit 7 of each file's status byte ($c341/$c345/$c349) -> $c99a-$c99c
    (0xF1, 0x424A): "FE_StickerBook_Reset",
    (0xF1, 0x4258): "FE_MakeFlag_Reset",
    (0xF1, 0x426E): "FE_Alphabet_Reset",
    (0xF1, 0x4273): "FE_ClearFirstTile",
    (0xF1, 0x428B): "FE_LoadMenuFont",  # font tiles from bank $FF
    (0xF1, 0x42B3): "FE_FadeInScreen",  # palettes and gradient up from black, in steps of 8
    (0xF1, 0x4323): "FE_FadeOutScreen",  # down to black, then clears the palettes
    (0xF1, 0x4392): "FE_FadeOutScreen_NoInput",
    (0xF1, 0x43EE): "FE_FadeInScreenSlow",
    (0xF1, 0x4442): "FE_FadeToWhite",
    (0xF1, 0x44B1): "FE_FadeToColours",  # towards the colour list at $db50
    (0xF1, 0x44FB): "FE_FadeToColoursWithGradient",
    (0xF1, 0x4573): "FE_FadeToColoursSlow",
    (0xF1, 0x45C3): "FE_FadeStepToColour",
    (0xF1, 0x45ED): "FE_DrawRingItems",  # each item's sprite around the ring
    (0xF1, 0x4673): "FE_GetRingItemPosition",  # RingAngleLists by item count, rotated by $c96d
    (0xF1, 0x46C8): "FE_DrawMenu",  # clears OAM, draws the ring items and the cursor, waits for VBlank, OAM DMA
    (0xF1, 0x470A): "FE_MenuInput",  # right/left turn the ring, A or Start selects, B goes back
    (0xF1, 0x473C): "FE_TurnRingRight",
    (0xF1, 0x478C): "FE_IsRingItemHidden",  # by the ring's rule in the table at $67aa; d = 1 when hidden
    (0xF1, 0x47A9): "FE_RingRule_SaveFiles",
    (0xF1, 0x47AC): "FE_RingRule_UsedFilesOnly",
    (0xF1, 0x47AF): "FE_RingRule_EmptyFilesOnly",
    (0xF1, 0x4800): "FE_HideUnusedFile",
    (0xF1, 0x4813): "FE_HideUsedFile",
    (0xF1, 0x4826): "FE_TurnRingLeft",
    (0xF1, 0x4874): "FE_DrawMenuTurning",
    (0xF1, 0x4930): "FE_SetSaveFileIcons",
    (0xF1, 0x4954): "FE_SelectRingItem",  # by the item's action byte: a ring number, or bit 7 action, bit 6 file, bit 5 language, bit 4 option
    (0xF1, 0x4A0F): "FE_BackToParentRing",
    (0xF1, 0x4A94): "FE_Action_StickerBook",  # actions $80-$8d: jp table
    (0xF1, 0x4A97): "FE_Action_ViewItems",
    (0xF1, 0x4A9A): "FE_Action_None",
    (0xF1, 0x4A9D): "FE_Action_MakeFlag",
    (0xF1, 0x4AA0): "FE_Action_Link",
    (0xF1, 0x4AA3): "FE_Action_EraseFile",
    (0xF1, 0x4AA6): "FE_Action_Alphabet",
    (0xF1, 0x4AA9): "FE_Action_CopyFrom",
    (0xF1, 0x4AAC): "FE_Action_CopyTo",
    (0xF1, 0x4AAF): "FE_Action_FunkysFishing",
    (0xF1, 0x4AB2): "FE_Action_StartGame8A",  # no ring item uses action $8a
    (0xF1, 0x4AB5): "FE_Action_SoundTest",
    (0xF1, 0x4AB8): "FE_Action_HiScore",
    (0xF1, 0x4D7B): "FE_CrosshairCranky_Start",  # leaves the front end (main game stack) with the game number in d and e
    (0xF1, 0x4AED): "FE_SoundTest_Play",
    (0xF1, 0x4B0E): "FE_SoundTest_Previous",
    (0xF1, 0x4B1F): "FE_SoundTest_Next",
    (0xF1, 0x4B2F): "FE_FunkysFishing_Start",
    (0xF1, 0x4C0E): "FE_StartGame8A",
    (0xF1, 0x4C63): "FE_ReturnToMenuFromLink",
    (0xF1, 0x4C80): "FE_Link_Start",
    (0xF1, 0x4C89): "FE_CopyFrom_Start",  # remembers the source file, opens the target ring (12)
    (0xF1, 0x4CB0): "FE_CopyTo_Confirm",  # "Sure?", then copies the 64-byte file block
    (0xF1, 0x4D20): "FE_MakeFlag_Start",
    (0xF1, 0x4D29): "FE_EraseFile_Confirm",  # "Sure?", then clears the file's 64-byte block
    (0xF1, 0x4E10): "FE_ClearBGMap",
    (0xF1, 0x4E4A): "FE_ReadSaveFileStatus",
    (0xF1, 0x4E87): "FE_DrawSaveFileInfo",
    (0xF1, 0x4F77): "FE_DrawRingLabelPicture",
    (0xF1, 0x5055): "FE_LoadLanguageWords",
    (0xF1, 0x505D): "FE_DrawRingExtras",
    (0xF1, 0x514C): "FE_AskSure",  # Yes/No box; [$c994] = answer
    (0xF1, 0x5196): "FE_AskSure_FromF2",
    (0xF1, 0x5237): "FE_DrawYesNo",
    (0xF1, 0x52B9): "FE_YesNoInput",
    (0xF1, 0x52E2): "FE_YesNo_Next",
    (0xF1, 0x52F8): "FE_YesNo_Previous",
    (0xF1, 0x530D): "FE_JP_VBlank_Menu",  # jp templates written into the interrupt slots
    (0xF1, 0x5310): "FE_JP_VBlank_Plain",
    (0xF1, 0x5313): "FE_JP_VBlank_Link",
    (0xF1, 0x5316): "FE_JP_STAT_Gradient",
    (0xF1, 0x5319): "FE_JP_STAT_Sound",
    (0xF1, 0x531C): "FE_JP_Serial_Printer",
    (0xF1, 0x531F): "FE_JP_Serial_Handshake",
    (0xF1, 0x5322): "FE_JP_Serial_WaitForPartner",
    (0xF1, 0x5325): "FE_JP_Serial_Flag",
    (0xF1, 0x5328): "FE_InstallInterruptHandlers",  # copies the handlers at $57f0-$59bc to $ccba-$ce80
    (0xF1, 0x53A7): "FE_SetInterrupts_Menu",
    (0xF1, 0x53C4): "FE_SetInterrupts_Plain",
    (0xF1, 0x53E1): "FE_SetInterrupts_Printer",
    (0xF1, 0x53FE): "FE_SetInterrupts_Handshake",
    (0xF1, 0x540D): "FE_SetInterrupts_WaitForPartner",
    (0xF1, 0x541C): "FE_SetInterrupts_SerialFlag",
    (0xF1, 0x542B): "FE_WriteJumpSlot",
    (0xF1, 0x55FD): "FE_EnableInterrupts_Menu",  # VBlank and per-line STAT (the gradient)
    (0xF1, 0x560E): "FE_EnableInterrupts_Plain",  # VBlank, STAT at line $64 updates the sound
    (0xF1, 0x5623): "FE_EnableInterrupts_VBlankOnly",
    (0xF1, 0x5630): "FE_EnableInterrupts_Printer",
    (0xF1, 0x563D): "FE_EnableInterrupts_Handshake",
    (0xF1, 0x564A): "FE_EnableInterrupts_SerialFlag",
    (0xF1, 0x565B): "FE_WaitForLinkPartner",  # sends $ea and waits for the other Game Boy
    (0xF1, 0x5674): "FE_ViewItems",
    (0xF1, 0x5746): "FE_LoadViewItemsScreen",
    (0xF1, 0x57C5): "FE_CopyTilesToMap2",
    (0xF1, 0x57DE): "FE_CopyTileRows",
    (0xF1, 0x59FC): "FE_Printer_InitPackets",  # packet templates and the serial routine (copied to $ce87)
    (0xF1, 0x5A44): "FE_Printer_InitInitPacket",
    (0xF1, 0x5A51): "FE_Printer_InitEmptyDataPacket",
    (0xF1, 0x5A5E): "FE_Printer_InitStatusPacket",
    (0xF1, 0x5A6B): "FE_Printer_BuildPrintPacket",  # $88 $33, command 2: sheets, margins, palette, exposure
    (0xF1, 0x5A95): "FE_Printer_SendInit",  # command 1
    (0xF1, 0x5AB2): "FE_Printer_SendPrint",
    (0xF1, 0x5ADF): "FE_Printer_SendPacket",  # byte by byte through the serial port, then reads the status
    (0xF1, 0x5B31): "FE_Printer_DecodeStatus",  # printer status bits -> error number in [$ccb1]
    (0xF1, 0x5B83): "FE_Printer_DecodeStatus2",
    (0xF1, 0x5B9C): "FE_Printer_SendData",  # command 4, 640 bytes per packet from WRAM bank 5 on
    (0xF1, 0x5C35): "FE_Printer_SendEmptyData",
    (0xF1, 0x5C45): "FE_Printer_CopyAcrossWRAMBanks",
    (0xF1, 0x5C60): "FE_Printer_BuildDataPacket",
    (0xF1, 0x5C97): "FE_Printer_Checksum",
    (0xF1, 0x5CC6): "FE_PrinterSerial_Code",  # runs at $ce87, from the serial interrupt
    (0xF1, 0x5CF2): "FE_PrinterSendByte_Code",  # runs at $ceb3
    (0xF1, 0x5D36): "FE_FarCopyBankSwitching_Code",  # runs at $cef7
    (0xF1, 0x5D56): "FE_FarCopyBankSwitching",
    (0xF1, 0x5D63): "FE_SetDoubleSpeed_F1",
    (0xF1, 0x5D85): "FE_ToggleCPUSpeed",  # the printer is driven at single speed
    (0xF1, 0x5DA3): "FE_SetVBlankTimer",
    (0xF1, 0x5DBE): "FE_Multiply16",
    (0xF1, 0x5E3E): "FE_WriteScreen",
    (0xF1, 0x5E81): "FE_OrMapRect",
    (0xF1, 0x5EBA): "FE_FillMapRect",
    (0xF1, 0x5EE9): "FE_StartHDMA_F1",
    (0xF1, 0x5EF9): "FE_HDMAToVRAMBank",
    (0xF1, 0x5F0E): "FE_IsPointInRect",
    (0xF1, 0x5F20): "FE_CopyBytes_F1",  # bc bytes de -> hl
    (0xF1, 0x5F29): "FE_FillBytes_F1",  # de bytes of b at hl
    (0xF1, 0x5F31): "FE_DelayLoop",  # about bc / 8 iterations
    (0xF1, 0x5F48): "FE_BuildPointerList",
    (0xF1, 0x5F63): "FE_PrintWRAMImage",
    (0xF1, 0x5FCC): "FE_PrintPicture",  # a front-end picture, through FE_LoadPictureForPrinter
    (0xF1, 0x6065): "FE_PrintStickerPage",  # by the page's job list at $6586
    (0xF1, 0x6159): "FE_SetPrintDarkness",  # b = 0-2, from the table at $64cb
    (0xF1, 0x616B): "FE_GetPrintDarkness",
    (0xF1, 0x6182): "FE_Printer_ShowError",
    (0xF1, 0x6D7E): "FE_StickerBook",
    (0xF1, 0x6E4C): "FE_StickerBook_Input",  # by the screen's state [$c989], jp table at $715e
    (0xF1, 0x6E62): "FE_StickerBook_State0",
    (0xF1, 0x6E65): "FE_StickerBook_State1",
    (0xF1, 0x6E68): "FE_StickerBook_State2",
    (0xF1, 0x6E6B): "FE_StickerBook_State3",
    (0xF1, 0x6E6E): "FE_StickerBook_State4",
    (0xF1, 0x6E71): "FE_StickerBook_OptionsMenu",
    (0xF1, 0x6E8B): "FE_StickerBook_DarknessMenu",
    (0xF1, 0x6EAB): "FE_StickerBook_SendMenu",
    (0xF1, 0x6EC5): "FE_StickerBook_PrintMenu",
    (0xF1, 0x6F55): "FE_StickerBook_Browse",  # d-pad moves between stickers through MenuTable links, A opens a menu
    (0xF1, 0x6F92): "FE_StickerBook_ReadInput",
    (0xF1, 0x6FD8): "FE_MenuCursorNext",
    (0xF1, 0x6FFD): "FE_MenuCursorPrevious",
    (0xF1, 0x705B): "FE_StickerBook_ShowPage",
    (0xF1, 0x70B0): "FE_StickerBook_ShowSticker",
    (0xF1, 0x70F3): "FE_StickerBook_SelectSticker",
    (0xF1, 0x715F): "FE_StickerBook_OpenOptions",
    (0xF1, 0x7189): "FE_StickerBook_OpenDarkness",
    (0xF1, 0x71B4): "FE_StickerBook_OpenPrint",
    (0xF1, 0x71DE): "FE_StickerBook_OpenSend",
    (0xF1, 0x7208): "FE_MenuCursorHighlight",
    (0xF1, 0x7228): "FE_MenuCursorUnhighlight",
    (0xF1, 0x7248): "FE_DrawSubMenu",  # from SpriteLists_f1_691a by state
    (0xF1, 0x72BA): "FE_SlideMenuSpritesLeft",
    (0xF1, 0x72DB): "FE_SlideMenuSpritesRight",
    (0xF1, 0x72FC): "FE_StickerBook_DrawCursor",
    (0xF1, 0x735E): "FE_StickerBook_MoveUp",
    (0xF1, 0x7373): "FE_StickerBook_MoveDown",
    (0xF1, 0x7388): "FE_StickerBook_MoveLeft",
    (0xF1, 0x739D): "FE_StickerBook_MoveRight",
    (0xF1, 0x73B2): "FE_StickerBook_LoadItem",  # the current MenuTable item -> $c98a-$c991
    (0xF1, 0x73FD): "FE_LoadStickerFrameTile",
    (0xF1, 0x741C): "FE_StickerBook_SendIR",  # sends the sticker through the infrared port
    (0xF1, 0x7495): "FE_StickerBook_ReceiveIR",
    (0xF1, 0x74D3): "FE_StickerBook_IsStickerFound",
    (0xF1, 0x7507): "FE_TestStickerBit",  # bit a of the sticker bitfield at $b0c2
    (0xF1, 0x754E): "FE_SetStickerBit",
    (0xF1, 0x7565): "FE_SetBitN",
    (0xF1, 0x757E): "FE_SetBitN_Body",
    (0xF1, 0x75A0): "FE_TestBitN",
    (0xF1, 0x75B8): "FE_TestBitN_Body",
    (0xF1, 0x75D2): "FE_IR_Receive",  # waits for a $aa / $37 packet in $dd1f-$dd28
    (0xF1, 0x75FA): "FE_IR_CheckPacket",
    (0xF1, 0x7625): "FE_IR_Send",
    (0xF1, 0x7660): "FE_IR_CheckAck",
    (0xF1, 0x766A): "FE_StickerBook_DrawStickers",
    (0xF1, 0x76A4): "FE_StickerBook_DrawSticker",
    (0xF1, 0x7711): "FE_StickerBook_ScrollWhileSelect",
    (0xF1, 0x7731): "FE_StickerBook_ScrollUp",
    (0xF1, 0x774F): "FE_StickerBook_ScrollDown",
    (0xF1, 0x777D): "FE_StickerBook_LoadRowAbove",
    (0xF1, 0x7798): "FE_StickerBook_LoadRowBelow",
    (0xF1, 0x77B8): "FE_GetMapCell",
    (0xF1, 0x77D7): "FE_LoadPictureRow",
    (0xF1, 0x7844): "FE_CopyPictureRowTiles",
    (0xF1, 0x7887): "FE_CopyPictureRowTiles_A",
    (0xF1, 0x78B3): "FE_CopyPictureRowTiles_B",
    (0xF1, 0x78DC): "FE_CopyPictureRowTiles_C",
    (0xF1, 0x791A): "FE_CopyPictureRowTiles_D",
    (0xF1, 0x7944): "FE_CopyPictureRowTiles_E",
    (0xF1, 0x797B): "FE_LanguageSelect_Stub",  # a bare ret; the screen itself is at $7C96
    (0xF1, 0x7C96): "FE_LanguageSelect",  # the language ring at start-up (ring 6)
    (0xF1, 0x7CDB): "FE_LanguageSelect_Input",
    (0xF1, 0x7D13): "FE_LanguageSelect_Done",  # back to the main game, l = language, d = 1
    (0xF1, 0x7D32): "FE_LanguageSelect_Draw",
    (0xF0, 0x48E3): "FE_LoadPictureForPrinter",  # tiles of picture b, complemented, into WRAM bank 5 on
    (0xF0, 0x48DD): "FE_LoadPictureForPrinter_Check",
    (0xF1, 0x7570): "FE_SetBitN_0",
    (0xF1, 0x75AA): "FE_TestBitN_0",
    (0xF1, 0x7572): "FE_SetBitN_1",
    (0xF1, 0x75AC): "FE_TestBitN_1",
    (0xF1, 0x7574): "FE_SetBitN_2",
    (0xF1, 0x75AE): "FE_TestBitN_2",
    (0xF1, 0x7576): "FE_SetBitN_3",
    (0xF1, 0x75B0): "FE_TestBitN_3",
    (0xF1, 0x7578): "FE_SetBitN_4",
    (0xF1, 0x75B2): "FE_TestBitN_4",
    (0xF1, 0x757A): "FE_SetBitN_5",
    (0xF1, 0x75B4): "FE_TestBitN_5",
    (0xF1, 0x757C): "FE_SetBitN_6",
    (0xF1, 0x75B6): "FE_TestBitN_6",
    # --- front end, bank $F2: Alphabet, Make Flag, infrared, link play
    (0xF1, 0x7A2F): "FE_Alphabet_Loop",
    (0xF1, 0x7A6A): "FE_Alphabet_DrawArrows",
    (0xF1, 0x7AC0): "FE_Alphabet_Next",  # 52 pictures, PictureByItem
    (0xF1, 0x7AD1): "FE_Alphabet_Previous",
    (0xF1, 0x7AE2): "FE_Alphabet_ShowLetter",
    (0xF1, 0x7B11): "FE_Alphabet_OpenMenu",
    (0xF1, 0x7BAA): "FE_Alphabet_Print",  # "Printing...", through FE_PrintPicture
    (0xF1, 0x7C1B): "FE_ClearBGMap9C00AndTiles",
    (0xF1, 0x7C41): "FE_ClearBGMap9C00_Loop",
    (0xF2, 0x4000): "FE_MakeFlag",  # Print -> Make Flag: type a two-line banner, print it in big letters
    (0xF2, 0x4135): "FE_MakeFlag_Input",
    (0xF2, 0x4179): "FE_MakeFlag_DrawCursor",
    (0xF2, 0x4209): "FE_MakeFlag_MoveUp",  # through the key links in MenuItemRecords
    (0xF2, 0x4214): "FE_MakeFlag_MoveDown",
    (0xF2, 0x421F): "FE_MakeFlag_MoveLeft",
    (0xF2, 0x422A): "FE_MakeFlag_MoveRight",
    (0xF2, 0x4235): "FE_MakeFlag_LoadKey",  # key [$c9a0] of MenuItemRecords
    (0xF2, 0x425B): "FE_MakeFlag_TypeKey",  # adds the key's character (MenuItemBytes) to the current line
    (0xF2, 0x42A3): "FE_MakeFlag_Backspace",
    (0xF2, 0x42B3): "FE_MakeFlag_DeleteCharacter",
    (0xF2, 0x42E7): "FE_MakeFlag_DrawLines",
    (0xF2, 0x431F): "FE_MakeFlag_ClearLines",
    (0xF2, 0x4344): "FE_FillBytesD",
    (0xF2, 0x4349): "FE_MakeFlag_DrawKeyboard",
    (0xF2, 0x43FB): "FE_MakeFlag_Menu",  # the menu after Select: line 1 / line 2 / print
    (0xF2, 0x443F): "FE_MakeFlag_SwitchLine",
    (0xF2, 0x4449): "FE_MakeFlag_MenuInput",
    (0xF2, 0x4477): "FE_MakeFlag_MenuNext",
    (0xF2, 0x448C): "FE_MakeFlag_MenuDraw",
    (0xF2, 0x4499): "FE_MakeFlag_MenuPrevious",
    (0xF2, 0x44B0): "FE_PrintMenuInput",
    (0xF2, 0x44ED): "FE_PrintMenuNext",
    (0xF2, 0x4528): "FE_PrintMenuPrevious",
    (0xF2, 0x453F): "FE_HideMenuCursor",
    (0xF2, 0x455D): "FE_ShowMenuCursor",
    (0xF2, 0x457B): "FE_LoadMenuFrameTiles",
    (0xF2, 0x459A): "FE_SlideSpritesRight",
    (0xF2, 0x45C8): "FE_ShiftSpritesX",
    (0xF2, 0x45D9): "FE_MakeFlag_DarknessMenu",
    (0xF2, 0x464A): "FE_MakeFlag_DarknessInput",
    (0xF2, 0x466E): "FE_MakeFlag_PrintMenu",
    (0xF2, 0x476C): "FE_SlideSpritesLeftScroll",
    (0xF2, 0x4799): "FE_SlideSpritesRightScroll",
    (0xF2, 0x47C6): "FE_MakeFlag_OpenDarkness",
    (0xF2, 0x4810): "FE_MakeFlag_OpenPrintChoice",
    (0xF2, 0x485C): "FE_MakeFlag_BorderMenu",  # left/right pick the banner's border
    (0xF2, 0x4893): "FE_MakeFlag_DrawBorderChoice",
    (0xF2, 0x48EF): "FE_MakeFlag_BorderLoop",
    (0xF2, 0x49AF): "FE_TurnChoiceRight",  # also the language select
    (0xF2, 0x49F9): "FE_TurnChoiceLeft",
    (0xF2, 0x4BE5): "FE_MakeFlag_PrintBanner",
    (0xF2, 0x4C53): "FE_MakeFlag_SetUpLines",
    (0xF2, 0x4CA9): "FE_ClearBannerBuffer",  # WRAM $d000-$d9ff
    (0xF2, 0x4CB0): "FE_ClearBytes",
    (0xF2, 0x4CB9): "FE_ClearBannerTail",
    (0xF2, 0x4CC4): "FE_ScrollBannerBuffer",
    (0xF2, 0x4CD9): "FE_AdvanceBannerLines",
    (0xF2, 0x4D02): "FE_MakeFlag_PrintNextStrip",
    (0xF2, 0x4DED): "FE_MakeFlag_PrintFirstStrip",
    (0xF2, 0x4EBD): "FE_MakeFlag_SetLine1",
    (0xF2, 0x4ED1): "FE_MakeFlag_SetLine2",
    (0xF2, 0x4EE5): "FE_MakeFlag_GetLine1",
    (0xF2, 0x4EF9): "FE_MakeFlag_GetLine2",
    (0xF2, 0x4F0D): "FE_DrawBannerText",  # each character as a big letter from LetterPieces
    (0xF2, 0x4F35): "FE_BannerHasRoom",
    (0xF2, 0x4F44): "FE_AddHLToDE",
    (0xF2, 0x4F48): "FE_DrawBigLetter",
    (0xF2, 0x4FDD): "FE_DrawBigLetterTile",
    (0xF2, 0x5017): "FE_DrawBigLetterTile_Copy",
    (0xF2, 0x502B): "FE_PrintBannerStrip",
    (0xF2, 0x504D): "FE_PrintBannerStripShort",
    (0xF2, 0x506F): "FE_PrintBannerStripNoMargins",
    (0xF2, 0x5091): "FE_DrawBannerBorder",
    (0xF2, 0x50CF): "FE_CopyFarBytesTwice",
    (0xF2, 0x50DF): "FE_DrawBannerEndPiece",  # one of eight end pieces from $f2:5760, chosen at random
    (0xF2, 0x5120): "FE_DrawBannerStartPiece",
    (0xF2, 0x5161): "FE_CopyBannerPiece",
    (0xF2, 0x5188): "FE_FarCopyB",
    (0xF2, 0x5192): "FE_CopyBannerPieceRows",
    (0xF2, 0x63A0): "FE_IR_Init",  # infrared port on (rRP), waits, sets the timing for single or double speed
    (0xF2, 0x63D8): "FE_IR_WaitHigh",
    (0xF2, 0x63E0): "FE_IR_WaitLow",
    (0xF2, 0x63E8): "FE_IR_LightOn",
    (0xF2, 0x63EF): "FE_IR_LightOff",
    (0xF2, 0x63F6): "FE_IR_ReceiveHandshake",
    (0xF2, 0x6442): "FE_IR_SendHandshake",
    (0xF2, 0x6490): "FE_IR_Off",
    (0xF2, 0x6499): "FE_IR_SendPacket",  # $5a, length, data, checksum
    (0xF2, 0x64E5): "FE_IR_SendBytes",
    (0xF2, 0x6560): "FE_IR_SetError",
    (0xF2, 0x6572): "FE_IR_ReceivePacket",
    (0xF2, 0x65CD): "FE_IR_ReceiveBytes",
    (0xF2, 0x6652): "FE_IR_SendPacket_Entry",
    (0xF2, 0x6657): "FE_IR_ReceivePacket_Entry",
    (0xF2, 0x665C): "FE_IR_Nop",
    (0xF2, 0x665D): "FE_IR_Delay",
    (0xF2, 0x66E2): "FE_LinkResult_Compare",
    (0xF2, 0x66E5): "FE_LinkResult_GameOver",
    (0xF2, 0x66E8): "FE_LinkResult_TwoScores",
    (0xF2, 0x66EB): "FE_LinkResult_Zero",
    (0xF2, 0x68FC): "FE_DrawText_YouDraw",
    (0xF2, 0x6914): "FE_DrawText_YouWin",
    (0xF2, 0x692C): "FE_DrawText_YouLose",
    (0xF2, 0x6945): "FE_DrawText_GameOver",
    (0xF2, 0x695D): "FE_DrawText_Player1Wins",
    (0xF2, 0x6975): "FE_DrawText_Player1Loses",
    (0xF2, 0x698D): "FE_DrawText_Player1Draws",
    (0xF2, 0x69A6): "FE_DrawText_Player2Wins",
    (0xF2, 0x69BE): "FE_DrawText_Player2Loses",
    (0xF2, 0x69D6): "FE_DrawText_Player2Draws",
    (0xF2, 0x6A72): "FE_Link",  # main menu -> Link: connects, then the link ring
    (0xF2, 0x6C65): "FE_LinkFishing1_Start",  # Funky's Fishing ($50:4000) over the link cable
    (0xF2, 0x6E25): "FE_Link_Nop",
    (0xF2, 0x6E26): "FE_Link_ShowScreen",
    (0xF2, 0x6E95): "FE_LinkMenu",
    (0xF2, 0x6EBA): "FE_LinkMenu_Input",
    (0xF2, 0x6EF4): "FE_LinkMenu_Back",  # from the link ring: tells the other Game Boy ($77)
    (0xF2, 0x6F52): "FE_Link_StartHandshake",  # $bb / $66 exchange
    (0xF2, 0x6F77): "FE_Link_WaitForPartner",
    (0xF2, 0x7060): "FE_Link_ExchangeByte",
    (0xF2, 0x7099): "FE_Link_ExchangeChoices",
    (0xF2, 0x70DF): "FE_Link_AgreeOnChoices",  # takes each value both Game Boys sent the same, else the first
    (0xF2, 0x7102): "FE_Link_MajorityOfThree",
    (0xF2, 0x710D): "FE_ClearPalette7",
    (0xF2, 0x7123): "FE_RestorePalette7",
    (0xF2, 0x71AC): "FE_Padding_F2",
    # --- Crosshair Cranky, bank $F5 (game numbers: 0 Buddies Beware, 1 Barrel O'Kremlings, 2 Wanted,
    #     3 Kremling Krackdown, 4 Kremlings and Kongs, 5 Galleon Gunner)
    (0xF4, 0x4000): "Cranky_LoadPicture",  # as FE_LoadPicture, keeping the sound running
    (0xF4, 0x4082): "Cranky_LoadPictureTiles_8800",
    (0xF4, 0x40AF): "Cranky_LoadPictureTiles_9000",
    (0xF4, 0x40B6): "Cranky_HDMAAcrossBanks",
    (0xF4, 0x4194): "Cranky_InstallSpriteCopy",  # copies Cranky_FarCopySprites_Code to $ccdc
    (0xF4, 0x41C3): "Cranky_FadeIn",
    (0xF4, 0x41FA): "Cranky_FadeOut",
    (0xF4, 0x4223): "Cranky_UploadPalettes",
    (0xF4, 0x423C): "Cranky_UploadPaletteBytes",
    (0xF4, 0x4248): "Cranky_CopyOAM",  # 160 bytes to $fe00
    (0xF4, 0x442E): "Cranky_FarCopySprites_Code",  # runs at $ccdc
    (0xF4, 0x4473): "Cranky_StartHBlankDMA",
    (0xF4, 0x44BC): "Cranky_SetWRAMBank1",
    (0xF4, 0x44D6): "Cranky_DimForPause",
    (0xF4, 0x450C): "Cranky_UndimAfterPause",
    (0xF4, 0x4543): "Cranky_DimBackground",
    (0xF4, 0x4581): "Cranky_UndimBackground",
    (0xFE, 0x423E): "Cranky_ResetState",
    (0xFE, 0x429C): "Cranky_ClearGradient",
    (0xFE, 0x42A7): "Cranky_SetUpLinkGame",  # by game number, jp table at $46d8
    (0xFE, 0x42BA): "Cranky_SetUpLink_BuddiesBeware",
    (0xFE, 0x42BD): "Cranky_SetUpLink_BarrelOKremlings",
    (0xFE, 0x42C0): "Cranky_SetUpLink_Wanted",
    (0xFE, 0x42C3): "Cranky_SetUpLink_KremlingKrackdown",
    (0xFE, 0x42C6): "Cranky_SetUpLink_KremlingsAndKongs",
    (0xFE, 0x430F): "Cranky_SetUpLink_Wanted_Body",
    (0xFE, 0x43AB): "Cranky_LoadBackground",  # the game's picture and song from CrankyBackgrounds
    (0xFE, 0x44CA): "Cranky_LoadFont",
    (0xFE, 0x46FF): "Cranky_Shoot_BuddiesBeware",
    (0xFE, 0x4702): "Cranky_Shoot_BarrelOKremlings",
    (0xFE, 0x4705): "Cranky_Shoot_Wanted",
    (0xFE, 0x4708): "Cranky_Shoot_KremlingKrackdown",
    (0xFE, 0x470B): "Cranky_Shoot_KremlingsAndKongs",
    (0xFE, 0x470E): "Cranky_Shoot_GalleonGunner",
    (0xFE, 0x4979): "Cranky_Reload_BuddiesBeware",
    (0xFE, 0x497C): "Cranky_Reload_BarrelOKremlings",
    (0xFE, 0x497F): "Cranky_Reload_Wanted",
    (0xFE, 0x4982): "Cranky_Reload_KremlingKrackdown",
    (0xFE, 0x4985): "Cranky_Reload_KremlingsAndKongs",
    (0xFE, 0x4988): "Cranky_Reload_GalleonGunner",
    (0xFE, 0x49F9): "Cranky_UpdateTargets_BuddiesBeware",
    (0xFE, 0x49FC): "Cranky_UpdateTargets_BarrelOKremlings",
    (0xFE, 0x49FF): "Cranky_UpdateTargets_Wanted",
    (0xFE, 0x4A02): "Cranky_UpdateTargets_KremlingKrackdown",
    (0xFE, 0x4A05): "Cranky_UpdateTargets_KremlingsAndKongs",
    (0xFE, 0x4A08): "Cranky_UpdateTargets_GalleonGunner",
    (0xFE, 0x4E57): "Cranky_SetAmmoIcon_BuddiesBeware",
    (0xFE, 0x4E59): "Cranky_SetAmmoIcon_BarrelOKremlings",
    (0xFE, 0x4E5B): "Cranky_SetAmmoIcon_Wanted",
    (0xFE, 0x4E5D): "Cranky_SetAmmoIcon_KremlingKrackdown",
    (0xFE, 0x4E5F): "Cranky_SetAmmoIcon_KremlingsAndKongs",
    (0xFE, 0x59C2): "Cranky_Spawn_BuddiesBeware",
    (0xFE, 0x59C5): "Cranky_Spawn_BarrelOKremlings",
    (0xFE, 0x59C8): "Cranky_Spawn_Wanted",
    (0xFE, 0x59CB): "Cranky_Spawn_KremlingKrackdown",
    (0xFE, 0x59CE): "Cranky_Spawn_KremlingsAndKongs",
    (0xFE, 0x59D1): "Cranky_Spawn_GalleonGunner",
    (0xFE, 0x51E2): "Cranky_ActorType00",
    (0xFE, 0x51E5): "Cranky_ActorType01",
    (0xFE, 0x51E8): "Cranky_ActorType02",
    (0xFE, 0x51EB): "Cranky_ActorType03",
    (0xFE, 0x51EE): "Cranky_ActorType04",
    (0xFE, 0x51F1): "Cranky_ActorType05",
    (0xFE, 0x51F4): "Cranky_ActorType06",
    (0xFE, 0x51F7): "Cranky_ActorType07",
    (0xFE, 0x51FA): "Cranky_ActorType08",
    (0xFE, 0x51FD): "Cranky_ActorType09",
    (0xFE, 0x5200): "Cranky_ActorType10",
    (0xFE, 0x5203): "Cranky_ActorType11",
    (0xFE, 0x5206): "Cranky_ActorType12",
    (0xFE, 0x5209): "Cranky_ActorType13",
    (0xFE, 0x520C): "Cranky_ActorType14",
    (0xFE, 0x520F): "Cranky_ActorType15",
    (0xFE, 0x5212): "Cranky_ActorType16",
    (0xFE, 0x58AB): "Cranky_MoveActorDir0",
    (0xFE, 0x58AD): "Cranky_MoveActorDir1",
    (0xFE, 0x58AF): "Cranky_MoveActorDir2",
    (0xFE, 0x58B1): "Cranky_MoveActorDir3",
    (0xFE, 0x58B3): "Cranky_MoveActorDir4",
    (0xFE, 0x58B5): "Cranky_MoveActorDir5",
    (0xFE, 0x58B7): "Cranky_MoveActorDir6",
    (0xFE, 0x4A40): "Cranky_TestBitN_0",
    (0xFE, 0x4A7B): "Cranky_ResBitN_0",
    (0xFE, 0x4AB6): "Cranky_SetBitN_0",
    (0xFE, 0x4A42): "Cranky_TestBitN_1",
    (0xFE, 0x4A7D): "Cranky_ResBitN_1",
    (0xFE, 0x4AB8): "Cranky_SetBitN_1",
    (0xFE, 0x4A44): "Cranky_TestBitN_2",
    (0xFE, 0x4A7F): "Cranky_ResBitN_2",
    (0xFE, 0x4ABA): "Cranky_SetBitN_2",
    (0xFE, 0x4A46): "Cranky_TestBitN_3",
    (0xFE, 0x4A81): "Cranky_ResBitN_3",
    (0xFE, 0x4ABC): "Cranky_SetBitN_3",
    (0xFE, 0x4A48): "Cranky_TestBitN_4",
    (0xFE, 0x4A83): "Cranky_ResBitN_4",
    (0xFE, 0x4ABE): "Cranky_SetBitN_4",
    (0xFE, 0x4A4A): "Cranky_TestBitN_5",
    (0xFE, 0x4A85): "Cranky_ResBitN_5",
    (0xFE, 0x4AC0): "Cranky_SetBitN_5",
    (0xFE, 0x4A4C): "Cranky_TestBitN_6",
    (0xFE, 0x4A87): "Cranky_ResBitN_6",
    (0xFE, 0x4AC2): "Cranky_SetBitN_6",
    # --- Crosshair Cranky, bank $FE: the game. Actors are 32 slots of WRAM arrays (type $db00, x $db20,
    #     y $db40, flags $db60 ...); targets are 8 slots ($cbdc state, $cbe4 timer); score is BCD at
    #     $cbf1-$cbf3; shots left $cbee; game number [$cbbf]
    (0xFE, 0x407D): "Cranky_MainLoop",
    (0xFE, 0x40D2): "Cranky_GalleonGunner_CheckLost",
    (0xFE, 0x4107): "Cranky_BarrelOKremlings_UseBarrel",
    (0xFE, 0x4115): "Cranky_CheckGameOver",  # time up: tally, fade out, results
    (0xFE, 0x4711): "Cranky_Shoot_BuddiesBeware_Body",
    (0xFE, 0x474F): "Cranky_Shoot_BarrelOKremlings_Body",
    (0xFE, 0x47B2): "Cranky_Shoot_Wanted_Body",
    (0xFE, 0x4841): "Cranky_RemoveActor",
    (0xFE, 0x48C1): "Cranky_Shoot_Kremlings_Body",  # Kremling Krackdown and Kremlings and Kongs
    (0xFE, 0x4764): "Cranky_LinkHit_BarrelOKremlings_Body",
    (0xFE, 0x47C7): "Cranky_LinkHit_Wanted_Body",
    (0xFE, 0x48D6): "Cranky_LinkHit_Kremlings_Body",
    (0xFE, 0x4965): "Cranky_Reload",  # B, by game number (jp table at $4fe4)
    (0xFE, 0x49CE): "Cranky_GetTargetRecord",  # this player's target [$cbc0] in the game's position list ($789b)
    (0xFE, 0x49EA): "Cranky_UpdateTargets",  # by game number, jp table at $50ac
    (0xFE, 0x4A34): "Cranky_UpdateTargets_None",
    (0xFE, 0x4A35): "Cranky_TestBitN",
    (0xFE, 0x4A4E): "Cranky_TestBitN_Body",
    (0xFE, 0x4A70): "Cranky_ResBitN",
    (0xFE, 0x4A89): "Cranky_ResBitN_Body",
    (0xFE, 0x4AAB): "Cranky_SetBitN",
    (0xFE, 0x4AC4): "Cranky_SetBitN_Body",
    (0xFE, 0x4AF3): "Cranky_DrawCrosshairAt",
    (0xFE, 0x4B5B): "Cranky_BeginOAM",
    (0xFE, 0x4B77): "Cranky_SwapTileBuffer",
    (0xFE, 0x4BAC): "Cranky_SwapTileBuffer_B",
    (0xFE, 0x4BE1): "Cranky_SwapTileBuffer_A",
    (0xFE, 0x4BEC): "Cranky_CopyOAMBuffer",  # $c000 -> $cb00
    (0xFE, 0x4C04): "Cranky_ClearOAMTileBank",
    (0xFE, 0x4C13): "Cranky_ShiftOAMTiles",
    (0xFE, 0x4C26): "Cranky_AnimateBackgroundTiles",  # CrankyTileAnimTable ($79cf)
    (0xFE, 0x4D0D): "Cranky_FlashScore",
    (0xFE, 0x4D2D): "Cranky_SubtractPoints",
    (0xFE, 0x4D6E): "Cranky_DrawScore",
    (0xFE, 0x4E2D): "Cranky_DigitBlinkDown",
    (0xFE, 0x4E37): "Cranky_DigitRollUp",
    (0xFE, 0x4E4A): "Cranky_SetAmmoIcon",  # by game number, jr table at $55c1
    (0xFE, 0x4E61): "Cranky_SetAmmoIcon_Common",
    (0xFE, 0x5016): "Cranky_PauseNext",
    (0xFE, 0x502C): "Cranky_PausePrevious",
    (0xFE, 0x5042): "Cranky_PauseShowCursor",
    (0xFE, 0x508A): "Cranky_PauseHideCursor",
    (0xFE, 0x50D2): "Cranky_PauseSetItem",
    (0xFE, 0x50E7): "Cranky_DrawPauseText",
    (0xFE, 0x43CE): "Cranky_DrawTargets",
    (0xFE, 0x4497): "Cranky_DrawTarget",
    (0xFE, 0x420E): "Cranky_LoadPalettes",  # the game's eight sprite palettes from $7ba9
    (0xFE, 0x51BC): "Cranky_RunActors",  # each of the 32 actors by type, jp table at $5cd8
    (0xFE, 0x51D8): "Cranky_NextActor",
    (0xFE, 0x5215): "Cranky_Actor_BuddiesBeware_Buddy",  # types 1-3
    (0xFE, 0x5274): "Cranky_Actor_BuddiesBeware_Run",  # type 4
    (0xFE, 0x52B4): "Cranky_Actor_BuddiesBeware_AtHole",
    (0xFE, 0x532E): "Cranky_Actor_BuddiesBeware_CheckRowEnd",
    (0xFE, 0x53D2): "Cranky_Actor_BuddiesBeware_FindHole",
    (0xFE, 0x5404): "Cranky_Actor_Barrel",  # type 5: Barrel O'Kremlings and Wanted
    (0xFE, 0x5488): "Cranky_Actor_Type6",
    (0xFE, 0x54AF): "Cranky_Actor_Kremling_Arrive",  # type 8: Kremling Krackdown, Kremlings and Kongs
    (0xFE, 0x552C): "Cranky_Actor_Kremling_Steal",  # type 9
    (0xFE, 0x55E4): "Cranky_Actor_Kremling_Leave",  # type 7
    (0xFE, 0x5613): "Cranky_Actor_Kong_Arrive",  # type 11: Kremlings and Kongs
    (0xFE, 0x5693): "Cranky_Actor_Kong_Leave",  # type 10
    (0xFE, 0x56B3): "Cranky_Actor_Kong_Sit",  # type 12
    (0xFE, 0x5713): "Cranky_Actor_Galleon13",
    (0xFE, 0x5750): "Cranky_Actor_Type15",
    (0xFE, 0x5753): "Cranky_Actor_GalleonSink",  # type 16
    (0xFE, 0x5770): "Cranky_Actor_GalleonSpawnShot",
    (0xFE, 0x541F): "Cranky_Type18_Wait",
    (0xFE, 0x580E): "Cranky_AnimateActor",
    (0xFE, 0x586F): "Cranky_MoveActor",  # by its speed and direction (jr table at $682f)
    (0xFE, 0x5899): "Cranky_MoveActorStep",
    (0xFE, 0x58B9): "Cranky_MoveActorDir_Body",
    (0xFE, 0x592F): "Cranky_DrawActors",
    (0xFE, 0x5954): "Cranky_DrawActor",
    (0xFE, 0x598C): "Cranky_FindFreeActor",
    (0xFE, 0x59B3): "Cranky_Spawn",  # by game number, jp table at $6946
    (0xFE, 0x59E6): "Cranky_Spawn_BuddiesBeware_Body",
    (0xFE, 0x5A81): "Cranky_BuddiesBeware_CountActors",
    (0xFE, 0x5AB7): "Cranky_BuddiesBeware_SpawnBuddy",
    (0xFE, 0x5B16): "Cranky_BuddiesBeware_SpawnKremling",
    (0xFE, 0x5B74): "Cranky_BuddiesBeware_SpawnOther",
    (0xFE, 0x5C4A): "Cranky_InitActor",
    (0xFE, 0x5CF5): "Cranky_BarrelOKremlings_SpawnBarrel",
    (0xFE, 0x5F55): "Cranky_Wanted_SpawnSuspect",
    (0xFE, 0x5F68): "Cranky_Wanted_SpawnWanted",
    (0xFE, 0x5F74): "Cranky_Wanted_SpawnRandom",
    (0xFE, 0x627D): "Cranky_Spawn_GalleonGunner_Body",
    # --- Funky's Fishing (banks $50-$52). WRAM: joypad held/pressed $dd6f/$dd70; three characters
    #     ($dd81 Funky, $dd8d the rod, $dd99 the hook: anim records of 12 bytes); fish in 8 slots of
    #     16 bytes at $dda8 ([$de28] in use); 8 slots of 12 bytes at $de2c for hooked fish ([$de8c]);
    #     score BCD $de9b-$de9e, points to add $de9f; line meter [$deb1] (0-$4f)
    (0x50, 0x4000): "Fishing_Start",  # far-jumped to from the front end: saves the stack, installs the runtime, loads the screen
    (0x50, 0x418B): "Fishing_InstallRuntime",  # FishingRuntime ($51:42c2) -> $cb00
    (0x50, 0x41AD): "Fishing_LinkFrame",
    (0x50, 0x4246): "Fishing_LinkFinishOAM",
    (0x50, 0x4251): "Fishing_SetSTATHandler",
    (0x50, 0x428E): "Fishing_InitCharacters",  # Donkey Kong (anim $0d), Enguarde (9), the hook ($0e)
    (0x50, 0x437B): "Fishing_LinkSendState",  # score and meter to the other Game Boy
    (0x50, 0x447D): "Fishing_LinkReceiveState",
    (0x50, 0x4560): "Fishing_LinkCheckPacket",  # checksum of the 14 bytes received
    (0x50, 0x45A1): "Fishing_CopyOAM",
    (0x50, 0x4790): "Fishing_AnimateAll",
    (0x50, 0x47A3): "Fishing_MoveRod",
    (0x50, 0x4817): "Fishing_MoveHook",
    (0x50, 0x4913): "Fishing_DrawFunky",
    (0x50, 0x4948): "Fishing_DrawRod",
    (0x50, 0x497D): "Fishing_Return51C1",
    (0x50, 0x497E): "Fishing_DrawHook",
    (0x50, 0x49B3): "Fishing_Return51F7",
    (0x50, 0x49EE): "Fishing_HookPhysics",
    (0x50, 0x4AC4): "Fishing_ReelHook",  # the hook follows the rod's tip; up and down move it
    (0x50, 0x4C75): "Fishing_StartHDMA",
    (0x50, 0x4D01): "Fishing_FadeIn",
    (0x50, 0x4D17): "Fishing_FadeOut",
    (0x50, 0x4D2A): "Fishing_ClearRestOfOAM",
    (0x50, 0x4D34): "Fishing_SetAnim",  # anim b of FishingAnimTable for the record at hl ($52:4000)
    (0x50, 0x4D50): "Fishing_Return60F2",
    (0x50, 0x4D51): "Fishing_ScaleWord",
    (0x50, 0x4D79): "Fishing_ScaleWord2",
    (0x50, 0x4DA9): "Fishing_ScaleWord3",
    (0x50, 0x4DDC): "Fishing_ScaleWordRead",
    (0x50, 0x4DE8): "Fishing_SignedDifference",
    (0x50, 0x4DF6): "Fishing_ReadJoypad",  # hl = held, de = pressed; A+B+Select+Start resets
    (0x50, 0x4E1A): "Fishing_FindButton",
    (0x50, 0x4E27): "Fishing_SetDoubleSpeed",
    (0x50, 0x4E49): "Fishing_ToggleCPUSpeed",
    (0x50, 0x4E85): "Fishing_ClearWRAM",
    (0x50, 0x4E93): "Fishing_ClearVRAM",
    (0x50, 0x4EC3): "Fishing_ClearOAMBuffer",
    (0x50, 0x4ECE): "Fishing_OAMDMA_Code",  # runs at $ff80
    (0x50, 0x4ED8): "Fishing_HighestBitMask",
    (0x50, 0x4F13): "Fishing_RangeMask16",
    (0x50, 0x4F25): "Fishing_InitRandomFromDIV",
    (0x50, 0x4F4A): "Fishing_InitRandom",  # the generator's 1 KB state from FishingRandomSeed
    (0x50, 0x4F70): "Fishing_InitRandomIndices",
    (0x50, 0x4F7E): "Fishing_RandomSeedFromDIV",
    (0x50, 0x4FBD): "Fishing_RandomStep",  # lagged Fibonacci over $d96f, indices $d96d/$d96e
    (0x50, 0x4FFF): "Fishing_RandomRange",  # b <= result <= c
    (0x50, 0x5036): "Fishing_RandomRange16",
    (0x50, 0x506C): "Fishing_SignedDifference2",
    (0x50, 0x507A): "Fishing_MultiplySigned",
    (0x50, 0x50FA): "Fishing_Multiply16",
    (0x50, 0x5136): "Fishing_Multiply8",
    (0x50, 0x5185): "Fishing_Divide",
    (0x50, 0x51C3): "Fishing_IsWithin",
    (0x50, 0x51DC): "Fishing_IsBelow",
    (0x50, 0x51E7): "Fishing_CompareBCDE",
    (0x50, 0x51ED): "Fishing_CompareBCHL",
    (0x50, 0x51F3): "Fishing_CompareDEHL",
    (0x50, 0x51F9): "Fishing_AddDEToBC",
    (0x50, 0x5200): "Fishing_SubDEFromBC",
    (0x50, 0x5207): "Fishing_LoadPalette",
    (0x50, 0x5254): "Fishing_ReadBGPalettes",
    (0x50, 0x535E): "Fishing_UploadBGPalettes",
    (0x50, 0x53E5): "Fishing_UploadOBJPalettes",
    (0x50, 0x53F3): "Fishing_UploadOBJPalettesN",
    (0x50, 0x5405): "Fishing_UploadBGPalettesN",
    (0x50, 0x5417): "Fishing_MultiplyFade",
    (0x50, 0x543A): "Fishing_ScalePalettes",
    (0x50, 0x548A): "Fishing_UnpackPalettes",
    (0x50, 0x54C2): "Fishing_FadePalettes",  # from level h to l in b steps
    (0x50, 0x5543): "Fishing_FadeAllPalettes",
    (0x50, 0x55F8): "Fishing_SubClamped",
    (0x50, 0x5610): "Fishing_AddClamped",
    (0x50, 0x5627): "Fishing_AnimTimer",
    (0x50, 0x5640): "Fishing_UpdateAnim",
    (0x50, 0x5685): "Fishing_Return6A23",
    (0x50, 0x5686): "Fishing_Animate",  # next frame of an anim record
    (0x50, 0x57BA): "Fishing_DrawPauseWindow",
    (0x50, 0x5837): "Fishing_DrawPauseText",
    (0x50, 0x5854): "Fishing_DrawPauseCursor",
    (0x50, 0x5B22): "Fishing_PauseInput",
    (0x50, 0x5C29): "Fishing_DimForPause",
    (0x50, 0x5C4F): "Fishing_UndimAfterPause",
    (0x50, 0x5C70): "Fishing_PauseFade",
    (0x51, 0x4000): "Fishing_LoadScreen",  # one-player screen ($6a90) or the two-player one ($6d60), palettes, box
    (0x51, 0x409D): "Fishing_UploadScreenMap",
    (0x51, 0x40FE): "Fishing_LoadTiles",
    (0x51, 0x41A4): "Fishing_StartHDMA_51",
    (0x51, 0x41B4): "Fishing_UploadBGPalettes_51",
    (0x51, 0x423B): "Fishing_UploadOBJPalettes_51",
    (0x52, 0x4000): "Fishing_SetAnimRecord",  # from FishingAnimTable
    (0x52, 0x404B): "Fishing_DrawAnimFrame",  # sprites and tiles of the record's current frame
    (0x52, 0x4071): "Fishing_AllocOAM",
    (0x52, 0x409F): "Fishing_AllocTileBuffer",
    (0x52, 0x40BE): "Fishing_WriteSprites",
    (0x52, 0x40F4): "Fishing_CopyFrameTiles",
    (0x52, 0x4158): "Fishing_BeginFrame",  # resets the OAM and tile buffers (double-buffered by [$c8a4])
    (0x50, 0x4C63): "Fishing_IsPointInBox",
    # --- Hi-Score screen (bank $55), a second small program sharing Funky's Fishing's runtime.
    #     Table in save RAM in three copies ($b400, $b427, $b44e): signature $48 $08, five names
    #     ($dd9c, 3 characters) and BCD scores ($ddab, 4 bytes), checksum ($dd9a)
    (0x51, 0x4014): "HiScore_EnterName",  # three letters drawn as sprites
    # --- remaining main-game routines
    (0x04, 0x56AB): "Tire_SetBounceFlag",  # called from the tire's animations: OBJ_ANIM_WORD = $ff
    (0x04, 0x56B2): "Tire_ClearBounceFlag",
    (0x05, 0x4001): "WorldMap_DrawMetasprite",  # from WorldMapMetasprites
    (0x05, 0x4167): "WorldMap_DrawKong",  # Donkey Kong, Diddy or both, by $c30f and $c310
    (0x05, 0x419F): "WorldMap_DrawLevelMarkers",
    (0x05, 0x41F7): "WorldMap_DrawCursor",
    (0x07, 0x4192): "Title_UpdatePalettes",  # the colour changes listed at $cf00
    (0x07, 0x43AF): "Title_StartHDMA",
    (0x09, 0x4DC5): "HandSlap_Hitbox",  # spawned by Player_HandSlap: hits what it touches for 16 frames
    (0x09, 0x5148): "PlayerRambi_Jump",
    (0x09, 0x5162): "PlayerRambi_Bounce",
    (0x09, 0x529A): "PlayerExpresso_Jump",
    (0x09, 0x5537): "PlayerWinky_Jump",
    (0x09, 0x5EB4): "Player_HurtExitToEntrance",
    (0x09, 0x5ED1): "Player_LetGoWhenHurt",  # by what the player holds (OBJ_VAR_37): barrel, rope, cart...
    (0x09, 0x623E): "SwapKongs_Partner",  # the Kong that steps aside when the two swap
    (0x09, 0x628B): "Player_ApplySlope",  # by the terrain under the player (TerrainTable_09_63c6/63d6)
    (0x09, 0x6446): "Player_RidingBarrel",
    (0x09, 0x6735): "Player_SetFacingBits",
    (0x09, 0x6789): "Player_StoreFacing",
    (0x09, 0x679D): "Obj_KnockAway",  # sends the object away from the player
    (0x09, 0x684E): "Player_ApplySlope_Entry",
    (0x09, 0x6BB1): "Barrel_RideTouch",  # landing on a thrown barrel rides it
    (0x09, 0x6EF8): "BarrelBreak_Effect",  # spawned by BreakBarrel
    (0x09, 0x76F2): "BuriedItem_Touch",  # landing on the spot at full fall speed releases a KONG letter and patches the map
    (0x0D, 0x4130): "RareLogo_Init",
    (0x0D, 0x4216): "RareLogo_LoadAttributes",
    (0x0D, 0x4266): "RareLogo_DecodeFrame",  # run-length frames into $c800
    (0x0D, 0x4292): "RareLogo_StartHDMA",
    (0x0A, 0x4001): "Obj_GetFacingOffset",  # (OBJ_ANIM_WORD, OBJ_ANIM_WORD + 1), x mirrored when the object faces left
    (0x0A, 0x4422): "VeryGnawty_TurnAtEdge",
    (0x0A, 0x45AF): "MasterNecky_Bob",  # sine bob around OBJ_VAR_31
    (0x0A, 0x4888): "Obj_DoNothing_0A",
    (0x0A, 0x4E2C): "KingKRool_HopInAir",
    (0x0A, 0x4E3F): "KingKRool_Hopping",
    (0x0A, 0x4F01): "KingKRool_HopPause",
    (0x0A, 0x4F0E): "KingKRool_WaitForProjectiles",  # until every object of his spawn group is gone
    (0x0A, 0x4F20): "KingKRool_SpawnProjectile",
    (0x0A, 0x4F7A): "KingKRool_ThrowPause",  # then throws at a speed from WordTable_0a_5005
    (0x0A, 0x4FDB): "KingKRool_JumpBetweenThrows",
    (0x0A, 0x503A): "KingKRool_LandAfterTurn",
    (0x0A, 0x5FC1): "Bitesize_SaveBaseY",
    (0x0A, 0x6087): "Fish_TurnAndFace",
    (0x0A, 0x6595): "MiniNecky_RunScript",
    (0x0A, 0x68D7): "Croctopus_SetSpinAnim",
    (0x0A, 0x68F0): "Croctopus_SetRestAnim",
    # --- bank $00: game states (the jp table at $0301; the number is what $ff84 holds)
    (0x00, 0x2618): "State_NewGame",  # $0a
    (0x00, 0x2C59): "State_RareLogoInit",  # $10
    (0x00, 0x2C71): "State_RareLogoLoad",  # $13
    (0x00, 0x0F51): "State_ClearOAM",  # $16
    (0x00, 0x3971): "State_PlaySong",  # $19: song from the flow script
    (0x00, 0x05EF): "State_EnterShop",  # $22: by the location type [$c30c]
    # DK's banana hoard, the room Entrance_BananaHoard leads to after the game
    (0x0C, 0x7E9A): "LevelObjects_BananaHoard",
    # two data leftovers no rule names
    (0x5B, 0x77F8): "PicturePalettes_Black",   # all black; no picture record points here
    # the ending (flow script, bank $0D): credits, then the end message
    (0x00, 0x1C7B): "State_WorldMapWalk",  # $31
    (0x00, 0x1D3F): "State_WorldMapScroll",  # $34
    (0x00, 0x25B3): "State_Title",  # $37
    (0x00, 0x2E7A): "State_Fading",  # $3d
    (0x00, 0x2C80): "State_RareLogo",  # $40
    (0x00, 0x1C28): "State_WorldMapLook",  # $43
    (0x00, 0x395B): "State_Wait",  # $46
    (0x00, 0x397A): "State_WaitForMusic",  # $49
    (0x00, 0x3981): "State_WaitForButton",  # $4c
    # --- bank $00: other routines
    (0x00, 0x13DB): "HUD_DrawBananas",
    (0x00, 0x142B): "HUD_DrawLives",
    (0x00, 0x1498): "HUD_DrawItems",
    (0x00, 0x16BA): "DrawIcon16",  # two 8x16 sprites, tiles $7c/$7e
    (0x00, 0x1798): "BuildSpawnGrid",  # the level's objects ($a800 table) into a grid by position
    (0x00, 0x192E): "SpawnBananaString",  # level object type $10
    (0x00, 0x194C): "SpawnObjectGroup",
    (0x00, 0x1DFB): "WorldMap_ReadNode",
    (0x00, 0x21BB): "WorldMap_UpdateNodeSong",
    (0x00, 0x2924): "SpawnHUD",
    (0x00, 0x297E): "SpawnStopGoTimer",  # level kind 4
    (0x00, 0x29A8): "SpawnSnowflakes",  # level kind 7
    (0x00, 0x29BC): "SpawnAnimalMask",  # animal bonus levels
    (0x00, 0x29DB): "SpawnMineCart",  # level kind 1 entered by cart
    (0x00, 0x2BC5): "DrawPauseScreen",
    (0x00, 0x2C15): "Pause_LoadPalette",
    (0x00, 0x3290): "Music_JumpHL",
    (0x00, 0x3301): "Music_UpdateVibrato",
    (0x00, 0x333F): "Music_UpdatePitchSlide",
    (0x00, 0x3376): "Sound_WriteChannelRegisters",
    # --- bank $0F: shops, new game, save files
    (0x0F, 0x4001): "Shop_CandysChallenge",
    (0x0F, 0x40BE): "Shop_CrankysCabin",
    (0x0F, 0x4135): "Shop_FunkysFlights",
    (0x0F, 0x41C9): "Shop_SpawnKong",
    (0x0F, 0x41F0): "Shop_SpawnExtra",
    (0x0F, 0x420D): "Shop_SpawnOnce",
    (0x0F, 0x4240): "Shop_KongReactTimer",
    (0x0F, 0x4267): "Shop_KongCelebrate",
    (0x0F, 0x4285): "FunkysPlane_Bob",
    (0x0F, 0x42A5): "Shop_Input",
    (0x0F, 0x4331): "Shop_SetKongAnim",
    (0x0F, 0x4364): "Shop_LeaveTimer",
    (0x0F, 0x437D): "Shop_FlyAwayTimer",
    (0x0F, 0x439B): "Shop_Update",
    (0x0F, 0x4507): "Shop_SetDestination",
    (0x0F, 0x4517): "NewGame_InitState",  # five lives, counters cleared
    (0x0F, 0x4598): "Save_MarkLevelCleared",
    (0x0F, 0x4681): "Save_CheckFiles",  # at start-up: each file against its checksum, from the backup copies when needed
    (0x0F, 0x46A7): "Save_Checksum",  # seeded with $aa55
    (0x0F, 0x46C1): "Save_EraseFile",
    (0x0A, 0x6BDB): "Millstone_Despawn",
    # counterparts of retail routines that the demo has in another form
    # (what is different: docs/differences.md), and routines only the demo has
    (0x00, 0x0233): "InstallInterruptTrampolines",
    (0x00, 0x034F): "CharToTile",
    (0x00, 0x036E): "DisableLCD",  # waits for line $91; no caller found
    (0x00, 0x0423): "ClearBGMap",  # both VRAM banks, by HDMA from a cleared wWRAMX
    (0x00, 0x0716): "LoadRandomText",  # e = a random number below e; retail also keeps the last result, so as not to repeat it
    (0x00, 0x0BC2): "LoadMap",
    (0x00, 0x15A3): "UpdateBananas",  # the object itself is Bananas (bank $0a)
    (0x00, 0x16E2): "DrawCollectedBanana",  # one 8x16 sprite, tile $78
    (0x00, 0x1F40): "WorldMap_SetUpMarkers",
    (0x00, 0x1FF0): "WorldMap_SetMarker9",  # no caller found
    (0x00, 0x1FF7): "WorldMap_GetLevelState",
    (0x00, 0x2011): "WorldMap_GetPathBits",
    (0x00, 0x2990): "SpawnLightsFlicker",
    (0x00, 0x2A2F): "UpdateCamera",
    (0x00, 0x2C10): "Pause_RestorePalette",
    (0x00, 0x2C36): "ResetPlatformList",
    (0x00, 0x2C3C): "CommitPlatformList",
    (0x00, 0x2D0C): "AllocObjPalette",  # palettes from SRAM $b800, slots at $b700
    (0x00, 0x2D7A): "FreeObjPalette",
    (0x00, 0x2DA3): "UploadBGPalettesNow",  # 8 palettes from hl straight to the hardware; retail goes through wPaletteUpdate
    (0x00, 0x2EDD): "Save_ComputeSummaries",
    (0x00, 0x2F43): "AddCarryBCD",
    (0x00, 0x31B4): "StartQueuedSFX",  # no check of the sound effects option, unlike retail
    (0x00, 0x33F0): "GetChannelPanMask",
    (0x00, 0x3903): "SetFlowPointer",
    (0x00, 0x3989): "State_ClearBGMap",  # $28
    (0x00, 0x3C2D): "SwingingRope_Touch",
    (0x05, 0x41DE): "WorldMap_DrawGalleon",
    (0x05, 0x4269): "WorldMap_LoadGalleonTiles",
    (0x07, 0x4001): "Title_Init",
    (0x08, 0x4088): "LevelFadeIn",
    (0x08, 0x40A6): "Player_ExitFade",
    (0x08, 0x40C5): "LevelFadeStep",  # shared by the fades in and out
    (0x08, 0x40E3): "CollideWithTerrain",
    (0x08, 0x4575): "MatchBonus",
    (0x08, 0x472E): "ShuffleBonus",
    (0x08, 0x480D): "ShuffleBonus_WaitForChoice",
    (0x08, 0x4886): "StompBonus",
    (0x08, 0x49DE): "StompBonus_Klaptrap_Stomped",
    (0x08, 0x4AD3): "BonusPrize_WaitCollected",
    (0x08, 0x4B2E): "Bonus_ShowPrize",
    (0x08, 0x51E0): "StickerPad",
    (0x08, 0x5214): "Sticker_FlyToHUD",
    (0x08, 0x522C): "IsStickerAvailable",  # retail also wants the right difficulty options for stickers 1-3
    (0x08, 0x525F): "InitObjectByKind",  # InitObject with entry de of the table that follows
    (0x08, 0x537A): "MineCartKrash_Parked",
    (0x08, 0x53AF): "MineCartKrash",
    (0x08, 0x5615): "AnimalBonus_LoadMask",
    (0x09, 0x4725): "StompBoss_Touch",
    (0x09, 0x4884): "KingKRool_Touch",
    (0x09, 0x4900): "Player_FreeFlight",  # test mode: the control pad moves the Kong anywhere, A ends it; wFreeFlight turns it on, and nothing sets that
    (0x09, 0x499B): "Player_EnterLevel_Begin",
    (0x09, 0x4AC4): "Player_OnGround",
    (0x09, 0x4CC6): "Player_InAir",
    (0x09, 0x4DD5): "Player_HandSlapEnd",
    (0x09, 0x55FF): "Player_Defeated_Begin",
    (0x09, 0x5622): "Player_Defeated_Wait",
    (0x09, 0x5819): "Player_LiftBarrel",
    (0x09, 0x584E): "Player_ThrowBarrel",
    (0x09, 0x586A): "Player_ThrowCarried",
    (0x09, 0x58FB): "Player_BeginThrow",
    (0x09, 0x5ADD): "Player_GrabRope",
    (0x09, 0x5B4C): "Player_ResetAnim",
    (0x09, 0x5CFA): "HurtPlayer",
    (0x09, 0x5F2D): "BouncePlayer",
    (0x09, 0x6023): "Player_Recoil",
    (0x09, 0x62E3): "Player_InMineCart",
    (0x09, 0x64DF): "Player_StartBarrelRide",
    (0x09, 0x65E5): "Player_ExitWait",
    (0x09, 0x673E): "Player_GetFacingOffset",
    (0x09, 0x6D88): "FuelBarrel_Touch",  # the tank holds $500 at most; retail has no limit
    (0x09, 0x71D2): "BarrelCannon_Touch",
    (0x09, 0x721D): "BarrelCannon",
    (0x09, 0x7621): "Army_Touch",
    (0x09, 0x767A): "Squidge_Touch",
    (0x09, 0x768B): "Chomps_Touch",
    (0x09, 0x769C): "ChompsJr_Touch",
    (0x09, 0x76AD): "Bitesize_Touch",
    (0x09, 0x77DC): "Entrance_Touch",
    (0x09, 0x787B): "Sticker_Touch",
    (0x09, 0x7903): "Rockkroc",
    (0x09, 0x79A7): "Platform_Touch",
    (0x09, 0x7AF8): "Krusha_Touch",
    (0x09, 0x7C0C): "MineCart_Touch",
    (0x0A, 0x40AD): "Obj_MoveToTarget",
    (0x0A, 0x4812): "QueenB_PaletteColour",
    (0x0A, 0x4827): "QueenB_SetHitColour",
    (0x0A, 0x4832): "QueenB_SetYellow",
    (0x0A, 0x483E): "QueenB_CycleColour",
    (0x0A, 0x4F64): "KingKRool_StartThrowPause",
    (0x0A, 0x5060): "KingKRool_RecoverThenRun",  # when his animation ends: sound $4e and back to running; set by the list at $09:48E6
    (0x0A, 0x5121): "BossDefeated_Banana",
    (0x0A, 0x5181): "KingKRool_AfterKredits",  # only sets wMapFlags bit 3; retail scrolls back and goes on with the fight
    (0x0A, 0x52BA): "HUD_PartnerIcon",
    (0x0A, 0x5601): "Bananas",
    (0x0A, 0x5665): "BarrelSupply",
    (0x0A, 0x5730): "Barrel_Dropped",
    (0x0A, 0x5939): "Kritter_Jump",
    (0x0A, 0x59AE): "Zinger_Move",
    (0x0A, 0x59EA): "Zinger_Move2",
    (0x0A, 0x5A58): "Klump_Start",
    (0x0A, 0x5A68): "Klump_Walk",
    (0x0A, 0x5FA0): "Army_StopRolling",
    (0x0A, 0x5FD2): "Bitesize",
    (0x0A, 0x5FE0): "Bitesize_Wave",
    (0x0A, 0x5FEE): "Bitesize_Swim",
    (0x0A, 0x602F): "Chomps",
    (0x0A, 0x603C): "Chomps_Swim",
    (0x0A, 0x605B): "ChompsJr",
    (0x0A, 0x6068): "ChompsJr_Swim",
    (0x0A, 0x61CA): "Klaptrap",
    (0x0A, 0x621E): "LoopElevator_SpawnChain",  # one elevator every so many pixels, 144 in all
    (0x0A, 0x63BB): "TrackPlatform_Wait",
    (0x0A, 0x63D8): "TrackPlatform_Move",
    (0x0A, 0x63E7): "FuelPlatform_Wait",
    (0x0A, 0x6411): "FuelPlatform_Move",
    (0x0A, 0x64FF): "Platform_Register",
    (0x0A, 0x6543): "Krusha",
    (0x0A, 0x6A02): "LightsFlicker",
    (0x0A, 0x6A1E): "StopGoTimer",
    (0x0A, 0x6A7B): "Millstone",
    (0x0A, 0x6B8E): "Millstone_Scripted",
    (0x0A, 0x6CEA): "BlackDrum",
    (0x0F, 0x44D8): "Shop_Leave",
    (0x0F, 0x4553): "NewGame_Reset",  # NewGame_InitState, clock to zero, both Kongs, location $2a
    (0x0F, 0x4567): "Save_StartFile",  # clock and world from the file; the location is $2a whatever the world
    (0x0F, 0x469D): "Save_WriteFile",  # only the checksum: no backup copies, unlike retail
    (0x0F, 0x46D4): "NewGame_EverythingOpen",  # test routine: 66 lives and every level of the file cleared; no caller
    (0x50, 0x4091): "Fishing_LinkGame",
    (0x50, 0x415F): "Fishing_QuitGame",  # clears the sprites, fades and returns d = $ff; Fishing_Quit in RAM ($cc22) jumps here
    (0x50, 0x4240): "Fishing_DrawCharacters",
    (0x50, 0x4263): "Fishing_InitScroll",
    (0x50, 0x42F5): "Fishing_Init",
    (0x50, 0x458D): "Fishing_VBlankWork",
    (0x50, 0x47FA): "Fishing_RodFollowScroll",
    (0x50, 0x4893): "Fishing_HookFollowScroll",
    (0x50, 0x48AA): "Fishing_ScrollWater",
    (0x50, 0x4BAF): "Fishing_Input",
    (0x50, 0x4C85): "Fishing_CountDownClock",  # a time limit as a clock in minutes and seconds; carry when it is over. wFishing_ClockOn is only ever cleared
    (0x50, 0x4E67): "Fishing_InitLCD",
    (0x50, 0x4EB8): "Fishing_ClearHRAM",
    (0x50, 0x59C6): "Fishing_LinkPauseSync",  # a = 0: wait for the partner to pause, 1: to go on
    (0x50, 0x59EB): "Fishing_LinkPauseSync_Begin",  # after the far call that reads the joypad
    (0x50, 0x5A3E): "Fishing_LinkPauseSync_End",
    (0x50, 0x5A6E): "Fishing_CheckPause",  # Start pressed?
    (0x50, 0x5AA3): "Fishing_LinkPause",
    (0x50, 0x5B08): "Fishing_LinkPause_Input",
    (0x50, 0x5B90): "Fishing_PartnerPaused",
    (0x50, 0x5BBF): "Fishing_PartnerPaused_Wait",
    (0x50, 0x5C13): "Fishing_PartnerPaused_Check",
    (0x50, 0x5C97): "Fishing_InitPause",
    (0xF0, 0x52FC): "FE_PlaySong_Code",
    (0xF1, 0x4000): "FE_Enter",
    (0xF1, 0x4017): "FE_Main",
    (0xF1, 0x4128): "FE_CrankyGameOver",  # FE_Main uses only its second half, .show (entry mode 3)
    (0xF1, 0x4ABB): "FE_SoundTest",
    (0xF1, 0x4B85): "FE_FunkysFishing_AfterGame",
    (0xF1, 0x4BA0): "FE_HiScore_Start",  # starts Crosshair Cranky game 5, Galleon Gunner
    (0xF1, 0x4BF3): "FE_HiScore_AfterGame",
    (0xF1, 0x500D): "FE_AdvanceFarPointer_F1",
    (0xF1, 0x5030): "FE_HDMAAcrossBanks_F1",
    (0xF1, 0x5713): "FE_ViewItems_Loop",  # an older View Items: two pages of five sprites that fly in
    (0xF1, 0x57F7): "FE_ViewItems_ShowPage",
    (0xF1, 0x5858): "FE_ViewItems_FlyIn",
    (0xF1, 0x587F): "FE_ViewItems_FlyOut",
    (0xF1, 0x5888): "FE_ViewItems_MoveItems",
    (0xF1, 0x58C4): "FE_ViewItems_SlideLeft",
    (0xF1, 0x58F2): "FE_ViewItems_StepOut",
    (0xF1, 0x5916): "FE_ViewItems_StepBack",
    (0xF1, 0x5942): "FE_ViewItems_SetUpPage",
    (0xF1, 0x5F55): "FE_Printer_Init",
    (0xF1, 0x6D6A): "FE_StickerBook",
    (0xF1, 0x751E): "FE_StickerBook_UnlockReceived",
    (0xF1, 0x797C): "FE_Alphabet",
    (0xF1, 0x7B6D): "FE_Alphabet_OpenPrintMenu",
    (0xF2, 0x6692): "FE_LinkGameResults",
    (0xF2, 0x66EE): "FE_LinkResult_CompareBody",
    (0xF2, 0x6771): "FE_LinkResult_GameOverBody",
    (0xF2, 0x67C8): "FE_LinkResult_TwoScoresBody",
    (0xF2, 0x687C): "FE_LinkResult_ZeroBody",
    (0xF2, 0x69EF): "FE_ReturnToBonusMenu",  # menu ring 2
    (0xF2, 0x6C49): "FE_LinkCranky1_AfterGame",
    (0xF2, 0x6CA7): "FE_LinkFishing1_AfterGame",
    (0xF2, 0x6DAC): "FE_LinkCranky2_AfterGame",
    (0xF2, 0x6E0A): "FE_LinkFishing2_AfterGame",
    (0xF4, 0x412E): "Cranky_UploadBGMap",
    (0xF4, 0x4161): "Cranky_UploadBGMap9C00",
    (0xF4, 0x41A3): "Cranky_ClearPalettes",
    (0xF4, 0x4485): "Cranky_WaitLineAndUpdateSound",
    (0xF4, 0x448F): "Cranky_RestoreBGMap",
    (0xF4, 0x44C1): "Cranky_WaitHBlank",  # retail's Cranky_LinkAndWaitVBlank without the link work
    (0xFE, 0x4000): "CrosshairCranky",
    (0xFE, 0x40F9): "Cranky_CountDownBarrels",  # the game is over when wCranky_Barrels reaches 0
    (0xFE, 0x41A6): "CrankyShowInstructions",
    (0xFE, 0x42CC): "Cranky_SetUpLink_BuddiesBeware_Body",
    (0xFE, 0x42F3): "Cranky_SetUpLink_BarrelOKremlings_Body",
    (0xFE, 0x4340): "Cranky_SetUpLink_KremlingsAndKongs_Body",
    (0xFE, 0x435F): "Cranky_SetUpLink_GalleonGunner_Body",
    (0xFE, 0x44F7): "Cranky_DrawScreen",
    (0xFE, 0x4563): "Cranky_LoadPauseFont",
    (0xFE, 0x4658): "Cranky_Input",
    (0xFE, 0x468F): "Cranky_CursorUp",
    (0xFE, 0x46A1): "Cranky_CursorDown",
    (0xFE, 0x46B3): "Cranky_CursorLeft",
    (0xFE, 0x46C5): "Cranky_CursorRight",
    (0xFE, 0x46D7): "Cranky_Shoot",
    (0xFE, 0x4964): "Cranky_Shoot_GalleonGunner_Body",  # empty
    (0xFE, 0x498B): "Cranky_Reload_BuddiesBeware_Body",
    (0xFE, 0x49B3): "Cranky_ReloadFull",
    (0xFE, 0x4A0B): "Cranky_UpdateTargets_BuddiesBeware_Body",
    (0xFE, 0x4AE6): "Cranky_DrawCrosshairAt",
    (0xFE, 0x4CEE): "Cranky_DrawAmmo",
    (0xFE, 0x4E8D): "Cranky_DrawPlayerIcon",
    (0xFE, 0x4EA4): "Cranky_GivePendingPoint",
    (0xFE, 0x4EC3): "Cranky_Pause",
    (0xFE, 0x4FEE): "Cranky_PauseLoop",
    (0xFE, 0x514C): "Cranky_SetPausePalettes",
    (0xFE, 0x5716): "Cranky_Actor_GalleonPort",
    (0xFE, 0x5CB7): "Cranky_Spawn_BarrelOKremlings_Body",
    (0xFE, 0x5DB7): "Cranky_Spawn_Wanted_Body",
    (0xFE, 0x5EAC): "Cranky_Wanted_ShowPoster",
    (0xFE, 0x5F1E): "Cranky_Wanted_PosterFrames",
    (0xFE, 0x6048): "Cranky_Spawn_KremlingsAndKongs_Body",  # one time in eight a Kong
    (0xFE, 0x6179): "Cranky_Spawn_Kremlings_Body",
}
