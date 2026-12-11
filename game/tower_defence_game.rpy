default td_game = None
default td_chapter_menu_page = 1
default td_meta_gold = 0
default td_meta_arrow = 0
default td_meta_barracks = 0
default td_meta_cannon = 0
default td_meta_magic = 0
default td_unlocked_chapter = 1
default td_blueprint_magic = False
default td_blueprint_cannon = False
default td_level4_blueprints_claimed = {23: False, 27: False, 32: False, 37: False}
default td_level4_blueprint_inventory = {23: False, 27: False, 32: False, 37: False}
default td_level4_tower_unlocks = {}
default td_chapter_stars = {}
default td_blacksmith_hearts = 0
default td_heart_claimed = {}
default td_gate_reinforcement = 0
default td_recruited_bosses = {}
default td_boss_levels = {"warlord": 1, "desert_princess": 1, "shadow_general": 1}
default td_selected_boss = "warlord"
default td_inferno_unlocked = False
default td_overlord_seal_unlocked = False
default td_elite_guard_unlocked = False
default td_endless_unlocked = False
default td_faith_heir_unlocked = False
default td_endless_high_wave = 0
default td_equipped_rewards = {"elite_guard": False, "inferno": False, "yanwang_pen": False}
default td_endless_gear = {"sword": 0, "armor": 0, "boots": 0}
default td_equipped_gear = {"sword": False, "armor": False, "boots": False, "faith": False}
default td_endless_claimed_milestones = {}
default td_item_detail_key = "overlord_seal"
default td_item_box_tab = "items"
default td_item_box_sort = "category"
default td_blueprint_use_chapter = None
default td_unread_item_keys = []
default td_item_acquired_queue = []
default td_seen_guides = {}
default td_elf_princess_recruited = False
default td_boss_barracks_unlocked = False
default td_barracks_boss_slots = [None, None, None, None, None]
default td_equipment_tutorial_stage = 0
default td_equipment_tutorial_item = None
default td_equipment_tutorial_seen = False
default td_hero_menu_tutorial_stage = 0
default td_hero_menu_tutorial_seen = False
default td_first_chapter_menu_tutorial_stage = 0
default td_arc_prologues_seen = {}


# Core Python implementation is split across tower_defence_10_data.rpy
# through tower_defence_40_services.rpy. This file now owns labels and screens.

label after_load:
    $ td_frontend_unlock()
    $ td_migrate_save()
    $ td_refresh_loaded_route_geometry()
    $ td_refresh_loaded_site_geometry()
    $ td_restore_unrestricted_sites()
    if td_game is not None:
        $ td_game.restore_world_scale()
        $ td_game.clamp_barracks_rallies()
    return

style td_text is default:
    font "SourceHanSansLite.ttf"
    kerning -1

style td_button is button:
    xpadding 16
    ypadding 9
    hover_sound "audio/td/sfx_cc0/select_007.ogg"
    activate_sound "audio/td/sfx_cc0/click_003.ogg"

style td_image_button is image_button:
    hover_sound "audio/td/sfx_cc0/select_007.ogg"
    activate_sound "audio/td/sfx_cc0/click_003.ogg"

style td_button_text is button_text:
    font "SourceHanSansLite.ttf"
    size 27
    kerning -1
    color "#eef5ff"
    idle_color "#eef5ff"
    hover_color "#ffe0a1"
    insensitive_color "#6f7b8c"

style td_vscrollbar is vscrollbar:
    xsize 12
    base_bar Solid("#0b1524")
    thumb Solid("#4f8fb4")

transform td_tutorial_arrow_bob:
    alpha 0.96
    yoffset 0
    linear 0.42 yoffset 12 alpha 1.0
    linear 0.42 yoffset 0 alpha 0.96
    repeat

transform td_tutorial_arrow_static:
    alpha 1.0
    yoffset 6

transform td_new_item_pulse:
    alpha 0.42
    zoom 0.92
    linear 0.52 alpha 1.0 zoom 1.08
    linear 0.52 alpha 0.42 zoom 0.92
    repeat

transform td_new_item_static:
    alpha 1.0
    zoom 1.0

transform td_item_acquired_pop:
    alpha 0.0
    zoom 0.58
    yoffset 42
    easeout 0.26 alpha 1.0 zoom 1.08 yoffset 0
    easein 0.12 zoom 1.0

transform td_item_acquired_static:
    alpha 1.0
    zoom 1.0
    yoffset 0

# Reward reveal effects.  Tests use the static path below so screenshot
# comparisons remain deterministic, while normal play gets the full animation.
transform td_reward_screen_flash:
    alpha 0.0
    linear 0.05 alpha 0.30
    easeout 0.40 alpha 0.0

transform td_reward_border_pulse:
    alpha 0.18
    zoom 0.992
    ease 0.72 alpha 0.68 zoom 1.012
    ease 0.88 alpha 0.18 zoom 0.992
    repeat

transform td_reward_title_pulse:
    alpha 0.82
    zoom 0.985
    ease 0.58 alpha 1.0 zoom 1.025
    ease 0.72 alpha 0.82 zoom 0.985
    repeat

transform td_reward_item_aura:
    alpha 0.18
    zoom 0.97
    blur 20
    matrixcolor TintMatrix("#ffd76b")
    ease 0.68 alpha 0.58 zoom 1.075
    ease 0.82 alpha 0.18 zoom 0.97
    repeat

transform td_reward_item_shimmer:
    matrixcolor BrightnessMatrix(0.0)
    ease 0.58 matrixcolor BrightnessMatrix(0.24)
    ease 0.72 matrixcolor BrightnessMatrix(0.0)
    pause 0.28
    repeat

transform td_reward_light_sweep:
    xoffset -145
    alpha 0.0
    rotate 16
    pause 0.20
    linear 0.10 alpha 0.52
    linear 0.72 xoffset 525 alpha 0.0
    pause 0.62
    repeat

