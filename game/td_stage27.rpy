image td_map_roastery_spiral = "images/tower_defence/vampire_campaign/level_27_roastery_spiral.png"

init 2 python:
    # The original layout remains the reference for loaded battles.
    TD_ROASTERY_LEGACY_LEVEL = TD_LEVELS[27]
    TD_LEVELS[27] = dict(
        TD_ROASTERY_LEGACY_LEVEL, map="td_map_roastery_spiral",
        paths=[[
            (6, 424), (69, 419), (129, 403), (183, 380), (241, 342), (292, 296),
            (343, 241), (400, 194), (457, 162), (519, 139), (588, 125), (661, 118),
            (743, 118), (830, 119), (919, 118), (1008, 119), (1093, 118), (1182, 124),
            (1271, 130), (1357, 142), (1438, 160), (1518, 181), (1594, 207), (1663, 243),
            (1718, 292), (1757, 340), (1787, 393), (1809, 449), (1824, 504), (1829, 564),
            (1825, 629), (1813, 683), (1791, 736), (1767, 778), (1727, 813), (1670, 842),
            (1598, 865), (1523, 879), (1440, 886), (1354, 891), (1265, 893), (1178, 892),
            (1092, 892), (1005, 891), (918, 888), (831, 889), (744, 886), (663, 886),
            (581, 881), (508, 869), (442, 845), (386, 803), (351, 752), (328, 696),
            (322, 635), (336, 578), (365, 529), (402, 489), (454, 464), (513, 444),
            (578, 435), (643, 436), (709, 440), (775, 453), (845, 468), (913, 481),
            (971, 483),
        ]],
        sites=[(215, 179), (733, 285), (1607, 427), (1450, 728), (557, 630), (901, 660)],
        start_gold=365, world_scale=0.72, lane_spacing=12,
        stone_foundations=True, site_path_clearance=112, follow_path_facing=True,
        gate_names=(("深焙庫", "Roast Store"),), tower_menu_position=(1190, 305),
        spawn_interval=0.51, bounty_factor=0.43, carry_divisor=8,
        opening_health_scale=0.41, enemy_health_scale=0.62,
    )
