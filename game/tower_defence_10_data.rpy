# Combat constants, campaign data, audio routing, and shared helpers.

init python:
    import math
    import time

    TD_TICK = 0.033
    TD_LANE_OFFSET = 34
    TD_ROUTE_GEOMETRY_REVISION = 6
    TD_RANGE_ART_RADIUS = 488.0
    TD_SITE_GEOMETRY_REVISION = 8

    TD_SPECIAL_REWARDS = {
        5: dict(
            name=_("黑鋼近衛軍契"),
            choice_key="warlord_approach", correct="evidence",
            description=_("裝備後，兵營改派黑鋼近衛；生命、傷害、速度與補充效率皆為 1.2 倍。")),
        10: dict(
            name=_("皇室秘技・烈焰"),
            choice_key="princess_approach", correct="bait",
            description=_("戰鬥中可指定落點召下巨大火球，冷卻 30 秒。")),
        15: dict(
            name=_("無盡戰線通行令"),
            choice_key="shadow_approach", correct="answer",
            description=_("解鎖可隨時挑戰的無盡模式，並保存最高抵達波次。")),
        25: dict(
            name=_("人類最強的唯一繼承"),
            choice_key="emperor_final_25", correct="eradicate",
            description=_("主角專屬信仰。裝備後，九霄臨淵生命與攻擊皆提高 10%。")),
    }

    # Fixed research order; all four require Workshop Lv.8 and Stage 25 clear.
    TD_LEVEL4_BLUEPRINTS = {
        23: dict(name=_("蒼藍四階圖紙・兵營"), required_level=8, kind="barracks",
            image="td_level4_blueprint_8", color="#67c9ff"),
        27: dict(name=_("紫晶四階圖紙・弓箭塔"), required_level=8, kind="arrow",
            image="td_level4_blueprint_9", color="#c596ff"),
        32: dict(name=_("赤紅四階圖紙・魔法台"), required_level=8, kind="magic",
            image="td_level4_blueprint_10", color="#ff8080"),
        37: dict(name=_("熔金四階圖紙・大砲塔"), required_level=8, kind="cannon",
            image="td_level4_blueprint_11", color="#ffd36c"),
    }
    TD_BLUEPRINT_THIEF_CHAPTERS = (3, 4, 23, 27, 32, 37)

    TD_SOUNDS = {
        "ui_hover": "audio/td/sfx_cc0/select_007.ogg",
        "ui_click": "audio/td/sfx_cc0/click_003.ogg",
        "ui_back": "audio/td/sfx_cc0/back_003.ogg",
        "build": "audio/td/sfx_cc0/impactWood_heavy_002.ogg",
        "upgrade": "audio/td/sfx_cc0/impactMetal_medium_003.ogg",
        "specialize": "audio/td/sfx_cc0/impactBell_heavy_001.ogg",
        "sell": "audio/td/sfx_cc0/handleCoins.ogg",
        "error": "audio/td/sfx_cc0/error_007.ogg",
        "wave_start": "audio/td/sfx_cc0/jingles_HIT15.ogg",
        "batch_warning": "audio/td/sfx_cc0/impactBell_heavy_004.ogg",
        "loot_drop": "audio/td/sfx_cc0/handleCoins2.ogg",
        "blueprint_unlock": "audio/td/sfx_cc0/jingles_STEEL15.ogg",
        "item_acquired": "audio/td/sfx_cc0/jingles_STEEL15.ogg",
        "victory": "audio/td/sfx_cc0/victory_fanfare.wav",
        "major_victory": "audio/td/sfx_cc0/victory_brass_fanfare.ogg",
        "defeat": "audio/td/sfx_cc0/defeat_dark.ogg",
        "gate_hit": "audio/td/sfx_cc0/impactWood_heavy_004.ogg",
        "arrow_shot": "audio/td/sfx_cc0/bow_shot.wav",
        "arrow_hit": "audio/td/sfx_cc0/impactGeneric_light_004.ogg",
        "cannon_shot": "audio/td/cannon_shot.wav",
        "cannon_explosion": "audio/td/cannon_explosion.wav",
        "magic_shot": "audio/td/magic_shot.wav",
        "magic_hit": "audio/td/magic_hit.wav",
        "sword_slash": "audio/td/sfx_cc0/sword_swish.wav",
        "enemy_attack": "audio/td/sfx_cc0/impactPunch_heavy_002.ogg",
        "soldier_spawn": "audio/td/sfx_cc0/metalLatch.ogg",
        "enemy_die": "audio/td/sfx_cc0/impactSoft_heavy_001.ogg",
        "soldier_die": "audio/td/sfx_cc0/impactMetal_medium_004.ogg",
        "tar_splash": "audio/td/tar_splash.wav",
        "ice_hit": "audio/td/ice_hit.wav",
        "lightning": "audio/td/lightning.wav",
        "stasis": "audio/td/stasis.wav",
        "dialogue_tick": "audio/td/dialogue_tick.wav",
        "story_thunder": "audio/td/story_thunder.wav",
        # Story punctuation reuses the licensed CC0 battle/UI library.  These
        # are deliberately quieter than combat SFX so a dramatic line is
        # underlined without sounding like another tower fired off-screen.
        "story_document": "audio/td/sfx_cc0/metalLatch.ogg",
        "story_reveal": "audio/td/sfx_cc0/impactBell_heavy_001.ogg",
        "story_blade": "audio/td/sfx_cc0/sword_swish.wav",
        "story_impact": "audio/td/sfx_cc0/impactMetal_medium_003.ogg",
        "story_shatter": "audio/td/cannon_explosion.wav",
        "story_seal": "audio/td/sfx_cc0/jingles_STEEL15.ogg",
    }
    TD_AMBIENCE = {
        1: "audio/td/ambient_grass.wav",
        2: "audio/td/ambient_forest.wav",
        3: "audio/td/ambient_magic.wav",
        4: "audio/td/ambient_grass.wav",
        5: "audio/td/ambient_grass.wav",
    }
    TD_MUSIC = {
        "menu": "audio/td/concrete_siege.mp3",
        "grass": "audio/td/music_grass_battle_epic.ogg",
        "desert": "audio/td/music_desert_battle_epic.wav",
        "frost": "audio/td/music_frost_battle_epic.mp3",
        "market": "audio/td/music_main_theme_epic.mp3",
        "boss": "audio/td/music_boss_battle_epic.wav",
        "sorrow": "audio/td/music_sorrow_epic.ogg",
        "victory": "audio/td/music_victory_orchestral.mp3",
    }
    TD_SOUND_LAST = {}

    def td_audio_muted_for_tests():
        """Automated verification must never play audio through the user's speakers."""
        try:
            return renpy.is_in_test()
        except Exception:
            return False

    renpy.music.register_channel("td_ui", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_weapon", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_impact", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_event", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_reward", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_reward", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_ambient", mixer="sfx", loop=True, tight=True)
    renpy.music.register_channel("td_text", mixer="sfx", loop=False, tight=True)
    renpy.music.register_channel("td_story_fx", mixer="sfx", loop=False, tight=True)

    def td_play_sfx(key, channel="td_event", cooldown=0.0, volume=1.0):
        if td_audio_muted_for_tests():
            return
        path = TD_SOUNDS.get(key)
        if path is None:
            return
        now = time.monotonic()
        token = (channel, key)
        if now - TD_SOUND_LAST.get(token, -999.0) < cooldown:
            return
        TD_SOUND_LAST[token] = now
        renpy.sound.play(path, channel=channel, relative_volume=volume)

    def td_set_ambient(chapter):
        if td_audio_muted_for_tests():
            return
        if chapter <= 5:
            ambience = TD_AMBIENCE.get(chapter, TD_AMBIENCE[1])
            theme = TD_MUSIC["grass"]
        elif chapter <= 10:
            ambience = "audio/td/ambient_desert.wav"
            theme = TD_MUSIC["desert"]
        elif chapter <= 15:
            ambience = "audio/td/ambient_frost.wav"
            theme = TD_MUSIC["frost"]
        elif chapter >= 26:
            ambience = "audio/td/ambient_magic.wav"
            theme = TD_MUSIC["frost"]
        else:
            ambience = "audio/td/ambient_forest.wav"
            theme = TD_MUSIC["grass"]
        level_theme = TD_LEVELS.get(chapter, {}).get("battle_music")
        if level_theme in TD_MUSIC:
            theme = TD_MUSIC[level_theme]
        renpy.music.play(ambience, channel="td_ambient", loop=True, fadein=1.0, if_changed=True, relative_volume=0.18)
        renpy.music.play(theme, channel="music", loop=True, fadein=0.8, if_changed=True, relative_volume=0.72)

    def td_set_menu_music():
        if td_audio_muted_for_tests():
            return
        renpy.music.stop(channel="td_ambient", fadeout=0.5)
        renpy.music.play(TD_MUSIC["menu"], channel="music", loop=True, fadein=1.0, if_changed=True, relative_volume=0.78)

    def td_set_boss_music():
        if td_audio_muted_for_tests():
            return
        renpy.music.play(TD_MUSIC["boss"], channel="music", loop=True, fadein=0.45, if_changed=True, relative_volume=0.82)

    def td_set_final_duel_music():
        """Switch from the ominous boss theme to Lin-Yuan's heroic battle theme."""
        if td_audio_muted_for_tests():
            return
        renpy.music.play(TD_MUSIC["grass"], channel="music", loop=True,
            fadein=0.35, relative_volume=0.90)

    def td_set_victory_music(fanfare=False):
        """Play one victory flourish, then sustain the orchestral celebration."""
        if td_audio_muted_for_tests():
            return
        renpy.music.stop(channel="td_ambient", fadeout=0.35)
        if fanfare:
            # Sequence both pieces on one channel so the melodies do not clash.
            renpy.music.play(TD_SOUNDS["major_victory"], channel="music",
                loop=False, fadeout=0.12, relative_volume=0.82)
            renpy.music.queue(TD_MUSIC["victory"], channel="music", loop=True,
                clear_queue=False, relative_volume=0.72)
        elif renpy.music.get_playing(channel="music") not in (
                TD_SOUNDS["major_victory"], TD_MUSIC["victory"]):
            renpy.music.play(TD_MUSIC["victory"], channel="music", loop=True,
                fadein=0.30, if_changed=True, relative_volume=0.72)

    def td_set_finale_aftermath_music():
        """Keep the victory cue running throughout the aftermath dialogue."""
        td_set_victory_music()

    def td_story_text_tick():
        td_play_sfx("dialogue_tick", "td_text", cooldown=0.045, volume=0.34)

    def td_story_apply_cue(cue):
        if td_audio_muted_for_tests():
            return
        if not cue:
            return
        if cue == "victory":
            td_set_victory_music()
        elif cue == "death":
            renpy.sound.play(TD_SOUNDS["story_thunder"], channel="td_story_fx", relative_volume=0.96)
            renpy.music.play(TD_MUSIC["sorrow"], channel="music", loop=True, fadein=0.35, relative_volume=0.76)
        elif cue == "sorrow":
            renpy.music.play(TD_MUSIC["sorrow"], channel="music", loop=True, fadein=0.65, if_changed=True, relative_volume=0.72)
        elif cue == "tension":
            renpy.music.play(TD_MUSIC["boss"], channel="music", loop=True, fadein=0.55, if_changed=True, relative_volume=0.72)
        elif cue == "resolve":
            renpy.music.play(TD_MUSIC["menu"], channel="music", loop=True, fadein=0.75, if_changed=True, relative_volume=0.76)
        elif cue == "document":
            renpy.sound.play(TD_SOUNDS["story_document"], channel="td_story_fx", relative_volume=0.42)
        elif cue == "reveal":
            renpy.sound.play(TD_SOUNDS["story_reveal"], channel="td_story_fx", relative_volume=0.58)
            renpy.music.play(TD_MUSIC["boss"], channel="music", loop=True, fadein=0.45, if_changed=True, relative_volume=0.70)
        elif cue == "blade":
            renpy.sound.play(TD_SOUNDS["story_blade"], channel="td_story_fx", relative_volume=0.46)
        elif cue == "impact":
            renpy.sound.play(TD_SOUNDS["story_impact"], channel="td_story_fx", relative_volume=0.52)
        elif cue == "shatter":
            renpy.sound.play(TD_SOUNDS["story_shatter"], channel="td_story_fx", relative_volume=0.46)
        elif cue == "seal":
            renpy.sound.play(TD_SOUNDS["story_seal"], channel="td_story_fx", relative_volume=0.54)
            renpy.music.play(TD_MUSIC["menu"], channel="music", loop=True, fadein=0.75, if_changed=True, relative_volume=0.76)

    TD_LEVELS = {
        1: dict(name=_("第一章：草原直道"), map="td_map_level_1", start_gold=260, gate_hp=5,
            max_waves=5, allowed=["arrow", "barracks"], star_gold=135,
            paths=[[(90, 548), (1815, 548)]],
            sites=[(545, 344), (1349, 344), (545, 741), (1349, 741)], spawn_interval=0.54),
        2: dict(name=_("第二章：迴旋林道"), map="td_map_level_2", start_gold=340, gate_hp=5,
            max_waves=6, allowed=["arrow", "barracks"], star_gold=165,
            paths=[[(90, 612), (470, 612), (535, 600), (583, 570), (621, 522),
                (645, 460), (659, 400), (683, 350), (715, 301), (773, 266),
                (839, 232), (918, 219), (969, 220), (1030, 231), (1090, 256),
                (1140, 300), (1172, 352), (1205, 408), (1223, 464), (1239, 523),
                (1270, 565), (1325, 597), (1420, 606), (1815, 606)]],
            sites=[(615, 246), (1306, 324), (1603, 496), (676, 680), (1261, 700)], spawn_interval=0.51),
        3: dict(name=_("第三章：雙路伏擊"), map="td_map_level_3", start_gold=420, gate_hp=5,
            max_waves=7, allowed=["arrow", "barracks"], star_gold=190,
            paths=[[(90, 251), (300, 238), (470, 241), (610, 253), (725, 280),
                    (790, 306), (850, 348), (900, 389), (950, 431), (1003, 469),
                    (1045, 493), (1090, 510), (1145, 518), (1815, 518)],
                [(90, 783), (300, 799), (470, 804), (610, 795), (725, 770),
                    (790, 745), (850, 710), (900, 667), (950, 623), (1003, 581),
                    (1045, 552), (1090, 532), (1145, 518), (1815, 518)]],
            sites=[(488, 129), (779, 172), (1193, 385), (1589, 385), (542, 677),
                (1192, 649), (1589, 649), (488, 925), (775, 890)], spawn_interval=0.49),
        4: dict(name=_("第四章：綠野迴廊"), map="td_map_level_4", start_gold=285, gate_hp=5,
            max_waves=8, allowed=["arrow", "barracks", "magic"], star_gold=190,
            paths=[[
                (29, 326), (130, 326), (248, 325), (402, 325), (436, 328),
                (472, 340), (503, 358), (531, 388), (552, 426), (581, 473),
                (610, 521), (638, 568), (665, 612), (689, 643), (721, 670),
                (758, 692), (804, 708), (853, 721), (905, 727), (954, 728),
                (1008, 725), (1059, 718), (1106, 706), (1145, 687), (1180, 663),
                (1210, 632), (1234, 599), (1257, 566), (1282, 529), (1308, 499),
                (1334, 477), (1370, 457), (1407, 445), (1445, 441), (1484, 440),
                (1524, 444), (1576, 451), (1626, 463), (1678, 472), (1732, 476),
                (1788, 479), (1827, 479),
            ]],
            sites=[(247, 223), (1462, 332), (954, 602), (1287, 773), (902, 855)],
            waves=(
                ("ground", "ground", "sword", "ground", "sword"),
                ("ground", "sword", "ground", "wolf", "sword", "ground", "ground"),
                ("ground", "sword", "flying", "ground", "wolf", "sword", "ground", "wolf"),
                ("sword", "ground", "wolf", "ground", "flying", "wolf", "sword", "ground", "ground"),
                ("ground", "wolf", "sword", "flying", "ground", "wolf", "ground", "sword", "wolf", "flying"),
                ("sword", "ground", "flying", "wolf", "ground", "sword", "wolf", "ground", "flying", "wolf", "ground"),
                ("ground", "wolf", "sword", "wolf", "flying", "ground", "wolf", "sword", "flying", "ground", "wolf", "sword"),
                ("ground", "sword", "wolf", "flying", "ground", "wolf", "sword", "flying", "wolf", "ground", "wolf", "sword", "flying"),
            ),
            world_scale=0.86, lane_spacing=18, site_path_clearance=100.0,
            route_geometry_revision=7, site_geometry_revision=10, thief_opening_index=2, spawn_interval=0.47),
        5: dict(name=_("第五章：三路決戰"), map="td_map_level_5", start_gold=335, gate_hp=5,
            max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=250,
            paths=[[(90, 160), (350, 170), (550, 300), (720, 455), (950, 530), (1815, 530)],
                [(90, 530), (650, 530), (950, 530), (1815, 530)],
                [(90, 900), (350, 900), (560, 720), (720, 580), (950, 530), (1815, 530)]],
            sites=[(678, 207), (448, 350), (1119, 333), (1406, 333),
                (448, 700), (1119, 735), (1406, 735), (678, 861)], spawn_interval=0.45),
    }

    TD_DESERT_PATHS = [[(90, 282), (345, 282), (575, 344), (804, 516),
        (1033, 666), (1263, 700), (1492, 642), (1664, 516), (1810, 510)]]
    TD_DESERT_SITES = [(523, 181), (894, 266), (1565, 298), (358, 438),
        (1152, 476), (589, 707), (965, 793), (1348, 836), (1615, 665)]
    TD_FROST_PATHS = [
        [(90, 240), (400, 240), (650, 290), (820, 400), (960, 520), (1200, 535), (1815, 535)],
        [(90, 535), (620, 535), (960, 535), (1200, 535), (1815, 535)],
        [(90, 805), (400, 805), (650, 760), (820, 650), (960, 545), (1200, 535), (1815, 535)],
    ]
    TD_FROST_SITES = [(507, 138), (765, 184), (534, 355), (1148, 390), (1504, 396),
        (605, 675), (1153, 651), (1506, 654), (779, 841), (543, 907)]
    TD_LATE_LAYOUTS = {
        6: dict(map="td_map_desert_campaign", paths=TD_DESERT_PATHS, sites=TD_DESERT_SITES),
        7: dict(map="td_map_desert_7",
            paths=[[(90, 205), (330, 215), (560, 300), (735, 350), (800, 610),
                (930, 805), (1110, 750), (1240, 620), (1500, 610), (1810, 570)]],
            sites=[(245, 390), (520, 510), (710, 190), (955, 250), (1120, 420),
                (1370, 310), (1490, 790), (900, 930), (1660, 760)]),
        8: dict(map="td_map_desert_8",
            paths=[[(90, 230), (340, 270), (680, 320), (1050, 380), (1370, 520), (1810, 540)],
                [(90, 800), (350, 750), (700, 770), (1030, 700), (1300, 600),
                    (1370, 540), (1810, 540)]],
            sites=[(240, 450), (460, 550), (560, 120), (900, 160), (1190, 160),
                (1520, 220), (620, 950), (960, 930), (1250, 850), (1600, 780)],
            site_path_clearance=180.0),
        9: dict(map="td_map_desert_9",
            paths=[[(90, 105), (430, 130), (620, 285), (930, 330), (1160, 500), (1810, 500)],
                [(90, 505), (470, 505), (760, 515), (1030, 500), (1160, 500), (1810, 500)],
                [(90, 920), (390, 855), (640, 720), (900, 690), (1050, 560), (1160, 500), (1810, 500)]],
            sites=[(250, 310), (525, 405), (780, 170), (980, 240), (1390, 300),
                (275, 675), (560, 620), (820, 890), (1160, 760), (1510, 720)]),
        10: dict(map="td_map_desert_10",
            paths=[[(90, 185), (340, 250), (700, 310), (1020, 350), (1200, 345),
                    (1300, 390), (1390, 480), (1500, 520), (1810, 530)],
                [(90, 825), (350, 780), (700, 735), (1030, 695), (1240, 620),
                    (1390, 540), (1810, 530)]],
            # These coordinates are the centers of the nine painted circular
            # foundations in level_10_red_gold_city.png.
            sites=[(611, 177), (1047, 212), (1496, 246), (299, 485), (687, 500),
                (1107, 522), (600, 918), (1016, 855), (1514, 819)],
            site_path_clearance=104.0),
        11: dict(map="td_map_frost_campaign", paths=TD_FROST_PATHS, sites=TD_FROST_SITES),
        12: dict(map="td_map_frost_12",
            paths=[[(90, 190), (390, 190), (560, 330), (850, 360), (1040, 520), (1810, 520)],
                [(90, 835), (410, 835), (560, 680), (850, 690), (1040, 520), (1810, 520)]],
            sites=[(260, 400), (535, 150), (750, 185), (930, 260), (1300, 325),
                (330, 655), (640, 905), (900, 860), (1260, 735), (1570, 740)]),
        13: dict(map="td_map_frost_13",
            paths=[[(70, 458), (320, 458), (430, 430), (520, 360), (575, 280),
                    (690, 245), (900, 245), (1060, 300), (1150, 390),
                    (1210, 445), (1380, 458), (1600, 458), (1810, 500)],
                [(610, 1030), (690, 925), (810, 855), (990, 810),
                    (1160, 810), (1320, 800), (1395, 730), (1435, 635),
                    (1500, 570), (1620, 535), (1810, 500)]],
            sites=[(260, 260), (515, 180), (1270, 250), (1000, 520), (250, 620),
                (1640, 690), (800, 650), (1250, 650), (1100, 1000), (300, 920)],
            site_path_clearance=110.0),
        14: dict(map="td_map_frost_14",
            paths=[[(90, 225), (370, 230), (640, 380), (820, 285), (1040, 260),
                (1240, 470), (1810, 500)],
                [(90, 760), (350, 760), (620, 625), (850, 760), (1080, 700),
                (1240, 520), (1810, 500)]],
            sites=[(240, 430), (520, 150), (720, 210), (980, 440), (1350, 300),
                (300, 600), (620, 900), (920, 880), (1260, 760), (1550, 700)]),
        15: dict(map="td_map_frost_15",
            paths=[[(70, 110), (300, 115), (420, 135), (520, 185), (650, 220),
                    (770, 220), (850, 290), (900, 400), (1010, 480),
                    (1180, 500), (1450, 500), (1810, 500)],
                [(70, 500), (320, 500), (610, 500), (780, 520),
                    (930, 585), (1040, 610), (1130, 575), (1180, 510),
                    (1450, 500), (1810, 500)],
                [(70, 890), (300, 890), (430, 835), (560, 805),
                    (700, 870), (820, 920), (920, 885), (980, 810),
                    (1020, 715), (1090, 640), (1150, 585), (1180, 510),
                    (1450, 500), (1810, 500)]],
            sites=[(370, 330), (510, 385), (980, 275), (1370, 300), (350, 700),
                (530, 630), (780, 700), (1250, 920), (1500, 750), (1730, 760)],
            site_path_clearance=110.0),
        16: dict(map="td_map_forest_16",
            paths=[[(80, 535), (310, 590), (470, 635), (640, 535), (690, 390),
                (850, 420), (1030, 625), (1190, 690), (1370, 555), (1510, 455), (1810, 445)]],
            sites=[(250, 310), (510, 245), (780, 245), (1040, 315), (1450, 245),
                (245, 825), (600, 820), (930, 865), (1280, 820), (1580, 710)]),
        17: dict(map="td_map_forest_17",
            # Follow the two painted forest roads. The old lower spline cut
            # upward through the waterfall basin instead of staying on dirt.
            paths=[[(55, 190), (250, 175), (430, 225), (520, 300), (700, 350),
                    (900, 340), (1080, 390), (1240, 500), (1390, 510),
                    (1550, 480), (1810, 475)],
                [(55, 760), (250, 760), (430, 850), (650, 875), (850, 810),
                    (1050, 720), (1220, 620), (1370, 500), (1810, 475)]],
            # The painted lower trail and surrounding water leave no honest
            # room for another site here. Keep eight usable land sites instead
            # of forcing extra markers onto the road or into the river.
            sites=[(320, 455), (515, 500), (785, 120), (1010, 540), (1420, 235),
                (330, 600), (1240, 805), (1580, 665)],
            site_path_clearance=120.0),
        18: dict(map="td_map_forest_18",
            paths=[[(80, 120), (330, 135), (540, 225), (720, 175), (930, 275),
                (1160, 420), (1810, 430)],
                [(80, 500), (370, 510), (650, 545), (920, 510), (1160, 440), (1810, 430)],
                [(80, 860), (330, 825), (560, 750), (790, 785), (1010, 700),
                (1160, 470), (1810, 430)]],
            # Sites follow the player's marked ruin platforms instead of
            # covering the three enemy roads.
            sites=[(300, 430), (550, 430), (930, 410), (1235, 220), (1430, 260),
                (260, 675), (445, 650), (595, 965), (1010, 740), (1640, 815)]),
        19: dict(map="td_map_forest_19",
            # Keep both armies on the painted moonlit roads. They remain
            # separate until the final approach instead of cutting through
            # the blue marsh and piling up in the centre of the map.
            paths=[[(55, 190), (250, 250), (480, 285), (700, 340), (900, 405),
                (1060, 480), (1210, 520), (1810, 520)],
                [(55, 790), (260, 745), (500, 680), (720, 610), (920, 560),
                (1080, 525), (1210, 520), (1810, 520)]],
            sites=[(250, 430), (500, 190), (720, 225), (980, 315), (1370, 330),
                (270, 615), (520, 870), (780, 835), (1080, 760), (1510, 735)]),
        20: dict(map="td_map_forest_20",
            paths=[[(55, 105), (330, 150), (520, 300), (760, 420), (980, 515), (1810, 515)],
                [(55, 520), (340, 535), (610, 555), (790, 520), (980, 515), (1810, 515)],
                [(55, 875), (330, 830), (560, 735), (790, 650), (980, 525), (1810, 515)]],
            # The seventh marker used to sit directly on the broad middle
            # road. Keep it on the isolated upper branch platform instead.
            sites=[(250, 340), (490, 420), (710, 205), (960, 300), (1370, 315),
                (250, 700), (805, 350), (720, 900), (1030, 790), (1490, 735)]),
        21: dict(map="td_map_orc_21",
            paths=[[(35, 390), (105, 520), (300, 575), (520, 560),
                (735, 490), (930, 495), (1120, 560), (1390, 610),
                (1610, 535), (1780, 395)]],
            # Six earthen arenas are visibly fenced off from the road.  The
            # added lower-left site gives the player one more useful tower
            # without placing a build marker on the marching route.
            sites=[(695, 298), (1030, 250), (1332, 344),
                (460, 760), (792, 712), (1447, 803)],
            site_path_clearance=108.0),
        22: dict(map="td_map_orc_22",
            paths=[[(35, 155), (265, 230), (470, 202), (610, 173),
                    (860, 178), (1170, 242), (1285, 368), (1380, 460),
                    (1550, 540), (1780, 574)],
                [(35, 842), (255, 815), (480, 838), (745, 918),
                    (975, 862), (1205, 746), (1380, 598), (1550, 540),
                    (1780, 574)]],
            sites=[(505, 109), (918, 132), (1226, 158), (218, 344), (1464, 344),
                (201, 631), (1584, 711), (551, 970), (976, 998), (1320, 930)],
            site_path_clearance=48.0),
        23: dict(map="td_map_orc_23",
            # Three hand-traced road centrelines.  In particular, the lower
            # route now bends around the round basalt arenas instead of
            # cutting through their centres and deleting valid build sites.
            paths=[[(25, 92), (145, 102), (235, 215), (375, 270),
                    (520, 250), (700, 165), (810, 162), (880, 218),
                    (945, 325), (1125, 410), (1260, 470), (1410, 520),
                    (1580, 520), (1710, 492), (1780, 500)],
                [(25, 470), (170, 465), (270, 505), (325, 572),
                    (435, 608), (550, 608), (670, 562), (800, 515),
                    (925, 515), (1050, 535), (1175, 575), (1290, 590),
                    (1385, 552), (1450, 512), (1600, 495), (1780, 500)],
                [(25, 948), (195, 872), (365, 858), (520, 924),
                    (675, 975), (755, 940), (835, 838), (938, 780),
                    (1062, 758), (1178, 700), (1258, 620), (1350, 552),
                    (1462, 507), (1600, 495), (1780, 500)]],
            # The twelve candidates below are the exact centres of the twelve
            # painted basalt arenas.  The player restores nine before battle.
            sites=[(502, 199), (705, 110), (1113, 231), (1481, 291),
                (729, 383), (587, 495), (975, 519), (1211, 586),
                (678, 744), (815, 806), (1200, 833), (963, 942)]),
        24: dict(map="td_map_orc_24",
            paths=[[(25, 95), (225, 195), (460, 320), (645, 470),
                    (760, 585), (980, 625), (1260, 650), (1580, 625),
                    (1780, 620)],
                [(25, 930), (205, 815), (390, 755), (575, 690),
                    (680, 590), (980, 625), (1260, 650), (1580, 625),
                    (1780, 620)]],
            # Five painted circles plus four stable pieces of high ground.
            # None intersects either enemy road, so this late chapter no
            # longer becomes harder merely because it offers too few towers.
            sites=[(934, 135), (757, 313), (1517, 448), (239, 599),
                (542, 891), (1235, 190), (1110, 820), (1460, 825),
                (900, 920)]),
        25: dict(map="td_map_final_25",
            # The finale uses one enormous straight avenue. Its single site is
            # aligned with the lone stone foundation painted above the road.
            paths=[[(20, 540), (1810, 540)]],
            sites=[(960, 238)]),
        26: dict(map="td_map_vampire_26",
            paths=[[(23, 584), (155, 581), (287, 581), (367, 582), (408, 582),
                (442, 570), (474, 557), (508, 528), (541, 496), (570, 467),
                (597, 445), (632, 420), (666, 412), (705, 398), (744, 399),
                (779, 410), (815, 425), (847, 449), (881, 480), (911, 513),
                (937, 543), (968, 581), (1006, 611), (1052, 631), (1093, 654),
                (1144, 666), (1194, 674), (1234, 677), (1275, 669), (1322, 655),
                (1368, 631), (1412, 609), (1456, 604), (1499, 591), (1544, 589),
                (1596, 588), (1650, 596), (1689, 595), (1719, 598)]],
            sites=[(531, 263), (840, 309), (1074, 255), (1358, 344),
                (314, 459), (731, 563), (421, 710), (714, 771),
                (989, 749), (1535, 722)],
            site_path_clearance=96.0),
        27: dict(map="td_map_vampire_27",
            paths=[[(30, 82), (230, 180), (460, 250), (700, 345),
                    (900, 455), (1160, 520), (1400, 530), (1810, 530)],
                [(30, 930), (230, 820), (460, 690), (700, 625),
                    (930, 555), (1160, 520), (1400, 530), (1810, 530)]],
            sites=[(571, 184), (913, 198), (1259, 190), (457, 506),
                (1173, 395), (554, 834), (903, 895), (1200, 698),
                (1309, 864)],
            site_path_clearance=88.0),
        28: dict(map="td_map_vampire_28",
            paths=[[(25, 180), (260, 220), (490, 180), (720, 190),
                    (940, 290), (1135, 455), (1340, 525), (1810, 525)],
                [(25, 525), (280, 525), (560, 520), (790, 585),
                    (990, 650), (1160, 590), (1340, 525), (1810, 525)]],
            sites=[(1189, 165), (384, 424), (767, 355),
                (976, 512), (1474, 389), (312, 762), (665, 728),
                (566, 922), (1043, 873), (1474, 700)],
            site_path_clearance=84.0),
        29: dict(map="td_map_vampire_29",
            paths=[[(25, 155), (250, 250), (520, 330), (750, 465),
                    (960, 525), (1180, 525), (1450, 525), (1810, 525)],
                [(25, 895), (240, 760), (500, 650), (750, 565),
                    (960, 525), (1180, 525), (1450, 525), (1810, 525)]],
            sites=[(674, 198), (1273, 198), (1061, 329), (1454, 336),
                (249, 493), (568, 531), (1053, 698), (1463, 698),
                (642, 858), (1240, 851)],
            site_path_clearance=90.0),
        30: dict(map="td_map_vampire_30",
            paths=[
                [(20, 140), (300, 195), (520, 220), (625, 315),
                    (900, 365), (1085, 445), (1190, 530), (1500, 530), (1810, 530)],
                [(20, 520), (420, 520), (570, 570), (630, 690),
                    (900, 745), (1040, 690), (1190, 530), (1500, 530), (1810, 530)],
                [(20, 840), (430, 840), (590, 790), (820, 790),
                    (1035, 745), (1120, 650), (1190, 530), (1500, 530), (1810, 530)],
            ],
            sites=[(766, 204), (1069, 218), (1382, 302), (748, 449),
                (963, 532), (744, 633), (1433, 716), (793, 854), (1113, 861)],
            site_path_clearance=60.0),
    }
    TD_LATE_NAMES = {
        6: _("第六章：黃沙前哨"), 7: _("第七章：風蝕古道"), 8: _("第八章：赤日峽口"),
        9: _("第九章：獅群荒原"), 10: _("第十章：赤金帝城之影"),
        11: _("第十一章：冰原入口"), 12: _("第十二章：霜風裂谷"), 13: _("第十三章：極夜道路"),
        14: _("第十四章：熊甲堡前"), 15: _("第十五章：絕地冰城"),
        16: _("第十六章：翠境邊界"), 17: _("第十七章：深林雙徑"),
        18: _("第十八章：白石遺跡"), 19: _("第十九章：月影樹海"),
        20: _("第二十章：世界樹王庭"),
        21: _("第二十一章：斷牙邊境"), 22: _("第二十二章：慶典灰燼"),
        23: _("第二十三章：黑岩借刀局"), 24: _("第二十四章：萬魂歸筆"),
        25: _("第二十五章：白晝霸星"),
        26: _("第二十六章：夜雨咖啡路"), 27: _("第二十七章：深焙的鐵鏽味"),
        28: _("第二十八章：黑書與迷香"), 29: _("第二十九章：雙刃夜行"),
        30: _("第三十章：醇血與硝煙的卡菲莊園"),
    }
    for td_chapter in range(6, 31):
        td_desert = td_chapter <= 10
        td_layout = TD_LATE_LAYOUTS[td_chapter]
        TD_LEVELS[td_chapter] = dict(
            name=TD_LATE_NAMES[td_chapter], map=td_layout["map"],
            start_gold=365 + (td_chapter - 6) * 21, gate_hp=5,
            max_waves=8 + (td_chapter - 6) // 2, allowed=["arrow", "barracks", "magic", "cannon"],
            star_gold=260 + (td_chapter - 5) * 18,
            paths=td_layout["paths"], sites=td_layout["sites"],
            site_path_clearance=td_layout.get("site_path_clearance", 0.0),
            spawn_interval=max(0.34, 0.44 - (td_chapter - 6) * 0.006))
    # Each new regional campaign restarts with a shorter, readable curve.
    # The half-orc arc opens at ten waves and grows gradually instead of
    # inheriting the forest finale's fifteen-wave marathon.
    for td_chapter, td_waves in ((21, 10), (22, 10), (23, 11), (24, 12)):
        TD_LEVELS[td_chapter]["max_waves"] = td_waves
    for td_chapter, td_waves in ((26, 10), (27, 10), (28, 11), (29, 11), (30, 12)):
        TD_LEVELS[td_chapter]["max_waves"] = td_waves
        TD_LEVELS[td_chapter]["start_gold"] = 790 + (td_chapter - 26) * 35
        TD_LEVELS[td_chapter]["star_gold"] = 390 + (td_chapter - 26) * 20
        TD_LEVELS[td_chapter]["spawn_interval"] = 0.34
    for td_chapter in tuple(range(4, 25)) + tuple(range(26, 30)):
        TD_LEVELS[td_chapter].update(
            bounty_factor=0.82 if td_chapter <= 24 else 0.90,
            early_bonus_factor=0.60, carry_divisor=25)
    TD_LEVELS[29].update(enemy_health_scale=0.82, boss_health_scale=0.46)
    TD_LEVELS[30]["boss_health_scale"] = 0.58
    TD_LEVELS[26].update(start_gold=345, bounty_factor=0.40, carry_divisor=8,
        opening_health_scale=0.25, enemy_health_scale=0.55, spawn_interval=0.53,
        world_scale=0.82, route_geometry_revision=7, site_geometry_revision=10,
        lane_spacing=18, site_relocations={
            (840, 309): (846, 306),
            (1358, 344): (1362, 357),
            (314, 459): (335, 466),
            (731, 563): (737, 539),
            (989, 749): (991, 749),
            (1535, 722): (1538, 732),
        })
    # Chapter 25 is a scripted one-enemy last stand, not a normal regional map.
    # One platform and 200 starting gold are intentional.
    TD_LEVELS[25]["max_waves"] = 1
    TD_LEVELS[25]["start_gold"] = 200
    TD_LEVELS[25]["star_gold"] = 0
    TD_LEVELS[25]["spawn_interval"] = 0.60
    TD_LAST_CHAPTER = 30
    TD_LEVEL_NAMES_EN = {
        1: "Chapter 1: Grassland Road", 2: "Chapter 2: Woodland Spiral",
        3: "Chapter 3: Twin-Route Ambush", 4: "Chapter 4: Greenfield Corridor",
        5: "Chapter 5: Three-Way Showdown", 6: "Chapter 6: Desert Outpost",
        7: "Chapter 7: Windworn Road", 8: "Chapter 8: Red Sun Pass",
        9: "Chapter 9: Lionwild", 10: "Chapter 10: Shadow of the Scarlet-Gold City",
        11: "Chapter 11: Threshold of the Icefields", 12: "Chapter 12: Frostwind Rift",
        13: "Chapter 13: Polar-Night Road", 14: "Chapter 14: Before Bear-Armor Hold",
        15: "Chapter 15: Absolute Ice City", 16: "Chapter 16: Verdant Frontier",
        17: "Chapter 17: Deepwood Twin Paths", 18: "Chapter 18: White-Stone Ruins",
        19: "Chapter 19: Moonshadow Forest", 20: "Chapter 20: Court of the World Tree",
        21: "Chapter 21: Broken-Tusk Border", 22: "Chapter 22: Ashes of the Festival",
        23: "Chapter 23: The Blackrock Borrowed-Blade Plot",
        24: "Chapter 24: Ten Thousand Souls Return to the Brush",
        25: "Chapter 25: Daylight Imperial Star", 26: "Chapter 26: Night-Rain Coffee Road",
        27: "Chapter 27: Rust Beneath the Dark Roast",
        28: "Chapter 28: Black Grimoire and Bewitching Incense",
        29: "Chapter 29: Twin Blades in the Night",
        30: "Chapter 30: Blood Vintage and Gun Smoke at the Khafi Estate",
    }

    TD_CAMPAIGN_ARC_NAMES = {
        1: (_("八國叩關"), "Eight Nations at the Gates"),
        2: (_("瀚海孤刃"), "The Blade of the Sand Sea"),
        3: (_("凜冬問戰"), "The Winter Challenger"),
        4: (_("腐根迷局"), "The Blight Beneath the Roots"),
        5: (_("灰燼借刀"), "The Borrowed Blade of Ash"),
        6: (_("醇血硝煙"), "Blood Vintage and Gun Smoke"),
    }

    TD_CAMPAIGN_ARC_ATTACKERS = {
        1: (_("蒼狼蠻朝、裂谷墨國、擎天岳國、大澤楚國"), "Canglang, Rift-Mo, Qingtian and Great Marsh"),
        2: (_("瀚海沙皇國"), "Sandsea Tsardom"),
        3: (_("凜冬雪國"), "Winter Kingdom"),
        4: (_("精靈王庭"), "Elven Royal Court"),
        5: (_("斷牙半獸人部族（受魔族煽動）"), "Broken-Tusk Orc Clans (manipulated by demons)"),
        6: (_("卡菲吸血鬼領"), "Khafi Vampire Domain"),
    }

    TD_CAMPAIGN_STAGE_LABELS = {
        1: _("第一關"), 2: _("第二關"), 3: _("第三關"), 4: _("第四關"), 5: _("第五關"),
        6: "第六關", 7: "第七關", 8: "第八關", 9: "第九關", 10: "第十關",
    }

    def td_campaign_arc(stage):
        return max(1, min(td_campaign_arc_count(), (int(stage) - 1) // 5 + 1))

    TD_CAMPAIGN_BOOK_TITLES = {
        1: ("八國叩關與赤金城", "Eight Nations and the Scarlet-Gold City"),
        2: ("雪國與世界樹", "The Winter Kingdom and the World Tree"),
        3: ("父子離別與卡菲條約", "The Emperor's Farewell and the Khafi Treaty"),
        4: ("日出前的名冊", "The Register Before Dawn"),
    }

    def td_campaign_stage_in_arc(stage):
        return (int(stage) - 1) % 10 + 1

    def td_campaign_arc_count():
        return (TD_LAST_CHAPTER + 4) // 5

    def td_campaign_available_arc_count():
        """Reveal only arcs the player has actually reached."""
        return min(td_campaign_arc_count(), td_campaign_arc(td_unlocked_chapter))

    def td_campaign_arc_heading(arc):
        arc = max(1, min(td_campaign_arc_count(), int(arc)))
        chapter = (arc + 1) // 2
        book_name = TD_CAMPAIGN_BOOK_TITLES[chapter][1 if td_is_english() else 0]
        return td_ui("第 %d 章・%s", "Chapter %d - %s") % (chapter, book_name)

    def td_campaign_segment_heading(arc):
        side = td_ui("上篇", "Part I") if arc % 2 else td_ui("下篇", "Part II")
        name = TD_CAMPAIGN_ARC_NAMES[arc][1 if td_is_english() else 0]
        return "%s・%s" % (side, name) if not td_is_english() else "%s - %s" % (side, name)

    def td_campaign_arc_attacker_text(arc):
        arc = max(1, min(td_campaign_arc_count(), int(arc)))
        attacker = TD_CAMPAIGN_ARC_ATTACKERS[arc][1 if td_is_english() else 0]
        if td_is_english():
            return "Primary invading force: %s" % attacker
        return _("主要進攻國家：%s") % attacker

    def td_campaign_menu_stage_name(stage, revealed=True):
        part = td_campaign_stage_in_arc(stage)
        subtitle = td_level_subtitle(stage, td_is_english()) if revealed else td_ui("？？？", "???")
        if td_is_english():
            return "Stage %d: %s" % (part, subtitle)
        return "%s：%s" % (TD_CAMPAIGN_STAGE_LABELS[part], subtitle)

    def td_level_subtitle(stage, english=False):
        source = TD_LEVEL_NAMES_EN.get(stage, "") if english else TD_LEVELS[stage]["name"]
        for separator in ("：", ":"):
            if separator in source:
                return source.split(separator, 1)[1].strip()
        return source

    def td_stage_display_name(stage, compact=False):
        arc = (stage - 1) // 10 + 1
        part = td_campaign_stage_in_arc(stage)
        if td_is_english():
            prefix = "Ch.%d-%d" if compact else "Chapter %d - Stage %d"
            return (prefix % (arc, part)) + ": " + td_level_subtitle(stage, True)
        prefix = _("第%d章・%d關") if compact else _("第%d章・第%d關")
        return (prefix % (arc, part)) + "：" + td_level_subtitle(stage, False)

    # Endless Mode owns a hand-authored battlefield. It deliberately does not
    # borrow chapter 15's art, routes, or build sites.
    TD_ENDLESS_LEVEL = dict(
        name=_("無盡戰線・風暴界垣"), map="td_map_endless_frontier",
        start_gold=1280, gate_hp=5, max_waves=999999,
        allowed=["arrow", "barracks", "magic", "cannon"], star_gold=0,
        paths=[
            [(18, 118), (242, 108), (470, 116), (688, 174), (916, 182),
             (1128, 214), (1290, 332), (1428, 470), (1580, 540), (1815, 540)],
            [(18, 520), (255, 520), (476, 520), (700, 475), (915, 510),
             (1138, 478), (1340, 486), (1580, 540), (1815, 540)],
            [(18, 822), (242, 822), (468, 816), (688, 760), (905, 770),
             (1095, 792), (1270, 700), (1428, 606), (1580, 540), (1815, 540)],
        ],
        sites=[
            (505, 112), (729, 211), (1088, 114), (1410, 233),
            (408, 403), (959, 407), (717, 541), (1174, 542),
            (507, 718), (874, 709), (1278, 773), (669, 893),
        ],
        site_path_clearance=0.0, spawn_interval=0.34)

    TD_BOSS_ROSTER = {
        "warlord": dict(name=_("黑鋼統帥"), unlock=5, image="td_enemy_boss_warlord",
            attack_images=("td_boss_warlord_attack_1", "td_boss_warlord_attack_2"),
            hp_factor=2.0, damage_factor=1.0, speed=176, range=205, zoom=0.096, target_count=1),
        "desert_princess": dict(name=_("赤金郡主"), unlock=10, image="td_enemy_boss_desert_princess",
            attack_images=("td_boss_princess_attack_1", "td_boss_princess_attack_2"),
            hp_factor=2.15, damage_factor=1.40, speed=194, range=215, zoom=0.083, target_count=2),
        "shadow_general": dict(name=_("影鎧大將・魘刃"), unlock=15, image="td_story_enemy_calm",
            attack_images=("td_boss_shadow_attack_1", "td_boss_shadow_attack_2"),
            hp_factor=2.35, damage_factor=3.50, speed=184, range=220, zoom=0.132, target_count=2),
        "crown_prince": dict(name=_("九霄臨淵"), unlock=25, image="td_story_hero_determined",
            attack_images=("td_story_hero_neutral", "td_story_hero_determined"),
            hp_factor=2.65, damage_factor=1.62, speed=206, range=235, zoom=0.069, target_count=2),
        "elizabeth": dict(name=_("伊莉莎白"), unlock=30, image="td_vampire_elizabeth",
            attack_images=("td_vampire_elizabeth_attack_1", "td_vampire_elizabeth_attack_2"),
            hp_factor=2.45, damage_factor=1.58, speed=198, range=238, zoom=0.066,
            target_count=2),
        "lilith": dict(name=_("莉莉絲"), unlock=28, image="td_vampire_lilith",
            attack_images=("td_vampire_lilith_attack",),
            hp_factor=1.0, damage_factor=1.0, speed=0, range=0, zoom=0.075,
            target_count=1, story_only=True),
        "carmilla": dict(name=_("卡蜜拉"), unlock=29, image="td_vampire_carmilla",
            attack_images=("td_vampire_carmilla_attack_1", "td_vampire_carmilla_attack_2"),
            hp_factor=1.0, damage_factor=1.0, speed=0, range=0, zoom=0.075,
            target_count=1, story_only=True),
        "possessed_emperor": dict(name=_("附身先帝・九霄鎮嶽"), unlock=25,
            image="td_enemy_boss_possessed_emperor", attack_images=(),
            hp_factor=1.0, damage_factor=1.0, speed=0, range=0, zoom=0.105,
            target_count=1, story_only=True),
    }
    TD_BOSS_SLOTS = ("warlord", "desert_princess", "shadow_general", "crown_prince", "elizabeth")

    def td_boss_allowed_in_chapter(boss_key, chapter):
        """A boss cannot fight its enemy self or replace Lin-Yuan in the finale."""
        if boss_key not in TD_BOSS_ROSTER or TD_BOSS_ROSTER[boss_key].get("story_only", False):
            return False
        if int(chapter) == 25 and boss_key == "crown_prince":
            return False
        return int(TD_BOSS_ROSTER[boss_key]["unlock"]) != int(chapter)

    # Boss story scenes and chapter briefings live in td_story_bosses.rpy
    # and td_story_chapters.rpy. Their public names remain unchanged.

    def td_distance(a, b):
        return math.hypot(a[0] - b[0], a[1] - b[1])

    def td_level4_blueprint_item_key(chapter):
        return "level4_blueprint_%d" % int(chapter)

    def td_level4_blueprint_chapter(key):
        prefix = "level4_blueprint_"
        if not isinstance(key, str) or not key.startswith(prefix):
            return None
        try:
            chapter = int(key[len(prefix):])
        except (TypeError, ValueError):
            return None
        return chapter if chapter in TD_LEVEL4_BLUEPRINTS else None

    def td_level4_tower_unlocked(kind):
        return bool(td_engineering_ready() and td_meta_level(kind) >= 8 and kind in td_level4_tower_unlocks)

    def td_blueprint_name_for_chapter(chapter):
        if chapter == 3:
            return td_l10n("魔法台製作圖紙")
        if chapter == 4:
            return td_l10n("大砲塔製作圖紙")
        spec = TD_LEVEL4_BLUEPRINTS.get(chapter)
        return td_l10n(spec["name"]) if spec is not None else td_l10n("未知圖紙")

    def td_chapter_has_blueprint_thief(chapter):
        return chapter in TD_BLUEPRINT_THIEF_CHAPTERS

    def td_blueprint_thief_should_spawn(chapter):
        if chapter in (3, 4):
            return True
        return bool(chapter in TD_LEVEL4_BLUEPRINTS and
            not td_level4_blueprints_claimed.get(chapter, False))

    def td_level4_blueprint_status(chapter):
        spec = TD_LEVEL4_BLUEPRINTS.get(chapter)
        if spec is None:
            return None
        if not td_level4_blueprints_claimed.get(chapter, False):
            return td_l10n("%s：未取得") % td_l10n(spec["name"])
        if td_level4_blueprint_inventory.get(chapter, False):
            return td_l10n("%s：已取得・未使用") % td_l10n(spec["name"])
        assigned_kind = next((kind for kind, source in td_level4_tower_unlocks.items()
            if source == chapter), None)
        if assigned_kind is not None:
            return td_l10n("%s：已用於%s") % (td_l10n(spec["name"]), td_tower_label(assigned_kind))
        return td_l10n("%s：已取得") % td_l10n(spec["name"])

    def td_use_level4_blueprint(chapter, kind):
        """Research only this paper's fixed tower family, in order."""
        global td_item_detail_key, td_blueprint_use_chapter
        spec = TD_LEVEL4_BLUEPRINTS.get(chapter)
        if (spec is None or kind not in ("arrow", "barracks", "magic", "cannon") or
                not td_level4_blueprint_inventory.get(chapter, False)):
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
            return False
        if not td_blueprint_research_ready(chapter, kind):
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
            return False
        td_level4_tower_unlocks[kind] = chapter
        td_level4_blueprint_inventory[chapter] = False
        td_item_detail_key = "overlord_seal"
        td_blueprint_use_chapter = None
        td_play_sfx("blueprint_unlock", "td_event", cooldown=0.20, volume=0.95)
        renpy.restart_interaction()
        return True

    def td_path_lengths(points):
        lengths = []
        total = 0.0
        for i in range(len(points) - 1):
            segment = td_distance(points[i], points[i + 1])
            lengths.append(segment)
            total += segment
        return lengths, total

    def td_point_on_path(points, lengths, distance):
        if distance <= 0:
            return points[0]
        remaining = distance
        for i, segment in enumerate(lengths):
            if remaining <= segment:
                x1, y1 = points[i]
                x2, y2 = points[i + 1]
                t = remaining / segment
                return (x1 + (x2 - x1) * t, y1 + (y2 - y1) * t)
            remaining -= segment
        return points[-1]

    def td_path_segment_at(lengths, distance):
        remaining = max(0.0, distance)
        for index, segment in enumerate(lengths):
            if remaining <= segment or index == len(lengths) - 1:
                return index, min(segment, remaining)
            remaining -= segment

    def td_point_and_tangent_on_path(points, lengths, distance):
        index, remaining = td_path_segment_at(lengths, distance)
        x1, y1 = points[index]
        x2, y2 = points[index + 1]
        segment = max(0.001, lengths[index])
        t = max(0.0, min(1.0, remaining / segment))
        tx = (x2 - x1) / segment
        ty = (y2 - y1) / segment
        return (x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, tx, ty)

    def td_segment_normal(points, lengths, index):
        x1, y1 = points[index]
        x2, y2 = points[index + 1]
        segment = max(0.001, lengths[index])
        return (y1 - y2) / segment, (x2 - x1) / segment

    def td_point_on_lane(points, lengths, distance, offset):
        """Keep continuous lanes across bends and converge at both endpoints."""
        index, along = td_path_segment_at(lengths, distance)
        nx, ny = td_segment_normal(points, lengths, index)
        x = points[index][0] + along * ny
        y = points[index][1] - along * nx
        if not offset:
            return x, y
        segment = lengths[index]
        blend_distance = min(70.0, segment * 0.5)
        if along < blend_distance:
            neighbor, weight = index - 1, 1.0 - along / blend_distance
        elif segment - along < blend_distance:
            neighbor, weight = index + 1, 1.0 - (segment - along) / blend_distance
        else:
            return x + offset * nx, y + offset * ny
        if 0 <= neighbor < len(lengths):
            other_x, other_y = td_segment_normal(points, lengths, neighbor)
            nx += (other_x - nx) * weight * 0.5
            ny += (other_y - ny) * weight * 0.5
        else:
            nx *= 1.0 - weight
            ny *= 1.0 - weight
        return x + offset * nx, y + offset * ny

    def td_point_in_radius(cx, cy, x, y, radius):
        return (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2 + 0.000001

    def td_limit_to_radius(cx, cy, x, y, radius):
        distance = math.hypot(x - cx, y - cy)
        if distance <= radius:
            return x, y
        scale = radius / distance
        return cx + (x - cx) * scale, cy + (y - cy) * scale

    def td_closest_path_distance(points, lengths, x, y):
        best = None
        walked = 0.0
        for i, segment in enumerate(lengths):
            x1, y1 = points[i]
            x2, y2 = points[i + 1]
            vx = x2 - x1
            vy = y2 - y1
            length_sq = max(0.001, vx * vx + vy * vy)
            t = max(0.0, min(1.0, ((x - x1) * vx + (y - y1) * vy) / length_sq))
            px = x1 + vx * t
            py = y1 + vy * t
            separation = td_distance((x, y), (px, py))
            candidate = (separation, walked + segment * t)
            if best is None or candidate[0] < best[0]:
                best = candidate
            walked += segment
        return best

    def td_interleave_groups(groups):
        queue = []
        groups = [list(group) for group in groups if group]
        while groups:
            next_groups = []
            for group in groups:
                if group:
                    queue.append(group.pop(0))
                if group:
                    next_groups.append(group)
            groups = next_groups
        return queue

    def td_spawn_in_batches(queue):
        result = []
        sizes = [3, 4, 4]
        offset = 0
        batch_index = 0
        while offset < len(queue):
            size = sizes[batch_index % len(sizes)]
            result.extend(queue[offset:offset + size])
            offset += size
            if offset < len(queue):
                result.append(None)
            batch_index += 1
        return result

    TD_SPECIALIZATIONS = {
        "arrow": [
            ("triple", _("三連弩"), _("三目齊射・每發 0.8 倍")),
            ("sniper", _("鷹眼狙擊"), _("長射程・快速單發・優先射擊飛兵")),
            ("piercing", _("破城穿甲"), _("巨力穿甲")),
        ],
        "cannon": [
            ("ice", _("寒冰雙砲"), _("雙目凍擊")),
            ("lightning", _("雷霆巨砲"), _("傷害 2.2 倍")),
            ("tar", _("焦油砲台"), _("速度降為 0.6 倍")),
        ],
        "magic": [
            ("arcane", _("奧術核心"), _("單體奧術")),
            ("chain", _("連鎖法陣"), _("三目連鎖")),
            ("stasis", _("時滯封印"), _("短暫定身")),
        ],
    }

    # Instructor dialogue lives in td_story_guides.rpy.

    def td_specialization_info(kind, key):
        for item in TD_SPECIALIZATIONS.get(kind, []):
            if item[0] == key:
                return item
        return (key, key, "")


