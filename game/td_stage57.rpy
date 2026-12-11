image td_map_cloth_yard = "images/tower_defence/level_57_cloth_yard.png"

init 2 python:
    TD_LEVELS[57] = dict(
        name="布場的乾秤", map="td_map_cloth_yard", start_gold=375, gate_hp=5, south_gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=255,
        paths=[
            [
                (3, 312), (59, 306), (108, 290), (152, 263), (196, 227), (245, 188),
                (291, 164), (344, 150), (408, 143), (477, 141), (555, 142), (640, 145),
                (722, 147), (807, 151), (896, 153), (982, 156), (1067, 157), (1153, 157),
                (1234, 160), (1314, 166), (1391, 173), (1464, 184), (1534, 199), (1604, 219),
                (1665, 243), (1720, 280), (1762, 321), (1793, 367), (1812, 415), (1821, 466),
                (1826, 519), (1824, 576), (1814, 623), (1797, 662), (1773, 700), (1744, 729),
                (1702, 749), (1649, 766), (1598, 776), (1549, 779), (1508, 779),
            ],
            [
                (247, 1074), (246, 1030), (237, 984), (218, 938), (196, 892), (171, 844),
                (152, 797), (140, 746), (141, 694), (163, 651), (198, 619), (241, 591),
                (292, 573), (343, 565), (400, 565), (458, 572), (516, 578), (572, 581),
                (627, 580), (673, 569), (715, 555), (756, 533), (782, 505), (803, 467),
                (823, 430), (850, 402), (888, 384), (931, 381), (977, 382), (1030, 386),
                (1083, 386), (1130, 386), (1163, 384),
            ],
        ],
        sites=[(303, 340), (1054, 266), (1662, 456), (1590, 901), (398, 725), (687, 442)],
        world_scale=0.68, lane_spacing=10, follow_path_facing=True,
        stone_foundations=True, site_path_clearance=106, tower_menu_position=(975, 804),
        route_forecast_x=942,
        route_names=(("外牆長路", "Outer Wall Road"), ("內院短路", "Inner Yard Road")),
        gate_names=(("外牆布庫", "Cloth Store"), ("內院驗票房", "Tally Office")),
        route_entry_markers=((0, 163, 188), (1, 355, 966)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((0, 14), (0, 10), (0, 16), (0, 12), (0, 15), (0, 17), (0, 13), (0, 16), (0, 15)),
        spawn_interval=0.65, battle_music="market", bounty_factor=0.68,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.37, enemy_health_scale=0.67,
        briefing="td_cloth_yard_briefing", aftermath="td_cloth_yard_aftermath",
        route_waves=(
            (("ground", "sword", "ground", "ground"), ("ground", "sword", "ground")),
            (("desert_lancer", "sword", "ground", "sword"), ("grass_spearman", "ground", "sword", "ground")),
            (("desert_lancer", "flying", "sword", "ice_halberdier", "ground"), ("sword", "ground", "grass_spearman", "sword")),
            (("desert_lancer", "steppe_archer", "ground", "ice_halberdier", "sword"),
             ("ice_halberdier", "sword", "flying", "ground", "sword")),
            (("orc_boar_rider", "desert_lancer", "sword", "ice_halberdier", "ground", "flying"),
             ("sand_warlock", "grass_spearman", "ground", "sword", "sword")),
            (("orc_boar_rider", "desert_lancer", "steppe_archer", "sword", "flying", "ice_halberdier"),
             ("ice_halberdier", "sword", "flying", "ground", "sand_warlock", "ground")),
            (("orc_boar_rider", "desert_lancer", "flying", "ground", "ice_halberdier", "sword", "sand_warlock"),
             ("ice_halberdier", "grass_spearman", "sword", "ground", "flying", "ground")),
            (("orc_boar_rider", "desert_lancer", "steppe_archer", "desert_lancer", "sword", "flying", "ice_halberdier"),
             ("orc_colossus", "sand_warlock", "ice_halberdier", "sword", "flying", "ground", "sword")),
            (("orc_boar_rider", "desert_lancer", "desert_lancer", "flying", "ice_halberdier", "steppe_archer", "sword", "flying"),
             ("orc_colossus", "ice_halberdier", "sword", "sand_warlock", "grass_spearman", "flying", "ground")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[57] = "The Cloth Yard's Dry Weight"
    TD_MAP_SURVEYS[57] = (
        _("沿牆晾布的工場"),
        _("兩條獨立的石路"),
        _("外路從西口繞到東側布庫。內路從南口進場，離驗票房較近。兩路各有一處要守。"),
        _("看兩處的出兵倒數。外路騎兵先走，內路步兵晚出，仍可能一起抵達。"))

label td_cloth_yard_briefing:
    call td_story_line(td_game.map_image, _("鴉"), _("阿樹圈了這兩筆。上頭寫濕布，搬貨的人說包裡硬得像石頭。"),
        "td_story_hero_determined", "td_story_crow", "right", _("布場的乾秤"))
    call td_story_line(td_game.map_image, _("布場師傅"), _("票在內院。外牆下的工人還沒進庫，我走不了。你們先把門守住。"),
        None, None, "narrator", _("布場的乾秤"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("外牆騎兵繞得遠。內院路短，兩頭都先留人。"),
        "td_story_hero_determined", None, "left", _("布場的乾秤"))
    return

label td_cloth_yard_aftermath:
    call td_story_line(td_game.map_image, _("布場師傅"), _("這匹乾布十六斤。你看，票上寫同一匹濕布才九斤半。"),
        None, None, "narrator", _("布場的乾秤"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("布浸了水還變輕？把那兩張原票給我。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("布場的乾秤"))
    call td_story_line(td_game.map_image, _("布場師傅"), _("原票上有油。他們包好鐵件，清早從布庫抬去裝車。押車人姓嚴。"),
        None, None, "narrator", _("布場的乾秤"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("走。問嚴師傅貨上了哪一車。那幾個工人就留這兒，讓他們把門關好。"),
        "td_story_hero_determined", None, "left", _("布場的乾秤"))
    jump start
