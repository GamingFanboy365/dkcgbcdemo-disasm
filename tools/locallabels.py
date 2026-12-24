"""Descriptive names for the local labels.

Most come from the retail disassembly, for the label at the same place in the
same routine.

tools/localnames.py names every jump target after the shape of the code around
it (.loop, .skip, .else_5a84). Here they get names for what the code there
does, from reading it. A label not listed keeps its structural name, where
that already says it (.return, .jp_NextObject, .done for a plain exit).

TEXT: bank -> lines of "Routine: address=name ...", continued on indented
lines. Addresses are the CPU's. names() checks that every entry still is a
local label of the routine it is listed under.
"""

TEXT = {
    0x00: """
OAMDMARoutine: 001f=wait
FillMemory: 002d=fill
SetDoubleSpeed: 00b0=wait_switch
SetNormalSpeed: 00cb=wait_switch
Init: 0155=restart 019c=clear_hram 01a7=copy_oam_dma 01b7=wait_release 01f2=main_loop
    021e=wait_vblank
NotGBC: 0269=wait_vblank 02a0=hang
CopyScreenTileMap: 035e=next_row 035f=next_tile
DisableLCD: 0379=wait_line 0383=return
WaitFrames_Unused: 0386=wait_vblank
Random: 03a1=check_bit_1 03a7=shift
HDMACopy: 03e3=wait_hdma
GetBitMask: 04ad=low_shift 04af=shift_low 04b5=high_byte 04be=high_shift 04c0=shift_high
Decompress: 04d1=fill 04d9=not_a_run 04e0=copy_literals 04e8=back_reference 04f6=copy_back
State_EnterShop: 066a=cranky 0681=funky
LCDSplitHandler: 06c9=near_bottom 06d0=set_edge_colour 06e4=at_top 06ec=blank_palette
    06fb=at_bottom 0705=restore_palette
LoadRandomText: 0719=reduce 071f=below
LoadTextString: 0751=next_char 0763=advance 0766=new_line 0776=end_of_text
WriteScrollEdges: 07a1=column_tiles 07ba=row_tiles 07d0=column_attrs 07eb=row_attrs
UpdateMapScroll: 0804=load_column 0813=load_row 0817=vertical 0821=load_column_vertical
    0830=load_row_vertical
LoadMapColumn: 0856=got_tile_x 085f=got_map_bank 0896=got_tile_y 08af=next_block
    08c5=got_block_bank
LoadMapRow: 0926=got_tile_y 0976=got_tile_x 097f=got_map_bank 0994=next_block
    09aa=got_block_bank 09ed=same_map_bank
LoadMapColumn_Vertical: 0a13=got_tile_x 0a47=got_tile_y 0a50=got_map_bank 0a6e=next_block
    0a84=got_block_bank 0ad8=same_map_bank
LoadMapRow_Vertical: 0afe=got_tile_y 0b07=got_map_bank 0b4f=got_tile_x 0b6d=next_block
    0b83=got_block_bank
LoadMap: 0bf1=load_layer 0c18=load_extra_layer
DrawMapArea: 0c7b=next_row 0c7e=next_block 0c88=got_map_bank 0c9f=got_block_bank
    0cab=got_plane 0cb7=next_tile_row 0cb9=next_tile 0cd4=same_map_bank 0cf7=wait_hdma
DrawMapArea_Vertical: 0d3b=next_row 0d3e=next_block 0d48=got_map_bank 0d68=got_block_bank
    0d74=got_plane 0d82=next_tile_row 0d84=next_tile 0dbd=wait_hdma
ApplyMapPatch: 0dda=next_row 0ddc=next_cell
SetMapCell: 0e04=got_map_bank 0e21=vertical 0e29=got_map_bank_vertical 0e4b=draw_if_visible
    0e91=got_block_bank 0e9a=next_tile_row 0e9c=wait_drawing 0ea1=wait_hblank 0eab=copy_tiles
    0eb6=wait_drawing_2 0ebb=wait_hblank_2 0ec8=copy_attrs
LoadCommonSpriteTiles: 0efe=wait_not_hblank 0f08=wait_hdma 0f21=wait_not_hblank_2
    0f2b=wait_hdma_2
ClearOAM: 0f49=hide_sprite
BuildOAM: 0f72=backward
AnimateSpriteTiles: 0fa1=wait_hdma
CopyOAMBuffersForward: 0fb6=copy_layer_2 0fc9=layer_1 0fd5=copy_layer_1 0fe8=layer_0
    0ff4=copy_layer_0 1003=fill_rest 1008=hide_next
CopyOAMBuffersBackward: 101f=copy_layer_0 1037=layer_1 1043=copy_layer_1 105b=layer_2
    1067=copy_layer_2 107f=fill_rest 1080=hide_next
DrawSpriteFrame: 10b9=got_tile_count 10d5=got_sprite_count 10fb=choose_flip 110a=next_sprite
    1119=got_x 112b=got_y 114d=advance 1152=finish 115e=wait_hdma 1163=return 1165=cancel_hdma
    116a=flip_x 1176=next_sprite_flip_x 1185=got_x_flip_x 1197=got_y_flip_x
    11b9=advance_flip_x 11c1=flip_y 11cd=next_sprite_flip_y 11dc=got_x_flip_y
    11ee=got_y_flip_y 1210=advance_flip_y 1218=own_attrs 1221=next_sprite_attrs
    1230=got_x_attrs 1242=got_y_attrs 1265=advance_attrs 126e=flip_x_attrs
    127a=next_sprite_flip_x_attrs 1289=got_x_flip_x_attrs 129b=got_y_flip_x_attrs
    12be=advance_flip_x_attrs
AnimateObject: 12df=next_command 1300=command 1325=cmd_jump 132a=cmd_call 1337=cmd_speed
    1340=cmd_xor_attr 134b=cmd_clear_flag 1355=cmd_sfx_1 135c=cmd_sfx_2 1363=cmd_sfx_3
    136a=cmd_sfx_4 1371=cmd_hitbox 137b=cmd_word
DrawObject: 1399=draw 13d6=restore_bank
HUD_DrawBananas: 141c=units_digit
HUD_DrawLives: 1489=units_digit 1494=store_layer_fill
HUD_DrawItems: 14d0=kong_letters 14f2=letter_o 150d=letter_n 1528=letter_g 1541=letters_done
    154a=row_of_icons 1562=next_icon 157b=icons_done 1580=icon_and_number
UpdateBananas: 15d7=next_row 15eb=next_banana 1609=right_half 161a=off_screen 161e=next_column
    162e=end_of_row 1649=finish
DrawRope: 168e=limit_bottom 1692=got_bottom 16a0=next_piece 16b6=store_layer_fill
InitObjectSlots: 1776=fill_free_list
BuildSpawnGrid: 17a0=next_object 17bc=find_end 17c4=advance 17ca=vertical
    17cd=next_object_vertical 17f4=find_end_vertical 17fc=advance_vertical
LoadLevelObjects: 1808=next_object 1811=copy_fields 1824=copy_string 182d=banana_strings
    1834=next_banana_string 1844=copy_rows
SpawnLevelObjects: 18cd=spawn 1910=banana_string 1915=object_group 1918=next_object
SpawnObjectGroup: 1960=count_member 196b=spawn
ApplyObjInit: 197c=start_list 1980=next_field 198f=word_field 199a=control 19a4=include_list
AllocObject: 19b5=take_slot 19ca=clear_slot
DeleteObject: 19fc=free_slot
UpdateSpawnWindow: 1a7f=water_level
SpawnObjectsOnScroll: 1af1=next_column 1b02=vertical 1b21=next_row 1b23=next_cell
State_WorldMapInit: 1b5d=play_song 1bce=copy_raster_table
State_WorldMapLook: 1c4d=scroll_left 1c52=check_right 1c62=scroll_right 1c65=draw_column
    1c69=stop_looking
State_WorldMapWalk: 1ce4=scale_x 1cfc=scale_y 1d27=set_step_frames 1d32=start_step
    1d3a=arrived
AddSignedWordTo24: 1d73=add
WorldMapLCDHandler: 1dcf=load_palette 1dda=wait_hblank 1df2=set_next_line
WorldMap_ReadNode: 1e56=enter_level 1e65=change_map 1e6f=enter_shop 1eb5=got_direction
DrawWorldMapColumn: 1f19=copy_tiles 1f32=copy_attrs
WorldMap_SetUpMarkers: 1f56=next_node 1f7a=node_done 1f81=stop_after_node 1f82=end_of_path
    1f88=no_level 1f93=level 1f9f=not_cleared 1fa1=mark_paths 1fb5=world
    1fd2=world_not_cleared 1fd4=mark_world_paths 1fe3=shop 1fe9=mark_shop_paths
WorldMap_GetLevelState: 200d=store_state
WorldMap_GetPathBits: 2026=check_exits_2 202d=check_exits_3 2034=check_exits_4
    203b=store_exits
GetWorldMapColumnToDraw: 2056=moving_left
InitWorldMapGraphics: 2063=next_tile_set
AnimateWorldMapTiles: 2095=got_frame
DrawWorldMapScreen: 20f5=next_row 20f7=next_tile
CopyWorldTileMap: 2154=next_column 2155=copy_column
GetWorldMapScrollTarget: 2177=not_negative 2181=check_max
UpdateWorldMapScroll: 21ac=scroll_left 21b2=scroll
WorldMap_UpdateNodeSong: 21fc=next_char 221a=advance 2220=check_cleared 2238=end_of_line
    2244=centre_line 2250=line_centred 225b=end_of_text 2264=hide_rest
UpdateWorldMapSprites: 228f=hide_rest
UpdateCameraRegion: 22a8=check_region 22e1=next_region 22e9=found_region 2307=limit_left
    230d=got_left 2320=got_right 2345=limit_top 234b=got_top 235e=got_bottom
GetCameraRegionEdge: 2375=got_edge
SetCameraRegion: 2389=copy
GetTerrainUnderObject: 23ed=get_row 23f4=got_row 240e=got_map_bank 243a=found 2461=search_up
    2475=above_map 2478=search_down 248c=below_map 248f=vertical 249d=get_row_vertical
    24a6=got_row_vertical 24dd=got_map_bank_vertical 24f9=found_vertical
    2521=search_up_vertical 2535=got_bank_up 254a=above_map_vertical 254c=search_down_vertical
    2561=got_bank_down 2577=no_ground 258f=solid_to_top
RasterLCDHandler: 2613=return
State_EnterLevel: 2640=got_entrance
State_LoadLevel: 271e=check_stop_go 272e=check_loopy_lights 2740=check_flicker 2749=check_snow
    2750=draw_level 279a=check_entrance_1 27b2=check_entrance_2 27cf=start_level
State_Level: 27ff=play_frame 2818=pause 2829=paused 283c=unpause 284d=select_pressed
    2853=leave_level 2896=add_bananas 28b3=add_lives 28cd=over_99_lives 28da=choose_next
    28f1=game_over
UpdateCamera: 2a40=shift_x_positive 2a41=store_shift_x 2a44=move_x 2a78=move_right 2a89=add_x
    2a9e=update_y 2aaf=shift_y_positive 2ab0=store_shift_y 2ab3=move_y 2ac6=got_target_y
    2aec=move_down 2afd=add_y
GetCameraTargetX: 2b4f=got_left 2b60=got_right
GetCameraTargetY: 2b83=check_ground_line 2b9a=got_player_y 2baf=got_top 2bc0=got_bottom
Pause_LoadPalette: 2c18=load 2c1d=wait_hblank
CommitPlatformList: 2c52=copy
State_RareLogo: 2c96=finished
PreloadObjPalettes: 2cd1=next_palette 2ceb=copy_colours 2cfe=list_free_slots
    2d06=store_free_count
AllocObjPalette: 2d19=load 2d41=copy_colours 2d4f=copy_to_shadow 2d63=wait_hblank
LoadBGPalettesHL: 2d9a=copy
UploadBGPalettesNow: 2dab=wait_hblank
LoadOBJPalettesHL: 2dcd=copy
LoadOBJPalettesInHBlank: 2dde=next_palette
FadePalettesToBlack: 2dfd=next_colour 2e08=next_bit 2e0d=no_add 2e1b=store
FadePalettesToWhite: 2e2f=next_colour 2e3e=next_bit 2e43=no_add 2e51=store
State_BeginFade: 2e75=start_at_zero
State_Fading: 2e97=store_fade_out 2e9c=fade_in 2eab=store_fade_in 2eae=apply 2ebd=to_white
    2ec3=check_blank_palette
Save_ComputeSummaries: 2ee0=next_file 2eec=count_level 2f0f=and_all_levels 2f27=store_summary
StartSFX: 2fa6=start 2fbb=not_channel_1
UpdateSFXChannel: 2ffc=keep_note 3017=set_timer 3022=write_regs 302a=command 303b=no_tick
    304a=slide_step 305e=slide 3068=got_slide_sign 307c=vibrato
PlaySong: 3179=init_channel
StartQueuedSFX: 31c4=check_queue_2 31cf=check_queue_3 31da=check_queue_4 31e5=clear_queue
UpdateMusic: 31fe=next_channel 3222=write_channel 322e=check_nrx2 3236=check_nrx3
    323e=check_nrx4 3249=next_registers
UpdateMusicChannel: 3276=read_stream 327b=next_byte
Music_JumpHL: 32c1=default_envelope 32c4=store_envelope 32c5=start_note 32ec=set_note_timer
    32f0=rest
Music_UpdateVibrato: 330f=delay_over 331a=got_count 3328=up 332a=add_depth 332f=got_high
Sound_WriteChannelRegisters: 3391=got_mask
MusCmd_Ret: 3514=last_level
MusCmd_LoopEnd: 3590=count_down
RunFlowScript: 3915=follow_pointer 392e=save_pointer 3937=three_args 3945=two_args
    394f=one_arg 3955=one_arg_2
ApplyXVelocity: 39da=add 39ed=got_high
UndoYVelocity: 3a10=got_high
UpdateVelocity: 3a44=x_increased 3a4d=decrease_x 3a69=x_decreased 3a70=update_y
    3aa1=y_increased 3aa9=decrease_y 3ac5=y_decreased
DespawnIfOutOfRange: 3ae1=check_spawn_point 3b14=check_position 3b46=despawn
CheckRangeLimit: 3b8d=minus_side 3b95=check_sign
TurnAtRangeLimit: 3ba4=vertical 3ba7=check
SwingingRope_Touch: 3c86=next_segment 3c9b=segment_missed 3ca0=next_segment_flipped
    3cb4=segment_missed_flipped 3cb7=got_segment 3ceb=finish
""",
    0x05: """
WorldMap_DrawMetasprite: 400d=next_sprite
WorldMap_DrawKong: 4171=not_flying 417b=got_kong 4183=got_metasprite
WorldMap_DrawLevelMarkers: 41a2=next_node 41d3=advance 41da=off_screen
WorldMap_DrawCursor: 4223=next_path 4241=no_path
""",
    0x07: """
Title_Init: 407b=next_row 407c=copy 408a=wait_hblank 4090=wait_not_hblank 40ad=wait_hblank_2
    40b3=wait_not_hblank_2 40bb=upload_row
Title_UpdatePalettes: 41a5=next_swap 41b0=apply_swap 41c6=copy 41d3=store_swap_start
    41f2=fade_in 4202=fade_out 4211=wait_timer 4219=next_step 4221=scroll
    423f=load_sprite_palettes 4247=wait_button
Title_StartHDMA: 43da=wait_tile_row 43f5=wait_attr_row
""",
    0x08: """
Obj_ReleaseSpawnGroup: 401c=next_group
LevelFadeIn: 409c=store_brightness 40a0=fade_finished
Player_ExitFade: 40b6=store_brightness 40ba=fade_finished
CollideWithTerrain: 40eb=check_position 4141=deep_in_ceiling 4144=not_ceiling
    4151=at_or_below_ground 4175=set_on_ground 41a4=stop_x 41b1=stop_y 41be=deep_below
    41c7=blocked 41fc=try_offset 4205=got_x_offset 421b=got_x_high 4228=offset_y
    422d=got_y_offset 4243=got_y_high 424e=next_offset 4257=check_platforms 4287=next_platform
    42af=got_x_distance 42be=take_platform 42c6=skip_platform 42c9=advance 42cf=wrong_height
    42d4=too_far_aside 42d9=all_checked 4302=got_platform_x 431e=got_platform_y
SpellBonus: 4382=next_item 43b5=blue_banana 43bf=green_banana 43c7=set_up_item
SpellBonus_Main: 4439=turn_ring 4469=won 446e=lost 4495=touched_palette 4497=set_palette
    449a=place_on_ring
SpellBonus_Item_Spread: 44d2=spread_out
SpellBonus_Item_Circle: 44fb=lost 450a=won 4520=got_place
SpellBonus_Item_Gather: 4563=move_in
MatchBonus: 45a9=next_item
MatchBonus_Main: 4626=won 4639=lost
MatchBonus_Item_Cycle: 4667=got_step 46ad=no_picture
MatchBonus_Item_Stopped: 46e3=won
MatchBonus_Item_FlyTogether: 4728=fly
ShuffleBonus: 4762=next_spot
ShuffleBonus_Shuffle: 47f2=pick_spot 4801=start_choice
ShuffleBonus_WaitForChoice: 481d=won 482a=next_spot 4837=at_prize_spot 4843=lost
ShuffleBonus_Spot: 4865=check_spot 487b=hide
StompBonus: 48b7=next_klaptrap 48d2=got_palette
StompBonus_Main: 493a=won 495b=lost
StompBonus_Klaptrap_Walk: 4981=playing 49a3=check_facing 49b7=update_timer 49cd=animate
StompBonus_Klaptrap_Stomped: 49f3=got_side 4a24=speed_up 4a36=speed_up_left 4a3e=drop_bananas
    4a70=got_xvel 4a78=animate
StompBonus_Bananas: 4ac4=move 4ac8=animate 4ace=remove
BonusPrize_WaitCollected: 4af5=no_next_round 4b03=animate
OpenedWall: 508c=opened 5099=delete
BreakableWall: 50be=stay_closed 50c5=opened 50df=become_entrance
Entrance: 5121=set_idle 5128=opened 5142=delete
Entrance_BananaHoard: 517c=got_destination
StickerBananaBunch: 51d1=set_handler
StickerPad: 51f0=delete
Sticker_Appear: 5203=animate
MineCart_JumpedOut: 5415=check_rider 5441=animate
MineCartKrash_Main: 5464=set_slope_anim
AnimalBonus_LoadMask: 5631=next_row 5632=copy
TileAnimator: 5914=shift_bit 591b=got_cell_bit 59c1=count_down 59fd=draw_count
AnimalBonus_CountTokens: 5a3d=draw_count 5a43=all_counted
BigAnimalToken_Count: 5a9c=all_added
SpawnObjectDigits: 5b02=next_row 5b05=next_column 5b0d=place_token 5b2c=advance 5b3a=row_done
AnimalBonus_DrawCount: 5bf8=no_hundreds 5bff=draw_tens 5c0f=draw_ones 5c2e=draw_time
""",
    0x09: """
DroppedEnemy: 4040=animate
LevelExit_Touch: 4068=leave
ReturnExit_Touch: 4098=leave
GiveExtraLife: 40c6=over_99
LoseLife: 40e1=no_spares 40ee=last_life
SetOrbitPosition: 4107=x_bit_4 410e=x_bit_3 4115=x_bit_2 411c=x_bit_1 4123=x_bit_0
    412a=x_scaled 4131=got_x_high 4158=y_bit_4 415f=y_bit_3 4166=y_bit_2 416d=y_bit_1
    4174=y_bit_0 417b=y_scaled 4182=got_y_high
Enemy_HandleContact: 41ad=hit_by_object 41b4=defeat 41ce=defeated 41d0=survived
Obj_PatrolOnTerrain: 4256=check_range
CheckPlayerContact: 440c=store_object 4450=got_left_flipped 4454=not_flipped 4462=got_left
    4464=get_top 4473=got_top 4479=check_object 4485=check_collision 44ac=check_x_distance
    44ec=got_other_top 44ff=check_y_distance
SpellBonus_CheckTouch: 4538=ignored
SpellBonus_Letter_Touch: 4560=right_letter 4567=wrong_letter
MatchBonus_Item_Touch: 45e9=any_order 4603=check_same 460f=matched 4628=lose
ShuffleBonus_Spot_Touch: 4666=right_spot
StompBonus_Klaptrap_Touch: 46a3=hurt 46a6=lose
StompBoss_Touch: 473c=check_attack 4764=apply_hit 476c=guarded 477a=recoil 477f=not_attacked
    4790=defeated 47a3=apply_defeat
QueenB_Touch: 4807=hit_by_barrel 4827=apply_hit 4840=set_speed
KingKRool_Touch: 4891=check_attack 48af=apply_hit 48cc=play_sound
Player_FreeFlight: 4911=check_right 4918=set_xvel 492a=check_down 4931=set_yvel 4946=move
Player_EnterLevel_Begin: 49b9=choose_player 49ce=start_as_kong 49e3=on_land 49e8=in_water
    49ed=animal_level 49fb=keep_animal 4a07=winky 4a0c=rambi 4a11=expresso 4a16=enguarde
    4a1b=check_entry 4a25=launched 4a60=launched_animal 4a78=set_animation
Player_SetKongOnLand: 4a8a=set_palette 4aa5=set_accel
Player_OnGround: 4ada=check_b 4ae9=check_select 4af0=check_down 4af6=check_direction
    4b1d=update 4b28=start_crouch 4b44=held_right 4b52=walk_right 4b76=no_run_right
    4b8d=set_speed_right 4ba8=right_done 4bab=held_left 4bb9=walk_left 4bdd=no_run_left
    4bf4=set_speed_left 4c0f=left_done 4c12=pressed_a 4c34=pressed_b 4c6c=roll_right
    4c76=roll_right_standing 4c7b=roll_left 4c85=roll_left_standing 4c88=start_roll
    4ca5=set_roll_time 4cab=swap_kongs 4cb6=start_crawl
Player_InAir: 4cf1=check_landing 4d0d=move
Player_Crouch: 4d3b=diddy 4d3d=check_stand_up 4d51=update
Player_HandSlap: 4d8c=place_hitbox 4dab=update
Player_HandSlapEnd: 4dde=update
Player_Roll: 4df8=check_end 4e11=roll_on 4e1d=stop_rolling 4e2e=coast 4e3a=move 4e4c=held_left
    4e66=held_right 4e81=jump 4e97=pause
Player_Crawl: 4ec9=set_animation 4ed2=check_ceiling 4edc=update 4ee7=crawl_left
    4efd=crawl_right
Player_RollPause: 4f1d=update 4f25=pause_over
Player_SetKongSwimming: 4f3a=set_palette
Player_Swim: 4f69=steer 4f75=got_side_speed 4f86=move 4f91=held_down 4f9d=set_dive_speed
    4fa5=stroke 4fb0=get_stroke_speed 4fbc=check_down 4fce=set_stroke_speed 4fd6=swap_kongs
PlayerRambi: 5017=check_b 5031=check_a 5058=check_direction 5086=update 5091=held_right
    50b5=get_speed_right 50c1=set_speed_right 50ce=walk_left 50f3=get_speed_left
    50ff=set_speed_left 510d=dismount
PlayerRambi_InAir: 512d=check_landing 5134=move
PlayerExpresso: 51bd=check_a 51c4=check_direction 51f2=update 51fd=pressed_a 5224=walk_right
    5248=set_speed_right 5258=walk_left 527d=set_speed_left 528f=dismount
PlayerExpresso_InAir: 52bd=steer 52ca=move 52d8=pressed_a
PlayerExpresso_Flap: 5322=move
PlayerEnguarde: 537c=check_stab 53a3=up_down 53a9=move 53b4=stab 53b9=held_right
    53cc=held_left 53dd=turn 53f1=dismount
PlayerEnguarde_Stab: 540f=set_speed
PlayerWinky: 545f=check_a 5466=check_direction 5494=update 549f=pressed_a 54c1=walk_right
    54e5=set_speed_right 54f5=walk_left 551a=set_speed_left 552c=dismount
PlayerWinky_InAir: 557c=check_landing
Player_LeaveAnimal: 55da=in_water
Player_Defeated_Fall: 55f6=move
Player_Defeated_Wait: 5634=animate
Player_Defeated_Exit: 564f=animate
Player_Launched: 566b=check_steer 5675=check_coast 5681=move 5693=hit_something 56b2=in_water
    56b7=riding_animal 56cd=rambi 56d2=expresso 56d7=enguarde 56dc=winky
Player_HoldBarrel: 5701=check_direction 572b=update 5736=pressed_a 5758=held_right
    576c=set_speed_right 577c=walk_left 5791=set_speed_left 57a3=released_b 57c0=throw
Player_HoldBarrel_InAir: 57ee=set_accel 57fa=move 5808=throw
Player_LiftBarrel: 5843=move
Player_ThrowBarrel: 585f=move
Player_ThrowCarried: 5888=set_speed
Player_PutDownBarrel: 58c7=move
Player_OnRope: 5944=check_turn 5950=follow_rope 59ab=check_bottom 59c2=look_and_move
    59d9=rope_carries 59ee=look_along_motion 59f6=set_look 5a0a=climb_up 5a14=set_climb_speed
    5a2e=slide_down 5a38=set_slide_speed 5a52=held_left 5a6a=held_right 5a82=jump_off
    5a9e=set_jump_speed
Player_OnSwingingRope: 5b60=update 5b6b=jump_off
HurtKong_RunAway: 5bac=gone 5bb9=set_palette 5bec=in_water 5c08=check_look_ahead
CheckPlayerAttack: 5c6f=attack_works 5c71=hand_slap 5c92=no_attack 5c94=riding_animal
    5c9e=winky 5cb6=rambi 5ce5=other_animal
HurtPlayer: 5d0e=in_mine_cart 5d18=check_bonus_room 5d62=return_zero 5d64=partner_takes_over
    5da3=set_partner_anim 5db4=set_partner_palette 5e21=set_hurt_anim 5e32=set_hurt_palette
    5e7e=lose_animal
Player_LetGoWhenHurt: 5ee3=rope 5efb=swinging_rope 5f14=mine_cart
BouncePlayer: 5f6c=count_bounce 5f79=extra_life 5f81=launch 5f89=rolling 5f9f=rolling_left
    5fa9=riding_animal
Player_Jump: 5fdd=set_speed 6008=holding_barrel 6016=riding_animal
Player_Recoil: 6050=set_animation
Player_SteerX: 607a=right 6088=left
PlayerEnguarde_UpDown: 60ab=down 60af=up
Player_SetGravity: 60e2=set
Player_SwapKongs: 6101=check_partner 6149=set_partner_anim 615a=set_partner_palette
    61c7=set_leaving_anim 61d8=set_leaving_palette
Obj_MoveForTime: 6239=time_over
SwapKongs_Partner: 624e=arrived 625b=set_palette 6280=in_water
Player_ApplySlope: 62a5=got_table 62bc=subtract
Player_InMineCart: 62fd=check_launch 630b=move 631e=draw 632a=pressed_a 6359=jump_out
    6385=launch
Player_MineCartJump: 63ab=move
Player_SetMineCartFrame: 63d9=got_index
Player_RidingBarrel: 645a=check_wall 6483=turn_barrel 6494=move 64b3=jump_off
Player_WinAndExit: 6532=diddy
Player_LoseAndExit: 6581=diddy
Player_ExitToEntrance: 65bd=restart_console
Player_ExitAfterJingle: 6615=still_playing
Player_EnterInBarrel: 663c=animate
Player_ClampToLevel: 6664=left_is_link 666b=check_right 6688=right_is_link 668f=check_vertical
    66a6=check_bottom 66b2=past_left 66b7=past_right 66ba=switch_region 66c8=stop_at_edge
    66da=past_top 66df=past_bottom 6718=leave_bonus_room 6728=switch_region_vertical
Player_GetFacingOffset: 6764=step_forward 6765=store
Player_StoreFacing: 6794=set_look
Obj_KnockAway: 67aa=set_speed
SetPlayerAnimation: 67c3=got_index
KongLetter_Touch: 6892=find_hud_x 68ba=letter_k 68c1=letter_o 68c8=letter_n
AnimalToken_Touch: 692d=find_hud_x 692f=next_place
Bananas_Touch: 6979=next_row 6992=got_y_distance 6997=next_banana 69ac=got_x_distance
    69c8=advance_x 69da=advance_y
SpawnCollectedBanana: 6ad3=spawn
Barrel_Thrown: 6c81=start_rolling 6cc0=break
Barrel_Rolling: 6cd3=move 6ce6=hit_wall 6cf5=steel_barrel 6d20=turned 6d22=fall
DKBarrel_Touch: 6d75=dk_barrel
FuelBarrel_Touch: 6da0=set_fuel
BreakBarrel: 6de9=not_held 6df6=smash 6e10=delete 6e19=dk_barrel 6e43=tnt_barrel
Barrel_BreakAfterDelay: 6f1b=animate
Zinger_Touch: 6f3a=hurt 6f3f=hit_by_barrel 6f46=defeat 6f73=winky
Klump_Touch: 6fb3=bounce 6fb6=defeat 6fc4=recoil 6fd3=hit_by_barrel
BouncingCoconut_Touch: 6ffc=rambi 7006=hit_by_barrel 700d=knock_away
Tire_Touch: 70b5=tire_on_left 70bf=tire_on_right 70cd=push_tire 70d4=got_high
Tire: 7106=check_bounce 7130=update 7136=animate
Tire_Top_Touch: 7170=squash
Tire_BouncePlayer: 71a2=small_bounce 71ba=big_bounce
BarrelCannon_Loaded: 726c=check_swing 7273=set_handler
BarrelCannon_TurnToAim: 72b0=decrease_angle 72be=at_aim 72d2=set_handler
BarrelCannon_Fire: 735d=check_half_xvel 7365=set_xvel 7388=check_half_yvel 7390=set_yvel
    73cd=launch 73e1=on_animal 73f9=set_anim 73ff=start_cooldown
BarrelCannon_TurnBack: 74a0=turn 74a9=at_rest
BarrelCannon_AutoRotate: 74d4=carry_player
BarrelCannon_SwingForward: 753d=set_frame 7543=swing_back
BarrelCannon_SwingBack: 757f=set_frame 7585=at_limit
BarrelCannon_SetFrame: 75c7=got_frame
Army_Touch: 7646=bounce 7649=defeat 7657=roll_up 7666=hit_by_barrel
Fish_HandleContact: 76dc=hurt 76e1=defeat
BuriedItem_Touch: 7700=check_landing 7723=dig_up 7735=set_speed 7759=check_kind_1
    7763=check_kind_2 776d=check_kind_3 7777=already_found 7779=appear
BreakableWall_Touch: 7796=patch_map
Entrance_Touch: 77f3=enter 7811=go_through
Klaptrap_Touch: 78e5=defeat 78f4=hit_by_barrel 78fd=hurt
Rockkroc_Run: 792a=animate
Rockkroc_CurledUp: 7971=animate
Rockkroc_Uncurl: 799e=animate
BlackDrum_Touch: 79e6=blow_up 79fc=delete 7a01=touched_by_player 7a22=drum_above
    7a2b=drum_below 7a3a=hurt 7a40=on_top 7a4f=push_y 7a56=got_y_high 7a7b=check_side
    7a97=drum_on_left 7a9c=drum_on_right 7aa5=push_x 7aac=got_x_high
ArrowPlatform_Move: 7ad4=update 7ae1=fall
Krusha_Touch: 7b27=bounce 7b2a=defeat 7b38=recoil 7b44=hit_by_barrel
Nut_Touch: 7b6c=hit_by_barrel
MankyBarrel_Touch: 7bc6=hurt 7bcb=hit_by_barrel
AnimalCrate_Touch: 7c9d=open
AnimalCrate: 7ced=already_opened 7cfb=set_idle
AnimalCrate_Open: 7d10=opened 7d37=resume 7d47=rambi 7d5b=expresso 7d6f=enguarde 7d83=winky
    7d97=no_animal
SwitchBarrel_Touch: 7dcc=switch
""",
    0x0a: """
Obj_GetFacingOffset: 4010=store_xoffset 4019=xoffset_high 4025=yoffset_high
Obj_MoveToTarget: 40d3=check_y 40f8=not_arrived 40fa=move_left 4121=left_got_carry
    4130=left_store 4139=move_right 4158=right_got_carry 4167=right_store 4171=move_up
    4198=up_got_carry 41a7=up_store 41b1=move_down 41d0=down_got_carry 41df=down_store
VeryGnawty: 4207=prepare_hop
VeryGnawty_Hop: 4267=set_xvel 428c=update
VeryGnawty_Land: 42f3=update
VeryGnawty_Recoil: 4321=update
VeryGnawty_Hit: 4350=set_handler 435d=update
VeryGnawty_AngryHop: 43a2=set_xvel 43d0=update
VeryGnawty_AngryLand: 4408=set_handler 440f=update
VeryGnawty_TurnAtEdge: 4440=check_right_edge
MasterNecky: 4466=set_nuts
MasterNecky_Spit: 4521=spawn_nut
MasterNecky_AfterSpit: 45a8=set_handler
MasterNecky_Nut: 4650=animate
QueenB_Fly: 46a8=check_direction 46b5=face_left 46bd=face_right 46c5=animate
QueenB_Hit: 4702=update
QueenB_HitRise: 471e=update
QueenB_Charge: 4749=set_xvel
QueenB_Wave: 4773=set_height 4786=update 478f=calm_down
BossDefeated: 47dd=animate
DumbDrum_Hover: 48d8=update
DumbDrum_Pause: 48f7=animate
DumbDrum_Drop: 4921=animate
DumbDrum_Rise: 493f=set_handler 4946=animate
DumbDrum_Descend: 498a=update
DumbDrum_SpawnEnemies: 49e1=bob 4a03=leave
DumbDrum_Leave: 4b05=move
DumbDrum_WaitForEnemies: 4b2e=defeated
KingKRool: 4b67=in_air 4b7e=aim_camera
KingKRool_Wait: 4bbb=animate
KingKRool_Throw: 4c0f=spawn_crown 4c3c=place_crown 4c58=store_crown_slot
KingKRool_WaitForCrown: 4ca6=animate
KingKRool_BeginRuns: 4cf9=animate 4d02=start_runs 4d05=start_hops 4d18=start_throws
KingKRool_RunPause: 4d4f=animate
KingKRool_Run: 4d77=set_xvel 4d98=check_left_edge 4da3=move 4db3=turn_at_edge
KingKRool_Hop: 4e14=set_xvel 4e1b=set_handler
KingKRool_Hopping: 4e53=in_air 4e66=last_hop_landed 4e82=place_at_edge 4eb6=drop_leftwards
    4ec5=set_ball_count 4efe=spawn_cannonball
KingKRool_ThrowPause: 4fa0=set_xvel 4fc2=update
KingKRool_JumpBetweenThrows: 4ff5=check_left_edge 5000=check_landed 501c=turn
KingKRool_LandAfterTurn: 504d=in_air
Crownerang: 5099=move
Crownerang_Return: 50ac=move_back
Cannonball: 50d8=update 50ea=despawn_check
KingKRool_AimCamera: 510f=set_camera 5116=player_left
GiantBanana: 517b=animate
HUD_Bananas_Shown: 51f6=count_down
HUD_Lives_Shown: 5284=count_down
HUD_Items_Hidden: 531d=rambi_token 5328=expresso_token 5333=enguarde_token 533e=winky_token
    5349=bonus_coin
HUD_Items_Shown: 5388=count_down 53a3=slide_out 53af=start_reward
HUD_Items_Draw: 540c=kong_letters 5421=animal_tokens 542d=item_5 5434=item_6
HUD_Items_Reward: 5480=send_k 549b=fly_letter 54b7=send_o 54ce=send_n 54e5=send_g
KongLetter: 554b=already_found
KongLetter_Collected: 5590=delete
AnimalToken_FlyToHUD: 55a9=animate
AnimalToken_Count: 55f3=not_three_yet
DKBarrel_Wait: 5640=animate
DKBarrel2: 565f=both_kongs
Barrel_Dropped: 575c=dk_barrel 576a=tnt_barrel 577c=set_touch 578b=despawn_check
RunKritterScript: 5795=follow_goto 5798=next_command 57af=wait 57c3=turn_round 57ca=walk
    57f5=jump 580d=save_position 582b=restore_position 5849=store_script_pos
Kritter_JumpStart: 589a=animate 58a3=jump
Kritter_Jumping: 5915=face_left 5917=check_ground 591f=animate 5928=landed
Kritter_Jump: 5967=face_left
Kritter_Jump_Loop: 5998=animate
Zinger_Move2_Loop: 5a34=check_angle_b 5a3f=set_position
Klump_Recoil: 5a86=animate 5a8f=walk_again
RunNeckyScript: 5aaa=follow_goto 5aad=next_command 5abb=wait 5ad1=set_idle_anim 5ade=throw
    5b08=store_script_pos
Necky_ThrowNuts: 5b26=animate
Necky_Throw: 5b37=animate 5b3d=throw_nut
BouncingCoconut_Fall: 5be0=start_bounce 5bec=animate
Rope: 5c55=player_on_left 5c5b=check_height 5c8f=not_grabbed
Rope_Slide: 5cb4=move 5cbb=stop
SwingingRope_SetFrame: 5cfc=set_flip 5d08=look_up_frame
SwingingRope_Held: 5e50=offset_left 5e5b=set_y 5e75=set_frame
Army: 5ed4=roll 5ef6=roll_right 5eff=face_direction 5f12=face_left 5f18=move 5f22=animate
Army_Idle: 5f6e=update
Army_Roll: 5f92=animate 5f9b=recovered
Chomps_Swim: 604c=update
ChompsJr_Swim: 6078=update
Fish_TurnAndFace: 60af=no_turn
Squidge: 60ba=update 60c9=new_stroke 60e3=set_xvel
RunClamboScript: 60f9=follow_goto 60fc=next_command 610d=wait 6121=open_shell 612e=close_shell
    613b=throw_pearl 6174=store_script_pos
Clambo: 619a=animate 61a3=run_script
Klaptrap_Walk: 6203=animate
LoopElevator_SpawnChain: 6253=next_platform 628b=chain_finished
LoopElevator: 62b9=back_one_spacing 62c2=store_y 62cb=got_y 62cc=step_down
    62d8=first_on_screen 62e3=draw_platform 630c=chain_drawn 6328=out_of_range
    6329=delete_platform
Platform_RunScript: 633e=follow_goto 6343=next_command 635d=skip_byte 6360=set_target_x
    636f=set_target_y 637e=set_speed 6393=fall 639d=end_script 63a0=store_script_pos
TrackPlatform_Wait: 63d2=not_started
FuelPlatform_Wait: 640b=register
FuelPlatform_Move: 643f=fuel_remains 644a=draw_fuel 647a=register 6483=out_of_fuel
ArrowPlatform_Wait: 64e7=register
Krusha2: 658c=animate
MiniNecky_RunScript: 6599=follow_goto 65aa=wait 65bd=swoop 65d0=spit 65ef=store_script_pos
MiniNecky_Hover: 661f=animate 6628=run_script
MiniNecky_Spit: 6635=animate 6645=release_nut 665c=got_nut_speed
MiniNecky_Swoop: 66ba=move_up 66c2=animate 66cb=run_script
RunMankyKongScript: 66f1=follow_goto 66ff=wait 6712=throw_barrel 674f=spawn_barrel
    676e=store_script_pos
MankyKong_Throw: 67c1=throw 6804=throw_left 680d=run_script
MankyKong_Wait: 6823=animate
MankyBarrel_Rolling: 685a=break_barrel
RunCroctopusScript: 6865=follow_goto 686a=next_command 687f=chase 688f=set_target_x
    689e=set_target_y 68ad=stop 68be=wait_for_player 68ce=store_script_pos
Croctopus_WaitForPlayer: 6969=animate
StopGoBarrel: 697c=check_timer 69a3=set_normal_frame 69ae=switched 69c9=set_switched_frame
    69d3=despawn_check
OnOffBarrel: 69e3=check_timer 69f5=set_frame
LightsFlicker: 6a16=got_palettes
StopGoTimer: 6a53=second_palettes 6a67=first_palettes
Millstone_Roll: 6abc=update_rider
Millstone_UpdateRider: 6ae1=place_rider
RunMillstoneScript: 6b02=follow_goto 6b07=next_command 6b24=skip_byte 6b27=set_target_x
    6b36=set_target_y 6b45=set_speed 6b5a=set_x_speed 6b69=set_y_speed 6b78=despawn
    6b85=store_script_pos
Millstone_Wait: 6bb5=update_rider 6bbb=start_moving
Millstone_Move: 6bd5=update_rider
Snowflakes_Init: 6c0f=next_snowflake
Snowflakes: 6c37=next_snowflake 6c5e=check_end 6c65=finish 6c6c=respawn
RunBlackDrumScript: 6c79=follow_goto 6c7c=next_command 6c87=wait 6c91=spawn_enemy
    6cdc=no_free_slot 6ce1=store_script_pos
OilDrum_RunScript: 6d28=follow_goto 6d2b=next_command 6d49=sound_94 6d50=sound_9a
    6d57=flames_hurt 6d61=flames_harmless 6d6b=die_down 6d75=flare_up 6d7f=wait_burning
    6d8f=wait_unlit 6d9f=store_script_pos
ExtraLifeBalloon: 6e19=check_timer 6e22=animate 6e2b=float_up 6e3b=delete
""",
    0x0d: """
RareLogo_Init: 419b=next_attr_row 419d=fill 41cd=next_column 41cf=next_tile
RareLogo_LoadAttributes: 422f=next_row 4231=copy
RareLogo_DecodeFrame: 4273=next_run 427c=copy 4284=skip_bytes 4289=save_position
""",
    0x0f: """
Shop_CandysChallenge: 4036=next_challenge 4040=no_challenge 4042=store_state 4078=first_visit
    4081=coin_taken
Shop_CrankysCabin: 4109=first_visit 410e=random_text
Shop_FunkysFlights: 4187=random_text 418b=first_visit
Shop_SpawnKong: 41d8=got_init
Shop_SpawnOnce: 4222=animate
Shop_KongReactTimer: 425b=delete 425e=move
Shop_KongCelebrate: 427f=animate
Shop_Input: 42af=animate 42b5=accept 42d1=begin 42e0=got_accept_anim 42e8=leave
    42f4=got_leave_anim
Shop_SetKongAnim: 4343=got_anim 434f=animate
Shop_LeaveTimer: 4374=move
Shop_FlyAwayTimer: 4390=time_up
Shop_Update: 43cc=cranky 43e5=open_window 43f1=got_box_lines 440f=open_box 4426=show_text
    4435=check_button 444c=next_lines 445c=start_scroll 4471=scroll_text 4479=close_box
    448b=second_text 44c0=load_hint 44cc=next_step
NewGame_InitState: 454e=fill
Save_StartFile: 4589=got_world
Save_MarkLevelCleared: 45b7=mark_cleared 45c7=check_star_barrels 45d4=normal_mode
    45dd=newly_cleared 45e5=update_bonuses 4617=store_play_time
Save_CheckFiles: 4684=next_file 4691=erase_file 4697=advance
Save_Checksum: 46b1=next_byte
Save_EraseFile: 46cc=fill
NewGame_EverythingOpen: 46ed=fill
""",
    0x50: """
Fishing_Start: 400f=wait_not_vblank 4015=wait_vblank 4026=fill 403c=copy
    404a=wait_not_vblank_2 4050=wait_vblank_2
Fishing_LinkGame: 40bc=wait_not_vblank 40c2=wait_vblank 40ce=use_external_clock
    40e3=next_frame 40f7=delay 4103=wait_not_vblank_2 4109=wait_vblank_2 4113=wait_vblank_end
    411b=check_end 413e=game_over 4154=other_role
Fishing_QuitGame: 4162=wait_not_vblank 4168=wait_vblank 4175=fill
Fishing_InstallRuntime: 419e=copy
Fishing_LinkFrame: 41f1=role_bb
Fishing_LinkSendState: 4386=buffer_a 4389=build_packet 439b=send_buttons 439f=send_rest
    43df=not_negative 4470=add_byte
Fishing_LinkReceiveState: 4491=packet_arrived 44b8=apply_packet 44dc=other_role
    4553=next_packet
Fishing_LinkCheckPacket: 456d=add_byte 4586=bad_packet
Fishing_MoveRod: 47d2=move_right 47f2=stop_at_edge
Fishing_RodFollowScroll: 4808=got_offset
Fishing_MoveHook: 4837=move_right 4843=check_y_speed 4860=move_up 486d=going_down
    487e=move_down 488b=stop_at_limit
Fishing_ScrollWater: 48cb=scroll_back 48e4=turn_round 48ec=sway
Fishing_HookPhysics: 49fe=going_down 4a29=going_up 4a4a=at_top 4a59=reached_end
    4a69=past_table
Fishing_ReelHook: 4af8=go_right 4b1f=full_x_speed 4b29=check_hook_state 4b33=read_buttons
    4b50=check_down 4b65=slow_down 4b7d=stop 4b81=speed_up 4ba1=check_low_byte
    4ba7=full_y_speed 4bab=store_speed
Fishing_Input: 4bc7=check_left 4bf1=check_right 4c19=slow_down 4c31=stop 4c35=speed_up
    4c55=check_low_byte 4c5b=full_speed 4c5f=store_speed
Fishing_IsPointInBox: 4c68=check_right 4c6d=check_top 4c72=check_bottom
Fishing_CountDownClock: 4cb8=next_minute 4cc6=count_step 4cdc=next_step 4ced=time_up
    4cff=already_over
Fishing_FadeIn: 4d0c=fade
Fishing_FadeOut: 4d22=fade
Fishing_ClearRestOfOAM: 4d2f=fill
Fishing_FindButton: 4e25=found
Fishing_SetDoubleSpeed: 4e40=restore_interrupts
Fishing_InitLCD: 4e7b=copy
Fishing_ClearWRAM: 4e8b=clear
Fishing_ClearVRAM: 4e9d=clear_bank_0 4eac=clear_bank_1
Fishing_ClearHRAM: 4ebe=fill
Fishing_ClearOAMBuffer: 4ec9=fill
Fishing_OAMDMA_Code: 4ed4=delay
Fishing_HighestBitMask: 4efb=bit_7 4efe=bit_6 4f01=bit_5 4f04=bit_4 4f07=bit_3 4f0a=bit_2
    4f0d=bit_1 4f10=bit_0
Fishing_RangeMask16: 4f1e=low_byte_only
Fishing_InitRandomFromDIV: 4f27=copy 4f36=mix_seed
Fishing_InitRandom: 4f4c=copy 4f5c=mix_seed
Fishing_RandomRange: 5008=try_again 5032=in_range
Fishing_RandomRange16: 5044=try_again 5065=in_range
Fishing_MultiplySigned: 5092=check_de_sign 50a2=store_sign 50b2=next_bit 50cb=check_rest
    50dc=apply_sign
Fishing_Multiply16: 510d=next_bit 5126=check_rest
Fishing_Multiply8: 513f=bit_0_done 5149=bit_1_done 5153=bit_2_done 515d=bit_3_done
    5167=bit_4_done 5171=bit_5_done 517b=bit_6_done
Fishing_Divide: 518d=bit_7_done 5194=bit_6_done 519b=bit_5_done 51a2=bit_4_done
    51a9=bit_3_done 51b0=bit_2_done 51b7=bit_1_done 51be=return_result
Fishing_IsWithin: 51d2=within_below 51d5=above 51da=within_above
Fishing_IsBelow: 51e5=not_below
Fishing_LoadPalette: 5230=bg_palette
Fishing_UploadOBJPalettes: 53ed=copy
Fishing_UploadOBJPalettesN: 53ff=copy
Fishing_UploadBGPalettesN: 5411=copy
Fishing_MultiplyFade: 5422=bit_4_done 5427=bit_3_done 542c=bit_2_done 5431=bit_1_done
    5436=round
Fishing_ScalePalettes: 543c=next_palette 543e=next_colour
Fishing_UnpackPalettes: 548e=next_colour
Fishing_FadePalettes: 54d2=check_direction 54d8=store_levels 54dc=next_step 54ee=brighter
    54f7=show_step 5508=wait_not_vblank 550e=wait_vblank 551f=last_step 552f=wait_not_vblank_2
    5535=wait_vblank_2
Fishing_FadeAllPalettes: 5561=check_direction 5567=store_levels 556b=next_step 557d=brighter
    5586=show_step 55a4=wait_not_vblank 55aa=wait_vblank 55c1=last_step 55de=wait_not_vblank_2
    55e4=wait_vblank_2
Fishing_SubClamped: 560d=below_limit
Fishing_AddClamped: 5624=above_limit
Fishing_AnimTimer: 563d=store_count
Fishing_Animate: 56a0=count_up 56b2=store_count
Fishing_DrawPauseWindow: 57c0=wait_not_vblank 57c6=wait_vblank 57de=draw_one_line
Fishing_DrawPauseText: 583c=wait_not_vblank 5842=wait_vblank 584d=clear_sprites
    5864=first_line_selected 586e=check_page 592e=draw_one_line
Fishing_LinkPauseSync: 59c9=read_buttons
Fishing_LinkPauseSync_Begin: 5a1c=read_buttons
Fishing_CheckPause: 5a77=wait_not_vblank 5a7d=wait_vblank
Fishing_LinkPause: 5ab3=pause_loop 5ac9=packet_arrived 5ad6=read_buttons 5ad9=wait_not_vblank
    5adf=wait_vblank
Fishing_PauseInput: 5b3c=check_start 5b40=choose 5b4f=answered_no 5b59=on_menu_page
    5b69=resume 5b6b=check_up_down 5b75=switch_line 5b7d=redraw
Fishing_PartnerPaused: 5b93=wait_not_vblank 5b99=wait_vblank
Fishing_PartnerPaused_Wait: 5bc4=next_frame 5bd4=reset_timeout 5be1=wait_screen
    5be4=wait_not_vblank 5bea=wait_vblank
Fishing_DimForPause: 5c2d=wait_not_vblank 5c33=wait_vblank 5c40=fill
Fishing_UndimAfterPause: 5c52=wait_not_vblank 5c58=wait_vblank 5c65=fill
Fishing_PauseFade: 5c86=undim
""",
    0x51: """
Fishing_LoadScreen: 4017=wait_not_vblank 401d=wait_vblank 4041=next_attribute_row
    4047=wait_not_vblank_2 404d=wait_vblank_2 4055=copy 4071=next_tile_row
    4077=wait_not_vblank_3 407d=wait_vblank_3 4085=copy_2
Fishing_UploadScreenMap: 40a8=next_attribute_row 40ae=wait_not_vblank 40b4=wait_vblank
    40bc=copy 40d8=next_tile_row 40de=wait_not_vblank_2 40e4=wait_vblank_2 40ec=copy_2
Fishing_LoadTiles: 4101=wait_not_vblank 4107=wait_vblank 4122=wait_not_vblank_2
    4128=wait_vblank_2 4143=wait_not_vblank_3 4149=wait_vblank_3 4164=wait_not_vblank_4
    416a=wait_vblank_4 4185=wait_not_vblank_5 418b=wait_vblank_5
""",
    0x52: """
Fishing_AllocOAM: 4089=store_low 4091=store_high
Fishing_AllocTileBuffer: 40b8=store_high
Fishing_WriteSprites: 40d3=next_sprite
""",
    0xf0: """
FE_OAMDMA_Code: 401c=delay
FE_HDMAAcrossBanks: 4069=crosses_bank 4092=send_second_part 4095=wait_frame
    40ab=send_first_part 40ae=wait_frame_2 40bc=in_one_bank 40c2=wait_frame_3
FE_FarCopy_Code: 40f6=copy
FE_ClearPalettes: 41d5=wait_frame 41dc=fill 41e5=fill_2
FE_FadeToTargetPalettes: 41fe=wait_frame
FE_FadeIn: 421a=next_level 4230=wait_frame
FE_FadeOut: 4244=next_level 425a=wait_frame
FE_UnpackPalettes: 4271=next_color
FE_ReadPalettesFromHW: 4299=wait_frame 42ac=next_bg_byte 42bc=next_obj_byte
FE_StepChannelTowards: 42ff=clamp_to_target 4300=store_lowered 4303=step_up 430a=store_raised
    430d=already_there
FE_FadePaletteStep: 431c=next_color 432c=store_red 4332=step_green 433f=store_green
    4345=step_blue 4352=store_blue 4358=pack_color
FE_ScalePalettes: 4382=next_color 4394=red_bit_3 4399=red_bit_2 439e=red_bit_1 43a3=red_bit_0
    43a8=red_scaled 43bc=green_bit_3 43c1=green_bit_2 43c6=green_bit_1 43cb=green_bit_0
    43d0=green_scaled 43e4=blue_bit_3 43e9=blue_bit_2 43ee=blue_bit_1 43f3=blue_bit_0
    43f8=blue_scaled
FE_ReadJoypadPressed_Link: 4562=wait_vblank 4577=delay
FE_WaitForButton: 45a8=wait_press 45ab=wait_frame
FE_RandomBelow: 45f9=shrink_mask 4600=draw_number
FE_SeedRandom: 4632=store_seed
FE_Multiply: 464b=bit_1 4654=bit_2 465d=bit_3 4666=bit_4 466f=bit_5 4678=bit_6 4681=bit_7
    468a=return_product
FE_Divide: 4696=bit_6 469d=bit_5 46a4=bit_4 46ab=bit_3 46b2=bit_2 46b9=bit_1 46c0=bit_0
    46c7=return_quotient
FE_WaitFrames: 46d1=wait_frame
FE_InitLineStep: 46ff=check_dy 4709=pick_kind 4725=x_major 4733=horizontal 473b=vertical
    4743=diagonal
FE_LineStep: 4761=horizontal 4765=vertical 476a=diagonal 476e=x_major 477e=y_major
FE_LoadPictureMap: 47a5=tiles_only 47b2=move_tile
FE_CopyPictureMap: 47ef=next_attr_row 47f3=copy_attr_row 480c=next_tile_row 4810=copy_tile_row
    4837=copy_unique_attrs 4852=copy_unique_tiles
FE_LoadPictureForPrinter: 4913=next_row 4916=next_cell 4936=copy_inverted 494b=count_cell
    497b=next_unique_tile 497e=copy_unique_inverted 4996=check_wram_end 49a2=count_unique_tile
FE_UploadBGMap: 49e8=wait_frame
FE_UploadBGMap9C00: 4a12=wait_frame
FE_DrawSpriteAnim: 4fbb=stepped_flip 4fee=fixed 5025=stepped_flip_attrs 5064=fixed_attrs
    50a3=stepped_attrs
FE_PlaceSpritesFixed: 50f0=next_sprite 5119=oam_full
FE_PlaceSpritesStepped: 5134=next_sprite 515d=oam_full
FE_AddSpriteAttributes: 5176=next_sprite
FE_PlaceSpritesSteppedFlip: 51a1=unflipped 51a4=next_unflipped 51ce=flip_x 51d5=next_flipped_x
    5200=oam_full 520b=flip_y 5212=next_flipped_y 523d=flip_both 5248=next_flipped_both
FE_FarCopySprites_Code: 5283=copy
FE_ClearOAM: 52c3=fill
FE_DrawText: 69e6=next_column 69e9=new_line
FE_DrawTextOnMap: 6a21=next_char 6a59=next_column 6a5c=new_line
FE_DrawBox: 6a95=top_edge 6ab2=next_row 6ac4=fill_row 6af5=bottom_edge
""",
    0xf1: """
FE_Main: 40cd=main_loop 40d9=crosshair_cranky
FE_CrankyGameOver: 414b=wait_frame 4191=show_frame 4192=wait_not_vblank 4199=wait_vblank
FE_LoadGradientColours: 41dd=copy
FE_ClearGradientColours: 41ea=fill
FE_SetGradientColoursWhite: 41f6=fill
FE_SetBGPalettesWhite: 4202=fill
FE_LoadMenuOBJPalettes: 420f=copy
FE_ClearFirstTile: 427a=wait_frame 4286=fill
FE_LoadMenuFont: 429a=wait_frame
FE_FadeInScreen: 42c6=next_level 42f8=wait_frame
FE_FadeOutScreen: 4325=next_level 4357=wait_frame
FE_FadeOutScreen_NoInput: 4394=next_level 43c6=wait_frame
FE_FadeInScreenSlow: 43f0=next_level 4422=wait_frame
FE_FadeToWhite: 4483=wait_frame
FE_FadeToColours: 44c5=fade_step 44df=wait_frame 44f0=wait_frame_2
FE_FadeToColoursWithGradient: 4521=fade_step 4549=wait_frame
FE_FadeToColoursSlow: 4575=fade_step 458f=wait_frame 45ac=wait_frame_2
FE_GetRingItemPosition: 46a5=pick_table 46ba=not_four_items
FE_DrawMenu: 46f0=wait_frame
FE_MenuInput: 472f=check_b
FE_TurnRingRight: 473f=next_item 475a=turn_step 4767=store_angle 477d=store_item
FE_IsRingItemHidden: 4799=read_rule 47a8=run_rule
FE_HideUnusedFile: 480d=test_used
FE_HideUsedFile: 4820=test_used
FE_TurnRingLeft: 4829=next_item 4844=turn_step 4851=store_angle 4865=store_item
FE_DrawMenuTurning: 4899=wait_frame
FE_LoadRing: 491b=load_parent
FE_SetSaveFileIcons: 493c=check_second_file 4948=check_third_file
FE_SelectRingItem: 49c9=cycle_title_option 49db=store_title_option 49e8=toggle_option
    4a0a=set_language
FE_BackToParentRing: 4a6b=read_item_steps
FE_SoundTest: 4ac2=main_loop 4ae5=wait_frame
FE_SoundTest_Play: 4af9=read_entry 4b09=request_sound
FE_SoundTest_Previous: 4b18=store_effect
FE_SoundTest_Next: 4b28=store_effect
FE_CopyTo_Confirm: 4cdc=copy 4cef=get_dest_summary 4cfc=copy_summary 4d0e=show_files
FE_EraseFile_Confirm: 4d4c=fill 4d5d=clear_summary 4d68=show_files
FE_DrawRingLabel: 4df9=wait_frame
FE_ClearBGMap: 4e1a=clear_cell 4e33=wait_frame
FE_DrawSaveFileInfo: 4eb8=draw_info
FE_DrawRingLabelPicture: 4faf=next_row 4fb2=next_cell
FE_DrawRingExtras: 5069=save_files_ring 509f=file_used 50a3=options_ring 50f1=title_item
LoadLanguageWordTiles: 5131=wait_frame
FE_AskSure: 5167=wait_frame
FE_AskSure_FromF2: 51d5=wait_frame
FE_DrawYesNo: 529f=wait_frame
FE_YesNoInput: 52d7=wait_frame
FE_InstallInterruptHandlers: 5330=copy 533e=copy_2 534c=copy_3 535a=copy_4 5368=copy_5
    5376=copy_6 5384=copy_7 5392=copy_8 53a0=copy_9
FE_ViewItems: 5688=wait_frame
FE_ViewItems_Loop: 5735=next_page
FE_LoadViewItemsScreen: 57a5=wait_frame 57b7=wait_frame_2
FE_CopyTileRows: 57e1=copy_tile
FE_ViewItems_ShowPage: 57fe=wait_frame 5830=wait_button 5833=wait_frame_2
FE_ViewItems_FlyIn: 5862=hide_sprite 5876=restore_y
FE_ViewItems_MoveItems: 5891=next_item 58aa=wait_frame
FE_ViewItems_SlideLeft: 58cd=move_sprite 58d8=wait_frame
FE_ViewItems_SetUpPage: 5982=draw_item 59ab=set_step
FE_Printer_SendPacket: 5ae5=send 5b06=wait_sent 5b27=retry
FE_Printer_DecodeStatus: 5b3c=check_device_id 5b47=check_packet_error 5b51=check_low_battery
    5b5b=check_other_error 5b65=check_paper_jam 5b6f=check_printing 5b79=check_checksum_error
FE_Printer_DecodeStatus2: 5b97=no_error
FE_Printer_SendData: 5bad=next_packet
FE_Printer_CopyAcrossWRAMBanks: 5c49=copy 5c5a=count_byte
FE_Printer_Checksum: 5cb5=add_data 5cc2=got_sum
FE_PrinterSerial_Code: 5ce4=read_device_id 5cee=send_next
FE_FarCopyBankSwitching_Code: 5d3d=copy 5d50=count_byte
FE_SetDoubleSpeed_F1: 5d7c=restore_interrupts
FE_Multiply16: 5dd6=check_de_sign 5de6=store_sign 5df6=next_bit 5e0f=shift 5e20=apply_sign
FE_WriteScreen: 5e50=next_attr_row 5e53=copy 5e6d=next_tile_row 5e70=copy_2
FE_OrMapRect: 5e88=next_or_row 5e8d=or_row 5ea4=next_add_row 5ea9=add_row
FE_FillMapRect: 5ec1=next_row 5ec3=fill_row 5ed8=next_row_2 5eda=fill_row_2
FE_IsPointInRect: 5f13=check_right 5f18=check_top 5f1d=check_bottom
FE_DelayLoop: 5f3f=delay
FE_PrintWRAMImage: 5fa0=print_failed 5fad=wait_print 5fbc=wait_timer
FE_PrintPicture: 6028=print_failed 6035=wait_print 603f=poll_printer 6051=check_timer
FE_PrintStickerPage: 6076=next_part 60f8=poll_printer 610a=check_timer 611b=print_failed
    612b=wait_last_part 6135=poll_last_part 6147=check_last_timer
FE_SetPrintDarkness: 615f=valid
FE_GetPrintDarkness: 6174=check_level 617e=found
FE_Printer_ShowError: 61a6=store_text
FE_StickerBook: 6d9b=wait_frame
FE_StickerBook_PrintMenu: 6edc=open_darkness 6ee2=print 6f47=close_box
FE_StickerBook_Browse: 6f86=wait_frame
FE_StickerBook_ReadInput: 6fb9=check_buttons 6fd0=wait_frame
FE_MenuCursorNext: 6ff3=wait_frame
FE_MenuCursorPrevious: 702d=first_page 704f=last_page
FE_StickerBook_ShowPage: 709b=wait_frame
FE_StickerBook_SelectSticker: 712e=wait_frame
FE_StickerBook_OpenOptions: 7176=wait_frame
FE_StickerBook_OpenDarkness: 71a1=wait_frame
FE_StickerBook_OpenPrint: 71cb=wait_frame
FE_StickerBook_OpenSend: 71f5=wait_frame
FE_DrawSubMenu: 7265=next_option 7285=next_shadow 72a0=wait_frame
FE_SlideMenuSpritesLeft: 72bc=slide_step 72c6=wait_frame 72ce=next_sprite
FE_SlideMenuSpritesRight: 72dd=slide_step 72e7=wait_frame 72ef=next_sprite
FE_LoadStickerFrameTile: 7412=wait_frame
FE_StickerBook_SendIR: 7460=failed
FE_StickerBook_ReceiveIR: 74b7=wait_frame
FE_StickerBook_IsStickerFound: 74f5=next_part 7505=missing
FE_StickerBook_UnlockReceived: 7540=next_part
FE_SetBitN_Body: 759c=set_bit7
FE_TestBitN_Body: 75cf=test_bit7
FE_IR_Receive: 75e0=try_handshake
FE_IR_Send: 7644=try_handshake
FE_StickerBook_DrawStickers: 767f=next_sticker 7689=next_part 7696=count_part
FE_StickerBook_DrawSticker: 76d8=next_cell 7704=wait_frame
FE_StickerBook_ScrollUp: 773f=wait_frame
FE_StickerBook_ScrollDown: 776d=wait_frame
FE_LoadPictureRow: 7817=has_attributes 781b=add_tile_offset
FE_CopyPictureRowTiles: 7858=got_dest
FE_Alphabet: 7996=wait_frame
FE_Alphabet_Loop: 7a47=check_open_menu 7a56=check_right
FE_Alphabet_DrawArrows: 7aa5=upload_sprites 7aa8=wait_frame
FE_Alphabet_Next: 7aca=store_letter
FE_Alphabet_Previous: 7adb=store_letter
FE_Alphabet_ShowLetter: 7b04=wait_frames 7b07=wait_frame
FE_Alphabet_OpenMenu: 7b1c=wait_frame 7b3a=wait_frame_2 7b69=close
FE_Alphabet_OpenPrintMenu: 7b84=wait_frame 7b96=read_input
FE_Alphabet_Print: 7c0f=finish
FE_ClearBGMap9C00AndTiles: 7c25=wait_frame 7c39=wait_frame_2
FE_ClearBGMap9C00_Loop: 7c55=wait_frame 7c5d=fill
FE_LanguageSelect_Input: 7cf1=check_left 7cff=check_select 7d0e=draw
FE_LanguageSelect_Draw: 7d71=wait_frame
""",
    0xf2: """
FE_MakeFlag: 403b=wait_frame
FE_MakeFlag_DrawCursor: 41ff=hide_caret
FE_MakeFlag_TypeKey: 4285=go_to_line_2 428a=type_line_2 42a1=line_2_full
FE_MakeFlag_DeleteCharacter: 42cf=go_to_line_1 42d3=delete_line_1
FE_MakeFlag_DrawKeyboard: 43e1=wait_frame
FE_MakeFlag_Menu: 4404=main_loop
FE_MakeFlag_MenuInput: 4451=poll_input
FE_PrintMenuInput: 44c5=check_up 44d6=wait_frame
FE_PrintMenuNext: 4512=wait_frame
FE_LoadMenuFrameTiles: 4590=wait_frame
FE_SlideSpritesRight: 459f=slide_step 45a4=next_sprite 45af=wait_frame
FE_ShiftSpritesX: 45d0=next_sprite
FE_MakeFlag_DarknessMenu: 4618=shift_sprites 461e=wait_frame
FE_MakeFlag_PrintMenu: 4691=has_text 46a4=wait_frame 4704=wait_frame_2
FE_SlideSpritesLeftScroll: 476e=slide_step 4778=wait_frame 4780=next_sprite
FE_SlideSpritesRightScroll: 479b=slide_step 47a5=wait_frame 47ad=next_sprite
FE_MakeFlag_OpenDarkness: 47db=wait_frame
FE_MakeFlag_OpenPrintChoice: 4827=wait_frame
FE_MakeFlag_BorderMenu: 4884=check_b
FE_MakeFlag_DrawBorderChoice: 48c6=upload_sprites 48c9=wait_frame
FE_MakeFlag_BorderLoop: 4907=wait_frame 4943=wait_frame_2
FE_TurnChoiceRight: 49d2=turn_step 49df=store_angle 49f5=store_choice
FE_TurnChoiceLeft: 4a1c=turn_step 4a29=store_angle 4a3d=store_choice
FE_MakeFlag_PrintBanner: 4c2e=next_strip
FE_MakeFlag_SetUpLines: 4c76=only_line_1 4c8b=only_line_2 4ca0=line_1_empty
FE_ScrollBannerBuffer: 4ccd=copy
FE_MakeFlag_PrintNextStrip: 4d14=end_without_border 4d39=end_banner
FE_DrawBannerText: 4f10=next_letter 4f28=space
FE_BannerHasRoom: 4f40=no_room
FE_DrawBigLetter: 4fbd=next_row 4fc1=next_tile
FE_CopyBannerPieceRows: 5194=next_row
FE_IR_Init: 63ab=delay 63c9=single_speed
FE_IR_LightOn: 63eb=delay
FE_IR_LightOff: 63f2=delay
FE_IR_SendBytes: 64f4=next_byte 650f=no_carry 6512=next_bit 6527=send_zero 6535=bit_sent
    6544=byte_sent 6546=send_end
FE_IR_ReceivePacket: 65ba=send_status
FE_IR_ReceiveBytes: 65f8=next_byte 65ff=next_bit 6613=got_zero 6617=count_bit 6629=store_byte
    663d=no_carry 6640=byte_stored 6642=receive_end
FE_IR_Delay: 665f=delay_more
FE_LinkGameResults: 66a2=got_screen 66b8=wait_frame 66e1=run_result
FE_LinkResult_CompareBody: 66f6=tied 6708=won 671a=lost 672a=show_result 673c=flash_frame
    673f=wait_frame 675d=read_joypad
FE_LinkResult_GameOverBody: 6793=flash_text 6796=wait_frame 67b4=read_joypad
FE_LinkResult_TwoScoresBody: 67d0=draw 67e5=lower 6806=lower_p1_wins 6814=higher
    6835=higher_p1_wins 6841=show_result 6853=flash_text 6856=wait_frame
FE_LinkResult_ZeroBody: 6884=draw 6899=both_lose 68ae=both_win 68c1=show_result
    68d3=flash_text 68d6=wait_frame
FE_Link: 6a95=wait_frame 6b67=partner_found 6bb4=wait_exchange 6bbc=wait_not_vblank
    6bc3=wait_vblank
FE_LinkCranky2_AfterGame: 6dcb=play_fishing
FE_Link_ShowScreen: 6e71=wait_message 6e72=wait_not_vblank 6e79=wait_vblank
FE_LinkMenu_Input: 6ed0=check_left 6ede=check_select
FE_LinkMenu_Back: 6f04=leave_link
FE_Link_WaitForPartner: 6f7e=wait_vblank 6fb6=start_pressed 6fc6=wait_serial
FE_Link_ExchangeByte: 7063=send_byte 7068=delay 7076=wait_serial 708b=no_reply
""",
    0xf4: """
Cranky_HDMAAcrossBanks: 410f=one_bank 4116=transfer
Cranky_InstallSpriteCopy: 419c=copy
Cranky_ClearPalettes: 41b5=fill 41be=fill_2
Cranky_FadeIn: 41d6=next_level
Cranky_FadeOut: 41fc=next_level
Cranky_FarCopySprites_Code: 4439=copy
Cranky_WaitHBlank: 44c7=wait_not_vblank 44ce=wait_vblank
Cranky_DimForPause: 44d8=fade_step
Cranky_UndimAfterPause: 450e=fade_step
Cranky_DimBackground: 4545=next_level
Cranky_UndimBackground: 4583=next_level
""",
    0xfe: """
CrosshairCranky: 4028=wait_not_vblank 402f=wait_vblank
CrankyModeToGame: 4072=read_game
Cranky_MainLoop: 40af=wait_not_vblank 40b6=wait_vblank
Cranky_CheckGameOver: 4170=wait_not_vblank 4177=wait_vblank
CrankyShowInstructions: 41e2=show_frame 41eb=wait_not_vblank 41f2=wait_vblank
Cranky_LoadPalettes: 421c=set_destination 4221=next_palette 422f=copy_palette 4231=copy
Cranky_ClearGradient: 42a2=fill
Cranky_SetUpLinkGame: 42b9=jump_to_entry
Cranky_LoadBackground: 43b7=read_pointer
Cranky_DrawTargets: 43da=read_targets 43ed=draw_target 43fa=next_target 43fe=draw_ammo
    440b=wait_not_vblank 4412=wait_vblank 441c=wait_not_vblank_2 4423=wait_vblank_2
    442d=wait_not_vblank_3 4434=wait_vblank_3 443e=wait_not_vblank_4 4445=wait_vblank_4
    444f=wait_not_vblank_5 4456=wait_vblank_5 4460=wait_not_vblank_6 4467=wait_vblank_6
    4471=wait_not_vblank_7 4478=wait_vblank_7 4482=wait_not_vblank_8 4489=wait_vblank_8
Cranky_DrawTarget: 44b1=first_tile 44b2=next_row 44b4=next_tile
Cranky_LoadFont: 44d6=wait_not_vblank 44dd=wait_vblank
Cranky_DrawScreen: 4513=wait_not_vblank 451a=wait_vblank 4542=wait_not_vblank_2
    4549=wait_vblank_2
Cranky_LoadPauseFont: 457b=wait_not_vblank 4582=wait_vblank 4598=wait_not_vblank_2
    459f=wait_vblank_2 45b5=wait_not_vblank_3 45bc=wait_vblank_3 45d2=wait_not_vblank_4
    45d9=wait_vblank_4 45ef=wait_not_vblank_5 45f6=wait_vblank_5 460c=wait_not_vblank_6
    4613=wait_vblank_6 4629=wait_not_vblank_7 4630=wait_vblank_7 4646=wait_not_vblank_8
    464d=wait_vblank_8
Cranky_CursorUp: 4699=read_neighbour
Cranky_CursorDown: 46ab=read_neighbour
Cranky_CursorLeft: 46bd=read_neighbour
Cranky_CursorRight: 46cf=read_neighbour
Cranky_Shoot: 46f0=jump_to_entry 46f1=no_ammo
Cranky_Shoot_BuddiesBeware_Body: 471d=check_plugged 472c=set_timer
Cranky_Shoot_BarrelOKremlings_Body: 4769=check_actor 47a8=next_actor
Cranky_Shoot_Wanted_Body: 47cc=check_actor 4818=hit_wanted 482b=next_actor
Cranky_Shoot_Kremlings_Body: 48db=check_actor 4928=check_kong_target 495a=next_actor
Cranky_Reload: 4978=jump_to_entry
Cranky_GetTargetRecord: 49da=read_pointer
Cranky_UpdateTargets: 49f8=jump_to_entry
Cranky_UpdateTargets_BuddiesBeware_Body: 4a15=check_target 4a2c=next_target
Cranky_TestBitN: 4a3f=jump_to_entry
Cranky_TestBitN_Body: 4a6c=test_bit7
Cranky_ResBitN: 4a7a=jump_to_entry
Cranky_ResBitN_Body: 4aa7=res_bit7
Cranky_SetBitN: 4ab5=jump_to_entry
Cranky_SetBitN_Body: 4ae2=set_bit7
Cranky_DrawCrosshairAt: 4aff=read_offset 4b2d=read_offset_2
Cranky_BeginOAM: 4b70=second_buffer
Cranky_CopyOAMBuffer: 4bf4=copy
Cranky_ClearOAMTileBank: 4c0c=next_sprite
Cranky_ShiftOAMTiles: 4c1b=next_sprite
Cranky_AnimateBackgroundTiles: 4c34=read_game_tiles 4c54=test_target_1 4c66=test_target_2
    4c78=test_target_3 4c8a=test_target_4 4c9c=test_target_5 4cae=test_target_6
    4cc0=test_target_7 4cd1=find_target 4cd8=read_target 4ce8=read_source
Cranky_SubtractPoints: 4d60=borrow_tens 4d67=subtract_units
Cranky_DrawScore: 4d8c=hundreds_up 4d95=check_tens 4dad=tens_up 4db6=check_units 4dce=units_up
    4dd7=draw_digits
Cranky_SetAmmoIcon: 4e56=jump_to_entry
Cranky_SetAmmoIcon_Common: 4e63=by_result 4e6f=result_below_3 4e79=result_1 4e7f=by_escapes
    4e88=first_icon
Cranky_Pause: 4ee0=wait_not_vblank 4ee7=wait_vblank 4efe=draw_menu 4f41=wait_not_vblank_2
    4f48=wait_vblank_2 4f9b=wait_not_vblank_3 4fa2=wait_vblank_3 4fb6=resume
    4fca=wait_not_vblank_4 4fd1=wait_vblank_4
Cranky_PauseLoop: 4ff1=read_input
Cranky_PauseNext: 5025=set_item
Cranky_PausePrevious: 503b=set_item
Cranky_PauseShowCursor: 504d=read_first_sprite 505e=read_sprite_count 5061=fill
    5071=wait_not_vblank 5078=wait_vblank
Cranky_PauseHideCursor: 5095=read_first_sprite 50a6=read_sprite_count 50a9=fill
    50b9=wait_not_vblank 50c0=wait_vblank
Cranky_PauseSetItem: 50db=store_first_sprite 50e5=store_sprite_count
Cranky_DrawPauseText: 50f3=read_text_list 50fd=read_text 510f=next_letter 512b=read_tile
    513a=end_of_text
Cranky_SetPausePalettes: 5153=wait_vblank 5163=copy
Cranky_RunActors: 51cc=type_ok 51d7=jump_to_entry
Cranky_Actor_BuddiesBeware_Buddy: 5221=animate 5241=falling
Cranky_Actor_BuddiesBeware_Run: 5293=check_hole
Cranky_Actor_BuddiesBeware_AtHole: 52bd=check_plugged 531f=flag_linked_actor 5322=hole_plugged
    532b=set_hole_timer
Cranky_Actor_BuddiesBeware_CheckRowEnd: 5348=moving_right 5356=end_of_row 5397=set_flip
    53a7=end_of_last_row
Cranky_Actor_BuddiesBeware_FindHole: 53ea=find_row 5400=hole_number
Cranky_Type18_Wait: 5454=remove_actor 5462=play_once
Cranky_Actor_Kremling_Arrive: 54cc=count_down
Cranky_Actor_Kremling_Steal: 5556=got_hits
Cranky_Actor_Kremling_Leave: 55f6=move
Cranky_Actor_Kong_Arrive: 5677=other_kong
Cranky_Actor_GalleonPort: 5740=got_hits
Cranky_Actor_GalleonSpawnShot: 577f=read_position
Cranky_AnimateActor: 584e=forwards 5864=store_frame
Cranky_MoveActor: 587b=next_step 5881=add_speed
Cranky_MoveActorStep: 58aa=jump_to_entry
Cranky_MoveActorDir_Body: 591c=dir7
Cranky_DrawActors: 5932=check_actor 594a=next_actor
Cranky_FindFreeActor: 5991=check_eight 59b0=keep_looking
Cranky_Spawn: 59c1=jump_to_entry
Cranky_Spawn_BuddiesBeware_Body: 59f5=check_spawn 59fc=next_spawn 5a0c=read_order
    5a1f=find_entrance 5a2c=read_entrance 5a33=pick_kind 5a57=spawn_buddy 5a65=spawn_kremling
    5a73=spawn_other
Cranky_BuddiesBeware_CountActors: 5a86=check_actor 5a98=check_hidden 5aa6=next_actor
Cranky_BuddiesBeware_SpawnOther: 5bde=moving_right 5be2=spawn_second
Cranky_Spawn_BarrelOKremlings_Body: 5cc2=ready 5ce9=read_kind
Cranky_BarrelOKremlings_SpawnBarrel: 5cfc=pick_target 5d2d=read_position
Cranky_Spawn_Wanted_Body: 5dcd=check_targets 5ddf=next_wave 5df3=read_level 5e01=read_poster
    5e10=read_wave 5e1f=spawn_wanted 5e2a=spawn_random 5e34=next_level 5e48=read_level_2
    5e5a=check_posters 5e60=next_poster 5e74=read_level_3 5e82=read_poster_2
Cranky_Wanted_ShowPoster: 5ebf=next_suspect 5eca=next_frame 5ee6=wait_not_vblank
    5eed=wait_vblank
Cranky_Wanted_PosterFrames: 5f20=next_frame 5f32=wait_not_vblank 5f39=wait_vblank
Cranky_Wanted_SpawnRandom: 5f7e=pick_kind 5fc2=read_position
Cranky_Spawn_KremlingsAndKongs_Body: 6053=ready 6086=pick_spot 60b8=got_position
Cranky_Spawn_Kremlings_Body: 6184=ready 619b=pick_target 61cd=read_position
Cranky_Spawn_GalleonGunner_Body: 628b=check_ports_left 629b=pick_port 62c5=open_port
    62e4=next_wave
""",
}


def parse():
    """{(bank, address): (routine, name)}"""
    res = {}
    for bank, text in TEXT.items():
        routine = None
        for line in text.splitlines():
            if not line.strip():
                continue
            if not line.startswith(" "):
                routine, line = line.split(":", 1)
            for item in line.split():
                addr, name = item.split("=")
                key = (bank, int(addr, 16))
                assert key not in res, "label listed twice: %02x:%s" % (bank, addr)
                res[key] = (routine, name)
    return res


def names(scopes):
    """scopes: {(bank, address): routine} of the local labels that exist.
    Returns {(bank, address): name}, or stops with the entries that are stale."""
    table = parse()
    stale = ["%02x:%04x %s.%s" % (k + v) for k, v in table.items() if scopes.get(k) != v[0]]
    if stale:
        raise SystemExit("tools/locallabels.py names labels that are not there: " + ", ".join(stale))
    return {k: v[1] for k, v in table.items()}
