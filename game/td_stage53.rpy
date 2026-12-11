image td_map_wax_foundry = "images/tower_defence/level_53_wax_foundry.png"

init 2 python:
    TD_WAX_APPROACH = [
        (21, 389), (86, 379), (149, 366), (210, 362), (274, 362), (325, 367),
        (376, 380),
    ]
    TD_WAX_SOUTH_TRUNK = [
        (397, 421), (415, 469), (435, 502), (466, 534), (508, 559), (552, 581),
        (599, 599), (652, 611), (703, 619), (753, 621), (803, 621),
    ]
    TD_WAX_SOUTH_TAIL = [
        (1485, 766), (1535, 772), (1590, 782), (1638, 788), (1693, 794), (1747, 795),
        (1789, 783),
    ]

    TD_LEVELS[53] = dict(
        name="灰爐的封蠟", map="td_map_wax_foundry", start_gold=365, gate_hp=5, south_gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=245,
        paths=[
            TD_WAX_APPROACH + [
                (409, 339), (438, 296), (468, 258), (508, 223), (551, 198), (603, 182),
                (666, 172), (726, 180), (783, 194), (841, 213), (892, 236), (947, 258),
                (1008, 265), (1066, 266), (1120, 266), (1176, 257), (1236, 240), (1285, 211),
                (1336, 181), (1386, 161), (1443, 162), (1502, 161), (1556, 169), (1608, 180),
                (1659, 192), (1714, 203), (1768, 204), (1803, 187),
            ],
            TD_WAX_APPROACH + TD_WAX_SOUTH_TRUNK + [
                (845, 595), (893, 574), (942, 559), (991, 551), (1044, 546), (1094, 545),
                (1148, 551), (1195, 565), (1244, 582), (1291, 609), (1330, 643), (1371, 674),
                (1402, 709), (1438, 752),
            ] + TD_WAX_SOUTH_TAIL,
            TD_WAX_APPROACH + TD_WAX_SOUTH_TRUNK + [
                (821, 667), (842, 712), (870, 756), (913, 789), (954, 816), (999, 836),
                (1050, 854), (1104, 858), (1156, 858), (1210, 853), (1265, 838), (1310, 821),
                (1355, 797), (1399, 770), (1438, 752),
            ] + TD_WAX_SOUTH_TAIL,
        ],
        sites=[(258, 228), (807, 333), (566, 444), (1184, 717), (1543, 293), (1593, 917)],
        tower_menu_position=(980, 382), route_forecast_x=940,
        stone_foundations=True, site_path_clearance=108, lane_spacing=9,
        world_scale=0.72, follow_path_facing=True,
        route_names=(("北路", "North Road"), ("爐上路", "Upper Foundry"), ("爐下路", "Lower Foundry")),
        gate_names=(("帳房", "Ledger House"), ("封箱場", "Packing Yard")),
        route_gate_indices=(0, 1, 1),
        route_arrivals=((0, 4, 0), (3, 0, 0), (0, 0, 5), (0, 3, 6), (5, 0, 3),
            (0, 5, 2), (2, 0, 4), (0, 4, 2), (0, 3, 1)),
        spawn_interval=0.68, battle_music="market", bounty_factor=0.70,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.30, enemy_health_scale=0.43,
        briefing="td_wax_foundry_briefing", aftermath="td_wax_foundry_aftermath",
        route_waves=(
            (("ground", "sword", "ground"),
             ("ground", "sword", "ground"),
             ()),
            (("sword", "grass_spearman", "ground"),
             (),
             ("ground", "sword", "grass_spearman", "ground")),
            ((),
             ("ground", "desert_lancer", "sword", "ground"),
             ("sword", "ground", "flying", "ground")),
            (("sword", "flying", "ground", "sword"),
             ("ground", "ice_halberdier", "sword"),
             ("ground", "desert_lancer", "sword")),
            (("flying", "sword", "ground", "grass_spearman"),
             ("sand_warlock", "ground", "sword", "ice_halberdier"),
             ("sword", "flying", "ground")),
            (("ground", "ice_halberdier", "sword", "flying"),
             ("ground", "sword", "orc_boar_rider", "ground", "sword"),
             ("sword", "flying", "sand_warlock", "ground")),
            (("ice_halberdier", "ground", "sword", "flying", "ground"),
             ("desert_lancer", "ground", "sword", "ice_halberdier", "flying"),
             ("ground", "sword", "sand_warlock", "flying")),
            (("sword", "flying", "ice_halberdier", "ground", "sword"),
             ("ice_halberdier", "ground", "flying", "orc_boar_rider", "sword"),
             ("sand_warlock", "ground", "sword", "desert_lancer", "flying")),
            (("orc_colossus", "sword", "flying", "ice_halberdier", "ground", "sword"),
             ("ice_halberdier", "flying", "sword", "ground", "orc_boar_rider", "ground"),
             ("desert_lancer", "sand_warlock", "ground", "flying", "sword", "ice_halberdier")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[53] = "Sealing Wax at the Ash Foundry"
    TD_MAP_SURVEYS[53] = (
        _("西口灰爐"),
        _("兩個岔口、兩處守備目標"),
        _("敵軍從西口進場。北路通帳房，南路在灰爐旁再次分成兩隊，繞過爐區後會合。"),
        _("分岔前可共用火力。北路先到帳房，南側兩隊都會攻向封箱場，後段須分開守。"))

label td_wax_foundry_briefing:
    call td_story_line(td_game.map_image, _("封蠟師傅"), _("昨晚接了一單封蠟。那人自己帶印，只借我的爐。我叫他在燃料簿按個指印，他拿了筆，寫的是我的姓。"),
        "td_story_hero_determined", None, "narrator", _("灰爐的封蠟"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("昨晚出礦棚的那趟車呢？"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("灰爐的封蠟"))
    call td_story_line(td_game.map_image, _("封蠟師傅"), _("車在下面等蠟乾。領燃料的簿子在上頭。你看，他們到岔口就分人了。"),
        "td_story_hero_determined", None, "narrator", _("灰爐的封蠟"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("帳房派人過去。南邊繞爐的兩條路最後都通封箱場，那裡也要有人接應。"),
        "td_story_hero_determined", None, "left", _("灰爐的封蠟"))
    return

label td_wax_foundry_aftermath:
    call td_story_line(td_game.map_image, _("封蠟師傅"), _("哪，這面還熱。翻過來，中間有道裂口。這樣的印壓深一點，就只剩半個字。"),
        "td_story_hero_determined", None, "narrator", _("灰爐的封蠟"))
    call td_story_line(td_game.map_image, _("鴉"), _("燃料簿的名字是假的，領灰的單子倒蓋得清楚。和封箱木片是同一個缺口。"),
        "td_story_hero_determined", "td_story_crow", "right", _("灰爐的封蠟"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("把兩張都帶走。到舊印庫先找修印的簿子，再看是誰把那方裂印領出去。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("灰爐的封蠟"))
    jump start
