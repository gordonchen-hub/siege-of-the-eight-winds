# First-launch opening cinematic. The movie itself ends on the screen slash.

define TD_OPENING_CINEMATIC = "movies/td/opening_cinematic.webm"
define TD_OPENING_SKIP_FINISHER = "movies/td/opening_skip_finisher.webm"
define TD_OPENING_CINEMATIC_SECONDS = 119.0
define TD_OPENING_SKIP_FINISHER_SECONDS = 2.0
define TD_OPENING_CARD_SECONDS = 10.0
define TD_OPENING_CARD_REVEAL_SECONDS = 3.0
define TD_OPENING_EXTRA_SFX = False


init python:
    # Keep legacy cue data for old saves, but do not layer timed combat sounds
    # over the movie's own mix. Web buffering makes wall-clock timers drift
    # relative to video playback; the embedded soundtrack stays in sync.
    renpy.music.register_channel("td_cinematic_weapon", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_cinematic_impact", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_cinematic_detail", mixer="sfx", loop=False, tight=True)

    TD_OPENING_SFX_CUES = (
        (28.30, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.88),
        (28.72, "audio/td/sfx_cc0/impactMetal_medium_003.ogg", "td_cinematic_impact", 0.72),
        (30.12, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.84),
        (30.55, "audio/td/sfx_cc0/impactPunch_heavy_002.ogg", "td_cinematic_impact", 0.66),
        (32.62, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.86),
        (33.04, "audio/td/sfx_cc0/impactMetal_medium_004.ogg", "td_cinematic_impact", 0.70),
        (35.46, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.82),
        (35.88, "audio/td/sfx_cc0/impactSoft_heavy_001.ogg", "td_cinematic_impact", 0.64),
        (38.70, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.88),
        (39.12, "audio/td/sfx_cc0/impactMetal_medium_003.ogg", "td_cinematic_impact", 0.73),
        (42.42, "audio/td/sfx_cc0/bow_shot.wav", "td_cinematic_weapon", 0.82),
        (43.02, "audio/td/sfx_cc0/impactGeneric_light_004.ogg", "td_cinematic_impact", 0.92),
        (48.40, "audio/td/sfx_cc0/impactSoft_heavy_001.ogg", "td_cinematic_detail", 0.42),
        (50.05, "audio/td/sfx_cc0/impactMetal_medium_004.ogg", "td_cinematic_detail", 0.38),
        (73.95, "audio/td/sfx_cc0/metalLatch.ogg", "td_cinematic_detail", 0.76),
        (86.10, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.66),
        (90.35, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.70),
        (94.65, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.74),
        (100.55, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.80),
        (101.02, "audio/td/sfx_cc0/impactMetal_medium_003.ogg", "td_cinematic_impact", 0.58),
        (106.30, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.76),
        (110.85, "audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 0.92),
    )

    def td_play_opening_sfx(path, channel, volume):
        if not TD_OPENING_EXTRA_SFX:
            return
        try:
            if renpy.is_in_test():
                return
        except Exception:
            pass
        renpy.sound.play(path, channel=channel, relative_volume=volume)

    def td_stop_opening_sfx():
        for channel in ("td_cinematic_weapon", "td_cinematic_impact", "td_cinematic_detail"):
            renpy.sound.stop(channel=channel)

    # Keep this on a function object instead of in the save store. Loading an
    # older save must never restore the locked pre-title input state.
    def td_frontend_is_locked():
        return getattr(td_frontend_is_locked, "locked", True)

    def td_frontend_lock():
        td_frontend_is_locked.locked = True

    def td_frontend_unlock():
        td_frontend_is_locked.locked = False

    def td_is_english():
        return getattr(_preferences, "language", None) == "english"

    def td_ui(zh_text, en_text):
        return en_text if td_is_english() else zh_text

    def td_l10n(value):
        """Translate dynamic text at display time.

        Ren'Py's _() marks literal text for the Text displayable, but values
        saved in combat objects and dictionaries are plain strings.  Using
        the immediate translator here keeps those values in sync after the
        player changes language and also repairs existing save files.
        """
        if value is None:
            return ""
        return renpy.translate_string(str(value))

    class TDGuardedGameMenu(Action):
        """Suppress Esc/right-click until the player actually enters game."""

        def __call__(self):
            if not td_frontend_is_locked():
                renpy.retain_after_load()
                renpy.call_in_new_context("_game_menu")

        def get_sensitive(self):
            return not td_frontend_is_locked()

    config.game_menu_action = TDGuardedGameMenu()


transform td_opening_card_reveal:
    alpha 0.20
    blur 28.0
    linear TD_OPENING_CARD_REVEAL_SECONDS alpha 1.0 blur 0.0


label td_play_opening_sequence:
    # The title and notice cards are intentionally silent.
    $ renpy.music.stop(channel="music", fadeout=0.0)
    call screen td_opening_card_screen("title")
    call screen td_opening_card_screen("notice")
    call td_play_opening_cinematic
    return


label td_play_opening_cinematic:
    $ td_stop_opening_sfx()
    $ renpy.music.stop(channel="music", fadeout=0.6)
    $ _td_opening_result = renpy.call_screen("td_opening_cinematic_screen")
    $ renpy.music.stop(channel="movie")

    if _td_opening_result == "skip":
        # A skip still keeps the signature sword-cut transition into the title screen.
        $ renpy.call_screen("td_opening_skip_finisher_screen")
        $ renpy.music.stop(channel="movie")

    return


screen td_opening_card_screen(card_kind):
    modal True
    zorder 299
    default reveal_complete = False
    default skip_clicks = 0

    if card_kind == "title":
        # The illustration and title are intentionally baked into one image so
        # their blur, opacity, and reveal timing can never drift apart.
        add "images/tower_defence/opening/00_game_title_card_complete.png":
            xysize (config.screen_width, config.screen_height)
            at td_opening_card_reveal
    else:
        # The icon, heading, and warning copy are also baked together so the
        # entire notice reveals as one synchronized image.
        add "images/tower_defence/opening/00_game_notice_card_complete.png":
            xysize (config.screen_width, config.screen_height)
            at td_opening_card_reveal

    timer TD_OPENING_CARD_REVEAL_SECONDS action SetScreenVariable("reveal_complete", True)
    timer TD_OPENING_CARD_SECONDS action Return("finished")

    button:
        xfill True
        yfill True
        background None
        focus_mask None
        if reveal_complete:
            action If(skip_clicks >= 1, Return("skip"), SetScreenVariable("skip_clicks", skip_clicks + 1))
        else:
            action NullAction()

    use td_frontend_key_guard

screen td_opening_cinematic_screen():
    modal True
    zorder 300

    add Movie(
        play=TD_OPENING_CINEMATIC,
        channel="movie",
        loop=False,
        size=(config.screen_width, config.screen_height),
    )

    on "show" action Function(td_stop_opening_sfx)
    on "hide" action Function(td_stop_opening_sfx)

    if TD_OPENING_EXTRA_SFX:
        for cue_delay, cue_path, cue_channel, cue_volume in TD_OPENING_SFX_CUES:
            timer cue_delay action Function(td_play_opening_sfx, cue_path, cue_channel, cue_volume)

    timer TD_OPENING_CINEMATIC_SECONDS action Return("finished")

    # The movie can only be skipped through this explicit control.  Clicking
    # or double-clicking the movie itself does nothing.
    frame:
        xalign 0.975
        ypos 30
        background Solid("#07111fda")
        padding (18, 10)
        textbutton _("跳過"):
            text_size 27
            text_color "#ffffff"
            text_hover_color "#ffe0a1"
            action Return("skip")

    use td_frontend_key_guard


screen td_opening_skip_finisher_screen():
    modal True
    zorder 301

    add Movie(
        play=TD_OPENING_SKIP_FINISHER,
        channel="movie",
        loop=False,
        size=(config.screen_width, config.screen_height),
    )

    timer TD_OPENING_SKIP_FINISHER_SECONDS action Return()
    use td_frontend_key_guard


screen td_frontend_key_guard():
    # Symbolic mappings cover Esc, the right mouse button and rollback.
    # Explicit keys also protect projects with custom keymaps.
    key "game_menu" action NullAction()
    key "rollback" action NullAction()
    key "K_ESCAPE" action NullAction()
    key "mouseup_3" action NullAction()


screen td_frontend_menu():
    modal True
    zorder 310
    default panel = "menu"
    default load_page = 1

    add "images/tower_defence/opening/09_final_screen_slash.png":
        xysize (config.screen_width, config.screen_height)
    add Solid("#02071338")
    add Solid("#020713bd"):
        xsize 720

    frame:
        xpos 74
        ypos 66
        xsize 585
        background Solid("#071221e8")
        padding (34, 28)
        vbox:
            spacing 7
            text td_ui(_("孤城八面風"), "Siege of the Eight Winds"):
                size 56
                color "#eef8ff"
                bold True
                italic True
                outlines [(4, "#176dba", 0, 0), (2, "#020b1dcc", 4, 5)]
            text td_ui(_("九霄皇族・霸星隕落"), "The Fall of the Imperial Star"):
                size 22
                color "#bedcff"

    if panel == "menu":
        frame:
            xpos 74
            ypos 405
            xsize 540
            background Solid("#071221e8")
            padding (28, 26)
            vbox:
                spacing 14
                textbutton td_ui(_("開始"), "START"):
                    xsize 480
                    ysize 86
                    text_size 31
                    text_color "#f7fbff"
                    text_hover_color "#ffffff"
                    text_insensitive_color "#c5d3e0"
                    text_bold True
                    background Solid("#2d6695f5")
                    hover_background Solid("#4389c1ff")
                    action Return("start")
                textbutton td_ui(_("載入"), "LOAD"):
                    xsize 480
                    ysize 76
                    text_size 28
                    text_color "#eef7ff"
                    text_hover_color "#ffffff"
                    text_insensitive_color "#b7c6d4"
                    text_bold True
                    background Solid("#193a5af2")
                    hover_background Solid("#326f9ff8")
                    action SetScreenVariable("panel", "load")
                textbutton td_ui(_("設置"), "SETTINGS"):
                    xsize 480
                    ysize 76
                    text_size 28
                    text_color "#eef7ff"
                    text_hover_color "#ffffff"
                    text_insensitive_color "#b7c6d4"
                    text_bold True
                    background Solid("#193a5af2")
                    hover_background Solid("#326f9ff8")
                    action SetScreenVariable("panel", "settings")
                textbutton td_ui(_("製作人員"), "CREDITS"):
                    xsize 480
                    ysize 76
                    text_size 28
                    text_color "#eef7ff"
                    text_hover_color "#ffffff"
                    text_insensitive_color "#b7c6d4"
                    text_bold True
                    background Solid("#193a5af2")
                    hover_background Solid("#326f9ff8")
                    action SetScreenVariable("panel", "credits")

    elif panel == "load":
        frame:
            xpos 735
            ypos 95
            xsize 1110
            ysize 890
            background Solid("#071221f2")
            padding (34, 28)
            vbox:
                spacing 18
                hbox:
                    xfill True
                    text td_ui(_("載入進度"), "Load Game") size 42 color "#ffffff"
                    textbutton td_ui(_("返回"), "Back"):
                        xalign 1.0
                        action SetScreenVariable("panel", "menu")
                grid 3 2:
                    spacing 18
                    for slot in range(1, 7):
                        button:
                            xsize 335
                            ysize 310
                            sensitive FileLoadable(slot, page=load_page)
                            action [Function(td_frontend_unlock), FileLoad(slot, confirm=False, page=load_page)]
                            has vbox
                            spacing 8
                            add FileScreenshot(slot, page=load_page):
                                xalign 0.5
                                xysize (300, 169)
                            text FileSaveName(slot):
                                xalign 0.5
                                size 20
                                color "#ffffff"
                            text FileTime(slot, format="%Y/%m/%d  %H:%M", empty=td_ui(_("空存檔"), "Empty Slot"), page=load_page):
                                xalign 0.5
                                size 18
                                color "#b9c9dc"
                hbox:
                    xalign 0.5
                    spacing 22
                    textbutton "◀":
                        text_size 34
                        text_font "DejaVuSans.ttf"
                        text_color "#eef7ff"
                        text_hover_color "#ffffff"
                        sensitive load_page > 1
                        action SetScreenVariable("load_page", load_page - 1)
                    text td_ui(_("第 [load_page] 頁"), "Page [load_page]") size 23 color "#dcecff" yalign 0.5
                    textbutton "▶":
                        text_size 34
                        text_font "DejaVuSans.ttf"
                        text_color "#eef7ff"
                        text_hover_color "#ffffff"
                        sensitive load_page < 9
                        action SetScreenVariable("load_page", load_page + 1)

    elif panel == "settings":
        frame:
            xpos 770
            ypos 115
            xsize 1020
            ysize 820
            background Solid("#071221f2")
            padding (42, 34)
            vbox:
                spacing 20
                hbox:
                    xfill True
                    text td_ui(_("設置"), "Settings") size 44 color "#ffffff"
                    textbutton td_ui(_("返回"), "Back"):
                        xalign 1.0
                        action SetScreenVariable("panel", "menu")
                vbox:
                    spacing 10
                    text td_ui(_("語言"), "Language") size 27 color "#bfe0ff"
                    hbox:
                        spacing 16
                        textbutton _("繁體中文") action Language(None)
                        textbutton "English" action Language("english")
                vbox:
                    spacing 10
                    text td_ui(_("字體大小"), "Text Size") size 27 color "#bfe0ff"
                    hbox:
                        spacing 16
                        textbutton td_ui(_("小"), "Small") action Preference("font size", 0.90)
                        textbutton td_ui(_("標準"), "Default") action Preference("font size", 1.0)
                        textbutton td_ui(_("大"), "Large") action Preference("font size", 1.18)
                vbox:
                    spacing 10
                    text td_ui(_("顯示"), "Display") size 27 color "#bfe0ff"
                    hbox:
                        spacing 16
                        textbutton td_ui(_("視窗"), "Windowed") action Preference("display", "window")
                        textbutton td_ui(_("全螢幕"), "Fullscreen") action Preference("display", "fullscreen")
                vbox:
                    spacing 8
                    text td_ui(_("音樂音量"), "Music Volume") size 25 color "#ffffff"
                    bar value Preference("music volume") xsize 790
                    text td_ui(_("音效音量"), "Sound Volume") size 25 color "#ffffff"
                    bar value Preference("sound volume") xsize 790
                    text td_ui(_("文字顯示速度"), "Text Speed") size 25 color "#ffffff"
                    bar value Preference("text speed") xsize 790
                textbutton td_ui(_("全部靜音"), "Mute All"):
                    action Preference("all mute", "toggle")

    else:
        frame:
            xpos 825
            ypos 245
            xsize 910
            ysize 560
            background Solid("#071221f2")
            padding (48, 42)
            vbox:
                spacing 30
                text td_ui(_("製作人員"), "Credits") size 46 color "#ffffff"
                text td_ui(
                    _("2026/8/26\n靜宜大學大三學生陳冠瑜製作"),
                    "Created by Kuan-Yu Chen\nJunior, Providence University\n2026/8/26"
                ):
                    size 29
                    color "#dcecff"
                    line_spacing 12
                null height 180
                textbutton td_ui(_("返回"), "Back"):
                    xalign 0.5
                    action SetScreenVariable("panel", "menu")

    use td_frontend_key_guard
