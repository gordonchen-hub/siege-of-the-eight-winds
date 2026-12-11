image td_map_council_porticoes = "images/tower_defence/level_39_council_porticoes.png"

init 2 python:
    TD_LEVELS[39] = dict(
        name="議門三路", map="td_map_council_porticoes", start_gold=1150, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=610,
        paths=[
            [(533, 30), (548, 93), (560, 149), (584, 184), (628, 209),
             (686, 228), (745, 233), (819, 227), (884, 223), (947, 226),
             (1002, 238), (1058, 261), (1109, 288), (1161, 323), (1205, 370),
             (1241, 415), (1285, 477), (1302, 513), (1323, 539), (1376, 531),
             (1450, 530), (1613, 532), (1719, 534), (1779, 530)],
            [(26, 572), (118, 572), (186, 572), (230, 561), (278, 543),
             (327, 515), (374, 488), (420, 472), (469, 465), (520, 467),
             (573, 476), (629, 491), (689, 518), (752, 543), (811, 559),
             (870, 569), (945, 574), (1027, 573), (1100, 568), (1177, 560),
             (1240, 549), (1323, 539), (1376, 531), (1450, 530), (1613, 532),
             (1719, 534), (1779, 530)],
            [(555, 1054), (572, 999), (595, 952), (628, 921), (666, 892),
             (725, 877), (793, 869), (861, 861), (923, 846), (990, 826),
             (1048, 806), (1102, 769), (1146, 729), (1195, 685), (1239, 647),
             (1282, 613), (1309, 577), (1323, 539), (1376, 531), (1450, 530),
             (1613, 532), (1719, 534), (1779, 530)],
        ],
        sites=[(369, 259), (843, 379), (822, 700), (1379, 244), (1502, 710)],
        stone_foundations=True, site_path_clearance=125.0, lane_spacing=20,
        route_names=(("北路", "North"), ("中路", "Center"), ("南路", "South")),
        briefing="td_council_porticoes_briefing", aftermath="td_council_porticoes_aftermath",
        spawn_interval=0.48, battle_music="desert",
        route_waves=(
            (("ground", "sword", "ground", "ice_halberdier", "ground"),
             ("sword", "ground", "sword", "desert_lancer"),
             ()),
            ((),
             ("ground", "ice_halberdier", "sword", "sand_warlock", "ground"),
             ("desert_lancer", "ground", "sword", "flying", "sword")),
            (("flying", "sword", "ground", "flying", "ice_halberdier", "ground"),
             (),
             ("desert_lancer", "sword", "ground", "orc_boar_rider", "sword")),
            (("ice_halberdier", "ground", "orc_boar_rider", "sword", "sand_warlock", "ground"),
             ("ground", "flying", "sword", "flying", "ice_halberdier", "sword"),
             ()),
            (("flying", "ice_halberdier", "ground", "flying"),
             ("ice_halberdier", "ground", "sand_warlock", "sword", "ground"),
             ("sword", "desert_lancer", "ground", "desert_lancer")),
            (("sword", "flying", "ground", "desert_lancer"),
             ("orc_colossus", "sword", "ground", "ice_halberdier", "sand_warlock"),
             ("desert_lancer", "flying", "ground", "sword", "desert_lancer")),
            (("flying", "sword", "flying", "ice_halberdier", "ground"),
             ("orc_boar_rider", "ice_halberdier", "ground", "sand_warlock", "sword"),
             ("desert_lancer", "ground", "desert_lancer", "flying", "sword")),
            (("ice_halberdier", "ground", "orc_boar_rider", "flying", "desert_lancer"),
             ("ground", "sand_warlock", "sword", "ice_halberdier", "orc_boar_rider", "ground"),
             ("flying", "desert_lancer", "ground", "flying", "sword")),
            (("flying", "ice_halberdier", "orc_boar_rider", "flying", "sword", "ground"),
             ("orc_colossus", "ice_halberdier", "sand_warlock", "sword", "ground", "orc_boar_rider"),
             ("desert_lancer", "sword", "flying", "desert_lancer", "ground", "flying")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[39] = "Three Roads to the Council"
    TD_MAP_SURVEYS[39] = (
        _("盛京議事廳外"), _("三路匯進同一座議門"),
        _("北、中、南三條石路各自繞過院地，到東側議門前才會合。"),
        _("前四波輪流走兩路，第五波起三路夾攻。南路較短，優先防備快騎；議門前的陣地能收住漏網的敵軍。"))

label td_council_porticoes_briefing:
    call td_story_line(td_game.map_image, _("門房"), _("小門進去那位是你的人？他抱著一張紙，連喝水都不肯放。"),
        "td_story_hero_determined", None, "narrator", _("議門三路"))
    call td_story_line(td_game.map_image, _("鴉"), _("你讓他留著。這張車票上的簽字，你看過嗎？"),
        "td_story_hero_determined", "td_story_crow", "right", _("議門三路"), cue="document")
    call td_story_line(td_game.map_image, _("門房"), _("像我名冊裡的一個人。別沾水，那頁我等一下翻給你。外面那幾個……也是來等開議的？"),
        "td_story_hero_determined", None, "narrator", _("議門三路"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("來等你翻那一頁的。先進去。鴉，南邊路短，留弓手。"),
        "td_story_hero_determined", "td_story_crow", "left", _("議門三路"))
    return

label td_council_porticoes_aftermath:
    call td_story_line(td_game.map_image, _("門房"), _("喏。你看最後那一捺。我每天叫他簽，他每次都劃到下一行。"),
        "td_story_hero_determined", None, "narrator", _("議門三路"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("車票也是。我只抄這行。往前兩頁先別翻，讓他自己說那晚幾時進來的。"),
        "td_story_hero_determined", "td_story_crow", "right", _("議門三路"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("原冊你拿著，跟我們進去。等庫吏到了，再把兩張都攤開。"),
        "td_story_hero_determined", "td_story_crow", "left", _("議門三路"))
    jump start
