image td_map_north_dike_checkpoint = "images/tower_defence/level_44_north_dike_checkpoint.png"
image td_map_north_dike_spiral = "images/tower_defence/level_44_north_dike_spiral.png"

init 2 python:
    TD_NORTH_DIKE_JOINED_PATH = [
        (1192, 475), (1231, 472), (1275, 461), (1329, 452), (1383, 449),
        (1431, 452), (1484, 459), (1538, 473), (1586, 488), (1635, 508),
        (1685, 528), (1733, 535), (1759, 529), (1775, 513),
    ]
    TD_NORTH_DIKE_LEGACY_LEVEL = dict(
        name="北堤驗票棚", map="td_map_north_dike_checkpoint", start_gold=1010, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=625,
        paths=[
            [
                (28, 273), (154, 273), (266, 271), (354, 267), (420, 267),
                (483, 270), (548, 277), (618, 283), (691, 287), (745, 294),
                (792, 303), (839, 321), (884, 341), (936, 362), (988, 382),
                (1038, 403), (1085, 426), (1127, 450), (1171, 471),
            ] + TD_NORTH_DIKE_JOINED_PATH,
            [
                (28, 846), (118, 852), (208, 858), (286, 862), (358, 861),
                (431, 853), (501, 842), (562, 832), (607, 818), (641, 797),
                (665, 774), (683, 744), (702, 718), (727, 697), (757, 684),
                (791, 676), (828, 678), (861, 684), (904, 687), (946, 684),
                (980, 675), (1007, 659), (1030, 629), (1048, 606), (1073, 583),
                (1102, 560), (1133, 536), (1164, 505),
            ] + TD_NORTH_DIKE_JOINED_PATH,
        ],
        sites=[(410, 422), (439, 674), (836, 502), (1439, 637)],
        stone_foundations=True, site_path_clearance=145.0, lane_spacing=20,
        route_names=(("堤路", "Dike Road"), ("岸路", "Shore Road")),
        route_entry_markers=((0, 139, 333), (1, 139, 915)),
        route_arrivals=((6, 0), (0, 5), (6, 0), (0, 8), (5, 0),
            (0, 6), (7, 0), (0, 7), (0, 4)),
        briefing="td_north_dike_briefing", aftermath="td_north_dike_aftermath",
        spawn_interval=0.49, battle_music="grass",
        route_waves=(
            (("ground", "ice_halberdier", "sword", "grass_spearman", "ground"),
             ("steppe_archer", "ground", "desert_lancer", "sword", "steppe_archer", "ground")),
            (("ice_halberdier", "ground", "sand_warlock", "sword", "ground", "desert_lancer"),
             ("flying", "steppe_archer", "flying", "sword", "ground", "steppe_archer")),
            (("steppe_archer", "flying", "ground", "flying", "sword", "steppe_archer"),
             ("ice_halberdier", "sword", "desert_scorpion", "ground", "sand_warlock", "desert_lancer")),
            (("flying", "sword", "flying", "steppe_archer", "desert_lancer", "sword"),
             ("orc_boar_rider", "ground", "ice_halberdier", "sand_warlock", "sword", "ground", "desert_lancer")),
            (("steppe_archer", "flying", "steppe_archer", "desert_lancer", "sword", "flying", "steppe_archer"),
             ("boar_raider", "ice_halberdier", "sand_warlock", "sword", "orc_boar_rider", "desert_scorpion", "ground")),
            (("ice_halberdier", "desert_scorpion", "sand_warlock", "flying", "sword", "orc_boar_rider", "ground"),
             ("steppe_archer", "steppe_archer", "flying", "desert_lancer", "ground", "flying", "steppe_archer")),
            (("flying", "steppe_archer", "desert_lancer", "flying", "sword", "steppe_archer", "ice_halberdier"),
             ("orc_colossus", "ground", "orc_boar_rider", "sword", "sand_warlock", "desert_lancer", "ice_halberdier")),
            (("boar_raider", "flying", "sand_warlock", "ice_halberdier", "ground", "flying", "sword"),
             ("steppe_archer", "flying", "steppe_archer", "sword", "desert_lancer", "flying", "steppe_archer", "orc_boar_rider")),
            (("ice_halberdier", "flying", "orc_boar_rider", "sand_warlock", "flying", "steppe_archer", "sword", "ice_halberdier"),
             ("orc_colossus", "steppe_archer", "ice_halberdier", "flying", "steppe_archer", "desert_lancer", "flying", "sword")),
        ))
    TD_LEVELS[44] = dict(
        name="北堤驗票棚", map="td_map_north_dike_spiral", start_gold=345, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=240,
        paths=[[
            (21, 212), (111, 210), (204, 211), (291, 209), (374, 203), (471, 194),
            (564, 189), (660, 191), (765, 193), (857, 197), (945, 203), (1043, 207),
            (1144, 207), (1240, 208), (1334, 210), (1427, 213), (1509, 222), (1585, 241),
            (1654, 275), (1712, 326), (1747, 387), (1765, 461), (1766, 544), (1745, 614),
            (1710, 674), (1658, 725), (1595, 770), (1527, 807), (1442, 842), (1350, 870),
            (1252, 889), (1154, 900), (1056, 906), (960, 907), (858, 908), (762, 904),
            (671, 895), (583, 879), (500, 856), (426, 824), (362, 787), (310, 738),
            (274, 683), (256, 631), (255, 585), (269, 548), (294, 512), (324, 485),
            (370, 465), (433, 449), (509, 440), (586, 436), (667, 433), (748, 434),
            (828, 441), (905, 456), (975, 475), (1030, 495), (1070, 506),
        ]],
        sites=[(669, 303), (1495, 404), (1401, 662), (539, 698), (932, 622)],
        tower_menu_position=(1035, 971),
        stone_foundations=True, site_path_clearance=104, lane_spacing=15,
        world_scale=0.76, follow_path_facing=True,
        briefing="td_north_dike_briefing", aftermath="td_north_dike_aftermath",
        spawn_interval=0.54, battle_music="grass", bounty_factor=0.60,
        early_bonus_factor=0.60, carry_divisor=3,
        opening_health_scale=0.42, enemy_health_scale=0.67,
        waves=(
            ("ground", "sword", "grass_spearman", "sword", "ground", "ground", "sword"),
            ("ice_halberdier", "ground", "sword", "desert_lancer", "sword", "ground", "steppe_archer", "sword"),
            ("ground", "ice_halberdier", "flying", "steppe_archer", "sword", "flying", "ground", "desert_lancer", "sword"),
            ("ice_halberdier", "ice_halberdier", "sand_warlock", "sword", "desert_lancer", "flying", "ground", "flying", "sword", "flying"),
            ("ground", "orc_boar_rider", "sand_warlock", "ice_halberdier", "flying", "desert_lancer", "steppe_archer", "sword", "flying", "ground", "desert_lancer"),
            ("orc_colossus", "ground", "sword", "ice_halberdier", "desert_lancer", "flying", "steppe_archer", "flying", "desert_lancer", "sword", "ice_halberdier", "sword"),
            ("ice_halberdier", "orc_boar_rider", "sword", "sand_warlock", "ground", "flying", "steppe_archer", "ground", "desert_lancer", "flying", "ice_halberdier", "flying"),
            ("desert_lancer", "ice_halberdier", "sword", "orc_boar_rider", "flying", "flying", "desert_lancer", "sand_warlock", "ground", "flying", "sword", "flying", "desert_lancer"),
            ("orc_colossus", "ice_halberdier", "sword", "orc_boar_rider", "flying", "ground", "sand_warlock", "desert_lancer", "flying", "flying", "steppe_archer", "sword", "desert_lancer", "ice_halberdier", "flying"),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[44] = "The North Dike Checkpoint"
    TD_MAP_SURVEYS[44] = (
        _("北堤驗票棚"), _("沿河環繞高地的長堤"),
        _("敵軍繞過東彎和南岸才會折返驗票棚。外堤與內堤之間有高地。"),
        _("快兵會追上前方慢隊。可先在外堤削弱重甲，或留下資源守驗票棚前的折返路。"))

label td_north_dike_briefing:
    call td_story_line(td_game.map_image, _("棚吏"), _("七號有兩張。前腳剛過，後腳又來一輛。我問車號，兩個都指著牌子。"),
        None, None, "narrator", _("北堤驗票棚"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("第一張是車連鹽。第二張寫空車，可秤重一斤都沒少。"),
        "td_story_hero_determined", "td_story_crow", "right", _("北堤驗票棚"))
    call td_story_line(td_game.map_image, _("棚吏"), _("我把第二張扣下來。車往廢船埠去了。外頭那幾個帶刀的，就是剛才押車的。"),
        None, None, "narrator", _("北堤驗票棚"))
    if len(td_game.paths) > 1:
        call td_story_line(td_game.map_image, _("九霄臨淵"), _("鴉，先抄兩張。兩條路都留人，別讓他們碰秤桌。"),
            "td_story_hero_determined", "td_story_crow", "left", _("北堤驗票棚"))
    else:
        call td_story_line(td_game.map_image, _("九霄臨淵"), _("鴉，先抄兩張。堤上留幾個人，棚前也得留隊。快馬繞回來，會比那些重甲先到。"),
            "td_story_hero_determined", "td_story_crow", "left", _("北堤驗票棚"))
    return

label td_north_dike_aftermath:
    call td_story_line(td_game.map_image, _("棚吏"), _("這張小紙黏在空車底單背面。『卸貨只收船牌。』收貨人的名字沒寫。"),
        None, None, "narrator", _("北堤驗票棚"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("難怪查到車就斷了。棚吏，你能把兩張底單分開收嗎？別讓來取東西的人一次拿齊。"),
        "td_story_hero_determined", "td_story_crow", "right", _("北堤驗票棚"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("我們去廢船埠。等那輛車卸貨，再看是哪條船來接。"),
        "td_story_hero_determined", "td_story_crow", "left", _("北堤驗票棚"))
    jump start
