image td_map_ferry_landing = "images/tower_defence/level_42_ferry_landing.png"

init 2 python:
    TD_LEVELS[42] = dict(
        name="四號船的下客處", map="td_map_ferry_landing", start_gold=1110, gate_hp=5,
        south_gate_hp=5, max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=580,
        paths=[
            [(24, 202), (137, 211), (187, 224), (249, 246), (312, 269),
             (372, 289), (434, 306), (497, 323), (568, 343), (634, 367),
             (706, 387), (780, 398), (856, 404), (943, 404), (1009, 397),
             (1079, 380), (1152, 356), (1220, 333), (1288, 312), (1356, 290),
             (1422, 277), (1496, 270), (1585, 270), (1669, 270), (1732, 265),
             (1783, 261)],
            [(1894, 763), (1773, 766), (1694, 764), (1626, 760), (1566, 748),
             (1497, 730), (1425, 707), (1360, 691), (1294, 676), (1232, 663),
             (1162, 654), (1084, 648), (1008, 650), (938, 652), (870, 662),
             (805, 681), (735, 698), (661, 718), (590, 737), (509, 754),
             (426, 766), (344, 774), (297, 777), (271, 784), (245, 794),
             (208, 792)],
        ],
        sites=[(380, 465), (844, 219), (978, 530), (1535, 488), (624, 872)],
        stone_foundations=True, site_path_clearance=110.0, lane_spacing=20,
        route_names=(("棚前路", "Shed road"), ("沿岸路", "Shore road")),
        gate_names=(("配糧棚", "Ration Shed"), ("下客處", "Landing Shelter")),
        mirrored_routes=(1,),
        briefing="td_ferry_landing_briefing", aftermath="td_ferry_landing_aftermath",
        spawn_interval=0.52, battle_music="frost",
        route_waves=(
            (("ground", "sword", "ice_halberdier", "ground", "sword"),
             ("sword", "ground", "desert_lancer", "sword")),
            (("ice_halberdier", "ground", "sword", "sand_warlock", "sword"),
             ("flying", "desert_lancer", "ground", "flying", "sword")),
            (("flying", "sword", "flying", "ground", "flying", "sword"),
             ("orc_boar_rider", "ice_halberdier", "sword", "ground", "sand_warlock")),
            (("orc_boar_rider", "sword", "ice_halberdier", "ground", "sand_warlock", "ground"),
             ("desert_lancer", "ground", "flying", "sword", "desert_lancer", "ground")),
            (("flying", "sword", "flying", "sword", "ground", "desert_lancer"),
             ("orc_colossus", "sword", "ground", "ice_halberdier", "sand_warlock", "sword")),
            (("desert_lancer", "ice_halberdier", "ground", "orc_boar_rider", "flying", "sword"),
             ("sword", "flying", "desert_lancer", "ground", "flying", "ice_halberdier", "ground")),
            (("orc_colossus", "ice_halberdier", "sword", "sand_warlock", "ground", "flying", "sword"),
             ("flying", "desert_lancer", "sword", "flying", "ground", "sword", "desert_lancer")),
            (("ice_halberdier", "ground", "orc_boar_rider", "flying", "sword", "sand_warlock", "flying"),
             ("desert_lancer", "sword", "ground", "orc_boar_rider", "flying", "ice_halberdier", "sword")),
            (("flying", "orc_boar_rider", "ice_halberdier", "sand_warlock", "ground", "flying", "sword", "ice_halberdier"),
             ("desert_lancer", "orc_colossus", "sword", "flying", "ground", "orc_boar_rider", "sword", "desert_lancer")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[42] = "Where Boat Four Unloaded"
    TD_MAP_SURVEYS[42] = (
        _("河灣下客處"), _("反向進軍的兩條彎道"),
        _("棚前路從西邊通往配糧棚，沿岸路從東邊通往下客處，兩路各有守備目標。"),
        _("配糧棚和下客處各有耐久，失守一端即敗。中央陣地能支援兩路，兩側還要各自留守。"))

label td_ferry_landing_briefing:
    call td_story_line(td_game.map_image, _("配糧棚管事"), _("四號船的人？昨天全領完了。名冊上的印是我按的。"),
        None, None, "narrator", _("四號船的下客處"))
    call td_story_line(td_game.map_image, _("渡工"), _("四號昨天傍晚才到。我扶了個阿婆下船，她的糧票還包在手帕裡。"),
        None, None, "narrator", _("四號船的下客處"))
    call td_story_line(td_game.map_image, _("鴉"), _("麻煩你別收冊子。等她把那張票拿過來，這一行再讓我看一次。"),
        "td_story_hero_determined", "td_story_crow", "right", _("四號船的下客處"), cue="document")
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("東邊糧棚要留人。渡工，你把人帶進西邊渡屋，門口我派人守。"),
        "td_story_hero_determined", "td_story_crow", "left", _("四號船的下客處"))
    return

label td_ferry_landing_aftermath:
    call td_story_line(td_game.map_image, _("配糧棚管事"), _("印是我早上按的。他們叫我先把紙備好，說船一到就補數字。"),
        None, None, "narrator", _("四號船的下客處"))
    call td_story_line(td_game.map_image, _("鴉"), _("那封袋要在哪兒秤？你看，這一行邊上還留著一點鹽。"),
        "td_story_hero_determined", "td_story_crow", "right", _("四號船的下客處"), cue="document")
    call td_story_line(td_game.map_image, _("配糧棚管事"), _("鹽市的秤房。昨天糧袋也從那邊抬過來。你去的話，我把這張底單給你。"),
        None, None, "narrator", _("四號船的下客處"))
    jump start
