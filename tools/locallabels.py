"""Descriptive names for the local labels of the engine and the player code.

Most come from the retail disassembly, for the label at the same place in the
same routine.

tools/localnames.py names every jump target after the shape of the code around
it (.loop, .skip, .else_5a84). Here the labels of bank $00 (the engine) and
bank $09 (the player and everything he touches) get names for what the code
there does, from reading it. A label not listed keeps its structural name,
where that already says it (.loop around a copy, .done before a ret).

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
DisableLCD: 0379=wait_line
WaitFrames_Unused: 0386=wait_vblank
Random: 03a1=check_bit_1 03a7=shift
HDMACopy: 03e3=wait_hdma
GetBitMask: 04ad=low_shift 04af=shift_low 04b5=high_byte 04be=high_shift 04c0=shift_high
Decompress: 04d1=fill 04d9=not_a_run 04e0=copy_literals 04e8=back_reference 04f6=copy_back
State_EnterShop: 066a=cranky 0681=funky
LCDSplitHandler: 06c9=near_bottom 06d0=set_edge_colour 06e4=at_top 06ec=blank_palette
    06fb=at_bottom 0705=restore_palette
RandomBelow: 0719=reduce 071f=below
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
    1119=got_x 112b=got_y 114d=advance 1152=finish 115e=wait_hdma 1163=done 1165=cancel_hdma
    116a=flip_x 1176=next_sprite_flip_x 1185=got_x_flip_x 1197=got_y_flip_x
    11b9=advance_flip_x 11c1=flip_y 11cd=next_sprite_flip_y 11dc=got_x_flip_y
    11ee=got_y_flip_y 1210=advance_flip_y 1218=own_attrs 1221=next_sprite_attrs
    1230=got_x_attrs 1242=got_y_attrs 1265=advance_attrs 126e=flip_x_attrs
    127a=next_sprite_flip_x_attrs 1289=got_x_flip_x_attrs 129b=got_y_flip_x_attrs
    12be=advance_flip_x_attrs
AnimateObject: 12df=next_command 1300=command 1325=cmd_jump 132a=cmd_call 1337=cmd_speed
    1340=cmd_xor_attr 134b=cmd_clear_flag 1355=cmd_sfx_1 135c=cmd_sfx_2 1363=cmd_sfx_3
    136a=cmd_sfx_4 1371=cmd_hitbox 137b=cmd_word
DrawObject: 1399=draw
HUD_DrawBananas: 141c=units_digit
HUD_DrawLives: 1489=units_digit
HUD_DrawItems: 14d0=kong_letters 14f2=letter_o 150d=letter_n 1528=letter_g 1541=letters_done
    154a=row_of_icons 1562=next_icon 157b=icons_done 1580=icon_and_number
UpdateBananas: 15d7=next_row 15eb=next_banana 1609=right_half 161a=off_screen 161e=next_column
    162e=end_of_row
CheckObjectOnScreen: 168e=limit_bottom 1692=got_bottom 16a0=next_piece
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
WorldMap_GetPathBits: 2026=check_exits_2 202d=check_exits_3 2034=check_exits_4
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
Save_ComputeSummaries: 2ee0=next_file 2eec=count_level 2f0f=and_all_levels
StartSFX: 2fa6=start 2fbb=not_channel_1
UpdateSFXChannel: 2ffc=keep_note 3017=set_timer 3022=write_regs 302a=command 303b=no_tick
    304a=slide_step 305e=slide 3068=got_slide_sign 307c=vibrato
PlaySong: 3179=init_channel
StartQueuedSFX: 31c4=check_queue_2 31cf=check_queue_3 31da=check_queue_4 31e5=clear_queue
UpdateMusic: 31fe=next_channel 3222=write_channel 322e=check_nrx2 3236=check_nrx3
    323e=check_nrx4 3249=next_registers
UpdateMusicChannel: 3276=read_stream 327b=next_byte
Music_JumpHL: 32c1=default_envelope 32c4=store_envelope 32c5=start_note 32f0=rest
Music_UpdateVibrato: 330f=delay_over 331a=got_count 3328=up 332a=add_depth 332f=got_high
Sound_WriteChannelRegisters: 3391=got_mask
MusCmd_Ret: 3514=last_level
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
HurtPlayer: 5d0e=in_mine_cart 5d18=check_bonus_room 5d64=partner_takes_over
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
BarrelCannon_TurnToAim: 72d2=set_handler
BarrelCannon_Fire: 735d=check_half_xvel 7365=set_xvel 7388=check_half_yvel 7390=set_yvel
    73cd=launch 73e1=on_animal 73f9=set_anim 73ff=start_cooldown
BarrelCannon_TurnBack: 74a0=turn 74a9=at_rest
BarrelCannon_AutoRotate: 74d4=carry_player
BarrelCannon_SwingForward: 753d=set_frame 7543=swing_back
BarrelCannon_SwingBack: 757f=set_frame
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
