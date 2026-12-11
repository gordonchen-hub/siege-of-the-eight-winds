# Protagonist loadout: portrait in the center, equipment slots around the body.

screen td_hero_equipment_slot(slot):
    $ slot_equipped = td_item_is_equipped(slot)
    $ slot_owned = td_item_owned(slot)
    button:
        id ("td_hero_slot_" + slot)
        xsize 430
        ysize 200
        padding (22, 16)
        background Solid("#294565f2" if slot_equipped else "#15273df2")
        hover_background Solid("#355778f8")
        action Function(td_open_hero_slot, slot)
        vbox:
            spacing 10
            text td_hero_slot_label(slot) size 27 color "#f4dda0"
            hbox:
                spacing 18
                add td_item_image(slot):
                    xysize (108, 108)
                    fit "contain"
                    alpha (1.0 if slot_equipped else 0.36)
                vbox:
                    xsize 255
                    spacing 7
                    text (td_l10n(td_item_name(slot)) if slot_equipped else _("未裝備")):
                        size 22
                        color "#ffffff"
                    if slot_equipped:
                        text td_l10n(td_item_effect(slot)) size 16 color "#b8e5cf" xmaximum 255
                    else:
                        text (_("點擊選擇已擁有的裝備") if slot_owned else _("尚無此部位裝備")):
                            size 18
                            color "#a8bed4"

screen td_crown_prince_menu():
    tag menu
    zorder 100
    style_prefix "td"
    add "td_story_cover" xysize (1920, 1080)
    add Solid("#050b16b8")
    frame:
        xpos 70
        ypos 40
        xsize 1780
        ysize 1000
        background Solid("#101a2af2")
        padding (0, 0)

    text _("九霄臨淵・武將整備"):
        xpos 110
        ypos 65
        size 42
        color "#ffffff"
    text _("強化 Lv.[td_boss_levels.get('crown_prince', 1)]"):
        xpos 1450
        ypos 80
        size 26
        color "#ffe0a1"
    frame:
        xpos 110
        ypos 135
        xsize 1700
        ysize 130
        background Solid("#1b2b43ef")
        padding (24, 14)
        vbox:
            spacing 6
            text _("目前能力") size 24 color "#ffe0a1"
            text "[td_boss_current_stat_text('crown_prince')]" size 23 color "#ffffff"
            text _("下次強化：[td_boss_stat_text('crown_prince')]") size 20 color "#aeeec1"

    text _("王城金幣 [td_meta_gold]"):
        xpos 150
        ypos 292
        size 24
        color "#f4dda0"
    # Equal widths and a shared center with the portrait below (x=960).
    textbutton (_("{font=DejaVuSans.ttf}✓{/font} 出戰") if td_selected_boss == "crown_prince" else _("{font=DejaVuSans.ttf}□{/font} 出戰")):
        id "td_hero_deploy"
        xpos 730
        ypos 280
        xsize 220
        ysize 60
        text_size 23
        text_xalign 0.5
        text_yalign 0.5
        background Solid("#234b73e8")
        hover_background Solid("#32689cf6")
        action Function(td_toggle_crown_prince_equipped)
    textbutton _("強化　[td_boss_upgrade_cost('crown_prince')] 金幣"):
        id "td_hero_upgrade"
        xpos 970
        ypos 280
        xsize 220
        ysize 60
        text_size 23
        text_xalign 0.5
        text_yalign 0.5
        background Solid("#394430e8")
        hover_background Solid("#586b44f6")
        action Function(td_upgrade_boss, "crown_prince")

    frame:
        xpos 730
        ypos 355
        xsize 460
        ysize 590
        padding (20, 10)
        background Solid("#091322b8")
        add "td_story_hero_determined" xysize (420, 570) fit "contain" xalign 0.5 yalign 1.0
    fixed:
        xpos 170
        ypos 400
        xysize (430, 200)
        use td_hero_equipment_slot("sword")
    fixed:
        xpos 1320
        ypos 400
        xysize (430, 200)
        use td_hero_equipment_slot("armor")
    fixed:
        xpos 170
        ypos 690
        xysize (430, 200)
        use td_hero_equipment_slot("boots")
    fixed:
        xpos 1320
        ypos 690
        xysize (430, 200)
        use td_hero_equipment_slot("faith")

    text _("點擊裝備欄位，比較能力後再決定是否裝備。"):
        xcenter 960
        ypos 935
        size 21
        color "#a8bed4"
    if td_hero_menu_tutorial_stage == 3:
        textbutton _("完成介紹"):
            id "td_hero_tutorial_finish"
            xpos 830
            ypos 972
            xsize 260
            ysize 58
            text_size 25
            text_xalign 0.5
            text_yalign 0.5
            background Solid("#234b73e8")
            hover_background Solid("#32689cf6")
            action Function(td_finish_hero_menu_tutorial)
    textbutton _("返回主選單"):
        xpos 1480
        ypos 972
        xsize 310
        ysize 58
        text_size 25
        text_xalign 0.5
        text_yalign 0.5
        action [Function(td_play_back), Hide("td_crown_prince_menu"), Show("td_title_menu")]

    if td_hero_menu_tutorial_stage == 2:
        use td_spotlight_overlay(730, 280, 220, 60, _("裝備九霄臨淵出戰"))
        use td_system_tutorial_panel(_("這裡會列出您的生命、攻擊、速度與範圍。點擊『出戰』即可切換勾選；打勾後，下一場戰鬥才會由您親自上陣。"))
    elif td_hero_menu_tutorial_stage == 3:
        use td_spotlight_overlay(830, 972, 260, 58, _("看完後完成介紹"))
        use td_system_tutorial_panel(_("上方可以強化武將；劍、盔甲、靴子與信仰分列兩側。點擊欄位後，先選擇裝備查看能力，再按『裝備』才會生效。"))

