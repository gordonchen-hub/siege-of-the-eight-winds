image td_map_wagon_yard = "images/tower_defence/level_58_wagon_yard.png"

init 2 python:
    TD_WAGON_CROSSINGS = ((566, 466), (1260, 529))
    TD_LEVELS[58] = dict(
        name="兩張裝車籤", map="td_map_wagon_yard", start_gold=385, gate_hp=5, south_gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=270,
        paths=[
            [
                (6, 182), (60, 181), (115, 184), (175, 193), (229, 207), (291, 230),
                (344, 259), (392, 294), (440, 332), (480, 371), (521, 414), TD_WAGON_CROSSINGS[0],
                (611, 522), (658, 575), (701, 615), (747, 656), (802, 683), (857, 700),
                (913, 709), (973, 710), (1028, 701), (1079, 683), (1128, 656), (1175, 621),
                (1218, 578), TD_WAGON_CROSSINGS[1], (1310, 475), (1359, 426), (1413, 384), (1474, 348),
                (1532, 318), (1588, 286), (1648, 258), (1703, 241), (1738, 235),
            ],
            [
                (92, 1074), (103, 1027), (119, 979), (136, 935), (157, 889), (180, 844),
                (207, 799), (240, 760), (270, 722), (307, 683), (350, 643), (394, 604),
                (438, 567), (484, 528), (527, 498), TD_WAGON_CROSSINGS[0], (610, 422), (653, 387),
                (696, 353), (747, 321), (796, 300), (849, 280), (904, 269), (961, 267),
                (1011, 275), (1059, 293), (1106, 325), (1146, 370), (1177, 415), (1205, 461),
                (1232, 495), TD_WAGON_CROSSINGS[1], (1296, 570), (1340, 615), (1386, 660), (1433, 702),
                (1486, 746), (1544, 780), (1598, 798), (1651, 806), (1717, 809),
            ],
        ],
        sites=[(299, 344), (293, 919), (558, 277), (894, 479), (1288, 312), (1310, 808), (1719, 627)],
        world_scale=0.67, lane_spacing=10, follow_path_facing=True,
        stone_foundations=True, site_path_clearance=94, tower_menu_position=(850, 833),
        route_forecast_x=960,
        route_names=(("西口車道", "West Wagon Road"), ("南口車道", "South Wagon Road")),
        gate_names=(("北車間", "North Workshop"), ("南卸臺", "South Platform")),
        route_entry_markers=((0, 172, 92), (1, 186, 1015)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((0, 4), (6, 0), (0, 7), (8, 0), (3, 0), (0, 5), (6, 0), (0, 6), (0, 2)),
        spawn_interval=0.64, battle_music="frost", bounty_factor=0.66,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.37, enemy_health_scale=0.49,
        briefing="td_wagon_yard_briefing", aftermath="td_wagon_yard_aftermath",
        route_waves=(
            (("ground", "ground", "sword", "ground"), ("ground", "sword", "ground")),
            (("sword", "grass_spearman", "ground", "ground"), ("sword", "ground", "sword", "ground")),
            (("ice_halberdier", "sword", "ground", "flying"), ("desert_lancer", "sword", "grass_spearman", "ground")),
            (("desert_lancer", "sword", "flying", "sword", "ground"),
             ("ice_halberdier", "sand_warlock", "sword", "ground", "ground")),
            (("orc_boar_rider", "desert_lancer", "flying", "ice_halberdier", "ground", "sword"),
             ("sword", "steppe_archer", "grass_spearman", "ground", "sword")),
            (("ice_halberdier", "sand_warlock", "sword", "flying", "ground", "ground"),
             ("desert_lancer", "desert_lancer", "sword", "orc_boar_rider", "ground", "flying")),
            (("orc_boar_rider", "desert_lancer", "flying", "ground", "sword", "ice_halberdier", "flying"),
             ("orc_colossus", "sword", "sand_warlock", "ground", "ice_halberdier", "sword", "flying")),
            (("orc_colossus", "ice_halberdier", "sand_warlock", "sword", "flying", "ground", "sword"),
             ("orc_boar_rider", "desert_lancer", "flying", "steppe_archer", "grass_spearman", "sword", "ground")),
            (("orc_boar_rider", "desert_lancer", "ice_halberdier", "sand_warlock", "ground", "sword", "flying", "sword"),
             ("orc_colossus", "desert_lancer", "ice_halberdier", "flying", "grass_spearman", "sword", "ground", "flying")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[58] = "Two Loading Tags"
    TD_MAP_SURVEYS[58] = (
        _("兩座地磅相連的車場"),
        _("前磅、後磅與兩處卸貨門"),
        _("西口來兵走下彎，最後往北車間。南口來兵走上彎，最後去南卸臺。兩條路在前、後磅各交會一次。"),
        _("先守哪一座磅都行。留火力看住兩扇門，隊伍過磅後還會分開。"))

label td_wagon_yard_briefing:
    call td_story_line(td_game.map_image, _("嚴師傅"), _("你們找哪一車？我手上有兩張籤，昨晚兩邊都簽了收。"),
        None, None, "narrator", _("兩張裝車籤"))
    call td_story_line(td_game.map_image, _("鴉"), _("這張是抄貨簿的。另一張有車軸油，連換輪的記號都在。哪張跟車走？"),
        "td_story_hero_determined", "td_story_crow", "right", _("兩張裝車籤"))
    call td_story_line(td_game.map_image, _("嚴師傅"), _("跟車的在北車間。南卸臺還留著輪子，我帶你們去看。"),
        None, None, "narrator", _("兩張裝車籤"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("前磅、後磅都看著。工人往兩端退，兩扇門都得留人。"),
        "td_story_hero_determined", None, "left", _("兩張裝車籤"))
    return

label td_wagon_yard_aftermath:
    call td_story_line(td_game.map_image, _("嚴師傅"), _("看這道細口。輪子有個缺，推起來每一圈就響一次。這半張籤是跟著它走的。"),
        None, None, "narrator", _("兩張裝車籤"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("抄件寫鐵件送去河邊。這張原籤背面有收貨記號，寫的是卸貨街的西庫。"),
        "td_story_hero_determined", "td_story_crow", "right", _("兩張裝車籤"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("嚴師傅，輪子留你這兒。鴉，帶我去看西庫有沒有車印。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("兩張裝車籤"))
    jump start
