image td_map_transfer_hall = "images/tower_defence/level_55_transfer_hall.png"

init 2 python:
    TD_TRANSFER_PASSAGE = [
        (520, 456), (575, 452), (636, 446), (704, 445), (772, 445), (841, 450),
        (911, 457), (983, 464), (1052, 468), (1117, 469), (1185, 468), (1253, 464),
        (1314, 458), (1375, 457),
    ]
    TD_TRANSFER_WEST_ENTRY = [
        (17, 184), (73, 179), (129, 174), (185, 173), (242, 178), (289, 191),
        (325, 215), (354, 247), (379, 290), (405, 335), (434, 376), (462, 406),
        (489, 430),
    ]
    TD_TRANSFER_EAST_ENTRY = [
        (1742, 18), (1694, 55), (1649, 95), (1607, 141), (1570, 193), (1542, 243),
        (1525, 296), (1509, 343), (1482, 389), (1449, 424), (1414, 444),
    ]

    TD_LEVELS[55] = dict(
        name="交割房的兩個匣", map="td_map_transfer_hall", start_gold=360, gate_hp=5, south_gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=245,
        paths=[
            TD_TRANSFER_WEST_ENTRY + TD_TRANSFER_PASSAGE + [
                (1420, 499), (1455, 534), (1482, 576), (1509, 627), (1536, 678), (1565, 729),
                (1601, 772), (1639, 807), (1683, 842), (1711, 878), (1743, 904), (1799, 903),
            ],
            TD_TRANSFER_EAST_ENTRY + TD_TRANSFER_PASSAGE[::-1] + [
                (489, 490), (460, 519), (431, 555), (401, 607), (373, 660), (343, 710),
                (313, 747), (280, 780), (247, 811), (226, 846), (208, 880), (171, 904),
                (125, 904),
            ],
        ],
        sites=[(286, 395), (1603, 420), (729, 306), (1102, 613), (513, 704), (1389, 690)],
        world_scale=0.70, lane_spacing=10, follow_path_facing=True, route_spawn_lanes=(1, 1),
        stone_foundations=True, site_path_clearance=107, tower_menu_position=(944, 876),
        route_forecast_x=927,
        route_names=(("西口敵軍", "West Column"), ("東口敵軍", "East Column")),
        gate_names=(("東封存房", "East Repository"), ("西抄驗房", "West Copy Room")),
        route_arrivals=((0, 4), (3, 0), (0, 3), (4, 0), (0, 0), (2, 0), (0, 3), (2, 0), (0, 2)),
        spawn_interval=0.64, battle_music="market", bounty_factor=0.69,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.36, enemy_health_scale=0.55,
        briefing="td_transfer_hall_briefing", aftermath="td_transfer_hall_aftermath",
        route_waves=(
            (("ground", "sword", "ground"),
             ("ground", "sword", "ground")),
            (("sword", "grass_spearman", "ground", "ground"),
             ("sword", "ground", "grass_spearman", "ground")),
            (("ground", "flying", "ice_halberdier", "sword", "ground"),
             ("ground", "desert_lancer", "sword", "ground")),
            (("sword", "ground", "ice_halberdier", "sand_warlock", "flying"),
             ("ground", "sword", "ice_halberdier", "flying", "ground")),
            (("flying", "ground", "orc_boar_rider", "sword", "ice_halberdier"),
             ("desert_lancer", "ground", "sand_warlock", "flying", "sword")),
            (("ice_halberdier", "sword", "ground", "flying", "desert_lancer", "sword"),
             ("orc_colossus", "ground", "ice_halberdier", "sword", "flying", "ground")),
            (("orc_boar_rider", "ground", "sand_warlock", "sword", "flying", "ice_halberdier"),
             ("desert_lancer", "flying", "ground", "ground", "sword", "ice_halberdier")),
            (("ice_halberdier", "sword", "ground", "ice_halberdier", "flying", "sword", "flying"),
             ("sand_warlock", "desert_lancer", "sword", "ground", "flying", "ice_halberdier", "ground")),
            (("orc_colossus", "ice_halberdier", "flying", "sword", "ground", "orc_boar_rider", "sand_warlock"),
             ("desert_lancer", "ground", "ice_halberdier", "flying", "orc_boar_rider", "sword", "flying", "ground")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[55] = "The Two Cases at the Transfer Hall"
    TD_MAP_SURVEYS[55] = (
        _("交割房的穿廊"),
        _("兩隊在同一條石廊相向行軍"),
        _("西口敵軍過廊後攻東封存房，東口敵軍過廊後攻西抄驗房。"),
        _("穿廊的塔能打兩個方向，末段地基只能守一端。兩處有各自的耐久。"))
    TD_TRANSFER_HALL_CHOICES = (
        dict(value="receipts", title=_("對收條"), detail=_("先對兩個匣號的收件筆跡。")),
        dict(value="witness", title=_("問見證人"), detail=_("問守門人看見誰搬匣。")),
        dict(value="clasp", title=_("查匣扣"), detail=_("查看木匣是否被動過。")),
    )
    TD_TRANSFER_HALL_RESPONSES = {
        "receipts": (_("交割吏"), _("收件的是兩個人，可第二筆都劃得一樣。你看，這兩筆是後補的。"),
            _("那兩筆先留著。誰改了領單，我要當面問。")),
        "witness": (_("守門人"), _("搬匣的是阿樹。他說兩匣都輕得不對，我才幫他多看了兩眼。"),
            _("先聽阿樹說。別讓他以為，我們是去抓他的。")),
        "clasp": (_("交割吏"), _("借你燈。裡頭有碎鐵，兩個匣扣都換過鉚釘。"),
            _("匣扣先別動。裡頭那些碎鐵，我帶去問阿樹。")),
    }

label td_transfer_hall_briefing:
    call td_story_line(td_game.map_image, _("交割吏"), _("四號匣在西頭，七號在東頭。領單跟匣子分放，我收東西一直是這樣。"),
        None, None, "narrator", _("交割房的兩個匣"), cue="document")
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("別搬匣。修印簿的底聯我帶來了，照原處一個個對。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("交割房的兩個匣"))
    call td_story_line(td_game.map_image, _("鴉"), _("穿廊兩頭都來人了。拿封存房那把鑰匙，我去東邊。"),
        "td_story_hero_determined", "td_story_crow", "right", _("交割房的兩個匣"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("我守穿廊。西房也留人。他們過了廊子，就各走一頭。"),
        "td_story_hero_determined", None, "left", _("交割房的兩個匣"))
    return

label td_transfer_hall_aftermath:
    call td_story_line(td_game.map_image, _("交割吏"), _("兩個匣都空了。昨天還有人在簿上寫收訖。收條在我桌上，守門人還沒走。"),
        None, None, "narrator", _("交割房的兩個匣"), cue="document")
    call screen td_story_choice(td_game.map_image, _("先從哪裡查起？"),
        TD_TRANSFER_HALL_CHOICES, _("交割房的兩個匣"), show_reward_hint=False)
    $ td_story_choices["seal_transfer"] = _return
    $ transfer_reply = TD_TRANSFER_HALL_RESPONSES[td_story_choices["seal_transfer"]]
    call td_story_line(td_game.map_image, transfer_reply[0], transfer_reply[1],
        None, None, "narrator", _("交割房的兩個匣"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("這張木籤夾在匣底。阿樹昨晚在東堆房換班，先去找他。"),
        "td_story_hero_determined", "td_story_crow", "right", _("交割房的兩個匣"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), transfer_reply[2],
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("交割房的兩個匣"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("我留下副本。你照原來的法子，把兩個匣分開鎖。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("交割房的兩個匣"))
    jump start