screen td_hero_equipment_picker(slot):
    modal True
    zorder 350
    style_prefix "td"
    default selected_key = None
    key "game_menu" action Hide("td_hero_equipment_picker")
    add Solid("#020713d9")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1280
        ysize 760
        background Solid("#101b2bf8")
        padding (36, 26)
        vbox:
            spacing 20
            text (_("選擇裝備：%s") % td_hero_slot_label(slot)) size 38 color "#f4dda0"
            hbox:
                spacing 28
                frame:
                    xsize 490
                    ysize 550
                    padding (18, 18)
                    background Solid("#17283ee8")
                    $ slot_candidates = td_hero_slot_candidates(slot)
                    viewport:
                        mousewheel True
                        draggable True
                        scrollbars "vertical"
                        vbox:
                            spacing 12
                            if not slot_candidates:
                                text _("尚無此部位裝備") size 25 color "#9eb3cc"
                            for candidate in slot_candidates:
                                button:
                                    xsize 440
                                    ysize 140
                                    padding (16, 14)
                                    background Solid("#31557f" if selected_key == candidate else "#20344f")
                                    hover_background Solid("#3a6088")
                                    action [SetScreenVariable("selected_key", candidate), Function(td_mark_item_seen, candidate)]
                                    hbox:
                                        spacing 18
                                        add td_item_image(candidate) xysize (100, 100) fit "contain"
                                        vbox:
                                            xsize 285
                                            spacing 8
                                            text td_l10n(td_item_name(candidate)) size 24 color "#ffffff"
                                            if candidate in ("sword", "armor", "boots"):
                                                text _("等級 [td_endless_gear[candidate]]") size 21 color "#e9c87d"
                                            if td_item_is_equipped(candidate):
                                                text _("已裝備") size 20 color "#9dffb3"
                frame:
                    xsize 680
                    ysize 550
                    padding (28, 22)
                    background Solid("#1b2b43ef")
                    vbox:
                        spacing 16
                        if selected_key is None:
                            text _("請先選擇一件裝備，查看能力。") size 27 color "#a8bed4" xmaximum 610
                        else:
                            text td_l10n(td_item_name(selected_key)) size 32 color "#ffffff"
                            add td_item_image(selected_key) xysize (210, 210) fit "contain" xalign 0.5
                            text td_l10n(td_item_effect(selected_key)) size 23 color "#cfe4ff" xmaximum 610
                            text (_("已裝備") if td_item_is_equipped(selected_key) else _("未裝備")) size 21 color "#e9c87d"
                            textbutton (_("卸下") if td_item_is_equipped(selected_key) else td_ui(_("裝備"), "Equip")):
                                id "td_hero_picker_equip"
                                xsize 250
                                ysize 58
                                text_size 25
                                text_xalign 0.5
                                text_yalign 0.5
                                background Solid("#31557f")
                                hover_background Solid("#4274a4")
                                sensitive td_can_equip_item(selected_key)
                                action Function(td_toggle_item_equipped, selected_key)
            textbutton _("返回整備"):
                xalign 0.5
                xsize 280
                ysize 58
                text_size 25
                text_xalign 0.5
                action Hide("td_hero_equipment_picker")
