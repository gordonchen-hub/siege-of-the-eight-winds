image td_map_seal_archive = "images/tower_defence/level_54_seal_archive.png"

init 2 python:
    TD_LEVELS[54] = dict(
        name="舊印庫的修補簿", map="td_map_seal_archive", start_gold=355, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=245,
        paths=[[
            (124, 15), (132, 50), (147, 88), (173, 121), (204, 147), (253, 165),
            (304, 177), (365, 182), (435, 184), (511, 184), (588, 184), (667, 184),
            (746, 181), (821, 180), (900, 179), (983, 180), (1066, 181), (1147, 184),
            (1230, 186), (1316, 186), (1395, 188), (1461, 191), (1516, 196), (1562, 210),
            (1598, 232), (1625, 261), (1642, 293), (1647, 323), (1640, 351), (1625, 383),
            (1598, 412), (1558, 434), (1515, 445), (1447, 450), (1365, 450), (1284, 449),
            (1201, 449), (1118, 448), (1032, 446), (950, 446), (865, 448), (781, 446),
            (702, 446), (621, 448), (542, 449), (471, 451), (405, 457), (354, 474),
            (317, 499), (293, 531), (286, 564), (288, 592), (299, 622), (322, 650),
            (357, 670), (400, 684), (455, 692), (517, 698), (597, 699), (683, 699),
            (766, 698), (850, 694), (929, 691), (1004, 691), (1083, 694), (1164, 698),
            (1246, 702), (1329, 707), (1410, 709), (1491, 712), (1567, 713), (1631, 715),
            (1680, 715), (1690, 715),
        ]],
        sites=[(466, 303), (1029, 310), (1457, 312), (642, 577), (1175, 574), (464, 834)],
        tower_menu_position=(733, 890), battle_hud_left_x=246,
        stone_foundations=True, site_path_clearance=107,
        world_scale=0.69, lane_spacing=11, follow_path_facing=True,
        gate_names=(("印庫", "Seal Archive"),),
        briefing="td_seal_archive_briefing", aftermath="td_seal_archive_aftermath",
        spawn_interval=0.65, battle_music="frost", bounty_factor=0.65,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.43, enemy_health_scale=0.98,
        waves=(
            ("ground", "ground", "sword", "grass_spearman", "ground", "sword", "sword"),
            ("ice_halberdier", "ground", "sword", "ground", "desert_lancer", "sword", "ground", "ground"),
            ("ground", "ice_halberdier", "sword", "flying", "ground", "desert_lancer", "flying", "sword",
             "ground"),
            ("ice_halberdier", "sword", "ice_halberdier", "ground", "sand_warlock", "flying", "desert_lancer", "flying",
             "sword", "ground"),
            ("orc_boar_rider", "ice_halberdier", "sword", "ground", "sand_warlock", "flying", "desert_lancer", "ground",
             "flying", "sword", "desert_lancer"),
            ("orc_colossus", "sword", "ground", "ice_halberdier", "desert_lancer", "flying", "steppe_archer", "sword",
             "ice_halberdier", "flying", "ground", "desert_lancer"),
            ("ice_halberdier", "orc_boar_rider", "sand_warlock", "ground", "sword", "flying", "steppe_archer", "flying",
             "desert_lancer", "ice_halberdier", "sword", "desert_lancer", "flying"),
            ("orc_boar_rider", "ice_halberdier", "sword", "ground", "sand_warlock", "flying", "desert_lancer", "flying",
             "sword", "ground", "steppe_archer", "flying", "ice_halberdier", "desert_lancer"),
            ("orc_colossus", "ice_halberdier", "ground", "orc_boar_rider", "sword", "flying", "ice_halberdier", "desert_lancer",
             "sand_warlock", "flying", "sword", "steppe_archer", "flying", "ground", "desert_lancer", "flying"),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[54] = "The Seal Archive Register"
    TD_MAP_SURVEYS[54] = (
        _("舊印庫的三道坡"),
        _("兩次折返通往同一座印庫"),
        _("敵軍沿上坡向東，繞到中坡又往西，最後沿下坡攻向印庫。"),
        _("兩波兵可能同時走在同一座塔旁的上下坡。東彎適合提早削弱重甲，下坡補防能攔下追過前軍的快兵。"))

label td_seal_archive_briefing:
    call td_story_line(td_game.map_image, _("守庫人"), _("這缺口我認得。那方印摔在石階上，我拿銅絲綁過。"),
        None, None, "narrator", _("舊印庫的修補簿"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("誰來取的印？簿子還在嗎？"),
        "td_story_hero_determined", "td_story_warlord_stern", "right", _("舊印庫的修補簿"))
    call td_story_line(td_game.map_image, _("守庫人"), _("那頁被撕了。我怕少一頁要賠，就留了張底聯。收在東頭庫裡。"),
        None, None, "narrator", _("舊印庫的修補簿"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("你進去拿。兵得繞兩道坡，快馬會追上前隊。下面也留一班人。"),
        "td_story_hero_determined", None, "left", _("舊印庫的修補簿"))
    return

label td_seal_archive_aftermath:
    call td_story_line(td_game.map_image, _("守庫人"), _("摸這裡。紙上有兩個凹痕，旁邊各抄了一個匣號。"),
        None, None, "narrator", _("舊印庫的修補簿"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("一方印能裝兩個匣？"),
        "td_story_hero_determined", "td_story_crow", "right", _("舊印庫的修補簿"))
    call td_story_line(td_game.map_image, _("守庫人"), _("修壞就得補一方。我把舊印封起來了。這裡有收條，說原件和補刻都送去了交割房。"),
        None, None, "narrator", _("舊印庫的修補簿"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("底聯交給我。你先鎖門，我們去交割房對匣號。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("舊印庫的修補簿"))
    jump start