screen td_spotlight_overlay(target_x, target_y, target_w, target_h, instruction):
    zorder 260
    $ spot_x = max(0, min(1919, int(target_x)))
    $ spot_y = max(0, min(1079, int(target_y)))
    $ spot_w = max(1, min(1920 - spot_x, int(target_w)))
    $ spot_h = max(1, min(1080 - spot_y, int(target_h)))
    $ spot_right = spot_x + spot_w
    $ spot_bottom = spot_y + spot_h

    # Four input-blocking panels create a real transparent hole.  The player
    # can only interact with the illuminated target inside that hole.
    if spot_y > 0:
        button:
            xpos 0 ypos 0 xysize (1920, spot_y)
            background Solid("#01040bc4")
            action NullAction()
    if spot_x > 0:
        button:
            xpos 0 ypos spot_y xysize (spot_x, spot_h)
            background Solid("#01040bc4")
            action NullAction()
    if spot_right < 1920:
        button:
            xpos spot_right ypos spot_y xysize (1920 - spot_right, spot_h)
            background Solid("#01040bc4")
            action NullAction()
    if spot_bottom < 1080:
        button:
            xpos 0 ypos spot_bottom xysize (1920, 1080 - spot_bottom)
            background Solid("#01040bc4")
            action NullAction()

    add Solid("#ffe67a") xpos (spot_x - 4) ypos (spot_y - 4) xysize (spot_w + 8, 4)
    add Solid("#ffe67a") xpos (spot_x - 4) ypos spot_bottom xysize (spot_w + 8, 4)
    add Solid("#ffe67a") xpos (spot_x - 4) ypos spot_y xysize (4, spot_h)
    add Solid("#ffe67a") xpos spot_right ypos spot_y xysize (4, spot_h)

    if spot_y >= 115:
        text "▼":
            xcenter (spot_x + spot_w // 2)
            ypos (spot_y - 82)
            size 58
            color "#ffe67a"
            outlines [(4, "#4a2e08", 0, 0)]
            at (td_tutorial_arrow_static if renpy.is_in_test() else td_tutorial_arrow_bob)
        if instruction:
            frame:
                xcenter (spot_x + spot_w // 2)
                ypos max(4, spot_y - 118)
                background Solid("#10213ef0")
                padding (18, 7)
                text instruction size 21 color "#ffffff"
    else:
        text "▲":
            xcenter (spot_x + spot_w // 2)
            ypos (spot_bottom + 12)
            size 58
            color "#ffe67a"
            outlines [(4, "#4a2e08", 0, 0)]
            at (td_tutorial_arrow_static if renpy.is_in_test() else td_tutorial_arrow_bob)
        if instruction:
            frame:
                xcenter (spot_x + spot_w // 2)
                ypos min(1018, spot_bottom + 74)
                background Solid("#10213ef0")
                padding (18, 7)
                text instruction size 21 color "#ffffff"

screen td_system_tutorial_panel(message, panel_y=92):
    zorder 270
    frame:
        xalign 0.5
        ypos panel_y
        xsize 1000
        background Solid("#071324f2")
        padding (20, 15)
        hbox:
            spacing 18
            add "td_story_sage_gentle" xysize (120, 150) fit "contain" yalign 1.0
            vbox:
                yalign 0.5
                spacing 7
                text _("長春真人") size 25 color "#fff0bd"
                text message size 23 color "#ffffff" line_spacing 5 xmaximum 800

screen td_title_menu():
    tag menu
    style_prefix "td"
    on "show" action [Function(td_set_menu_music), Function(td_repair_tutorial_overlap)]
    add "td_story_cover" xysize (1920, 1080)
    add Solid("#02071326")
    if td_recruited_bosses.get("crown_prince", False):
        imagebutton:
            idle "td_story_hero_idle"
            hover Transform("td_story_hero_idle", matrixcolor=BrightnessMatrix(0.22))
            focus_mask True
            at (td_cover_hero_static if renpy.is_in_test() else td_cover_hero)
            action [Function(td_open_crown_prince_menu), Hide("td_title_menu"), Show("td_crown_prince_menu")]
    else:
        add "td_story_hero_idle" at (td_cover_hero_static if renpy.is_in_test() else td_cover_hero)

    # 還原今天調整前的主選單：標題、狀態與操作入口分層顯示。
    frame:
        xpos 72
        ypos 58
        xsize 760
        background Solid("#071221e8")
        padding (38, 28)
        vbox:
            spacing 8
            text td_ui(_("孤城八面風"), "Siege of the Eight Winds") size 66 color "#eaf7ff" bold True italic True outlines [ (4, "#176dba", 0, 0), (2, "#020b1dcc", 4, 5) ]
            text td_ui(_("九霄皇族・霸星隕落"), "The Fall of the Imperial Star") size 27 color "#e9c87d"
            text td_ui(_("八國壓境，守住盛中正朝唯一的雄關。"), "Eight nations close in. Hold the last great pass of the Central Empire.") size 22 color "#dbe7ff"
            null height 8
            text td_ui(_("進度 [td_unlocked_chapter]/[TD_LAST_CHAPTER]　{font=DejaVuSans.ttf}★{/font} [td_total_stars()]　鐵匠之心 [td_blacksmith_hearts]　城牆 [5 + td_gate_reinforcement]"), "Progress [td_unlocked_chapter]/[TD_LAST_CHAPTER]   {font=DejaVuSans.ttf}★{/font} [td_total_stars()]   Forge Hearts [td_blacksmith_hearts]   Gate [5 + td_gate_reinforcement]") size 23 color "#ffe0a1"
            if td_has_overlord_seal():
                text td_ui(_("中正霸王令：可重戰舊章"), "Overlord Seal: cleared chapters can be replayed") size 18 color "#9dffb3"

    frame:
        xpos 72
        ypos 420
        xsize 1135
        background Solid("#071221dc")
        padding (30, 26)
        vbox:
            spacing 16
            text td_ui(_("從這裡開始"), "Begin Here") size 25 color "#e9c87d"
            if not td_prologue_seen:
                $ main_label = _("開始主線・序章")
                textbutton td_ui(_("開始主線・序章"), "Begin Story - Prologue"):
                    xsize 1010
                    ysize 118
                    text_size 38
                    background Solid("#8b4c24e8")
                    hover_background Solid("#b66e35f2")
                    action [Hide("td_title_menu"), Jump("td_begin_story")]
            elif not td_tutorial_completed:
                if td_first_chapter_menu_tutorial_stage > 0:
                    textbutton td_ui(_("前往第一章"), "Go to Chapter 1"):
                        xsize 1010
                        ysize 118
                        text_size 38
                        background Solid("#8b4c24e8")
                        hover_background Solid("#b66e35f2")
                        action [SetVariable("td_chapter_menu_page", 1), Hide("td_title_menu"), Show("td_chapter_menu")]
                else:
                    textbutton td_ui(_("繼續第一章第 1 關教學"), "Continue Chapter 1 - Stage 1 Tutorial"):
                        xsize 1010
                        ysize 118
                        text_size 38
                        background Solid("#8b4c24e8")
                        hover_background Solid("#b66e35f2")
                        action [Hide("td_title_menu"), Jump("td_begin_tutorial")]
            else:
                textbutton td_ui(_("繼續主線戰役"), "Continue Campaign"):
                    xsize 1010
                    ysize 118
                    text_size 38
                    background Solid("#8b4c24e8")
                    hover_background Solid("#b66e35f2")
                    action [SetVariable("td_chapter_menu_page", td_campaign_arc(td_unlocked_chapter)), Hide("td_title_menu"), Show("td_chapter_menu")]
            hbox:
                spacing 14
                textbutton td_ui(_("升級工坊"), "Upgrade Workshop"):
                    xsize 330
                    ysize 92
                    text_size 29
                    background Solid("#17304fe8")
                    action [Hide("td_title_menu"), Show("td_upgrade_menu")]
                fixed:
                    xsize 330
                    ysize 92
                    textbutton td_ui(_("道具箱"), "Inventory"):
                        xsize 330
                        ysize 92
                        text_size 29
                        background Solid("#214867ee" if td_has_new_items() else "#17304fe8")
                        hover_background Solid("#2c5e84f2")
                        action [Function(td_open_item_box), Hide("td_title_menu"), Show("td_item_box")]
                    if td_has_new_items():
                        text "●":
                            xpos 292
                            ypos -7
                            size 37
                            color "#62f3d1"
                            outlines [(5, "#126e7966", 0, 0)]
                            at (td_new_item_static if renpy.is_in_test() else td_new_item_pulse)
                if any(td_recruited_bosses.values()):
                    textbutton td_ui(_("Boss 編隊"), "Boss Roster"):
                        xsize 330
                        ysize 92
                        text_size 29
                        background Solid("#17304fe8")
                        action [Hide("td_title_menu"), Show("td_boss_menu")]
                else:
                    textbutton "？？？":
                        xsize 330
                        ysize 92
                        text_size 29
                        sensitive False
            hbox:
                spacing 14
                if td_endless_unlocked:
                    textbutton td_ui(_("無盡戰線　最高第 [td_endless_high_wave] 波"), "Endless Front - Best Wave [td_endless_high_wave]"):
                        xsize 500
                        ysize 76
                        text_size 24
                        action [Hide("td_title_menu"), Jump("td_begin_endless")]
                textbutton td_ui(_("離開遊戲"), "Quit Game"):
                    xsize 260
                    ysize 76
                    text_size 24
                    action [Function(td_play_back), Quit(confirm=True)]

    text td_ui(_("九霄臨淵"), "Jiuxiao Linyuan"):
        # Align with the visible head, which sits right of the portrait canvas center.
        xcenter 1708
        ypos 104
        size 25
        color "#f4dda0"
        outlines [ (3, "#050914", 0, 0) ]

    if td_recruited_bosses.get("crown_prince", False):
        text td_ui(_("移至角色可查看整備"), "Hover to inspect loadout"):
            xcenter 1708
            ypos 72
            size 17
            color "#d7e8ff"
            outlines [ (2, "#050914", 0, 0) ]

    if td_hero_menu_tutorial_stage == 1:
        use td_spotlight_overlay(1430, 70, 490, 1000, _("移到九霄臨淵身上並點擊"))
        use td_system_tutorial_panel(_("殿下，您已能親自上陣。把滑鼠移到右側的自己身上，人物發光後點下去，就能查看能力、裝備與強化。"))

    elif td_equipment_tutorial_stage == 1:
        use td_spotlight_overlay(430, 606, 370, 128, _("點擊『道具箱』"))
        use td_system_tutorial_panel(_("殿下，這是您第一件能主動裝備的物品。先進入『道具箱』，老臣再帶您完成裝備。"))

screen td_chapter_menu():
    tag menu
    zorder 100
    style_prefix "td"
    add "td_menu_campaign" xysize (1920, 1080)
    add Solid("#07111fb8")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1510
        ysize 930
        background Solid("#101a2af2")
        padding (34, 26)
        $ available_arc_count = td_campaign_available_arc_count()
        $ chapter_page = max(1, min(available_arc_count, td_chapter_menu_page))
        $ first_stage = (chapter_page - 1) * 5 + 1
        $ can_go_left = chapter_page > 1
        $ can_go_right = chapter_page < available_arc_count
        fixed:
            xfill True
            yfill True

            textbutton td_ui(_("本章序章"), "Chapter Prologue"):
                xalign 0.5
                ypos 0
                xsize 410
                ysize 82
                text_size 32
                text_color "#edf6ff"
                text_hover_color "#ffffff"
                text_xalign 0.5
                text_yalign 0.5
                background Solid("#623b78f2")
                hover_background Solid("#8a58a6fa")
                action [Function(td_play_sfx, "ui_click", "td_ui", cooldown=0.05, volume=0.72), Function(renpy.call_in_new_context, "td_replay_arc_prologue", chapter_page), Show("td_chapter_menu"), Function(td_finish_first_chapter_prologue_tutorial)]

            vbox:
                xpos 0
                ypos 94
                spacing 3
                text td_campaign_arc_heading(chapter_page) size 44 color "#ffffff"
                hbox:
                    spacing 24
                    text td_campaign_segment_heading(chapter_page) size 23 color "#cfe4ff"
                    text td_campaign_arc_attacker_text(chapter_page) size 20 color "#aebfda" yalign 0.5

            fixed:
                xpos 0
                ypos 168
                xfill True
                ysize 620

                textbutton "{font=DejaVuSans.ttf}◀{/font}":
                    xpos 0
                    yalign 0.5
                    xsize 70
                    ysize 120
                    text_size 48
                    text_color "#dbe7ff"
                    text_hover_color "#ffffff"
                    text_insensitive_color "#71809952"
                    background Solid("#15243acc")
                    hover_background Solid("#2a4d74ee")
                    insensitive_background Solid("#0b152438")
                    sensitive can_go_left
                    action [Function(td_play_sfx, "ui_click", "td_ui", cooldown=0.05, volume=0.72), SetVariable("td_chapter_menu_page", chapter_page - 1)]

                hbox:
                    xalign 0.5
                    yalign 0.5
                    spacing 14
                    for stage_offset in range(5):
                        $ stage = first_stage + stage_offset
                        $ stage_revealed = stage in TD_LEVELS and stage <= td_unlocked_chapter
                        $ stage_enterable = td_can_enter_chapter(stage)
                        $ stage_stars = td_chapter_stars.get(stage, 0)
                        $ special_reward_status = td_special_reward_status(stage)
                        $ blueprint_reward_status = td_level4_blueprint_status(stage)
                        button:
                            xsize 244
                            ysize 440
                            padding (16, 22)
                            background Solid("#14243be8")
                            hover_background Solid("#28486ff2")
                            insensitive_background Solid("#0b1524d9")
                            sensitive stage_enterable
                            if stage == 1 and not td_tutorial_completed:
                                action [Function(td_finish_first_chapter_stage_tutorial), Hide("td_chapter_menu"), Jump("td_begin_tutorial")]
                            else:
                                action [Hide("td_chapter_menu"), Function(td_create_game, stage), Jump("td_chapter_briefing")]
                            vbox:
                                xalign 0.5
                                yalign 0.5
                                spacing 14
                                text td_campaign_menu_stage_name(stage, stage_revealed):
                                    size 23
                                    color ("#ffffff" if stage_revealed else "#778394")
                                    xalign 0.5
                                    text_align 0.5
                                    xmaximum 210
                                if stage_revealed:
                                    text ("{font=DejaVuSans.ttf}" + "★" * stage_stars + "☆" * (3 - stage_stars) + "{/font}") size 31 color "#ffd86b" xalign 0.5
                                    if special_reward_status is not None:
                                        text td_l10n(special_reward_status) size 16 color ("#9dffb3" if td_special_reward_unlocked(stage) else "#b9c6d8") xalign 0.5 text_align 0.5 xmaximum 210
                                    if blueprint_reward_status is not None:
                                        text ("{b}%s{/b}" % td_l10n(blueprint_reward_status)) size 16 color TD_LEVEL4_BLUEPRINTS[stage]["color"] xalign 0.5 text_align 0.5 xmaximum 210
                                else:
                                    text "？？？" size 22 color "#778394" xalign 0.5

                textbutton "{font=DejaVuSans.ttf}▶{/font}":
                    xalign 1.0
                    yalign 0.5
                    xsize 70
                    ysize 120
                    text_size 48
                    text_color "#dbe7ff"
                    text_hover_color "#ffffff"
                    text_insensitive_color "#71809952"
                    background Solid("#15243acc")
                    hover_background Solid("#2a4d74ee")
                    insensitive_background Solid("#0b152438")
                    sensitive can_go_right
                    action [Function(td_play_sfx, "ui_click", "td_ui", cooldown=0.05, volume=0.72), SetVariable("td_chapter_menu_page", chapter_page + 1)]

            textbutton td_ui(_("返回主選單"), "Back to Main Menu"):
                xalign 1.0
                yalign 1.0
                xsize 205
                ysize 54
                text_size 23
                text_xalign 0.5
                text_yalign 0.5
                background Solid("#17283edc")
                hover_background Solid("#2a527ff2")
                action [Function(td_play_back), Hide("td_chapter_menu"), Show("td_title_menu")]

    if td_first_chapter_menu_tutorial_stage == 1 and chapter_page == 1:
        use td_spotlight_overlay(745, 90, 430, 105, _("先觀看本章序章"))
        use td_system_tutorial_panel(_("殿下，先不用急著上戰場。請點擊上方發光的『本章序章』，看清敵國為何出兵；看完後，老臣再帶您進入第一關。"), panel_y=815)
    elif td_first_chapter_menu_tutorial_stage == 2 and chapter_page == 1:
        use td_spotlight_overlay(308, 344, 264, 470, _("再進入第一關"))
        use td_system_tutorial_panel(_("序章已經看完了。現在請點擊發光的『第一關』；進入戰場前，老臣會先說明地圖與最基本的佈防方式。"), panel_y=72)


screen td_item_acquired_popup():
    modal True
    zorder 500
    style_prefix "td"

    if not td_item_acquired_queue:
        timer 0.01 action Hide("td_item_acquired_popup")
    else:
        $ acquired_entry = td_item_acquired_queue[0]
        $ acquired_key = acquired_entry["key"]
        $ acquired_amount = acquired_entry.get("amount", 1)
        $ acquired_image = td_item_image(acquired_key)
        $ acquired_quantity = td_item_quantity(acquired_key)
        $ acquired_equippable = td_item_is_equippable(acquired_key)
        $ acquired_blueprint_chapter = td_level4_blueprint_chapter(acquired_key)

        add Solid("#020713d9")
        if not renpy.is_in_test():
            add Solid("#fff3c7") at td_reward_screen_flash
            frame:
                at td_reward_border_pulse
                xalign 0.5
                yalign 0.5
                xsize 958
                ysize 778
                padding (0, 0)
                background Solid("#ffd66a")
        frame:
            at (td_item_acquired_static if renpy.is_in_test() else td_item_acquired_pop)
            xalign 0.5
            yalign 0.5
            xsize 940
            ysize 760
            background Solid("#101b2bf8")
            padding (42, 34)

            vbox:
                xalign 0.5
                spacing 14
                text _("獲得道具"):
                    at (td_item_acquired_static if renpy.is_in_test() else td_reward_title_pulse)
                    xalign 0.5
                    size 52
                    color "#ffe08a"
                    outlines [(4, "#6b3d12", 0, 0)]
                text td_l10n(td_item_category(acquired_key)):
                    xalign 0.5
                    size 22
                    color "#72ddff"

                frame:
                    xalign 0.5
                    xsize 410
                    ysize 300
                    background Solid("#07111fed")
                    if acquired_image is not None:
                        fixed:
                            xfill True
                            yfill True
                            clipping True
                            if not renpy.is_in_test():
                                add acquired_image:
                                    at td_reward_item_aura
                                    xalign 0.5
                                    yalign 0.5
                                    xysize (372, 268)
                                    fit "contain"
                            add acquired_image:
                                at (td_item_acquired_static if renpy.is_in_test() else td_reward_item_shimmer)
                                xalign 0.5
                                yalign 0.5
                                xysize (380, 274)
                                fit "contain"
                            if not renpy.is_in_test():
                                add Solid("#fff6c866"):
                                    at td_reward_light_sweep
                                    xpos 0
                                    ypos -30
                                    xysize (38, 365)
                    else:
                        text td_item_symbol(acquired_key):
                            xalign 0.5
                            yalign 0.5
                            size 112
                            font "DejaVuSans.ttf"
                            color "#f2ce73"
                            outlines [(5, "#492e0d", 0, 0)]

                text td_l10n(td_item_name(acquired_key)):
                    xalign 0.5
                    text_align 0.5
                    size 36
                    color "#ffffff"
                if acquired_amount > 1:
                    text _("本次獲得 ×[acquired_amount]") size 21 color "#9dffb3" xalign 0.5
                if acquired_key in ("blacksmith_heart", "sword", "armor", "boots"):
                    text _("目前持有 ×[acquired_quantity]") size 21 color "#e9c87d" xalign 0.5
                text td_l10n(td_item_effect(acquired_key)):
                    xalign 0.5
                    text_align 0.5
                    xmaximum 820
                    size (19 if acquired_blueprint_chapter is not None else 22)
                    line_spacing 4
                    color "#dbe7ff"
                if acquired_equippable and not td_can_equip_item(acquired_key):
                    text _("目前尚無可使用這件裝備的角色；道具會保留在道具箱中。"):
                        xalign 0.5
                        size 18
                        color "#ffcf83"

                hbox:
                    xalign 0.5
                    spacing 18
                    textbutton _("確認"):
                        id "td_reward_confirm"
                        xsize 230
                        ysize 58
                        text_size 24
                        text_xalign 0.5
                        text_yalign 0.5
                        action Function(td_dismiss_item_acquired)


screen td_item_box():
    tag menu
    zorder 100
    style_prefix "td"
    add "td_menu_campaign" xysize (1920, 1080)
    add Solid("#07111fc9")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1450
        ysize 900
        background Solid("#101a2af2")
        padding (38, 30)
        vbox:
            spacing 14
            text _("道具箱") size 48 color "#ffffff"
            hbox:
                spacing 14
                textbutton td_ui(_("道具"), "Items"):
                    xsize 210
                    ysize 48
                    text_size 25
                    text_xalign 0.5
                    text_yalign 0.5
                    background Solid("#31557f" if td_item_box_tab == "items" else "#182b43")
                    action Function(td_select_inventory_tab, "items")
                textbutton _("裝備"):
                    xsize 210
                    ysize 48
                    text_size 25
                    text_xalign 0.5
                    text_yalign 0.5
                    background Solid("#31557f" if td_item_box_tab == "equipment" else "#182b43")
                    action Function(td_select_inventory_tab, "equipment")
                null width 50
                textbutton _("依類別排序"):
                    text_size 20
                    selected td_item_box_sort == "category"
                    action Function(td_sort_inventory, "category")
                textbutton _("依名稱排序"):
                    text_size 20
                    selected td_item_box_sort == "name"
                    action Function(td_sort_inventory, "name")
            hbox:
                spacing 24
                frame:
                    xsize 820
                    ysize 640
                    background Solid("#15243ae8")
                    padding (22, 20)
                    $ item_keys = td_inventory_keys()
                    $ item_rows = max(3, (len(item_keys) + 3) // 4)
                    viewport:
                        xsize 776
                        ysize 590
                        scrollbars "vertical"
                        mousewheel True
                        draggable True
                        has grid 4 item_rows
                        spacing 14
                        for item_key in item_keys:
                            $ item_owned = td_item_owned(item_key)
                            $ item_image = td_item_image(item_key)
                            $ item_new = td_item_is_new(item_key)
                            button:
                                xsize 176
                                ysize 205
                                background Solid("#285f72f2" if item_new else ("#20344fe8" if item_owned else "#111a28e8"))
                                hover_background Solid("#31557ee8")
                                action Function(td_show_item_detail, item_key)
                                vbox:
                                    xalign 0.5
                                    spacing 8
                                    fixed:
                                        xsize 150
                                        ysize 112
                                        frame:
                                            xysize (150, 112)
                                            background Solid("#0b1b28f2" if item_new else "#09111de8")
                                            if item_image is not None:
                                                add item_image:
                                                    xalign 0.5
                                                    yalign 0.5
                                                    xysize (138, 104)
                                                    fit "contain"
                                            else:
                                                text td_item_symbol(item_key):
                                                    xalign 0.5
                                                    yalign 0.5
                                                    size 58
                                                    font "DejaVuSans.ttf"
                                                    color ("#e9c87d" if item_owned else "#687789")
                                        if item_new:
                                            text "●":
                                                xpos 124
                                                ypos -10
                                                size 32
                                                color "#62f3d1"
                                                outlines [(4, "#126e79aa", 0, 0)]
                                                at (td_new_item_static if renpy.is_in_test() else td_new_item_pulse)
                                    text (td_l10n(td_item_name(item_key)) if item_owned else "？？？") size 16 color ("#ffffff" if item_owned else "#778394") xalign 0.5 text_align 0.5
                                    if td_item_is_equippable(item_key):
                                        $ item_checked = td_item_is_equipped(item_key)
                                        text (("{font=DejaVuSans.ttf}✓{/font}") if item_checked else "—") size 20 color ("#77f59b" if item_checked else "#657286") xalign 0.5
                                    else:
                                        text (td_ui(_("持有 ×%d"), "Owned ×%d") % td_item_quantity(item_key)) size 16 color "#9eb3cc" xalign 0.5
                        for empty_index in range(item_rows * 4 - len(item_keys)):
                            null width 176 height 205
                frame:
                    xsize 530
                    ysize 640
                    background Solid("#1b2a40ef")
                    padding (28, 24)
                    $ detail_key = td_item_detail_key if td_item_detail_key in item_keys else (item_keys[0] if item_keys else None)
                    $ detail_owned = td_item_owned(detail_key)
                    $ detail_image = td_item_image(detail_key)
                    $ detail_blueprint_chapter = td_level4_blueprint_chapter(detail_key)
                    $ detail_is_blueprint = detail_blueprint_chapter is not None and detail_owned
                    vbox:
                        spacing 15
                        text (_("這個分類目前沒有道具。") if detail_key is None else (td_l10n(td_item_name(detail_key)) if detail_owned else "？？？")) size 34 color ("#ffffff" if detail_owned else "#778394")
                        if detail_owned:
                            text td_l10n(td_item_category(detail_key)) size 18 color "#72ddff"
                        frame:
                            xsize 350
                            ysize (205 if detail_is_blueprint else 295)
                            xalign 0.5
                            background Solid("#09111de8")
                            if detail_image is not None and detail_owned:
                                add detail_image:
                                    xalign 0.5
                                    yalign 0.5
                                    xsize 330
                                    ysize (185 if detail_is_blueprint else 275)
                                    fit "contain"
                            else:
                                text (_("已取得") if detail_owned else "？？？") size 42 color ("#9dffb3" if detail_owned else "#667487") xalign 0.5 yalign 0.5
                        $ detail_effect = td_item_effect(detail_key) if detail_owned else _("尚未取得")
                        # The full explanation is shown before Use. Keep the
                        # selection view compact so all four buttons fit in
                        # the panel in both languages rather than overflowing.
                        if detail_is_blueprint and td_blueprint_use_chapter == detail_blueprint_chapter:
                            $ detail_effect = td_blueprint_research_hint(detail_blueprint_chapter)
                        if detail_effect:
                            text td_l10n(detail_effect):
                                size (19 if detail_is_blueprint else 22)
                                color ("#dbe7ff" if detail_owned else "#8490a0")
                                xmaximum 470
                                line_spacing 3
                        if detail_key == "blacksmith_heart" and detail_owned:
                            text td_ui(_("目前城門生命：[5 + td_gate_reinforcement]"), "Current Gate HP: [5 + td_gate_reinforcement]"):
                                size 21
                                color "#e9c87d"
                                xalign 0.5
                        if detail_blueprint_chapter is not None and detail_owned:
                            $ blueprint_spec = TD_LEVEL4_BLUEPRINTS[detail_blueprint_chapter]
                            if td_blueprint_use_chapter != detail_blueprint_chapter:
                                textbutton _("使用"):
                                    id "td_blueprint_use"
                                    xsize 250
                                    ysize 56
                                    xalign 0.5
                                    text_size 25
                                    text_xalign 0.5
                                    text_yalign 0.5
                                    background Solid("#234b73e8")
                                    hover_background Solid("#32689cf6")
                                    action Function(td_begin_level4_blueprint_use_action, detail_blueprint_chapter)
                            else:
                                text td_ui("固定用途，確認研發後消耗圖紙", "Fixed research; confirmation consumes paper") size 19 color blueprint_spec["color"] xalign 0.5
                                vbox:
                                    xalign 0.5
                                    spacing 8
                                    for tower_kind in (blueprint_spec["kind"],):
                                        $ workshop_level = td_meta_level(tower_kind)
                                        textbutton ("%s　Lv.%d" % (td_tower_label(tower_kind), workshop_level)):
                                            id ("td_blueprint_assign_" + tower_kind)
                                            xsize 420
                                            ysize 56
                                            text_size 19
                                            text_color "#f4f7ff"
                                            text_hover_color "#ffffff"
                                            text_insensitive_color "#75859a"
                                            background Solid("#203a59e8")
                                            hover_background Solid("#315f8cf2")
                                            insensitive_background Solid("#101b2a9c")
                                            sensitive td_level4_blueprint_can_assign(detail_blueprint_chapter, tower_kind)
                                            action Function(td_use_level4_blueprint_action, detail_blueprint_chapter, tower_kind)
                        if detail_key in ("sword", "armor", "boots") and detail_owned:
                            text _("等級 [td_endless_gear[detail_key]]") size 21 color "#e9c87d"
                        if td_item_is_equippable(detail_key) and detail_owned:
                            if detail_key in ("sword", "armor", "boots") and not td_recruited_bosses.get("crown_prince", False):
                                text _("目前未能裝備") size 20 color "#ffcf83"
                            else:
                                textbutton (_("卸下") if td_item_is_equipped(detail_key) else td_ui(_("裝備"), "Equip")):
                                    xsize 250
                                    xalign 0.5
                                    text_size 25
                                    action Function(td_toggle_item_equipped, detail_key)
            textbutton _("返回主選單"):
                xalign 0.5
                action [Function(td_play_back), Hide("td_item_box"), Show("td_title_menu")]

    if td_equipment_tutorial_stage == 2 and td_equipment_tutorial_item is not None:
        $ tutorial_item_order = td_inventory_keys("equipment")
        $ tutorial_item_index = tutorial_item_order.index(td_equipment_tutorial_item)
        $ tutorial_item_col = tutorial_item_index % 4
        $ tutorial_item_row = tutorial_item_index // 4
        use td_spotlight_overlay(287 + tutorial_item_col * 190, 266 + tutorial_item_row * 219, 190, 215, _("點擊新獲得的裝備"))
        use td_system_tutorial_panel(_("先點擊剛獲得的『%s』。右側會顯示它的效果與裝備按鍵。") % td_item_name(td_equipment_tutorial_item))
    elif td_equipment_tutorial_stage == 3 and td_equipment_tutorial_item is not None:
        use td_spotlight_overlay(1170, 650, 430, 245, _("點擊『裝備』"))
        use td_system_tutorial_panel(_("看清效果後，點一下『裝備』。打勾才代表效果已生效；以後也能在這裡卸下或更換。"))

screen td_upgrade_menu():
    tag menu
    zorder 100
    style_prefix "td"
    on "show" action Function(td_maybe_show_orc_engineering_tutorial)
    on "replace" action Function(td_maybe_show_orc_engineering_tutorial)
    add "td_menu_campaign" xysize (1920, 1080)
    add Solid("#07111f99")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1190
        ysize 1000
        background Solid("#101a2af2")
        padding (38, 28)
        vbox:
            spacing 12
            text _("升級工坊") size 48 color "#ffffff"
            text _("王城金幣 [td_meta_gold]　累計星星 [td_total_stars()]　鐵匠之心 [td_blacksmith_hearts]") size 25 color "#ffe7a3"
            text td_ui("工坊每級使攻擊與兵營生命乘上 1.1，射程依戰場內的等級而定。通關第 25 關後，工坊 Lv.8 搭配專用圖紙可研發四階。", "Each workshop level multiplies attack and barracks health by 1.1. Range follows the tower level in battle. After Stage 25, Workshop Lv.8 and the matching blueprint unlock Tier IV.") size 19 color "#cfe4ff" xmaximum 1100
            grid 2 2:
                spacing 14
                frame:
                    xsize 545
                    ysize 210
                    background Solid("#1c2a3eea")
                    padding (20, 16)
                    vbox:
                        spacing 7
                        text _("弓箭塔訓練  Lv.[td_meta_arrow]") size 28 color "#ffffff"
                        text "[td_meta_stat_text('arrow')]" size 18 color "#cfe4ff"
                        textbutton _("強化　[td_meta_cost('arrow')] 金幣") action Function(td_upgrade_meta, "arrow")
                frame:
                    xsize 545
                    ysize 210
                    background Solid("#1c2a3eea")
                    padding (20, 16)
                    vbox:
                        spacing 7
                        text _("兵營訓練  Lv.[td_meta_barracks]") size 28 color "#ffffff"
                        text "[td_meta_stat_text('barracks')]" size 18 color "#cfe4ff"
                        textbutton _("強化　[td_meta_cost('barracks')] 金幣") action Function(td_upgrade_meta, "barracks")
                frame:
                    xsize 545
                    ysize 210
                    background Solid("#1c2a3eea")
                    padding (20, 16)
                    vbox:
                        spacing 7
                        if td_blueprint_magic:
                            text _("魔法台研究  Lv.[td_meta_magic]") size 28 color "#ffffff"
                            text "[td_meta_stat_text('magic')]" size 18 color "#cfe4ff"
                            textbutton _("強化　[td_meta_cost('magic')] 金幣") action Function(td_upgrade_meta, "magic")
                        else:
                            text "？？？  Lv.？？？" size 28 color "#8490a0"
                            text "？？？" size 20 color "#8490a0"
                            textbutton "？？？" sensitive False
                frame:
                    xsize 545
                    ysize 210
                    background Solid("#1c2a3eea")
                    padding (20, 16)
                    vbox:
                        spacing 7
                        if td_blueprint_cannon:
                            text _("大砲技術  Lv.[td_meta_cannon]") size 28 color "#ffffff"
                            text "[td_meta_stat_text('cannon')]" size 18 color "#cfe4ff"
                            textbutton _("強化　[td_meta_cost('cannon')] 金幣") action Function(td_upgrade_meta, "cannon")
                        else:
                            text "？？？  Lv.？？？" size 28 color "#8490a0"
                            text "？？？" size 20 color "#8490a0"
                            textbutton "？？？" sensitive False
            hbox:
                spacing 24
                vbox:
                    spacing 5
                    text _("每關首次取得 3 星，獲得 1 顆鐵匠之心。") size 20 color "#9dffb3"
                    text _("消耗 3 顆可手動加固城門：生命 [5 + td_gate_reinforcement] → [6 + td_gate_reinforcement]。") size 20 color "#9dffb3" xmaximum 720
                textbutton _("加固城門　3 顆"):
                    id "td_workshop_reinforce_gate"
                    xsize 300
                    ysize 68
                    text_size 24
                    text_xalign 0.5
                    text_yalign 0.5
                    sensitive td_blacksmith_hearts >= 3
                    action Function(td_reinforce_gate)
            if td_engineering_ready():
                textbutton td_ui("兵營四階・武將出場順序", "Tier IV Barracks - Commander Order"):
                    xalign 0.5
                    xsize 1000
                    ysize 60
                    background Solid("#294a65")
                    action [Hide("td_upgrade_menu"), Show("td_barracks_garrison_menu", return_screen="td_upgrade_menu")]
            textbutton _("返回目錄"):
                xalign 0.5
                action [Function(td_play_back), Hide("td_upgrade_menu"), Show("td_title_menu")]

screen td_boss_menu():
    tag menu
    zorder 100
    style_prefix "td"
    add "td_menu_campaign" xysize (1920, 1080)
    add Solid("#07111fb0")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1510
        background Solid("#101a2af2")
        padding (36, 30)
        vbox:
            spacing 18
            text _("Boss 編隊") size 48 color "#ffffff"
            text _("王城金幣 [td_meta_gold]　每場只能攜帶一名；武將強化成本每級約為 1.9 倍。") size 23 color "#cfe4ff"
            text _("戰鬥中點選夥伴，再點地圖即可移動。") size 20 color "#9dffb3"
            if td_elf_princess_recruited:
                $ pen_status = _("已裝備") if td_reward_equipped("yanwang_pen") else _("未裝備")
                text _("支援道具・閻王筆：[pen_status]（請至道具箱切換）") size 20 color "#b8ffd0"
            hbox:
                spacing 10
                for boss_key in TD_BOSS_SLOTS:
                    $ recruited = boss_key is not None and td_recruited_bosses.get(boss_key, False)
                    if recruited:
                        $ boss = TD_BOSS_ROSTER[boss_key]
                    frame:
                        xsize 274
                        ysize 565
                        background Solid("#1c2a3ef0")
                        padding (17, 16)
                        vbox:
                            xalign 0.5
                            spacing 7
                            if recruited:
                                add boss["image"] xysize (180, 215) fit "contain" xalign 0.5
                                text td_l10n(boss["name"]) size 27 color "#ffffff" xalign 0.5 text_align 0.5
                                text _("強化 Lv.[td_boss_levels.get(boss_key, 1)]") size 21 color "#ffe0a1" xalign 0.5
                                text "[td_boss_stat_text(boss_key)]" size 16 color "#cfe4ff" xalign 0.5 text_align 0.5
                                text "[td_boss_ability_text(boss_key)]" size 15 color "#b9c6d8" xalign 0.5 text_align 0.5 xmaximum 235
                                text _("倒下後進入虛弱狀態，30 秒復活。") size 16 color "#cfe4ff" xalign 0.5 text_align 0.5 xmaximum 235
                                if td_selected_boss == boss_key:
                                    text _("目前出戰") size 21 color "#9dffb3" xalign 0.5
                                elif boss_key in td_barracks_boss_slots:
                                    text _("已派駐兵營") size 21 color "#ffe0a1" xalign 0.5
                                else:
                                    textbutton _("選擇出戰") xalign 0.5 action Function(td_select_boss, boss_key)
                                textbutton _("強化　[td_boss_upgrade_cost(boss_key)] 金幣") xalign 0.5 action Function(td_upgrade_boss, boss_key)
                            else:
                                frame:
                                    xsize 180
                                    ysize 215
                                    xalign 0.5
                                    background Solid("#101722")
                                    text "？？？" size 56 color "#5f6b7a" xalign 0.5 yalign 0.5
                                text "？？？" size 32 color "#7d8999" xalign 0.5
                                text "？？？" size 21 color "#8f9bad" xalign 0.5
            if td_boss_barracks_unlocked:
                textbutton _("武將駐兵營設定"):
                    xalign 0.5
                    action [Hide("td_boss_menu"), Show("td_barracks_garrison_menu")]
            else:
                text _("武將駐兵營：？？？") size 19 color "#7d8999" xalign 0.5
            textbutton _("返回主選單"):
                xalign 0.5
                action [Function(td_play_back), Hide("td_boss_menu"), Show("td_title_menu")]


screen td_barracks_garrison_menu(return_screen="td_boss_menu"):
    tag menu
    zorder 100
    style_prefix "td"
    default selected_slot = 0
    add "td_menu_campaign" xysize (1920, 1080)
    add Solid("#07111fb8")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1510
        ysize 930
        background Solid("#101a2af2")
        padding (36, 28)
        vbox:
            spacing 15
            text td_ui("兵營四階・武將出場順序", "Tier IV Barracks - Commander Order") size 42 color "#ffffff"
            text td_ui("依兵營建造順序派將；升到四階才替換第四名士兵，前三名普通士兵保留。", "Build order determines the commander. Tier IV replaces only guard 4; guards 1-3 remain.") size 23 color "#cfe4ff"
            text td_ui("名單不足或該武將不能出戰時，第四兵照常為普通士兵。開戰後名單鎖定，同名武將不可重複。", "Empty or unavailable slots use a regular fourth guard. No duplicates. The order is locked at battle start.") size 21 color "#e9c87d"
            hbox:
                spacing 36
                vbox:
                    spacing 12
                    for slot_index in range(TD_GARRISON_SLOT_COUNT):
                        $ assigned_key = td_engineering_garrison_order()[slot_index]
                        hbox:
                            spacing 10
                            button:
                                xysize (470, 96)
                                background Solid("#73542e" if selected_slot == slot_index else "#1c3049")
                                action SetScreenVariable("selected_slot", slot_index)
                                vbox:
                                    text (td_ui("第%d座兵營", "Barracks %d") % (slot_index + 1)) size 24 color "#ffe0a1"
                                    text (td_l10n(TD_BOSS_ROSTER[assigned_key]["name"]) if assigned_key else td_ui("普通第四兵", "Regular fourth guard")) size 25 color "#eef5ff"
                            textbutton "↑":
                                xysize (78, 96)
                                sensitive slot_index > 0
                                action [Function(td_move_garrison_boss, slot_index, -1), SetScreenVariable("selected_slot", max(0, slot_index - 1))]
                            textbutton "↓":
                                xysize (78, 96)
                                sensitive slot_index < TD_GARRISON_SLOT_COUNT - 1
                                action [Function(td_move_garrison_boss, slot_index, 1), SetScreenVariable("selected_slot", min(TD_GARRISON_SLOT_COUNT - 1, slot_index + 1))]
                frame:
                    xysize (680, 545)
                    background Solid("#1c2a3ef0")
                    padding (24, 18)
                    vbox:
                        spacing 8
                        text (td_ui("第%d座兵營・選擇武將", "Barracks %d - Select Commander") % (selected_slot + 1)) size 29 color "#ffe0a1"
                        $ selected_key = td_engineering_garrison_order()[selected_slot]
                        if selected_key:
                            add TD_BOSS_ROSTER[selected_key]["image"] xysize (200, 170) fit "contain" xalign 0.5
                        else:
                            text td_ui("未派駐：保留普通第四兵", "Unassigned: regular fourth guard") size 24 color "#aebdd2"
                        for candidate_key in TD_BOSS_SLOTS:
                            if td_recruited_bosses.get(candidate_key, False):
                                textbutton td_l10n(TD_BOSS_ROSTER[candidate_key]["name"]):
                                    xsize 620
                                    ysize 44
                                    text_size 24
                                    selected candidate_key == selected_key
                                    action Function(td_assign_barracks_boss, selected_slot, candidate_key)
                        textbutton td_ui("清空此欄", "Clear Slot"):
                            xsize 620
                            ysize 52
                            action Function(td_assign_barracks_boss, selected_slot, None)
            textbutton td_ui("返回整備", "Back to Preparation"):
                xalign 0.5
                action [Function(td_play_back), Hide("td_barracks_garrison_menu"), Show(return_screen)]

# A save made inside the retired pre-battle selection can still return to combat.
screen td_ch23_site_selection():
    timer 0.01 action Return()

screen tower_defence_game():
    modal True
    style_prefix "td"
    $ relief_escort = getattr(td_game, "relief_escort", None)
    $ council_escort = getattr(td_game, "council_escort", None)
    $ rescue_skiff = getattr(td_game, "rescue_skiff", None)
    $ harbor_inspection = getattr(td_game, "harbor_inspection", None)
    $ market_lights = getattr(td_game, "market_lights", None)
    $ freight_barriers = getattr(td_game, "freight_barriers", None)
    $ sluice = td_game.level.get("sluice_release")
    $ storehouse_rail = getattr(td_game, "storehouse_rail", None)
    $ warehouse_captain = getattr(td_game, "warehouse_captain", None)
    add td_game.map_image:
        xysize (1920, 1080)
    timer TD_TICK repeat True action Function(td_update_game, TD_TICK)
    if td_game.level.get("stone_foundations"):
        add TDStoneFoundations(td_game.level["sites"])
    if td_game.level.get("flood_span"):
        use td_floodgate_terrain(td_game)
    if sluice and td_game.sluice_remaining > 0.0:
        add TDFloodedDeck(sluice["start_x"], sluice["end_x"], sluice["y"], sluice["depth"])
    if market_lights is not None:
        use td_night_market_terrain(market_lights)
    if freight_barriers is not None:
        add TDFreightBarrierTerrain(td_game.path_data, freight_barriers)
    if storehouse_rail is not None:
        use td_storehouse_rail_terrain(storehouse_rail)

    $ selected_site = td_game.selected()
    if (selected_site is not None and not td_game.inferno_targeting and
            not td_game.hero_selected and not td_game.barracks_rally_targeting):
        button:
            xpos 0
            ypos 0
            xysize (1920, 1080)
            background None
            action Function(td_clear_selection)
    if td_game.inferno_targeting:
        add TDInfernoTargetArea(td_game)
        text _("點擊戰場，指定『烈焰』隕石落點"):
            xalign 0.5
            ypos 118
            size 30
            color "#ffd08a"
            outlines [ (4, "#5d1710", 0, 0) ]
    elif td_game.barracks_rally_targeting:
        button:
            xpos 0
            ypos 0
            xysize (1920, 1080)
            background Solid("#56ff9a12")
            action Function(td_command_barracks_rally)
        text _("指派士兵營守備點：點擊兵營射程內的位置。太遠會自動拉回射程邊界。"):
            xalign 0.5
            ypos 118
            size 28
            color "#baffc8"
            outlines [ (4, "#123d24", 0, 0) ]
    elif td_game.hero is not None and td_game.hero_selected:
        button:
            xpos 0
            ypos 0
            xysize (1920, 1080)
            background Solid("#78bfff12")
            action Function(td_command_hero)

    if selected_site is not None and selected_site.tower is not None:
        $ radius_zoom = selected_site.tower.attack_range() / TD_RANGE_ART_RADIUS
        if selected_site.tower.kind == "barracks":
            $ leash_zoom = selected_site.tower.barracks_leash() / TD_RANGE_ART_RADIUS
            add "td_range_circle" at td_unit_place(selected_site.x, selected_site.y, leash_zoom, 0.45)
        add "td_range_circle" at td_unit_place(selected_site.x, selected_site.y, radius_zoom)
        if selected_site.tower.kind == "barracks" and getattr(selected_site.tower, "rally_x", None) is not None:
            add "td_range_circle" at td_unit_place(selected_site.tower.rally_x, selected_site.tower.rally_y, 0.13)
            text _("守"):
                xcenter selected_site.tower.rally_x
                ycenter selected_site.tower.rally_y - 55
                size 25
                color "#baffc8"
                outlines [ (4, "#123d24", 0, 0) ]

    $ tutorial_target_index = td_game.tutorial_target_site()
    if td_game.chapter in (27, 28, 29, 30) and not td_game.level.get("stone_foundations"):
        for ruined_x, ruined_y in TD_RETIRED_BUILD_SITES.get(td_game.chapter, []):
            add "td_build_site_marker_locked" xcenter ruined_x ycenter ruined_y xysize (84, 84) alpha 0.75
            text td_ui("毀損", "Ruined") xcenter ruined_x ycenter (ruined_y + 49) size 19 color "#b5a9a4" outlines [(2, "#000000", 0, 0)]
    for site in td_game.sites:
        $ td_site_click_action = Function(td_select_site, site.key)
        if td_game.inferno_targeting:
            $ td_site_click_action = None
        elif td_game.barracks_rally_targeting:
            $ td_site_click_action = Function(td_command_barracks_rally)
        elif td_game.hero_selected:
            $ td_site_click_action = Function(td_command_hero)
        if tutorial_target_index == site.index:
            add "td_range_circle" at td_unit_place(site.x, site.y, 0.19)
            text _("教學目標"):
                xcenter site.x
                ycenter site.y - 78
                size 23
                color "#bdeeff"
                outlines [ (4, "#174c6b", 0, 0) ]
        if site.tower is None:
            button:
                xcenter site.x
                ycenter site.y
                xysize (96, 96)
                background None
                action td_site_click_action
                add "td_build_site_marker" xysize (92, 92) xalign 0.5 yalign 0.5
        else:
            imagebutton:
                idle site.tower.image()
                hover site.tower.image()
                at td_tower_place(site.x, site.y, site.tower.zoom(), site.tower.foundation_anchor())
                focus_mask True
                action td_site_click_action

        if td_game.selected_site == site.key:
            text _("選"):
                xcenter site.x
                ycenter site.y - 66
                size 21
                color "#ffe680"
                outlines [ (2, "#111722", 0, 0) ]
    add DynamicDisplayable(td_battle_layer)

    if selected_site is not None and not td_game.barracks_rally_targeting:
        $ context_x = min(max(selected_site.x, 390), 1530)
        $ context_y = min(890, selected_site.y - 180) if selected_site.y >= 520 else max(285, selected_site.y + 180)
        $ context_x, context_y = td_game.level.get("tower_menu_position", (context_x, context_y))
        frame:
            xcenter context_x
            ycenter context_y
            background Solid("#111a29e8")
            padding (12, 10)
            if selected_site.tower is None:
                hbox:
                    spacing 7
                    $ context_kinds = td_game.allowed
                    if td_game.tutorial_mode and td_game.tutorial_step == 1:
                        $ context_kinds = ["arrow"]
                    elif td_game.tutorial_mode and td_game.tutorial_step == 4:
                        $ context_kinds = ["barracks"]
                    for kind in context_kinds:
                        $ build_name = td_l10n(td_tower_label(kind))
                        $ build_text = td_ui("%s %d 金錢", "%s - %d Gold") % (build_name, td_game.build_cost(kind))
                        textbutton build_text:
                            text_size 20
                            action Function(td_build_tower, kind)
            else:
                $ tower = selected_site.tower
                if tower.level == 2 and tower.kind in TD_SPECIALIZATIONS and td_game.tower_level_cap(tower.kind) >= 3:
                    vbox:
                        spacing 5
                        $ tower_name_text = td_l10n(tower.name)
                        text (td_ui("%s Lv.2　選擇三階型態（%d 金錢）", "%s Lv.2 - Choose Tier III (%d Gold)") % (tower_name_text, tower.upgrade_cost())) size 20 color "#ffffff" xalign 0.5
                        text (td_ui("目前：%s", "Current: %s") % tower.stat_text()) size 17 color "#cfe4ff" xalign 0.5
                        for specialization, branch_name, branch_desc in TD_SPECIALIZATIONS[tower.kind]:
                            $ branch_stats = td_specialization_stat_text(tower, specialization)
                            hbox:
                                xalign 0.5
                                spacing 8
                                textbutton td_l10n(branch_name):
                                    text_size 20
                                    action Function(td_choose_specialization, specialization)
                                text (td_ui("%s　%s", "%s - %s") % (td_l10n(branch_desc), branch_stats)) size 16 color "#dbe7ff" yalign 0.5
                        textbutton _("拆除"):
                            xalign 0.5
                            text_size 18
                            action Function(td_sell_selected)
                else:
                    vbox:
                        spacing 5
                        $ branch = getattr(tower, "specialization", None)
                        $ tower_title = "%s Lv.%d" % (td_l10n(tower.name), tower.level)
                        if branch:
                            $ tower_title += td_ui("・", " - ") + td_l10n(td_specialization_info(tower.kind, branch)[1])
                        text tower_title size 20 color "#ffffff" xalign 0.5
                        text (td_ui("目前：%s", "Current: %s") % tower.stat_text()) size 17 color "#cfe4ff" xalign 0.5
                        if tower.level < td_game.tower_level_cap(tower.kind):
                            $ upgrade_preview = td_tower_upgrade_preview(tower)
                            text (td_ui("升級後：%s", "After Upgrade: %s") % upgrade_preview) size 17 color "#9dffb3" xalign 0.5
                        else:
                            text _("滿等") size 17 color "#dbe7ff" xalign 0.5
                        if tower.kind == "barracks":
                            text td_ui("內圈可集結，外圈為守軍移動上限", "Inner ring: rally. Outer ring: guard movement limit.") size 17 color "#b9e7cb" xalign 0.5
                            hbox:
                                xalign 0.5
                                spacing 8
                                textbutton _("指派守備點"):
                                    text_size 18
                                    action Function(td_select_barracks_rally)
                                if getattr(tower, "rally_x", None) is not None:
                                    textbutton _("恢復自動"):
                                        text_size 18
                                        action Function(td_clear_barracks_rally)
                        hbox:
                            xalign 0.5
                            spacing 8
                            if tower.level < td_game.tower_level_cap(tower.kind):
                                textbutton _("升級 [tower.upgrade_cost()] 金錢"):
                                    text_size 20
                                    action Function(td_upgrade_selected)
                            textbutton _("拆除"):
                                text_size 18
                                action Function(td_sell_selected)

    # Keep combat information in compact corner panels so the map and units
    # are no longer hidden beneath a full-width 130px header.
    frame:
        xpos td_game.level.get("battle_hud_left_x", 16)
        ypos 14
        background Solid("#081221df")
        padding (15, 9)
        $ boss_name = td_l10n(td_game.hero.name) if td_game.hero is not None else td_ui("無", "None")
        $ wave_total_text = td_ui("無限", "Endless") if td_game.endless_mode else str(td_game.max_waves)
        $ battle_reward_status = None if td_game.endless_mode else td_special_reward_status(td_game.chapter)
        vbox:
            spacing 2
            if td_game.endless_mode:
                text td_ui("金錢 [td_game.gold]　城牆 [td_game.gate_hp]/[td_game.max_gate_hp]　波次 [td_game.wave]/[wave_total_text]　Boss [boss_name]　魔法增幅 [td_game.hero_magic_multiplier():.2f] 倍", "Gold [td_game.gold]   Gate [td_game.gate_hp]/[td_game.max_gate_hp]   Wave [td_game.wave]/[wave_total_text]   Boss [boss_name]   Magic x[td_game.hero_magic_multiplier():.2f]"):
                    size 18
                    color "#ffffff"
                    outlines [ (1, "#000000aa", 0, 0) ]
            elif harbor_inspection is not None:
                text td_ui("金錢 [td_game.gold]　波次 [td_game.wave]/[wave_total_text]　守備據點 3",
                    "Gold [td_game.gold]   Wave [td_game.wave]/[wave_total_text]   3 defenses"):
                    size 18
                    color "#ffffff"
            elif hasattr(td_game, "south_gate_hp"):
                $ first_gate = td_game.dual_gate_name(0)
                $ second_gate = td_game.dual_gate_name(1)
                text td_ui("金錢 [td_game.gold]　[first_gate] [td_game.gate_hp]/[td_game.max_gate_hp]　[second_gate] [td_game.south_gate_hp]/[td_game.max_south_gate_hp]　波次 [td_game.wave]/[wave_total_text]", "Gold [td_game.gold]   [first_gate] [td_game.gate_hp]/[td_game.max_gate_hp]   [second_gate] [td_game.south_gate_hp]/[td_game.max_south_gate_hp]   Wave [td_game.wave]/[wave_total_text]"):
                    size 18
                    color "#ffffff"
                    outlines [ (1, "#000000aa", 0, 0) ]
            else:
                text td_ui("金錢 [td_game.gold]　三星需 [td_game.level['star_gold']] 金錢　血量 [td_game.gate_hp]/[td_game.max_gate_hp]　波次 [td_game.wave]/[wave_total_text]　Boss [boss_name]　魔法增幅 [td_game.hero_magic_multiplier():.2f] 倍", "Gold [td_game.gold]   3-Star Goal [td_game.level['star_gold']]   Gate [td_game.gate_hp]/[td_game.max_gate_hp]   Wave [td_game.wave]/[wave_total_text]   Boss [boss_name]   Magic x[td_game.hero_magic_multiplier():.2f]"):
                    size 18
                    color "#ffffff"
                    outlines [ (1, "#000000aa", 0, 0) ]
            if td_game.can_request_river_supplies():
                textbutton td_ui("調撥外河補給", "Request river supplies"):
                    style "td_button"
                    text_size 21
                    action Function(td_game.request_river_supplies)
            if battle_reward_status is not None:
                text td_l10n(battle_reward_status) size 15 color ("#9dffb3" if td_special_reward_unlocked(td_game.chapter) else "#ffcf83")
            if td_game.endless_mode:
                text _("最高紀錄：第 [td_endless_high_wave] 波　敵軍每波指數強化") size 15 color "#ffcf83"

    frame:
        xalign 0.992
        ypos 10
        background Solid("#081221df")
        padding (10, 7)
        hbox:
            spacing 8
            yalign 0.5
            textbutton td_l10n(td_game.wave_button_label()):
                text_size 18
                sensitive td_game.can_start_wave()
                action Function(td_start_wave)
            frame:
                background Solid("#101b2ee8")
                padding (6, 4)
                hbox:
                    spacing 3
                    text _("速度") size 16 color "#aebdd2" yalign 0.5
                    for speed_value, speed_label in ((0.0, "0×"), (1.0, "1×"), (2.0, "2×"), (4.0, "4×")):
                        textbutton speed_label:
                            text_size 17
                            text_color "#dbe7ff"
                            text_hover_color "#ffffff"
                            text_selected_color "#201509"
                            background Solid("#172943")
                            hover_background Solid("#31557e")
                            selected_background Solid("#e2b85f")
                            selected td_game.game_speed == speed_value
                            xminimum 40
                            action Function(td_set_game_speed, speed_value)
            textbutton _("回目錄"):
                text_size 18
                action [Function(td_play_back), Return()]

    use td_battle_equipment_panel
    if td_game.level.get("witness_crossing") is not None:
        use td_north_post_objective(td_game)
    if "boat_plates_required" in td_game.level:
        use td_boatyard_objective(td_game)
    if td_game.level.get("flood_span"):
        use td_floodgate_status(td_game)
    if relief_escort is not None:
        use td_relief_escort_status(td_game, relief_escort)
    if council_escort is not None:
        use td_council_escort_status(td_game, council_escort)
    if rescue_skiff is not None:
        use td_skiff_controls(td_game, rescue_skiff)
    if harbor_inspection is not None:
        use td_harbor_inspection(td_game, harbor_inspection)
    if market_lights is not None:
        use td_night_market_controls(td_game, market_lights)
    if "route_waves" in td_game.level:
        use td_routed_wave_forecast(td_game)
    if "route_entry_markers" in td_game.level:
        use td_route_arrival_markers(td_game)
    if hasattr(td_game, "south_gate_hp") or td_game.level.get("gate_names"):
        use td_dual_gate_markers(td_game)
    if "thief_shortcut_route" in td_game.level:
        use td_foundry_shortcut_marker
    if freight_barriers is not None:
        use td_east_store_controls(td_game, freight_barriers)
    if sluice:
        use td_upper_sluice_controls(td_game)
    if storehouse_rail is not None:
        use td_storehouse_rail_controls(td_game, storehouse_rail)
    if warehouse_captain is not None:
        use td_warehouse_captain_controls(td_game, warehouse_captain)

    if td_chapter_has_blueprint_thief(td_game.chapter) and not td_game.tutorial_mode:
        $ thief_status_text, thief_status_color = td_game.thief_chest_status()
        frame:
            xalign 0.5
            yalign 0.985
            background Solid("#0a1220e8")
            padding (16, 8)
            hbox:
                spacing 12
                $ thief_icon = (TD_LEVEL4_BLUEPRINTS[td_game.chapter]["image"] if td_game.chapter in TD_LEVEL4_BLUEPRINTS else "td_thief_drop")
                add thief_icon xysize (54, 54) fit "contain" yalign 0.5
                vbox:
                    spacing 2
                    text ("{b}%s{/b}" % td_l10n(thief_status_text)) size 22 color thief_status_color
                    if td_level4_blueprints_claimed.get(td_game.chapter, False):
                        text _("已收入道具箱") size 14 color "#aebdd2"
                    elif "thief_shortcut_route" in td_game.level and not td_game.thief_spawned:
                        text td_ui("最後一波走運料短路，兵營無法攔截", "Final wave: material road. Guards cannot block the courier.") size 16 color "#ffd89a"
                    elif td_game.thief_spawned:
                        text _("盜賊已經現身") size 14 color "#aebdd2"
                    else:
                        text _("圖紙竊賊會在本關出現，兵營無法攔截") size 14 color "#aebdd2"

    $ active_spotlight = td_game.interactive_tutorial_spotlight()
    if active_spotlight is not None and not td_game.guide_lines and td_game.tutorial_dialogue is None:
        use td_spotlight_overlay(*active_spotlight)
        if td_game.early_wave_practice_required:
            use td_system_tutorial_panel(_("殿下，箭頭指著右上角『下一波』。現在點下去會立即出兵，並獲得畫面上顯示的額外金錢。"))
        elif td_game.inferno_tutorial_stage == 1:
            use td_system_tutorial_panel(_("戰場已暫停。先點擊右側裝備欄裡發光的『烈焰』。"))
        elif td_game.inferno_tutorial_stage == 2:
            use td_system_tutorial_panel(_("很好。現在點擊箭頭所指的敵人；隕石會落在他的位置，戰場將在施放後恢復。"))
        elif td_game.tutorial_mode:
            use td_system_tutorial_panel(_("請只操作箭頭指著、正在發光的位置。其他區域會維持鎖定，直到完成這一步。"))

    if td_game.tutorial_mode and td_game.tutorial_dialogue is not None:
        $ overlay_target_index = None
        if td_game.tutorial_step == 1 and td_game.tutorial_intro_stage == 2:
            $ overlay_target_index = 0
        elif td_game.tutorial_step == 4:
            $ overlay_target_index = 1
        elif td_game.tutorial_step == 5:
            $ overlay_target_index = 0

        if td_game.tutorial_step == 1 and td_game.tutorial_intro_stage == 1:
            frame:
                xcenter 960
                ypos 18
                xsize 1120
                background Solid("#d4aa50")
                padding (4, 4)
                frame:
                    xfill True
                    background Solid("#091525f2")
                    padding (26, 14)
                    text _("金錢 [td_game.gold]　　城牆生命 [td_game.gate_hp]/[td_game.max_gate_hp]　　敵軍路線：紅土小徑") size 27 color "#ffffff" xalign 0.5

        if overlay_target_index is not None:
            $ overlay_site = td_game.sites[overlay_target_index]
            use td_spotlight_overlay(int(overlay_site.x - 82), int(overlay_site.y - 82), 164, 164, _("跟著箭頭操作"))
            add "td_range_circle" at td_unit_place(overlay_site.x, overlay_site.y, 0.23)
            text _("看這裡"):
                xcenter overlay_site.x
                ycenter overlay_site.y - 96
                size 29
                color "#d8f7ff"
                outlines [ (5, "#174c6b", 0, 0) ]
        elif td_game.tutorial_step == 1 and td_game.tutorial_intro_stage == 1:
            use td_spotlight_overlay(396, 14, 1128, 78, _("先看金錢、城牆生命與敵軍路線"))
        else:
            add Solid("#02050d9e")

        button:
            xpos 0
            ypos 0
            xysize (1920, 1080)
            background None
            action Function(td_tutorial_dialogue_click)
        key "dismiss" action Function(td_tutorial_dialogue_click)
        key "K_RETURN" action Function(td_tutorial_dialogue_click)
        key "K_SPACE" action Function(td_tutorial_dialogue_click)

        add "td_story_hero_determined":
            xcenter 340
            yalign 1.0
            xysize (560, 875)
            fit "contain"
            alpha 0.30
        add td_game.tutorial_image:
            xcenter 1550
            yalign 1.0
            xysize (620, 900)
            fit "contain"

        $ tutorial_reaction_image = td_reaction_displayable(td_game.tutorial_reaction)
        if tutorial_reaction_image is not None:
            add tutorial_reaction_image:
                at (td_reaction_static if renpy.is_in_test() else td_reaction_pop_right)
                xcenter 1260
                ycenter 260

        frame:
            xalign 0.5
            ypos 800
            xsize 1740
            ysize 235
            background Solid("#c99b4a")
            padding (4, 4)
            frame:
                xfill True
                yfill True
                background Solid("#08142cf6")
                padding (42, 38)
                text td_l10n(td_game.tutorial_dialogue) size 28 color "#f7f4ea" line_spacing 7 slow_cps 0

        frame:
            xcenter 1510
            ypos 758
            xsize 360
            background Solid("#b98536")
            padding (4, 4)
            frame:
                xfill True
                background Solid("#4a1f18f5")
                padding (26, 8)
                text td_l10n(td_game.tutorial_speaker) size 27 color "#fff0bd" xalign 0.5

        text _("點擊下一句  ◆") xalign 0.95 ypos 1000 size 18 color "#d8c690"

    if td_game.guide_lines and td_game.tutorial_dialogue is None and not td_game.boss_story_pending:
        $ guide_line = td_game.current_guide_line()
        $ guide_title = (_("敵軍登場") if td_game.guide_key and (td_game.guide_key.startswith("thief_warning_") or td_game.guide_key.startswith("boss_warning_") or td_game.guide_key.startswith("elf_")) else (_("特殊敵人警告") if td_game.guide_key == "flying_warning" else _("專屬教官指引")))
        button:
            xfill True
            yfill True
            background Solid("#02050dd9")
            action Function(td_guide_dialogue_click)
        key "dismiss" action Function(td_guide_dialogue_click)
        key "K_RETURN" action Function(td_guide_dialogue_click)
        key "K_SPACE" action Function(td_guide_dialogue_click)
        frame:
            xalign 0.5
            yalign 0.5
            xsize 1420
            ysize 700
            background Solid("#0a1424fa")
            padding (44, 34)
            hbox:
                spacing 44
                add guide_line["image"] xysize (480, 625) fit "contain" yalign 1.0
                vbox:
                    xsize 800
                    yalign 0.5
                    spacing 17
                    text guide_title size 24 color "#d6b867"
                    text "[td_game.guide_index + 1] / [len(td_game.guide_lines)]" size 18 color "#8798b2"
                    text td_l10n(guide_line["speaker"]) size 42 color "#ffffff"
                    text (td_ui("「%s」", '"%s"') % td_l10n(guide_line["text"])) size 28 color "#dbe7ff" line_spacing 8 slow_cps 0
                    textbutton (_("明白了") if td_game.guide_index >= len(td_game.guide_lines) - 1 else _("下一句")):
                        action Function(td_guide_dialogue_click)
        $ guide_reaction_image = td_reaction_displayable(guide_line.get("reaction"))
        if guide_reaction_image is not None:
            add guide_reaction_image:
                at (td_reaction_static if renpy.is_in_test() else td_reaction_pop_left)
                xcenter 680
                ycenter 330

    if td_game.boss_story_pending:
        $ story_boss = TD_BOSS_ROSTER[td_game.boss_story_key]
        $ story_lines = td_game.boss_story_lines()
        $ story_line = td_game.current_boss_story_line()
        $ story_dialogue_text = td_ui("「%s」", '"%s"') % td_l10n(story_line["text"])
        $ story_is_last = td_game.boss_story_index >= len(story_lines) - 1
        $ story_title = {
            "warlord": _("三路決戰落幕・被謊言蒙蔽的刀"),
            "desert_princess": _("赤金決戰落幕・烈焰之心的選擇"),
            "shadow_general": _("冰城決戰落幕・最強之國的答案"),
            "possessed_emperor": _("白晝霸星・父子最後一戰"),
            "lilith": _("黑書迷庭・不致命的陷阱"),
            "carmilla": _("雙刃外庭・守門的妹妹"),
            "elizabeth": _("卡菲地窖・醇血與硝煙"),
        }[td_game.boss_story_key]
        button:
            xfill True
            yfill True
            background Solid("#030711d9")
            action Function(td_boss_story_click)
        key "dismiss" action Function(td_boss_story_click)
        key "K_RETURN" action Function(td_boss_story_click)
        key "K_SPACE" action Function(td_boss_story_click)
        frame:
            xalign 0.5
            yalign 0.5
            xsize 1320
            ysize 680
            background Solid("#0c1422fa")
            padding (42, 32)
            hbox:
                spacing 42
                add story_line["image"] xysize (430, 600) fit "contain" yalign 1.0
                vbox:
                    xsize 760
                    yalign 0.5
                    spacing 16
                    text story_title size 25 color "#ffd56a"
                    text "[td_game.boss_story_index + 1] / [len(story_lines)]" size 19 color "#8798b2"
                    text td_l10n(story_line["speaker"]) size 44 color "#ffffff"
                    text story_dialogue_text size 28 color "#dbe7ff" line_spacing 8 slow_cps 0
                    if story_is_last and td_game.boss_story_key == "desert_princess":
                        if td_special_reward_answer_is_correct(10):
                            text _("判斷正確：再贏下本關，即可取得『皇室秘技・烈焰』。") size 21 color "#9dffb3"
                        else:
                            text _("本次未符合烈焰傳授條件；仍可通關，之後持霸王令重戰重選。") size 21 color "#ffcc85"
                    if story_is_last:
                        if td_game.boss_story_key == "possessed_emperor":
                            text td_ui("通關後半獸人工匠開放四階研發；兵營四階可用預排武將替換第四名士兵。", "After victory, orc engineers open Tier IV research; prepared commanders replace guard 4 in Tier IV barracks.") size 21 color "#9dffb3"
                        elif td_game.boss_story_key in ("lilith", "carmilla"):
                            text _("她已停止迎戰；卡菲莊園更深處的道路已開啟。") size 21 color "#9dffb3"
                        elif td_game.boss_story_key == "elizabeth":
                            text _("解鎖伊莉莎白：血劍可同時牽制兩名敵人，斬擊會恢復自身生命。") size 21 color "#9dffb3"
                        else:
                            text _("劇情結束後，[story_boss['name']] 將加入軍隊，可在 Boss 編隊中強化、選擇出戰。") size 21 color "#9dffb3"
                    $ td_story_finish_label = (_("完成決戰") if td_game.boss_story_key == "possessed_emperor" else (_("繼續深入") if td_game.boss_story_key in ("lilith", "carmilla") else _("接納%s") % story_boss["name"]))
                    textbutton (td_story_finish_label if story_is_last else _("下一句")):
                        action Function(td_boss_story_click)
        $ boss_reaction_image = td_reaction_displayable(story_line.get("reaction"))
        if boss_reaction_image is not None:
            add boss_reaction_image:
                at (td_reaction_static if renpy.is_in_test() else td_reaction_pop_left)
                xcenter 650
                ycenter 330

    if td_game.victory:
        $ td_result_carry_divisor = getattr(td_game, "carry_divisor", 5 if td_game.chapter >= 30 else 100)
        frame:
            xalign 0.5
            yalign 0.5
            xsize 760
            background Solid("#111722f2")
            padding (30, 26)
            vbox:
                spacing 10
                xalign 0.5
                text _("關卡完成") size 50 color "#9dffb3" xalign 0.5
                text _("[td_game.name] 已通關，擊殺 [td_game.kills] 名敵人。") size 25 color "#ffffff" xalign 0.5
                if relief_escort is not None:
                    text (td_ui("糧車已送達 %d 車", "%d grain wagons delivered") % relief_escort.delivered) size 23 color "#b6e8c2" xalign 0.5
                if council_escort is not None:
                    text td_ui("三份證物送達・公開審理開始", "All three documents delivered. The hearing begins.") size 23 color "#b6e8c2" xalign 0.5
                text ("{font=DejaVuSans.ttf}" + "★" * td_game.earned_stars + "☆" * (3 - td_game.earned_stars) + "{/font}") size 54 color "#ffd86b" xalign 0.5
                if rescue_skiff is not None and rescue_skiff.arrived():
                    text td_ui("量船人已抵達避風屋", "The surveyor reached the shelter") size 23 color "#b6e8c2" xalign 0.5
                if harbor_inspection is not None:
                    text td_ui("兩項查驗完成，真渡船可以離港。", "Both checks are complete. The ferry can depart.") size 23 color "#b6e8c2" xalign 0.5
                    text td_ui("通關 +1 星／三處耐久全滿 +1 星／剩餘金錢達 [td_game.level['star_gold']] +1 星",
                        "Clear +1 star / All defenses intact +1 star / [td_game.level['star_gold']] gold left +1 star") size 21 color "#dbe7ff" xalign 0.5
                elif hasattr(td_game, "south_gate_hp"):
                    text td_ui("通關 +1 星／兩處耐久全滿 +1 星／剩餘金錢達 [td_game.level['star_gold']] +1 星", "Clear +1 star / Both defenses intact +1 star / [td_game.level['star_gold']] gold left +1 star") size 21 color "#dbe7ff" xalign 0.5
                else:
                    text _("通關 +1 星／城牆生命全滿 +1 星／剩餘金錢達 [td_game.level['star_gold']] +1 星") size 21 color "#dbe7ff" xalign 0.5
                text _("本關累計賺取 [td_game.gold_earned] ÷ [td_result_carry_divisor] ＝帶回 [td_game.carry_gold] 王城金幣。") size 24 color "#ffe0a1" xalign 0.5
                text _("局內已花費的金錢不會扣除累計賺取。") size 20 color "#cfe4ff" xalign 0.5
                if td_game.new_heart:
                    text _("首次三星：獲得 1 顆鐵匠之心！") size 24 color "#9dffb3" xalign 0.5
                elif td_game.earned_stars < 3 and td_has_overlord_seal():
                    text _("可持中正霸王令重戰本章，補滿三星並取得本章的鐵匠之心。") size 20 color "#e9c87d" xalign 0.5
                if td_game.new_special_reward is not None:
                    $ special_reward = TD_SPECIAL_REWARDS[td_game.chapter]
                    text _("獲得『[td_game.new_special_reward]』！") size 25 color "#9dffb3" xalign 0.5
                    text td_l10n(special_reward["description"]) size 19 color "#dbe7ff" xalign 0.5 text_align 0.5
                elif td_game.special_reward_missed:
                    $ special_reward = TD_SPECIAL_REWARDS[td_game.chapter]
                    text _("『[special_reward['name']]』仍未取得。") size 23 color "#ffcf83" xalign 0.5
                    text _("可持中正霸王令重戰本章，重新對話並選擇更合適的答案。") size 18 color "#dbe7ff" xalign 0.5
                textbutton _("回目錄"):
                    xalign 0.5
                    if td_game.chapter == 20 and not td_elf_princess_recruited:
                        action [Function(td_play_back), Jump("td_forest_epilogue")]
                    else:
                        action [Function(td_play_back), Return()]

    if td_game.game_over:
        frame:
            xalign 0.5
            yalign 0.5
            xsize 560
            background Solid("#111722f2")
            padding (30, 26)
            vbox:
                spacing 10
                xalign 0.5
                $ defeat_title = (_("Boss 突破防線") if td_game.boss_breached_gate else _("城門被攻破"))
                $ breach_route = td_game.breached_gate_route()
                if hasattr(td_game, "south_gate_hp") and breach_route is not None and not td_game.boss_breached_gate:
                    $ lost_gate = td_game.dual_gate_name(breach_route)
                    $ defeat_title = td_ui("%s被攻破", "%s breached") % lost_gate
                if getattr(td_game, "witness_hp", None) == 0:
                    $ defeat_title = td_ui("證人遭到截押", "Witness captured")
                if relief_escort is not None and relief_escort.failure:
                    $ defeat_title = td_ui("糧車護送失敗", "Grain escort failed")
                if council_escort is not None and council_escort.failure is not None:
                    $ defeat_title = td_ui("證物護送失敗", "Evidence escort failed")
                if rescue_skiff is not None and rescue_skiff.failure is not None:
                    $ defeat_title = td_ui("小船救援失敗", "Skiff rescue failed")
                if harbor_inspection is not None and harbor_inspection.failed:
                    $ defeat_title = td_ui("查驗未完成", "Inspections unfinished")
                if getattr(td_game, "boat_plate_objective_failed", False):
                    $ defeat_title = td_ui("船牌未能截獲", "No boat plate recovered")
                text defeat_title size 46 color "#ff9999" xalign 0.5
                if relief_escort is not None and relief_escort.failure:
                    text td_relief_failure_detail(relief_escort.failure) size 21 color "#ffd0d0" text_align 0.5 xalign 0.5
                if council_escort is not None and council_escort.failure is not None:
                    text council_escort.failure_detail() size 21 color "#ffd0d0" text_align 0.5 xalign 0.5
                if rescue_skiff is not None and rescue_skiff.failure is not None:
                    text rescue_skiff.failure_detail() size 21 color "#ffd0d0" text_align 0.5 xalign 0.5
                if td_game.boss_breached_gate:
                    text _("Boss 一旦進入王城便立即戰敗，無視剩餘城牆生命。") size 21 color "#ffd0d0" xalign 0.5
                text _("撐到第 [td_game.wave] 波，擊殺 [td_game.kills] 名敵人。") size 25 color "#ffffff" xalign 0.5
                if td_game.endless_mode:
                    text _("無盡最高紀錄：第 [td_endless_high_wave] 波") size 23 color "#ffcf83" xalign 0.5
                textbutton _("回目錄"):
                    xalign 0.5
                    action [Function(td_play_back), Return()]
