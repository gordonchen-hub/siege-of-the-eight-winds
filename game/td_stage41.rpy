image td_map_impounded_ferry = "images/tower_defence/level_41_impounded_ferry.png"

init 2 python:
    TD_LEVELS[41] = dict(
        name="渡口的扣押文書", map="td_map_impounded_ferry", start_gold=1150, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=620,
        paths=[
            [(24, 302), (138, 303), (238, 305), (288, 305), (335, 292),
             (392, 263), (448, 231), (500, 213), (567, 203), (635, 200),
             (694, 204), (758, 215), (819, 236), (878, 271), (934, 297),
             (993, 321), (1062, 341), (1128, 353), (1193, 358), (1278, 357),
             (1389, 358), (1486, 366), (1534, 366), (1652, 366), (1735, 367),
             (1764, 367), (1771, 358), (1774, 334)],
            [(524, 965), (524, 924), (531, 873), (539, 823), (549, 770),
             (565, 720), (588, 676), (618, 646), (660, 624), (704, 612),
             (748, 606), (816, 605), (883, 606), (950, 611), (1017, 613),
             (1079, 611), (1139, 605), (1200, 596), (1255, 569), (1299, 536),
             (1338, 505), (1381, 471), (1417, 429), (1456, 390), (1486, 366),
             (1534, 366), (1652, 366), (1735, 367), (1764, 367), (1771, 358),
             (1774, 334)],
            [(1263, 973), (1249, 927), (1236, 883), (1221, 832), (1210, 784),
             (1198, 745), (1191, 696), (1192, 652), (1200, 596), (1255, 569),
             (1299, 536), (1338, 505), (1381, 471), (1417, 429), (1456, 390),
             (1486, 366), (1534, 366), (1652, 366), (1735, 367), (1764, 367),
             (1771, 358), (1774, 334)],
        ],
        sites=[(302, 444), (689, 368), (892, 736), (1122, 466), (1495, 589)],
        stone_foundations=True, site_path_clearance=105.0, lane_spacing=20,
        route_names=(("陸路", "Inland"), ("西棧橋", "West pier"), ("東棧橋", "East pier")),
        route_entry_markers=((1, 524, 1008), (2, 1263, 1016)),
        route_entry_countdown=("%s・%d 秒後登岸", "%s: landing in %ds"),
        # First possible entry time for each route, in battle seconds.
        route_arrivals=((0, 6, 0), (0, 0, 7), (0, 3, 0), (0, 4, 8), (5, 0, 5),
            (0, 0, 7), (0, 7, 0), (4, 0, 4), (0, 5, 9)),
        briefing="td_impounded_ferry_briefing", aftermath="td_impounded_ferry_aftermath",
        spawn_interval=0.48, battle_music="grass", enemy_health_scale=0.63,
        route_waves=(
            (("ground", "sword", "ground", "ice_halberdier", "ground"),
             ("sword", "ground", "desert_lancer", "sword"), ()),
            (("ice_halberdier", "sword", "sand_warlock", "ground", "sword"), (),
             ("desert_lancer", "ground", "sword", "flying", "sword")),
            (("flying", "sword", "ice_halberdier", "ground", "flying", "ground"),
             ("orc_boar_rider", "sword", "ground", "desert_lancer", "ground"), ()),
            (("sword", "ice_halberdier", "ground", "sand_warlock", "flying"),
             ("orc_boar_rider", "sword", "ground", "ice_halberdier"),
             ("desert_lancer", "ground", "desert_lancer", "sword")),
            (("ice_halberdier", "sword", "orc_boar_rider", "ground", "flying"),
             ("ground", "flying", "sword", "flying", "ground"),
             ("desert_lancer", "night_seizer", "ground", "sword")),
            (("flying", "ground", "ice_halberdier", "sand_warlock", "sword"),
             ("orc_boar_rider", "ice_halberdier", "ground", "sword", "ground"),
             ("desert_lancer", "flying", "ground", "desert_lancer", "sword")),
            (("orc_colossus", "ground", "sword", "ice_halberdier", "flying", "sword"),
             ("ground", "orc_boar_rider", "flying", "sword", "ground"),
             ("desert_lancer", "night_seizer", "ground", "flying", "sword")),
            (("ice_halberdier", "ground", "sand_warlock", "sword", "orc_boar_rider", "ground"),
             ("flying", "desert_lancer", "sword", "flying", "ground", "sword"),
             ("desert_lancer", "ice_halberdier", "sword", "ground", "flying")),
            (("orc_boar_rider", "ice_halberdier", "ground", "sand_warlock", "flying", "ground"),
             ("flying", "orc_colossus", "sword", "ground", "flying", "ice_halberdier"),
             ("desert_lancer", "night_seizer", "sword", "desert_lancer", "flying", "ground")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[41] = "The Ferry Seizure Writ"
    TD_CAMPAIGN_BOOK_TITLES[5] = ("渡口不收空印", "No Blank Seals at the Ferry")
    TD_CAMPAIGN_ARC_NAMES[9] = ("扣船文書", "The Seizure Writ")
    TD_CAMPAIGN_ARC_ATTACKERS[9] = ("扣船護衛", "Seizure Detail")
    TD_MAP_SURVEYS[41] = (
        _("盛京下游渡口"), _("陸路、雙棧橋與渡務所"),
        _("從兩座木棧橋登岸的隊伍先走同一條岸路，再與陸路在渡務所前會合。"),
        _("同一波會分時抵達，棧橋上會顯示本波登岸倒數。東棧橋到渡務所最快，留一座塔照看匯流。"))

label td_impounded_ferry_briefing:
    call td_story_line(td_game.map_image, _("渡工"), _("這塊牌我見過。拿牌的已經走了，留張單叫我把整排船綁住。"),
        "td_story_hero_determined", None, "narrator", _("渡口的扣押文書"))
    if td_story_choice_value("council_hearing") == "witness":
        call td_story_line(td_game.map_image, _("鴉"), _("你慢慢說。昨天換馬的人也是一開口，就有人急著替他答。"),
            "td_story_hero_determined", "td_story_crow", "right", _("渡口的扣押文書"))
    elif td_story_choice_value("council_hearing") == "compare":
        call td_story_line(td_game.map_image, _("鴉"), _("借張乾桌。我把杜慎的圖放左邊，你把單放旁邊。我們一起看。"),
            "td_story_hero_determined", "td_story_crow", "right", _("渡口的扣押文書"))
    elif td_story_choice_value("council_hearing") == "copies":
        call td_story_line(td_game.map_image, _("鴉"), _("東庫那邊留了副本。你這張也抄一份，省得明早有人說沒開過單。"),
            "td_story_hero_determined", "td_story_crow", "right", _("渡口的扣押文書"))
    call td_story_line(td_game.map_image, _("渡工"), _("上頭只有印，沒寫要扣誰的。你先幫我看著東棧橋，船過了彎就會貼岸。"),
        "td_story_hero_determined", None, "narrator", _("渡口的扣押文書"), cue="document")
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("鴉，你跟他進渡務所。岸上的人我來顧。東邊先留一隊，別等船碰到橋。"),
        "td_story_hero_determined", "td_story_crow", "left", _("渡口的扣押文書"))
    return

label td_impounded_ferry_aftermath:
    call td_story_line(td_game.map_image, _("渡工"), _("扣押單背面有欄號。只准扣四號船。他們叫我綁整排，我當時哪敢翻過來看。"),
        "td_story_hero_determined", None, "narrator", _("渡口的扣押文書"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("四號今天沒回來。載的也不是砲管，登船簿寫的是領糧的名單。"),
        "td_story_hero_determined", "td_story_crow", "right", _("渡口的扣押文書"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("先把別艘的纜解開。留一條小船給我，能跟到四號下一次靠岸就行。"),
        "td_story_hero_determined", "td_story_crow", "left", _("渡口的扣押文書"))
    jump start
