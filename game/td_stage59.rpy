image td_map_west_warehouse = "images/tower_defence/level_59_west_warehouse.png"

init 2 python:
    TD_LEVELS[59] = dict(
        name="卸貨街西庫", map="td_map_west_warehouse", start_gold=390, gate_hp=9,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=276,
        paths=[
            [
                (217, 6), (212, 49), (210, 93), (219, 127), (233, 170), (262, 199),
                (307, 235), (353, 280), (374, 310), (388, 343), (382, 370), (374, 391),
            ],
            [
                (1913, 326), (1841, 318), (1768, 302), (1688, 275), (1608, 248), (1528, 227),
                (1453, 212), (1398, 223), (1321, 246), (1286, 277), (1242, 321), (1214, 373),
                (1183, 430), (1151, 484), (1122, 513), (1074, 537), (1030, 555), (963, 567),
                (887, 577), (815, 567), (740, 554), (671, 542), (609, 529), (547, 529),
                (488, 529), (454, 538), (418, 549),
            ],
            [
                (1375, 1074), (1363, 1035), (1347, 995), (1309, 955), (1272, 927), (1229, 906),
                (1186, 900), (1122, 893), (1073, 893), (1021, 898), (962, 907), (904, 924),
                (856, 942), (798, 941), (746, 940), (705, 914), (659, 884), (628, 847),
                (593, 809), (555, 780), (516, 749), (490, 739), (448, 731), (407, 728),
                (382, 725),
            ],
        ],
        sites=[(438, 163), (152, 303), (575, 372), (1471, 370), (1000, 730), (711, 709), (374, 888)],
        world_scale=0.66, lane_spacing=10, follow_path_facing=True,
        stone_foundations=True, site_path_clearance=140, tower_menu_position=(1555, 724),
        route_forecast_x=966,
        route_names=(("北門巷", "North Alley"), ("東卸貨街", "East Freight Road"), ("南貨坡", "South Slope")),
        gate_names=(("西庫", "West Warehouse"),), gate_marker_position=(164, 608),
        route_description=("三路各從不同的門攻向西庫", "three roads to separate doors of the West Warehouse"),
        route_entry_markers=((0, 321, 91), (1, 1751, 418), (2, 1461, 1019)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((13, 0, 4), (11, 5, 0), (9, 0, 6), (15, 4, 0), (11, 0, 3),
                        (16, 0, 6), (12, 6, 0), (14, 0, 3), (10, 0, 5)),
        spawn_interval=0.72, battle_music="grass", bounty_factor=0.63,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.24, enemy_health_scale=0.37,
        briefing="td_west_warehouse_briefing", aftermath="td_west_warehouse_aftermath",
        route_waves=(
            (("ground", "ground"),
             ("ground", "sword", "ground", "ground"),
             ("ground", "ground", "sword")),
            (("sword", "ground", "ground"),
             ("sword", "grass_spearman", "ground", "ground"),
             ("sword", "ground", "ground", "sword")),
            (("sword", "grass_spearman", "ground"),
             ("desert_lancer", "sword", "ground", "flying"),
             ("ice_halberdier", "sword", "ground", "ground")),
            (("ice_halberdier", "sword", "ground"),
             ("ice_halberdier", "sword", "flying", "ground", "sword"),
             ("sand_warlock", "sword", "ground", "sword", "ground")),
            (("desert_lancer", "ground", "sword"),
             ("orc_boar_rider", "grass_spearman", "sword", "ground", "flying"),
             ("ice_halberdier", "sand_warlock", "sword", "ground", "flying", "ground")),
            (("sword", "ice_halberdier", "ground", "sword"),
             ("sand_warlock", "desert_lancer", "ground", "flying", "sword", "ground"),
             ("orc_boar_rider", "ice_halberdier", "grass_spearman", "sword", "ground", "flying")),
            (("desert_lancer", "grass_spearman", "flying", "sword"),
             ("orc_colossus", "sword", "flying", "ground", "desert_lancer", "ground"),
             ("ice_halberdier", "orc_boar_rider", "sand_warlock", "flying", "ground", "ground")),
            (("ice_halberdier", "steppe_archer", "ground", "sword", "ground"),
             ("orc_boar_rider", "ice_halberdier", "sand_warlock", "sword", "flying", "ground"),
             ("orc_colossus", "desert_lancer", "sword", "flying", "ground", "ground", "sword")),
            (("orc_boar_rider", "grass_spearman", "sword", "flying", "ground"),
             ("orc_colossus", "ice_halberdier", "desert_lancer", "sand_warlock", "flying", "sword", "ground"),
             ("orc_colossus", "desert_lancer", "ice_halberdier", "flying", "ground", "sword", "ground")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[59] = "West Warehouse"
    TD_MAP_SURVEYS[59] = (
        _("三扇門的西庫"), _("北巷、東街、南坡"),
        _("三條路一路分開，都通往同一座西庫。看北巷的出兵時間，短路上的快兵可能先到。"),
        _("北門巷近，東街和南坡可以用中段地基一起守。三扇門有漏兵時都會扣西庫耐久。"))

label td_west_warehouse_briefing:
    call td_story_line(td_game.map_image, _("鴉"), _("照輪子的缺口量過，印子一路到東門。進門後地上就沒有了。"),
        "td_story_hero_determined", "td_story_crow", "right", _("卸貨街西庫"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("三扇門昨晚都有人值守。先讓他們進庫，等人都到了再問。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("卸貨街西庫"))
    call td_story_line(td_game.map_image, _("看守"), _("東街的人還遠。北巷只拐兩個彎，他們晚到路口也跑得過來。"),
        None, None, "narrator", _("卸貨街西庫"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("北巷留人報信。誰守東街，回頭也照看南坡。三扇門守的是同一間庫。"),
        "td_story_hero_determined", None, "left", _("卸貨街西庫"))
    return

label td_west_warehouse_aftermath:
    call td_story_line(td_game.map_image, _("看守"), _("我值北門。押車人把車留在東門，簽收的人從南門進來。這道印是我畫的，你們可以當面問我。"),
        None, None, "narrator", _("卸貨街西庫"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("好。明早開庫，我先把我的簽名擺出來。你們看見什麼，就照實說。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("卸貨街西庫"))
    call td_story_line(td_game.map_image, _("鴉"), _("我去通知阿樹和嚴師傅。手上的秤條和原籤，都一起帶過來。"),
        "td_story_hero_determined", "td_story_crow", "right", _("卸貨街西庫"))
    jump start
