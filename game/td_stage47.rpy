image td_map_lower_shoal = "images/tower_defence/level_47_lower_shoal.png"

init 2 python:
    TD_LOWER_SHOAL_APPROACH = [
        (18, 531), (95, 535), (173, 542), (253, 551), (327, 552),
        (402, 547), (465, 535), (513, 514), (560, 484), (605, 449),
        (651, 425), (698, 409), (746, 399), (808, 397), (869, 397),
        (920, 399), (945, 403),
    ]
    TD_LEVELS[47] = dict(
        name="下灘的押秤人", map="td_map_lower_shoal", start_gold=390, gate_hp=4,
        south_gate_hp=4, max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=280,
        paths=[
            TD_LOWER_SHOAL_APPROACH + [
                (978, 375), (1016, 357), (1058, 327), (1089, 294), (1118, 264),
                (1152, 238), (1192, 218), (1240, 209), (1300, 210), (1355, 218),
                (1417, 228), (1491, 235), (1564, 244), (1631, 254), (1688, 274), (1735, 282),
            ],
            TD_LOWER_SHOAL_APPROACH + [
                (975, 436), (1006, 464), (1040, 487), (1081, 505), (1120, 526),
                (1149, 554), (1176, 589), (1201, 622), (1238, 648), (1278, 666),
                (1324, 679), (1385, 687), (1454, 687), (1525, 683), (1596, 678),
                (1656, 682), (1688, 693), (1711, 699), (1758, 693),
            ],
        ],
        sites=[(340, 396), (637, 615), (850, 540), (1223, 367), (1456, 549), (1554, 378)],
        tower_menu_position=(950, 923),
        stone_foundations=True, site_path_clearance=120, lane_spacing=15,
        world_scale=0.82, follow_path_facing=True,
        route_names=(("秤房路", "Weighhouse Road"), ("泊船路", "Landing Road")),
        gate_names=(("秤房", "Weighhouse"), ("泊船處", "Landing")),
        route_entry_markers=((0, 164, 578), (1, 164, 616)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((0, 5), (4, 0), (0, 6), (5, 0), (0, 0), (0, 7), (6, 0), (2, 0), (0, 0)),
        spawn_interval=0.54, battle_music="market", bounty_factor=0.73,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.43, enemy_health_scale=0.62,
        briefing="td_lower_shoal_briefing", aftermath="td_lower_shoal_aftermath",
        route_waves=(
            (("ground", "grass_spearman", "sword", "ground"),
             ("ground", "sword", "ground")),
            (("ice_halberdier", "ground", "sword", "ground"),
             ("ground", "desert_lancer", "sword", "steppe_archer", "ground")),
            (("flying", "sword", "steppe_archer", "ice_halberdier", "ground"),
             ("ground", "sword", "desert_lancer", "flying", "ground", "sword")),
            (("orc_boar_rider", "ice_halberdier", "flying", "sand_warlock", "sword"),
             ("ground", "grass_spearman", "sword", "sand_warlock", "ground", "sword")),
            (("ice_halberdier", "flying", "sword", "flying", "steppe_archer", "ground"),
             ("orc_boar_rider", "desert_lancer", "flying", "sword", "ground", "sand_warlock")),
            (("orc_colossus", "ground", "ice_halberdier", "ground", "sand_warlock", "sword"),
             ("desert_lancer", "flying", "sword", "desert_lancer", "flying", "steppe_archer", "ground")),
            (("desert_lancer", "flying", "sand_warlock", "sword", "orc_boar_rider", "ice_halberdier", "sword"),
             ("ice_halberdier", "ground", "flying", "grass_spearman", "ground", "ice_halberdier", "sword")),
            (("ice_halberdier", "orc_boar_rider", "ground", "sword", "sand_warlock", "flying", "sword"),
             ("flying", "desert_lancer", "flying", "desert_lancer", "sword", "ground", "orc_boar_rider")),
            (("orc_colossus", "sand_warlock", "ice_halberdier", "flying", "sword", "flying", "steppe_archer", "sword"),
             ("flying", "desert_lancer", "orc_boar_rider", "sword", "flying", "desert_lancer", "ice_halberdier", "sand_warlock")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[47] = "The Lower Shoal Weigher"
    TD_MAP_SURVEYS[47] = (
        _("下灘"), _("卸貨長堤、秤房與泊船處"),
        _("敵軍共用西側長堤，在岔口分往秤房與泊船處。"),
        _("兩處耐久分開計算。先用長堤削弱兩路，再留火力守住各自的末段。"))

label td_lower_shoal_briefing:
    call td_story_line(td_game.map_image, _("鴉"), _("站上的簿子寫四號船三更到。你是在這裡過的秤？"),
        "td_story_hero_determined", "td_story_crow", "right", _("下灘的押秤人"))
    call td_story_line(td_game.map_image, _("押秤人"), _("過了兩次。第二次抬的是濕石頭。人家照付，我也收了。"),
        None, None, "narrator", _("下灘的押秤人"))
    call td_story_line(td_game.map_image, _("鴉"), _("石頭上了哪條船？"),
        "td_story_hero_determined", "td_story_crow", "right", _("下灘的押秤人"))
    call td_story_line(td_game.map_image, _("押秤人"), _("泊位上還留著綁過貨的繩。兩張秤單在我桌下。你看，昨晚付錢的人又來了。"),
        None, None, "narrator", _("下灘的押秤人"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("進秤房，把門閂上。鴉，帶一隊下去看住泊位，我留在岔口。"),
        "td_story_hero_determined", "td_story_crow", "left", _("下灘的押秤人"))
    return

label td_lower_shoal_aftermath:
    call td_story_line(td_game.map_image, _("押秤人"), _("你真留了人守我。第二張在這。收的錢我拿回去，還給得成嗎？"),
        None, None, "narrator", _("下灘的押秤人"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("先把秤單給鴉。錢等你能走出這扇門再說。"),
        "td_story_hero_determined", "td_story_crow", "left", _("下灘的押秤人"))
    call td_story_line(td_game.map_image, _("鴉"), _("石頭那張有渡口的救濟印。貨繩上的藍漆也沾到單角。你還記得誰驗這艘？"),
        "td_story_hero_determined", "td_story_crow", "right", _("下灘的押秤人"), cue="document")
    call td_story_line(td_game.map_image, _("押秤人"), _("拿藍漆的船都到上閘換繩。你趁放水前去，守閘的還認得那條船。"),
        None, None, "narrator", _("下灘的押秤人"))
    jump start
