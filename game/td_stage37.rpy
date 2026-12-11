image td_map_foundry_audit = "images/tower_defence/level_37_foundry.png"

init 2 python:
    TD_LEVELS[37] = dict(
        name="鑄場的驗收單", map="td_map_foundry_audit", start_gold=1100, gate_hp=5,
        max_waves=8, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=535,
        paths=[
            [(23, 174), (131, 173), (248, 173), (311, 178), (364, 192),
             (425, 225), (482, 263), (536, 293), (593, 318), (647, 328),
             (699, 328), (751, 317), (806, 302), (860, 289), (919, 281),
             (975, 281), (1025, 292), (1073, 313), (1121, 343), (1168, 379),
             (1223, 419), (1275, 450), (1329, 476), (1378, 488), (1432, 494),
             (1539, 494), (1677, 494), (1774, 489)],
            [(620, 923), (651, 912), (678, 898), (705, 870), (741, 830),
             (781, 794), (821, 766), (870, 730), (923, 716), (984, 702),
             (1048, 691), (1109, 675), (1172, 655), (1232, 627), (1286, 591),
             (1337, 543), (1386, 511), (1432, 494), (1539, 494), (1677, 494),
             (1774, 489)],
        ],
        sites=[(281, 325), (666, 215), (792, 642), (1137, 817), (1550, 325), (1511, 651)],
        stone_foundations=True, site_path_clearance=105.0, lane_spacing=22,
        briefing="td_foundry_audit_briefing", aftermath="td_foundry_audit_aftermath",
        spawn_interval=0.51, battle_music="market", thief_shortcut_route=1,
        route_waves=(
            (("ground", "ground", "sword", "ice_halberdier", "ground", "sword"),
             ("sword", "ground", "desert_lancer")),
            (("sword", "flying", "ground", "sword", "flying", "ground"),
             ("desert_lancer", "sword", "ground", "ice_halberdier")),
            (("ice_halberdier", "ground", "sand_warlock", "sword", "ice_halberdier", "ground"),
             ("orc_boar_rider", "sword", "desert_lancer", "ground", "sword")),
            (("ice_halberdier", "sword", "ground", "orc_boar_rider", "sand_warlock", "ground", "sword"),
             ("desert_lancer", "desert_lancer", "flying", "ground", "sword", "flying")),
            (("flying", "ground", "desert_lancer", "sword", "flying", "sword", "ground"),
             ("ice_halberdier", "sword", "orc_boar_rider", "ground", "sand_warlock", "desert_lancer")),
            (("orc_boar_rider", "ice_halberdier", "ground", "sand_warlock", "sword", "flying", "ground", "ice_halberdier"),
             ("flying", "desert_lancer", "sword", "flying", "desert_lancer", "sword", "ground")),
            (("ice_halberdier", "ground", "desert_lancer", "flying", "sword", "ground", "orc_boar_rider", "sword"),
             ("orc_boar_rider", "sword", "ice_halberdier", "sand_warlock", "flying", "ground", "desert_lancer")),
            (("orc_boar_rider", "ground", "desert_lancer", "flying", "ice_halberdier", "sword", "ground", "sand_warlock"),
             ("ice_halberdier", "flying", "desert_lancer", "sword", "ground", "orc_boar_rider", "flying", "sword")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[37] = "The Foundry Inspection Slip"
    TD_MAP_SURVEYS[37] = (
        _("西城鑄場"), _("鑄槽主路與爐房運料短路"),
        _("主路繞過鑄槽，爐房側門的運料路則直接通向東門前的匯流口。"),
        _("最後一波的信差走運料短路，會穿過兵營防線。預留遠程塔或烈焰攔截，擊倒後要親手撿起圖紙。"))
    TD_GUIDE_DIALOGUES["thief_warning_37"] = [
        dict(speaker=_("鴉"), image="td_story_crow",
            text=_("側門那個背筒子的人。信差走運料短路，兵營留不住他。用遠程塔或烈焰，打掉記得撿。")),
    ]

screen td_foundry_shortcut_marker():
    frame:
        xcenter 790
        ycenter 969
        background Solid("#161b24dc")
        padding (10, 4)
        text td_ui("爐房側門・運料短路", "Foundry side door: material road") size 18 color "#ffe2b1"

label td_foundry_audit_briefing:
    call td_story_line(td_game.map_image, _("斷牙戰主・格魯罕"), _("等一下，秤再借我。這一根比帳上重八斤。"),
        "td_story_hero_determined", "td_story_orc_warchief", "right", _("鑄場的驗收單"))
    call td_story_line(td_game.map_image, _("鑄工"), _("那根沒交給守軍。這幾根都是做給夜裡來載的，車也不用我們推。"),
        "td_story_hero_determined", None, "narrator", _("鑄場的驗收單"))
    call td_story_line(td_game.map_image, _("鴉"), _("你還記得車走哪邊？西口擠了兵，爐房側門那條路還開著。"),
        "td_story_hero_determined", "td_story_crow", "right", _("鑄場的驗收單"))
    call td_story_line(td_game.map_image, _("鑄工"), _("就那條。別站在軌痕上，運料的人從那邊跑，一眨眼就到門口。"),
        "td_story_hero_determined", None, "narrator", _("鑄場的驗收單"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("你進屋，把秤留下。鴉，留人盯側門。人過來先喊一聲。"),
        "td_story_hero_determined", "td_story_crow", "left", _("鑄場的驗收單"))
    return

label td_foundry_audit_aftermath:
    call td_story_line(td_game.map_image, _("鑄工"), _("後門鑰匙在我這，押車的人沒拿走。只是……名字我不敢寫，你看車票背面。"),
        "td_story_hero_determined", None, "narrator", _("鑄場的驗收單"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("東庫的章。前面三張都寫著同一趟，只有這張多一個空車回程。"),
        "td_story_hero_determined", "td_story_crow", "right", _("鑄場的驗收單"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("車票我帶走，秤你收好。要是還有人來拿，你就請他自己來東庫找我。"),
        "td_story_hero_determined", "td_story_crow", "left", _("鑄場的驗收單"))
    jump start
