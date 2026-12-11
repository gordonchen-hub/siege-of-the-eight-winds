image td_map_frost_pond = "images/tower_defence/level_61_frost_pond.png"

init 2 python:
    TD_FROST_POND_CROSSING = (935, 475)
    TD_LEVELS[61] = dict(
        name="壓冰的腳印", map="td_map_frost_pond", start_gold=390, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=285,
        paths=[[
            (6, 376), (70, 373), (144, 374), (214, 384), (278, 407), (347, 440),
            (409, 475), (471, 503), (539, 522), (602, 539), (667, 545), (733, 543),
            (800, 531), (864, 510), TD_FROST_POND_CROSSING, (1001, 432), (1061, 387), (1122, 336),
            (1180, 293), (1242, 257), (1304, 226), (1370, 211), (1437, 210), (1504, 213),
            (1571, 225), (1633, 242), (1691, 278), (1740, 318), (1768, 360), (1791, 413),
            (1802, 468), (1786, 520), (1766, 568), (1736, 606), (1698, 636), (1655, 662),
            (1604, 674), (1548, 689), (1491, 704), (1430, 702), (1371, 701), (1313, 690),
            (1261, 674), (1208, 648), (1158, 621), (1109, 590), (1060, 558), (1011, 522),
            (971, 496), TD_FROST_POND_CROSSING, (893, 446), (852, 414), (807, 374), (764, 339),
            (720, 305), (672, 274), (626, 255), (580, 241), (547, 218), (522, 187),
            (502, 147),
        ]],
        sites=[(180, 223), (467, 673), (823, 722), (1263, 131), (1619, 440), (1460, 845), (723, 106)],
        world_scale=0.64, lane_spacing=10, follow_path_facing=True,
        stone_foundations=True, site_path_clearance=102, tower_menu_position=(1055, 903),
        gate_names=(("糧棧", "Granary"),), gate_marker_position=(343, 154),
        route_description=("冰塘石口通過兩次", "past the stone crossing on both laps"),
        spawn_interval=0.72, battle_music="frost", bounty_factor=0.59,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.38, enemy_health_scale=0.80,
        briefing="td_frost_pond_briefing", aftermath="td_frost_pond_aftermath",
        waves=(
            ("ground", "sword", "ground", "ice_halberdier",
             "ground", "ground", "sword", "ground"),
            ("ice_halberdier", "ground", "sword", "frost_wolf", "ground",
             "sword", "ground", "ground", "ground"),
            ("snow_leopard", "ice_halberdier", "ground", "sword", "flying",
             "ice_halberdier", "sword", "frost_wolf", "ground", "ground"),
            ("ice_halberdier", "frost_wolf", "sword", "ground", "flying", "ice_halberdier",
             "frost_wolf", "sword", "flying", "ground", "ground"),
            ("frost_wolf", "ice_halberdier", "sword", "ground", "flying", "snow_leopard",
             "sword", "ice_halberdier", "flying", "ground", "sword", "ground"),
            ("orc_colossus", "ice_halberdier", "frost_wolf", "sword", "ground", "flying", "sword",
             "ice_halberdier", "frost_wolf", "flying", "ground", "sword", "ground"),
            ("ice_halberdier", "frost_wolf", "sword", "flying", "snow_leopard", "ice_halberdier", "ground",
             "frost_wolf", "sword", "flying", "frost_wolf", "sword", "ground", "ground"),
            ("orc_colossus", "ice_halberdier", "frost_wolf", "sword", "flying", "snow_leopard", "ice_halberdier", "ground",
             "frost_wolf", "sword", "ground", "flying", "sword", "ground", "ground"),
            ("orc_colossus", "frost_wolf", "ice_halberdier", "sword", "flying", "snow_leopard", "ice_halberdier", "ground", "frost_wolf",
             "sword", "flying", "ice_halberdier", "frost_wolf", "sword", "flying", "ground", "ground"),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[61] = "Tracks Across the Ice"
    TD_CAMPAIGN_BOOK_TITLES[7] = ("凜河借糧", "Borrowed Grain on the Frost River")
    TD_CAMPAIGN_ARC_NAMES[13] = ("冰口求援", "The Ice Pass Plea")
    TD_CAMPAIGN_ARC_ATTACKERS[13] = ("雪國斷糧的徵收隊", "Winter Kingdom Requisition Troops")
    TD_MAP_SURVEYS[61] = (
        _("凜河糧棧的冰塘"),
        _("繞塘車道與兩次經過的石口"),
        _("敵人從西口進場，繞完冰塘才會第二次經過石口，接著直往糧棧。"),
        _("先在西側攔敵可以提早拿到賞金。把塔升到長射程可看住交叉口，西北糧棧前再留一手。"))

label td_frost_pond_briefing:
    call td_story_line(td_game.map_image, _("鴉"), _("就是這枚記號。嚴師傅的裝車籤有，糧棧門上也有。"),
        "td_story_hero_determined", "td_story_crow", "right", _("壓冰的腳印"), cue="document")
    if td_story_choices.get("open_warehouses") == "residents":
        call td_story_line(td_game.map_image, _("鴉"), _("西庫的人替我們指了押車的方向。車輪到塘邊才換道。"),
            "td_story_hero_determined", "td_story_crow", "right", _("壓冰的腳印"))
    elif td_story_choices.get("open_warehouses") == "ledger":
        call td_story_line(td_game.map_image, _("鴉"), _("黑鋼的那張原件還在我這裡。等守棧人到，再請他看背面。"),
            "td_story_hero_determined", "td_story_crow", "right", _("壓冰的腳印"))
    call td_story_line(td_game.map_image, _("守棧人"), _("底板拆去當柴了。袋子翻一翻，還能掃出半碗。可以讓他們進來烤手嗎？"),
        None, None, "narrator", _("壓冰的腳印"))
    call td_story_line(td_game.map_image, _("魘刃"), _("三個庫都說缺糧，各自關門。再過兩天，守堤的人也得走。"),
        "td_story_hero_determined", "td_story_enemy_calm", "right", _("壓冰的腳印"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("門開著。車道要繞一大圈，石口會來兩次。庫前留人，繞回來的也要接得住。"),
        "td_story_hero_determined", None, "left", _("壓冰的腳印"))
    return

label td_frost_pond_aftermath:
    call td_story_line(td_game.map_image, _("守棧人"), _("先出去的那批米，冬封前就有人領。領糧單我留了一截，剩下的送去量斗房。"),
        None, None, "narrator", _("壓冰的腳印"), cue="document")
    call td_story_line(td_game.map_image, _("魘刃"), _("有人拿走了整批，你們連碗米都要等別人開門。要是我，早把三個庫的鎖都砸了。"),
        "td_story_hero_determined", "td_story_enemy_calm", "right", _("壓冰的腳印"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("你看，這座已經開了。等我把量斗房的那份拿回來，你再跟我說哪一個人該挨罰。"),
        "td_story_hero_determined", None, "left", _("壓冰的腳印"))
    jump start
