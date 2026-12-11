image td_map_mine_crossing = "images/tower_defence/level_52_mine_crossing.png"

init 2 python:
    TD_MINE_CROSSING = (998, 536)
    TD_LEVELS[52] = dict(
        name="礦棚外的人", map="td_map_mine_crossing", start_gold=360, gate_hp=5, south_gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=245,
        paths=[
            [
                (21, 345), (80, 333), (144, 313), (204, 295), (264, 286), (326, 288),
                (381, 294), (439, 309), (498, 332), (553, 370), (605, 407), (660, 441),
                (719, 463), (789, 481), (857, 498), (927, 515), (998, 536), (1070, 557),
                (1136, 574), (1198, 590), (1260, 608), (1317, 635), (1372, 669), (1414, 710),
                (1453, 749), (1494, 790), (1539, 823), (1585, 844), (1644, 856), (1702, 853),
                (1756, 842), (1787, 831),
            ],
            [
                (1562, 20), (1526, 68), (1494, 114), (1462, 160), (1437, 208), (1417, 255),
                (1395, 302), (1367, 339), (1324, 371), (1272, 397), (1217, 419), (1163, 440),
                (1115, 467), (1057, 499), (998, 536), (946, 566), (896, 600), (847, 642),
                (814, 685), (789, 731), (772, 778), (746, 819), (712, 852), (672, 881),
                (628, 903), (572, 914), (511, 912), (452, 914), (401, 926), (349, 948),
                (303, 969), (248, 972), (204, 956),
            ],
        ],
        sites=[(297, 425), (673, 323), (957, 398), (1504, 637), (568, 779), (1296, 169)],
        tower_menu_position=(960, 171), route_forecast_x=587,
        stone_foundations=True, site_path_clearance=103, lane_spacing=12,
        world_scale=0.71, follow_path_facing=True,
        route_names=(("採石路", "Quarry Road"), ("運礦路", "Haul Road")),
        gate_names=(("東礦棚", "East Mine Shelter"), ("西礦棚", "West Mine Shelter")),
        route_entry_markers=((0, 157, 235), (1, 1574, 216)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((0, 5), (3, 0), (0, 6), (6, 0), (0, 2), (4, 0), (0, 6), (3, 0), (0, 3)),
        spawn_interval=0.64, battle_music="frost", bounty_factor=0.69,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.37, enemy_health_scale=0.56,
        briefing="td_mine_crossing_briefing", aftermath="td_mine_crossing_aftermath",
        route_waves=(
            (("ground", "sword", "ground"), ("ground", "sword", "ground")),
            (("sword", "ground", "ice_halberdier", "ground"), ("ground", "sword", "grass_spearman", "ground")),
            (("ground", "ice_halberdier", "flying", "sword", "ground"),
             ("sword", "desert_lancer", "ground", "sword")),
            (("sword", "ground", "ice_halberdier", "sand_warlock", "flying"),
             ("ground", "sword", "ice_halberdier", "flying", "ground")),
            (("flying", "orc_boar_rider", "sword", "ground", "ice_halberdier"),
             ("desert_lancer", "ground", "sand_warlock", "sword", "flying")),
            (("ice_halberdier", "sword", "ground", "flying", "desert_lancer", "sword"),
             ("orc_colossus", "ground", "ice_halberdier", "sword", "flying", "sword")),
            (("orc_boar_rider", "ground", "sand_warlock", "sword", "flying", "ice_halberdier"),
             ("desert_lancer", "flying", "ground", "ground", "sword", "ice_halberdier")),
            (("ice_halberdier", "sword", "ground", "ice_halberdier", "flying", "sword", "flying"),
             ("sand_warlock", "desert_lancer", "sword", "ground", "flying", "ice_halberdier", "ground")),
            (("orc_colossus", "ice_halberdier", "flying", "sword", "ground", "orc_boar_rider", "sand_warlock"),
             ("desert_lancer", "ground", "ice_halberdier", "flying", "orc_boar_rider", "sword", "flying", "ground")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[52] = "The People at the Mine Shelters"
    TD_MAP_SURVEYS[52] = (
        _("舊礦棚"), _("斜交的採石路、運礦路與兩處避難棚"),
        _("兩隊穿過同一個路口，沿原路各自前進。採石路到東棚，運礦路到西棚。"),
        _("路口附近的地基能照看兩隊。兩棚各算耐久，請留火力守各自的末段。"))

label td_mine_crossing_briefing:
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("我是來問運單的。刀留在路口，你們想隔著門說也行。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("礦棚外的人"))
    call td_story_line(td_game.map_image, _("卸車工"), _("你認得這圈記號，總該認得我弟吧？他跟著末班車走，到今天還沒回來。"),
        None, None, "narrator", _("礦棚外的人"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("周小川。我記得他右腳怕冷。你坐著說，我請人去叫西棚的班頭。"),
        "td_story_hero_determined", "td_story_warlord_stern", "right", _("礦棚外的人"))
    call td_story_line(td_game.map_image, _("鴉"), _("先讓小孩進棚。坡上兩隊到路口會各走一邊，東西都得留人。"),
        "td_story_hero_determined", "td_story_crow", "right", _("礦棚外的人"), cue="tension")
    return

label td_mine_crossing_aftermath:
    call td_story_line(td_game.map_image, _("卸車工"), _("西棚說他最後一趟只負責綁篷。車裡塞的是什麼，他一路都沒看見。"),
        None, None, "narrator", _("礦棚外的人"))
    call td_story_line(td_game.map_image, _("班頭"), _("驗印的人在灰爐。他用熱蠟封箱。要找名字，去翻那邊領燃料的簿子。"),
        None, None, "narrator", _("礦棚外的人"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("小川的班我會再問。你們把家人留這兒，鴉和我去灰爐。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("礦棚外的人"))
    jump start
