image td_map_old_depot = "images/tower_defence/level_51_old_depot.png"

init 2 python:
    TD_OLD_DEPOT_ROAD = [
        (21, 238), (91, 238), (165, 241), (234, 250), (297, 263), (358, 288),
        (420, 320), (494, 366), (551, 399), (618, 428), (673, 436), (734, 433),
        (795, 418), (859, 390), (926, 344), (989, 300), (1054, 259), (1120, 219),
        (1182, 193), (1249, 171), (1319, 161), (1384, 165), (1443, 182), (1499, 223),
        (1530, 272), (1548, 324), (1540, 371), (1519, 415), (1489, 449), (1445, 479),
        (1383, 506), (1322, 530), (1256, 554), (1190, 570), (1116, 584), (1044, 596),
        (977, 616), (911, 638), (843, 660), (779, 687), (715, 712), (650, 736),
        (583, 758), (523, 783), (480, 822), (454, 859), (442, 896), (455, 926),
        (487, 948), (540, 957), (612, 962), (681, 956), (754, 951), (821, 942),
        (890, 930), (960, 919), (1033, 907), (1101, 895), (1172, 883), (1240, 872),
        (1316, 867), (1389, 868), (1465, 865), (1539, 873), (1610, 879), (1681, 904),
        (1739, 915), (1790, 907),
    ]
    TD_OLD_DEPOT_PASSAGE_JOIN = 33
    TD_LEVELS[51] = dict(
        name="燒剩的運單", map="td_map_old_depot", start_gold=350, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=245,
        paths=[TD_OLD_DEPOT_ROAD, [(1190, 542)] + TD_OLD_DEPOT_ROAD[TD_OLD_DEPOT_PASSAGE_JOIN:]],
        sites=[(241, 380), (744, 240), (1336, 337), (1071, 737), (652, 862), (1617, 704)],
        tower_menu_position=(1680, 260), stone_foundations=True,
        world_scale=0.74, lane_spacing=12, site_path_clearance=88, follow_path_facing=True,
        shared_road_entries=True, route_forecast_x=962,
        route_names=(("西口", "West Entry"), ("運廊側門", "Passage Door")),
        route_entry_markers=((0, 157, 284), (1, 1190, 470)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((0, 0), (0, 0), (0, 9), (0, 4), (2, 0), (0, 8), (4, 0), (0, 3), (0, 0)),
        spawn_interval=0.55, battle_music="sorrow", bounty_factor=0.68,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.39, enemy_health_scale=0.58,
        briefing="td_old_depot_briefing", aftermath="td_old_depot_aftermath",
        route_waves=(
            (("ground", "sword", "ground", "grass_spearman", "ground"), ()),
            (("sword", "ice_halberdier", "ground", "ground", "sword", "grass_spearman"), ()),
            (("ice_halberdier", "sword", "flying", "ground", "sword"), ("sword", "grass_spearman")),
            (("sand_warlock", "ground", "ice_halberdier", "sword", "flying"),
             ("ground", "desert_lancer", "sword")),
            (("ice_halberdier", "ground", "orc_boar_rider", "sword", "flying"),
             ("steppe_archer", "desert_lancer", "ground", "flying")),
            (("orc_colossus", "ground", "ice_halberdier", "sword", "ground", "flying"),
             ("sword", "flying", "ground", "desert_lancer", "sword")),
            (("ice_halberdier", "sword", "flying", "ground", "orc_boar_rider", "flying"),
             ("desert_lancer", "ground", "sand_warlock", "ice_halberdier", "ground")),
            (("ground", "sword", "sand_warlock", "flying", "orc_boar_rider", "ice_halberdier", "flying"),
             ("flying", "sword", "desert_lancer", "ground", "flying", "desert_lancer")),
            (("orc_colossus", "ice_halberdier", "sword", "orc_boar_rider", "ground", "flying", "sand_warlock"),
             ("desert_lancer", "flying", "ice_halberdier", "flying", "sword", "steppe_archer", "ground", "desert_lancer")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[51] = "The Unburned Freight Slip"
    TD_CAMPAIGN_BOOK_TITLES[6] = ("灰帳餘火", "Embers in the Ledger")
    TD_CAMPAIGN_ARC_NAMES[11] = ("舊運輸署", "The Old Freight Office")
    TD_CAMPAIGN_ARC_ATTACKERS[11] = ("舊運輸署的押貨隊", "The Freight Office Escorts")
    TD_MAP_SURVEYS[51] = (
        _("黑鋼舊運輸署"), _("稜脊運道、運廊側門與灰磚檔庫"),
        _("西口的敵軍走完整條運道。第 3 波起，增援從運廊側門走後半段。"),
        _("兩批敵軍會踏上同一條路的不同位置。留一部分火力給側門後方。"))

label td_old_depot_briefing:
    if td_story_choice_value("outer_river") == "measure":
        call td_story_line(td_game.map_image, _("鴉"), _("量船人把水線畫在抄本背面。你看出港那欄，還有一筆被撕掉半截。"),
            "td_story_warlord_stern", "td_story_crow", "right", _("燒剩的運單"), cue="document")
    elif td_story_choice_value("outer_river") == "pilot":
        call td_story_line(td_game.map_image, _("鴉"), _("我帶了引航人記的時間。第二張出港單有人代簽，對岸那時還沒接到船。"),
            "td_story_warlord_stern", "td_story_crow", "right", _("燒剩的運單"), cue="document")
    else:
        call td_story_line(td_game.map_image, _("鴉"), _("外河的守簿人給我一張抄本。真船還拴著，重貨已經有人簽走了。"),
            "td_story_warlord_stern", "td_story_crow", "right", _("燒剩的運單"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("這是我的印。我點過車，沒叫人開箱。當時有一隊在等糧，我催他們走。"),
        "td_story_hero_determined", "td_story_warlord_stern", "right", _("燒剩的運單"))
    call td_story_line(td_game.map_image, _("庫工"), _("昨晚有人燒了料棚。灰磚房還有一聯。運廊側門的閂也被他們卸走了。"),
        None, None, "narrator", _("燒剩的運單"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("堤上留眼睛。側門一出兵，先往後守，別追到牆底。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "left", _("燒剩的運單"))
    return

label td_old_depot_aftermath:
    call td_story_line(td_game.map_image, _("庫工"), _("這聯剩一半。重量燒掉了，回程那格還看得見。每輛車都圈了同一個記號。"),
        None, None, "narrator", _("燒剩的運單"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("是我以前派出去的換班隊。問他們在哪，我自己去。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("燒剩的運單"))
    call td_story_line(td_game.map_image, _("庫工"), _("有人住舊礦棚。你叫他們來這兒，他們以為又要被抓去扛箱。"),
        None, None, "narrator", _("燒剩的運單"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("那我去礦棚。門口就我一個。你幫我問哪家肯開門。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("燒剩的運單"))
    jump start
