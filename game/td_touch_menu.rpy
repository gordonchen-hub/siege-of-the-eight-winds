# Touch-accessible in-game menu. ShowMenu uses a new context so battle timers
# stop while the menu is open and FileSave captures the underlying game state.
default td_story_skipping = False

init python:
    TD_TOUCH_GAME_SCREENS = (
        "td_title_menu", "td_chapter_menu", "td_item_box", "td_upgrade_menu",
        "td_boss_menu", "td_barracks_garrison_menu", "td_crown_prince_menu",
        "td_hero_equipment_picker", "td_ch23_site_selection",
        "tower_defence_game", "td_story_scene", "td_world_map_scene", "td_story_choice",
    )

    def td_touch_controls_visible():
        return (not td_frontend_is_locked() and not renpy.context()._menu
                and not renpy.get_screen("td_item_acquired_popup")
                and any(renpy.get_screen(name) for name in TD_TOUCH_GAME_SCREENS))

    def td_reset_story_skip_at_interaction():
        # Only consecutive dialogue is skipped. Choices, rewards, tutorials,
        # and combat remain real interactions, with all their side effects.
        if (not renpy.context()._menu and not renpy.get_screen("td_story_scene")
                and not renpy.get_screen("td_world_map_scene")
                and not renpy.get_screen("td_skip_story_confirm")):
            renpy.store.td_story_skipping = False

    def td_skip_boss_dialogue():
        if td_game is not None and td_game.boss_story_pending:
            # Stop at the phase's final line: the accept/recruit action still
            # runs normally, and the chapter-25 duel must never be bypassed.
            last = len(td_game.boss_story_lines()) - 1
            if td_game.boss_story_key == "possessed_emperor" and td_game.finale_phase == "pre_duel_story":
                last = min(last, 11)
            td_game.boss_story_index = max(td_game.boss_story_index, last)
            td_game.boss_story_text_revealed = True
            renpy.restart_interaction()

    config.overlay_screens.append("td_touch_controls")
    config.interact_callbacks.append(td_reset_story_skip_at_interaction)


# Keep the authored script running, rather than jumping past rewards or flags.
label td_story_line(background, speaker, dialogue, left_image=None, right_image=None, speaker_side="narrator", scene_title="", cue=None, reaction=None):
    if not td_story_skipping:
        call screen td_story_scene(background, speaker, dialogue, left_image, right_image, speaker_side, scene_title, cue, reaction)
    return

label td_world_map_line(dialogue, focus="central", cue=None):
    if not td_story_skipping:
        call screen td_world_map_scene(dialogue, focus, cue)
    return


screen td_touch_controls():
    zorder 200
    style_prefix "td"
    if td_touch_controls_visible():
        $ in_battle = bool(renpy.get_screen("tower_defence_game"))
        $ in_dialogue = bool(renpy.get_screen("td_story_scene") or renpy.get_screen("td_world_map_scene"))
        $ in_boss_dialogue = in_battle and td_game is not None and td_game.boss_story_pending
        hbox:
            xpos (1460 if in_dialogue or in_boss_dialogue else 1700)
            ypos (94 if in_battle else 12)
            spacing 16
            if in_dialogue or in_boss_dialogue:
                textbutton td_ui("跳過劇情", "Skip Story"):
                    xysize (224, 72)
                    text_size 28
                    background Solid("#253954ed")
                    hover_background Solid("#456286")
                    action Show("td_skip_story_confirm", boss=in_boss_dialogue)
            textbutton td_ui("設定", "Settings"):
                xysize (196, 72)
                text_size 28
                background Solid("#13283fed")
                hover_background Solid("#456286")
                # A battle stays inside one call-screen statement. Preserve
                # mutations made during it instead of rolling them back on load.
                action [Function(renpy.retain_after_load), ShowMenu("td_pause_menu")]


screen td_skip_story_confirm(boss=False):
    modal True
    zorder 310
    style_prefix "td"
    add Solid("#000000aa")
    frame:
        xalign 0.5
        yalign 0.5
        xsize 1080
        padding (52, 40)
        background Solid("#101e32ff")
        vbox:
            spacing 28
            text td_ui("跳過這段劇情？", "Skip this story segment?") size 40 color "#ffe0a1"
            text td_ui("只略過對話；關鍵選擇、獎勵與戰鬥仍會保留。", "Dialogue only. Choices, rewards, and battles are preserved.") size 28 color "#dbe7ff"
            hbox:
                spacing 32
                textbutton td_ui("繼續閱讀", "Keep Reading"):
                    xysize (420, 84)
                    background Solid("#29415c")
                    action Hide("td_skip_story_confirm")
                textbutton td_ui("確認跳過", "Skip Now"):
                    xysize (420, 84)
                    background Solid("#76552b")
                    if boss:
                        action [Hide("td_skip_story_confirm"), Function(td_skip_boss_dialogue)]
                    else:
                        action [Hide("td_skip_story_confirm"), SetVariable("td_story_skipping", True), Return()]
    key "game_menu" action Hide("td_skip_story_confirm")


