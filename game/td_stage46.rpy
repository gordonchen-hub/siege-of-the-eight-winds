image td_map_tide_gauge = "images/tower_defence/level_46_tide_gauge.png"

init 2 python:
    TD_TIDE_GAUGE_JOIN = [
        (1199, 529), (1244, 525), (1298, 528), (1356, 534), (1426, 538),
        (1499, 543), (1578, 546), (1647, 556), (1701, 568), (1740, 577), (1771, 586),
    ]
    TD_LEVELS[46] = dict(
        name="潮尺站的夜簿", map="td_map_tide_gauge", start_gold=370, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=300,
        paths=[
            [(18, 311), (70, 303), (138, 292), (207, 279), (276, 270),
             (356, 265), (436, 264), (517, 259), (586, 256), (666, 259),
             (730, 269), (790, 285), (847, 309), (898, 341), (942, 374),
             (989, 399), (1038, 421), (1089, 442), (1136, 466), (1172, 497)] + TD_TIDE_GAUGE_JOIN,
            [(18, 704), (79, 710), (145, 720), (217, 730), (299, 737),
             (379, 745), (459, 752), (534, 756), (596, 759), (666, 757),
             (746, 757), (827, 756), (896, 755), (951, 754), (998, 743),
             (1056, 715), (1109, 682), (1140, 644), (1161, 601), (1182, 560)] + TD_TIDE_GAUGE_JOIN,
        ],
        sites=[(575, 145), (379, 473), (337, 871), (969, 545), (1416, 703)],
        tower_menu_position=(970, 935),
        stone_foundations=True, site_path_clearance=108, lane_spacing=15,
        world_scale=0.82, follow_path_facing=True,
        slow_bridge=(1, 590, 963, 0.78),
        route_names=(("高堤", "High Bank"), ("木橋", "Footbridge")),
        route_entry_markers=((0, 170, 178), (1, 160, 631)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((0, 0), (0, 5), (6, 0), (0, 6), (3, 0), (8, 0), (0, 4), (0, 0), (2, 0)),
        spawn_interval=0.52, battle_music="sorrow", bounty_factor=0.67,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.39, enemy_health_scale=0.56,
        briefing="td_tide_gauge_briefing", aftermath="td_tide_gauge_aftermath",
        route_waves=(
            (("ground", "sword", "ground", "steppe_archer"),
             ("ground", "sword", "ground")),
            (("ice_halberdier", "ground", "sand_warlock", "sword", "ground"),
             ("sword", "desert_lancer", "grass_spearman", "ground")),
            (("ice_halberdier", "steppe_archer", "sword", "ground"),
             ("flying", "sword", "desert_lancer", "flying", "ground", "sand_warlock")),
            (("orc_boar_rider", "ground", "sword", "flying", "ice_halberdier", "ground"),
             ("ground", "desert_lancer", "ice_halberdier", "sword", "ground")),
            (("flying", "steppe_archer", "flying", "ground", "ice_halberdier"),
             ("sword", "sand_warlock", "orc_boar_rider", "flying", "sword", "ground")),
            (("ground", "ice_halberdier", "orc_boar_rider", "sand_warlock", "sword"),
             ("ice_halberdier", "desert_lancer", "flying", "desert_lancer", "steppe_archer", "ground", "flying")),
            (("orc_colossus", "ice_halberdier", "ground", "sword", "sand_warlock", "ground"),
             ("sword", "flying", "orc_boar_rider", "grass_spearman", "sword", "desert_lancer", "flying")),
            (("ice_halberdier", "flying", "flying", "ground", "steppe_archer", "flying", "sand_warlock"),
             ("orc_boar_rider", "ice_halberdier", "flying", "sword", "desert_lancer", "sword", "ground")),
            (("orc_boar_rider", "flying", "ice_halberdier", "steppe_archer", "sand_warlock", "flying", "ground"),
             ("orc_colossus", "desert_lancer", "flying", "ice_halberdier", "desert_lancer", "sword", "flying", "sand_warlock")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[46] = "The Tide Gauge's Night Ledger"
    TD_CAMPAIGN_ARC_NAMES[10] = ("潮尺站的夜簿", "The Tide Gauge's Night Ledger")
    TD_CAMPAIGN_ARC_ATTACKERS[10] = ("扣船護衛", "Seizure Detail")
    TD_MAP_SURVEYS[46] = (
        _("潮尺站"), _("高堤、低木橋與水線樁"),
        _("高堤與木橋路在站前合流。木板濕滑，地面敵兵過橋時減速。"),
        _("依出兵倒數分配火力。飛兵能直接越過木橋。"))

label td_tide_gauge_briefing:
    call td_story_line(td_game.map_image, _("值夜人"), _("四號船昨晚在外樁。靠岸那艘是空的，船底擦著石階，吵得我上去罵人。"),
        None, None, "narrator", _("潮尺站的夜簿"))
    call td_story_line(td_game.map_image, _("鴉"), _("這兩欄都寫靠岸。你昨晚看錯，還是今天有人來找過你？"),
        "td_story_hero_determined", "td_story_crow", "right", _("潮尺站的夜簿"))
    call td_story_line(td_game.map_image, _("值夜人"), _("我自己的簿子在窗下。我先去拿。那邊木板濕，你們慢點走。"),
        None, None, "narrator", _("潮尺站的夜簿"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("橋頭有人。鴉，你陪他去，我守門。"),
        "td_story_hero_determined", "td_story_crow", "left", _("潮尺站的夜簿"))
    return

label td_tide_gauge_aftermath:
    call td_story_line(td_game.map_image, _("鴉"), _("我在外樁找到你說的刻痕了。有一條麻繩還夾在上面。"),
        "td_story_hero_determined", "td_story_crow", "right", _("潮尺站的夜簿"))
    call td_story_line(td_game.map_image, _("值夜人"), _("繩是我割的。船壓得深，水一退，繩子扯得樁要倒。我以為要賠一根。"),
        None, None, "narrator", _("潮尺站的夜簿"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("外樁那艘才有貨。去哪裡卸？"),
        "td_story_hero_determined", "td_story_crow", "left", _("潮尺站的夜簿"))
    call td_story_line(td_game.map_image, _("鴉"), _("簿上寫三更改泊下灘。那邊有秤，還有另一個人能問。"),
        "td_story_hero_determined", "td_story_crow", "right", _("潮尺站的夜簿"), cue="document")
    jump start
