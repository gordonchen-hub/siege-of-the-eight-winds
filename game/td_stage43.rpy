image td_map_salt_weighhouse = "images/tower_defence/level_43_salt_weighhouse.png"

init 2 python:
    TD_LEVELS[43] = dict(
        name="鹽市秤房", map="td_map_salt_weighhouse", start_gold=920, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=650,
        paths=[[
            (28, 321), (138, 321), (247, 319), (340, 318), (400, 321),
            (447, 332), (486, 357), (513, 390), (526, 428), (535, 474),
            (545, 520), (565, 560), (596, 592), (640, 617), (703, 643),
            (768, 665), (834, 687), (893, 704), (951, 710), (1009, 706),
            (1056, 691), (1098, 669), (1130, 640), (1156, 603), (1176, 559),
            (1193, 513), (1213, 468), (1236, 429), (1263, 395), (1298, 372),
            (1340, 356), (1386, 349), (1434, 351), (1481, 359), (1530, 373),
            (1576, 391), (1621, 418), (1666, 436), (1713, 448), (1762, 450),
            (1803, 442), (1833, 419), (1845, 402),
        ]],
        sites=[(319, 460), (780, 459), (1278, 764), (1513, 580)],
        stone_foundations=True, site_path_clearance=132.0, lane_spacing=20,
        briefing="td_salt_weighhouse_briefing", aftermath="td_salt_weighhouse_aftermath",
        spawn_interval=0.44, battle_music="market",
        waves=(
            ("ground", "grass_spearman", "sword",
             "ice_halberdier", "ground", "sword", "desert_lancer",
             "ground", "steppe_archer", "sword", "steppe_archer"),
            ("ice_halberdier", "sword", "grass_spearman",
             "sand_warlock", "ground", "flying", "steppe_archer",
             "desert_lancer", "sword", "flying", "steppe_archer"),
            ("ice_halberdier", "sand_warlock", "sword",
             "desert_scorpion", "ice_halberdier", "ground", "grass_spearman",
             "steppe_archer", "steppe_archer", "flying", "steppe_archer",
             "desert_lancer"),
            ("orc_boar_rider", "sword", "desert_lancer",
             "sand_warlock", "flying", "sword", "flying",
             "grass_spearman", "boar_raider", "steppe_archer", "desert_lancer",
             "steppe_archer", "steppe_archer"),
            ("ice_halberdier", "desert_lancer", "flying",
             "ice_halberdier", "sand_warlock", "desert_scorpion", "sword",
             "steppe_archer", "flying", "steppe_archer", "desert_lancer",
             "steppe_archer", "ground", "flying"),
            ("orc_boar_rider", "sand_warlock", "ice_halberdier",
             "boar_raider", "flying", "desert_lancer", "grass_spearman",
             "steppe_archer", "sword", "steppe_archer", "flying",
             "steppe_archer", "desert_lancer", "sword"),
            ("orc_colossus", "ice_halberdier", "sword",
             "sand_warlock", "desert_lancer", "ice_halberdier", "grass_spearman",
             "steppe_archer", "steppe_archer", "flying", "steppe_archer",
             "flying", "desert_lancer", "steppe_archer"),
            ("orc_boar_rider", "flying", "ice_halberdier",
             "flying", "steppe_archer", "flying", "sand_warlock",
             "desert_lancer", "flying", "sword", "steppe_archer",
             "steppe_archer", "ice_halberdier", "flying", "desert_lancer"),
            ("orc_colossus", "ice_halberdier", "sand_warlock",
             "desert_lancer", "orc_boar_rider", "ice_halberdier", "grass_spearman",
             "steppe_archer", "flying", "steppe_archer", "steppe_archer",
             "desert_lancer", "flying", "sand_warlock", "steppe_archer", "flying"),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[43] = "The Salt Weighhouse"
    TD_MAP_SURVEYS[43] = (
        _("鹽市秤房"), _("灰石路繞過曬鹽池"),
        _("前兩處陣地能壓住第一道彎，後兩處可接住穿過前線的敵軍。"),
        _("重甲部隊先走，騎射手會從後面追上。後段留一座能打快速敵軍和飛兵的塔。"))

label td_salt_weighhouse_briefing:
    call td_story_line(td_game.map_image, _("司秤"), _("三十二斤？這張寫的是袋子連鹽。你們拿這個數去發糧？"),
        None, None, "narrator", _("鹽市秤房"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("帳上有十二戶，各領三十二斤。連這個墨點都描過去了。"),
        "td_story_hero_determined", "td_story_crow", "right", _("鹽市秤房"))
    call td_story_line(td_game.map_image, _("司秤"), _("原簿在秤底。我得把秤架抬起來，你叫外頭的人先別擠門。"),
        None, None, "narrator", _("鹽市秤房"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("那些人沒帶袋子。守住門，讓他把簿子拿出來。"),
        "td_story_hero_determined", "td_story_crow", "left", _("鹽市秤房"))
    return

label td_salt_weighhouse_aftermath:
    call td_story_line(td_game.map_image, _("司秤"), _("那袋鹽是七號車卸的。車連貨過磅的底單還在北堤驗票棚。"),
        None, None, "narrator", _("鹽市秤房"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("我抄車號就好。簿子放回去，明天來領鹽的人還得對帳。"),
        "td_story_hero_determined", "td_story_crow", "right", _("鹽市秤房"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("留一班守這裡。鴉，去北堤看看那輛車過了沒有。"),
        "td_story_hero_determined", "td_story_crow", "left", _("鹽市秤房"))
    jump start