screen td_touch_confirmation(message, yes_action, no_action):
    style_prefix "td"
    add Solid("#000000aa")
    frame:
        xcenter 960
        ycenter 540
        xysize (1120, 380)
        padding (48, 48)
        background Solid("#101e32")
        fixed:
            text _(message) size 32 color "#eef5ff" xsize 1024 textalign 0.5
            hbox:
                ypos 180
                spacing 40
                textbutton td_ui("確認", "Confirm"):
                    xysize (492, 100)
                    background Solid("#76552b")
                    hover_background Solid("#a17843")
                    action yes_action
                textbutton td_ui("取消", "Cancel"):
                    xysize (492, 100)
                    background Solid("#29415c")
                    hover_background Solid("#456286")
                    action no_action


screen td_pause_menu():
    tag menu
    modal True
    style_prefix "td"
    default tab = "settings"
    default save_page = "1"

    add Solid("#040b16fa")
    frame:
        xpos 130
        ypos 50
        xysize (1660, 980)
        background Solid("#101e32")
        padding (50, 32)
        vbox:
            spacing 16
            fixed:
                xysize (1500, 70)
                text td_ui("遊戲選單", "Game Menu") size 44 color "#ffe0a1"
                textbutton td_ui("返回遊戲", "Resume Game"):
                    xalign 1.0
                    xysize (360, 70)
                    background Solid("#294a65")
                    action Return()
            hbox:
                spacing 24
                for key, caption in (("save", td_ui("儲存", "Save")), ("load", td_ui("讀取", "Load")), ("settings", td_ui("設定", "Settings"))):
                    textbutton caption:
                        xysize (480, 70)
                        text_size 32
                        background Solid("#20354f")
                        selected_background Solid("#76552b")
                        hover_background Solid("#456286")
                        selected tab == key
                        action SetScreenVariable("tab", key)
            if tab in ("save", "load"):
                text (td_ui("點選欄位儲存目前進度；已有存檔時會先詢問是否覆寫。", "Tap a slot to save. Overwriting an existing save requires confirmation.") if tab == "save" else td_ui("點選已有存檔的欄位，讀取遊戲進度。", "Tap an occupied slot to load your progress.")) size 24 color "#cfe4ff"
                grid 3 2:
                    spacing 20
                    for slot in range(1, 7):
                        button:
                            xysize (480, 215)
                            background Solid("#1c3049")
                            hover_background Solid("#365675")
                            padding (18, 10)
                            action (FileSave(slot, page=save_page) if tab == "save" else FileLoad(slot, page=save_page))
                            vbox:
                                xalign 0.5
                                spacing 6
                                add FileScreenshot(slot, page=save_page) xysize (224, 126) fit "contain" xalign 0.5
                                text (td_ui("欄位 %s", "Slot %s") % slot) size 23 color "#eef5ff" xalign 0.5
                                text FileTime(slot, page=save_page, format="%Y-%m-%d %H:%M", empty=td_ui("空欄位", "Empty Slot")) size 21 color "#b9c9de" xalign 0.5
                hbox:
                    spacing 14
                    text td_ui("頁面", "Page") size 28 color "#cfe4ff" yalign 0.5 xsize 110
                    for page in range(1, 10):
                        textbutton str(page):
                            xysize (104, 60)
                            background Solid("#20354f")
                            selected_background Solid("#76552b")
                            selected save_page == str(page)
                            action SetScreenVariable("save_page", str(page))
                text td_ui("網頁存檔保存在目前瀏覽器；清除網站資料或使用無痕模式可能使存檔遺失。", "Browser saves stay in this browser. Clearing site data or using private mode may erase them.") size 23 color "#e1c68e"
            else:
                hbox:
                    spacing 100
                    vbox:
                        xsize 680
                        spacing 28
                        text td_ui("音樂音量", "Music Volume") size 32 color "#ffe0a1"
                        bar value Preference("music volume") xsize 650 ysize 54
                        text td_ui("音效音量", "Sound Volume") size 32 color "#ffe0a1"
                        bar value Preference("sound volume") xsize 650 ysize 54
                        textbutton td_ui("全部靜音", "Mute All"):
                            xysize (650, 80)
                            background Solid("#20354f")
                            selected_background Solid("#76552b")
                            action Preference("all mute", "toggle")
                    vbox:
                        xsize 680
                        spacing 28
                        text td_ui("語言", "Language") size 32 color "#ffe0a1"
                        textbutton "繁體中文":
                            xysize (650, 80)
                            background Solid("#20354f")
                            selected_background Solid("#76552b")
                            action Language(None)
                        textbutton "English":
                            xysize (650, 80)
                            background Solid("#20354f")
                            selected_background Solid("#76552b")
                            action Language("english")
                null height 26
                text td_ui("開啟選單時戰鬥暫停；返回遊戲後才會繼續。", "Battles pause while this menu is open and resume when you return.") size 28 color "#cfe4ff"
                text td_ui("劇情右上角可選擇「跳過劇情」，不會略過關鍵選擇。", 'Use "Skip Story" during dialogue. Important choices are never skipped.') size 28 color "#cfe4ff"
    key "game_menu" action Return()
