# The Northern Post. Only the road is painted into the background. Legal
# foundations and the protected crossing are independent of the terrain art.
image td_map_north_post = "images/tower_defence/level_31_north_post.png"

init 2 python:
    TD_LEVELS[31] = dict(
        name="橋上的證人", map="td_map_north_post", start_gold=1100, gate_hp=5,
        max_waves=8, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=400,
        paths=[[(35, 322), (160, 324), (260, 345), (340, 355), (450, 341),
                (530, 345), (610, 370), (680, 425), (740, 467), (800, 515),
                (860, 549), (1780, 549)],
               [(35, 780), (160, 769), (260, 741), (340, 731), (450, 741),
                (530, 736), (610, 708), (680, 656), (740, 611), (800, 575),
                (860, 549), (1780, 549)]],
        sites=[(410, 186), (441, 527), (420, 904), (1250, 355),
               (1255, 732), (1535, 344), (1545, 763)],
        stone_foundations=True, site_path_clearance=105.0, lane_spacing=26, spawn_interval=0.43,
        briefing="td_north_post_briefing", aftermath="td_north_post_aftermath", witness_crossing=1160,
        witness_hp=3,
        waves=(
            ("ground", "sword", "ground", "ground", "sword", "ground"),
            ("ground", "sword", "night_seizer", "ground", "sword", "ground", "sword"),
            ("ice_halberdier", "ground", "sword", "ground", "ice_halberdier", "sword", "ground", "sword"),
            ("ground", "ice_halberdier", "sword", "ground", "night_seizer", "sword", "flying", "ground", "night_seizer"),
            ("ice_halberdier", "flying", "ground", "sword", "ice_halberdier", "flying", "ground", "sword", "ground", "sword"),
            ("ground", "ice_halberdier", "night_seizer", "sword", "ground", "ice_halberdier", "sword", "night_seizer", "ground", "sword", "flying"),
            ("ice_halberdier", "sword", "flying", "ice_halberdier", "ground", "flying", "sword", "ice_halberdier", "ground", "sword", "ground", "flying"),
            ("ice_halberdier", "sword", "night_seizer", "ground", "flying", "ice_halberdier", "night_seizer", "ground", "sword", "ice_halberdier", "night_seizer", "flying", "sword"),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[31] = "Witness on the Bridge"
    TD_CAMPAIGN_ARC_NAMES[7] = ("北驛護送", "The Northern Post Escort")
    TD_CAMPAIGN_ARC_ATTACKERS[7] = ("淨夜軍先遣隊", "Night Purge Vanguard")
    TD_MAP_SURVEYS[31] = (
        _("北驛橋"), _("溪谷晚藍與灰白石路"),
        _("兩條西岸石路在橋前會合。換馬吏帶著帳本等在東岸。"),
        _("截押隊有金色標記。讓三人越過橋頭，證人就會被帶走。保住他，也別讓普通士兵闖進驛門。"))
    TDEnemy.DATA["night_seizer"] = dict(name=_("淨夜截押隊"), image="td_enemy_thief",
        hp=211, speed=84, reward=36, armor=1.4, zoom=0.64, damage=22,
        attack_time=0.87, blockable=True, bar_offset=73)

    def td_north_post_crossing(game, enemy):
        return (game.level.get("witness_crossing") is not None and
            enemy.kind == "night_seizer" and enemy.hp > 0.0 and
            enemy.x >= game.level["witness_crossing"])


screen td_north_post_objective(game):
    $ crossing = game.level["witness_crossing"]
    $ wave_warning = min(game.max_waves, max(1, game.wave + 1))
    $ seizers_in_next_wave = game.level["waves"][wave_warning - 1].count("night_seizer")
    frame:
        xpos 16
        ypos 78
        background Solid("#121e2be8")
        padding (14, 8)
        vbox:
            spacing 3
            text (td_ui("護送證人　%d / %d", "Witness escort  %d / %d") % (game.witness_hp, game.level["witness_hp"])) size 26 color "#ffe6a5"
            if game.wave < game.max_waves and seizers_in_next_wave:
                text (td_ui("第 %d 波有截押隊 ×%d", "Wave %d has %d seizers") % (wave_warning, seizers_in_next_wave)) size 19 color "#ffe2a4"
    add Solid("#ffd06ce8", xysize=(5, 107)) xcenter crossing ycenter 549
    text td_ui("證人站", "Witness post"):
        xcenter crossing
        ycenter 477
        size 23
        color "#ffe3a4"
        outlines [(3, "#1b202a", 0, 0)]


label td_north_post_briefing:
    call td_story_line(td_game.map_image, _("鴉"), _("帳上那三匹馬，每個驛站都記成死了。可我剛去看過，有一匹還會踢人。"),
        "td_story_hero_determined", "td_story_crow", "right", _("橋上的證人"), cue="document")
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("換馬的人呢？"),
        "td_story_hero_determined", "td_story_crow", "left", _("橋上的證人"))
    call td_story_line(td_game.map_image, _("鴉"), _("人在橋那頭。扣了他半年工錢，他就把馬料收據全留著。有人正帶兵來要那些收據。"),
        "td_story_hero_determined", "td_story_crow", "right", _("橋上的證人"))
    call td_story_line(td_game.map_image, _("伊莉莎白"), _("他來作證，還得自己付回程的馬錢？你們盛京的帳真好做。"),
        "td_story_hero_determined", "td_vampire_elizabeth_smirk", "right", _("橋上的證人"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("我出。鴉，先領他進城。橋頭那些戴金牌的，別讓他們過線。"),
        "td_story_hero_determined", "td_story_crow", "left", _("橋上的證人"))
    return


label td_north_post_aftermath:
    call td_story_line(td_game.map_image, _("鴉"), _("人送進去了。收據有一半是馬料，一半是替軍營運銀。兩批都是同一個人按的印。"),
        "td_story_hero_determined", "td_story_crow", "right", _("橋上的證人"), cue="document")
    call td_story_line(td_game.map_image, _("伊莉莎白"), _("我看了軍牌。給我送停戰文書的人，也戴這一塊。"),
        "td_story_hero_determined", "td_vampire_elizabeth_warning", "right", _("橋上的證人"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("印跟牌都抄一份給妳。鴉，原件別交同一個人。"),
        "td_story_hero_determined", "td_story_crow", "left", _("橋上的證人"))
    jump start
