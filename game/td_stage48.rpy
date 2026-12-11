image td_map_upper_sluice_independent = "images/tower_defence/level_48_upper_sluice_independent.png"

init 2 python:
    TD_LEVELS[48] = dict(
        name="上閘的藍繩", map="td_map_upper_sluice_independent", start_gold=370, gate_hp=4,
        south_gate_hp=4, max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=230,
        paths=[
            [
                (21, 226), (104, 227), (183, 215), (254, 196), (331, 184), (418, 177),
                (498, 185), (583, 200), (665, 223), (740, 250), (812, 271), (889, 283),
                (971, 290), (1058, 287), (1138, 286), (1229, 289), (1311, 294), (1401, 287),
                (1491, 278), (1569, 273), (1631, 277), (1682, 287),
            ],
            [
                (1899, 574), (1802, 574), (1698, 574), (1595, 573), (1496, 573), (1400, 572),
                (1298, 575), (1199, 577), (1098, 577), (1001, 576), (906, 573), (812, 572),
                (719, 569), (628, 568), (547, 572), (486, 574), (434, 586), (397, 604),
                (372, 628), (365, 660), (381, 692), (410, 713), (450, 731), (514, 738),
                (605, 740), (698, 739), (802, 737), (900, 738), (1007, 741), (1108, 743),
                (1207, 741), (1292, 740), (1341, 745), (1379, 757), (1414, 777), (1430, 800),
                (1433, 832), (1423, 862), (1399, 888), (1365, 903), (1319, 916), (1260, 920),
                (1175, 925), (1085, 924), (990, 923), (893, 920), (803, 920), (711, 920),
                (620, 920), (529, 920), (436, 920), (346, 920), (268, 922), (224, 924),
            ],
        ],
        sites=[(310, 317), (1242, 170), (1466, 428), (1553, 700), (658, 829), (254, 791)],
        tower_menu_position=(970, 424),
        stone_foundations=True, site_path_clearance=85, lane_spacing=12,
        world_scale=0.76, follow_path_facing=True,
        sluice_release=dict(route=0, start_x=830, end_x=1090, y=286, depth=47,
            duration=10.0, speed=0.48, charges=2),
        route_names=(("北石堤", "North Causeway"), ("南折堤", "South Switchbacks")),
        gate_names=(("守閘所", "Sluice Station"), ("浮樁棚", "Pier Shelter")),
        route_entry_markers=((0, 175, 277), (1, 1730, 506)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((0, 4), (4, 0), (0, 0), (0, 6), (3, 0), (0, 4), (1, 0), (0, 0), (0, 3)),
        spawn_interval=0.53, battle_music="frost", bounty_factor=0.67,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.42, enemy_health_scale=0.58,
        briefing="td_upper_sluice_briefing", aftermath="td_upper_sluice_aftermath",
        route_waves=(
            (("ground", "sword", "ground", "grass_spearman"), ("ground", "sword", "ground")),
            (("sword", "ground", "ice_halberdier", "ground"), ("ground", "grass_spearman", "desert_lancer", "sword", "ground")),
            (("ice_halberdier", "ground", "flying", "steppe_archer", "ground"), ("sword", "flying", "ground", "ground", "sword")),
            (("ice_halberdier", "ice_halberdier", "sand_warlock", "sword", "ground", "steppe_archer"),
             ("flying", "desert_lancer", "sword", "flying", "ground")),
            (("orc_boar_rider", "ground", "sand_warlock", "flying", "sword", "ice_halberdier"),
             ("ground", "desert_lancer", "flying", "steppe_archer", "sword", "flying")),
            (("orc_colossus", "ice_halberdier", "sword", "sand_warlock", "ground", "ice_halberdier"),
             ("desert_lancer", "flying", "flying", "ground", "desert_lancer", "sword")),
            (("ground", "flying", "ice_halberdier", "sand_warlock", "orc_boar_rider", "sword", "flying"),
             ("orc_boar_rider", "ice_halberdier", "desert_lancer", "flying", "ground", "sand_warlock")),
            (("ice_halberdier", "desert_lancer", "ice_halberdier", "orc_boar_rider", "flying", "steppe_archer", "sword", "ground"),
             ("flying", "steppe_archer", "sword", "ground", "flying", "desert_lancer", "ice_halberdier")),
            (("orc_colossus", "ice_halberdier", "sand_warlock", "flying", "ground", "sword", "flying", "ice_halberdier"),
             ("desert_lancer", "flying", "orc_boar_rider", "sword", "grass_spearman", "desert_lancer", "flying", "flying")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[48] = "Blue Rope at the Upper Sluice"
    TD_MAP_SURVEYS[48] = (
        _("盛京上閘"), _("北側石堤、南側折返堤與浮樁"),
        _("北石堤通往守閘所。南路兩次折返後抵達浮樁棚，兩端分別計算耐久。"),
        _("每場可放水兩次，每次減慢石堤上的地面敵軍十秒。飛兵與南路照常通行。"))

screen td_upper_sluice_controls(game):
    if not game.victory and not game.game_over:
        frame:
            xpos 16
            ypos 370
            background Solid("#12242eea")
            padding (10, 8)
            vbox:
                spacing 5
                textbutton (td_ui("北堤放水　剩 %d 次", "Flood the causeway  ·  %d left") % game.sluice_charges):
                    style "td_button"
                    text_size 22
                    sensitive game.can_release_sluice()
                    action Function(game.release_sluice)
                if game.sluice_remaining > 0.0:
                    text (td_ui("北堤水流　%.1f 秒", "Water on the causeway  ·  %.1fs") % game.sluice_remaining) size 19 color "#a9eeff"
                else:
                    text td_ui("每次放水 10 秒，只減慢北堤地面敵軍。", "Ten seconds. Slows ground enemies on the causeway.") size 18 color "#d7e8fc"

label td_upper_sluice_briefing:
    call td_story_line(td_game.map_image, _("守閘人"), _("藍繩我昨晚才綁上。外河的橫浪會磨斷舊繩，每趟都得換。"),
        None, None, "narrator", _("上閘的藍繩"))
    call td_story_line(td_game.map_image, _("鴉"), _("往外河走的船，要留一份試航單。那張還在嗎？"),
        "td_story_hero_determined", "td_story_crow", "right", _("上閘的藍繩"))
    call td_story_line(td_game.map_image, _("守閘人"), _("在樓上。北堤底下還有兩次的水，你們看準再放。放完我得下去補輪子。"),
        None, None, "narrator", _("上閘的藍繩"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("浮樁也留人。他們走南堤，上頭的水碰不到。"),
        "td_story_hero_determined", "td_story_crow", "left", _("上閘的藍繩"))
    return

label td_upper_sluice_aftermath:
    call td_story_line(td_game.map_image, _("守閘人"), _("單在這。蓋章的是我。船上說裝救濟糧，要我讓他們走得快一點。"),
        None, None, "narrator", _("上閘的藍繩"))
    call td_story_line(td_game.map_image, _("鴉"), _("掛的是四號牌，船身卻比四號長兩丈。你量的？"),
        "td_story_hero_determined", "td_story_crow", "right", _("上閘的藍繩"), cue="document")
    call td_story_line(td_game.map_image, _("守閘人"), _("我兒子量的。他還在外河浮樁等船，六更前都回不來。"),
        None, None, "narrator", _("上閘的藍繩"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("把他站哪根樁畫一下。我們去接人。"),
        "td_story_hero_determined", "td_story_crow", "left", _("上閘的藍繩"))
    jump start
