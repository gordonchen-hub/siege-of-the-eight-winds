image td_map_measuring_house = "images/tower_defence/level_62_measuring_house.png"

init 2 python:
    TD_MEASURING_HOUSE_ROADS = dict(
        arrival=[
            (6, 459), (73, 459), (141, 459), (203, 460), (254, 460),
        ],
        upper_west=[
            (254, 460), (266, 406), (285, 356), (307, 308), (334, 269), (367, 233),
            (412, 197), (462, 170), (513, 166), (566, 166), (630, 174), (692, 194),
            (750, 217), (790, 251), (815, 288), (823, 324), (823, 359), (818, 398),
        ],
        lower_west=[
            (254, 460), (302, 489), (344, 506), (396, 521), (447, 527), (497, 523),
            (549, 513), (611, 494), (673, 467), (736, 438), (789, 413), (818, 398),
        ],
        connector=[
            (818, 398), (887, 399), (962, 401), (1005, 405), (1042, 410),
        ],
        upper_east=[
            (1042, 410), (1096, 406), (1161, 391), (1220, 373), (1275, 357), (1332, 343),
            (1383, 344), (1437, 352), (1485, 371), (1535, 391), (1587, 413), (1636, 434),
            (1674, 453),
        ],
        lower_east=[
            (1042, 410), (1068, 459), (1091, 507), (1109, 559), (1123, 608), (1137, 660),
            (1152, 706), (1168, 746), (1190, 774), (1222, 793), (1260, 809), (1306, 821),
            (1357, 824), (1403, 821), (1451, 809), (1494, 790), (1532, 754), (1564, 713),
            (1595, 663), (1623, 605), (1644, 544), (1662, 485), (1674, 453),
        ],
        approach=[
            (1674, 453), (1725, 448), (1765, 446),
        ],
    )
    TD_MEASURING_HOUSE_WEST = ("upper_west", "lower_west")
    TD_MEASURING_HOUSE_EAST = ("upper_east", "lower_east")
    TD_LEVELS[62] = dict(
        name="量斗房的換班簿", map="td_map_measuring_house", start_gold=395, gate_hp=6,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=289,
        paths=[
            TD_MEASURING_HOUSE_ROADS["arrival"] + TD_MEASURING_HOUSE_ROADS[west][1:]
            + TD_MEASURING_HOUSE_ROADS["connector"][1:] + TD_MEASURING_HOUSE_ROADS[east][1:]
            + TD_MEASURING_HOUSE_ROADS["approach"][1:]
            for west in TD_MEASURING_HOUSE_WEST for east in TD_MEASURING_HOUSE_EAST
        ],
        sites=[(172, 333), (496, 339), (658, 642), (869, 562), (1237, 232), (1342, 650), (1749, 296)],
        world_scale=0.64, lane_spacing=10, follow_path_facing=True,
        stone_foundations=True, site_path_clearance=112, tower_menu_position=(997, 892),
        gate_names=(("量斗房", "Measuring House"),), gate_marker_position=(1736, 506),
        route_names=(("西上・東短", "West high / East short"), ("西上・東繞", "West high / East loop"),
                     ("西低・東短", "West low / East short"), ("西低・東繞", "West low / East loop")),
        route_description=("兩處岔口各有上、下兩條路", "four combinations through the two forks"),
        route_arrivals=((1, 0, 4, 7), (5, 0, 2, 7), (1, 3, 8, 0), (2, 0, 5, 8), (6, 0, 9, 3),
                        (0, 4, 7, 2), (7, 0, 9, 3), (0, 2, 8, 5), (4, 0, 7, 2)),
        spawn_interval=0.68, battle_music="frost", bounty_factor=0.60,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.32, enemy_health_scale=0.57,
        briefing="td_measuring_house_briefing", aftermath="td_measuring_house_aftermath",
        route_waves=(
            (("ground", "ground"), ("ground", "sword"), ("sword", "ground"), ("ground", "ground")),
            (("sword", "ground"), ("ice_halberdier", "ground"), ("sword", "ground"), ("sword", "ground")),
            (("ice_halberdier", "ground", "ground"), ("sword", "ground"), ("frost_wolf", "sword", "ground"),
             ("ice_halberdier", "ground", "flying")),
            (("sword", "ground", "flying"), ("ice_halberdier", "ground", "flying"), ("snow_leopard", "sword", "ground"),
             ("ice_halberdier", "sword", "ground")),
            (("ice_halberdier", "sword", "ground"), ("frost_wolf", "sword", "ground", "ground"),
             ("snow_leopard", "ice_halberdier", "sword"), ("ice_halberdier", "ground", "flying")),
            (("frost_wolf", "ground", "flying"), ("ice_halberdier", "sword", "ground", "sword"), ("snow_leopard", "sword", "ground"),
             ("orc_boar_rider", "ice_halberdier", "ground", "flying")),
            (("orc_boar_rider", "sword", "flying", "ground"), ("ice_halberdier", "frost_wolf", "ground", "sword"),
             ("snow_leopard", "sword", "ground", "ground"), ("orc_colossus", "ice_halberdier", "sword", "flying")),
            (("frost_wolf", "sword", "flying", "ground"), ("orc_colossus", "ice_halberdier", "sword", "ground"),
             ("ice_halberdier", "snow_leopard", "sword", "flying"), ("orc_boar_rider", "ice_halberdier", "sword", "ground")),
            (("orc_boar_rider", "ice_halberdier", "flying", "ground"), ("orc_colossus", "frost_wolf", "sword", "flying", "ground"),
             ("snow_leopard", "ice_halberdier", "flying", "sword"), ("orc_colossus", "ice_halberdier", "frost_wolf", "sword", "ground")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[62] = "The Measuring House Register"
    TD_MAP_SURVEYS[62] = (
        _("兩處糧囤外的繞道"),
        _("西囤上、下兩路，東囤一短一長"),
        _("敵兵在西囤和東囤各換一次路。兩段之間共行，到量斗房前又會合。"),
        _("走西低、東短的快隊會提早到。中段塔能先打兩邊，東側仍要留火力擋住繞過來的人。"))

label td_measuring_house_briefing:
    call td_story_line(td_game.map_image, _("抄簿人"), _("這張是換班簿。我接班時，公斗已經不在架上了。"),
        None, None, "narrator", _("量斗房的換班簿"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("架下這把呢？我看斗口有新削的木屑。"),
        "td_story_hero_determined", "td_story_crow", "right", _("量斗房的換班簿"))
    call td_story_line(td_game.map_image, _("抄簿人"), _("他們帶來的。我拿自己的米倒進去試，公斗要裝兩次，它一次就吃完。"),
        None, None, "narrator", _("量斗房的換班簿"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("把斗也帶進去。這裡有兩道岔，從西囤下頭來的，過中段也可能再繞。量斗房留人。"),
        "td_story_hero_determined", None, "left", _("量斗房的換班簿"))
    return

label td_measuring_house_aftermath:
    call td_story_line(td_game.map_image, _("抄簿人"), _("昨晚多領那行還在，我抄在背面。押米人的最後一站是冰渡，說好在那裡換車。"),
        None, None, "narrator", _("量斗房的換班簿"), cue="document")
    call td_story_line(td_game.map_image, _("魘刃"), _("米進了大斗，帳上還是小斗的數。難怪前面一座一座都空。"),
        "td_story_hero_determined", "td_story_enemy_calm", "right", _("量斗房的換班簿"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("把兩把斗都留下。鴉，我們去冰渡看哪一輛車換了軸。"),
        "td_story_hero_determined", "td_story_crow", "left", _("量斗房的換班簿"))
    jump start
