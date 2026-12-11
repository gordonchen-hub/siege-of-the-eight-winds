image td_map_night_market = "images/tower_defence/level_34_night_market.png"
image td_enemy_masked_scout = "images/tower_defence/masked_scout.png"

init 2 python:
    TD_LEVELS[34] = dict(
        name="夜市對簿", map="td_map_night_market", start_gold=990, gate_hp=5,
        max_waves=8, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=490,
        paths=[
            [(30, 367), (568, 367), (604, 368), (637, 375), (666, 390),
             (704, 413), (743, 453), (781, 503), (822, 553), (865, 592),
             (907, 629), (949, 656), (988, 671), (1032, 678), (1062, 679),
             (1424, 679), (1458, 675), (1493, 663), (1533, 645), (1571, 628),
             (1608, 603), (1642, 590), (1688, 578), (1734, 578), (1780, 580),
             (1826, 581), (1883, 585)],
        ],
        sites=[(277, 495), (635, 221), (701, 625), (1106, 854), (1375, 503), (1635, 786)],
        stone_foundations=True, site_path_clearance=105.0, site_geometry_revision=9, lane_spacing=22,
        battle_music="market",
        lamp_spans=((253, 565, 367), (1080, 1450, 679)),
        briefing="td_night_market_briefing", aftermath="td_night_market_aftermath",
        spawn_interval=0.49,
        waves=(
            ("ground", "sword", "ground", "masked_scout", "sword", "ground", "ground", "sword"),
            ("ice_halberdier", "ground", "sword", "masked_scout", "ground", "masked_scout", "sword", "ice_halberdier", "sword", "ground"),
            ("flying", "ground", "flying", "sword", "desert_lancer", "masked_scout", "flying", "sword", "masked_scout", "flying", "ground", "masked_scout"),
            ("ice_halberdier", "ice_halberdier", "masked_scout", "sword", "masked_scout", "sand_warlock", "ground", "masked_scout", "ice_halberdier", "sword", "desert_lancer", "masked_scout"),
            ("masked_scout", "desert_lancer", "masked_scout", "ground", "masked_scout", "desert_lancer", "flying", "masked_scout", "sword", "masked_scout", "ground", "flying", "ground", "sword"),
            ("orc_boar_rider", "sword", "masked_scout", "ground", "ice_halberdier", "masked_scout", "ground", "flying", "masked_scout", "sand_warlock", "ice_halberdier", "masked_scout", "sword", "flying", "ground"),
            ("flying", "masked_scout", "ground", "desert_lancer", "flying", "masked_scout", "orc_boar_rider", "ground", "flying", "masked_scout", "ground", "sand_warlock", "masked_scout", "sword", "flying", "masked_scout"),
            ("ice_halberdier", "sword", "masked_scout", "orc_boar_rider", "masked_scout", "desert_lancer", "masked_scout", "flying", "sword", "masked_scout", "ice_halberdier", "sand_warlock", "flying", "masked_scout", "masked_scout", "ice_halberdier", "ground"),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[34] = "The Night Market Ledger"
    TD_MAP_SURVEYS[34] = (
        _("老城夜市"), _("兩棚巡燈與長彎石街"),
        _("石街由北棚繞過水井，再穿南棚到東門。兩段棚下道路各有一處能照亮行人的燈架。"),
        _("一次照亮一棚。遠程塔無法新鎖定暗棚裡的蒙面斥候，守軍仍可攔截。可在彎道外側補上塔火。"))
    TDEnemy.DATA["masked_scout"] = dict(name=_("蒙面斥候"), image="td_enemy_masked_scout",
        hp=128, speed=92, reward=26, armor=0.8, zoom=0.0815, damage=14,
        attack_time=0.80, blockable=True, bar_offset=58)
    TDEnemy.GROUND_FOOT_OFFSETS["td_enemy_masked_scout"] = 614
    TDEnemy.GROUND_FOOT_X_OFFSETS["td_enemy_masked_scout"] = 311.5

    class TDNightMarketLights(object):
        SWITCH_DELAY = 12.0

        def __init__(self, spans):
            self.spans = spans
            self.lit = 0
            self.cooldown = 0.0

        def conceals(self, enemy):
            if enemy.kind != "masked_scout":
                return False
            left, right, y = self.spans[1 - self.lit]
            return left <= enemy.x <= right

        def can_switch(self, game, side):
            return (side in (0, 1) and side != self.lit and self.cooldown <= 0.0
                and not game.victory and not game.game_over and not game.guide_lines)

        def switch(self, game, side):
            if not self.can_switch(game, side):
                return
            self.lit = side
            self.cooldown = self.SWITCH_DELAY
            td_play_sfx("ui_click", "td_ui", cooldown=0.08, volume=0.78)

        def update(self, dt):
            self.cooldown = max(0.0, self.cooldown - dt)


screen td_night_market_terrain(lights):
    for index, (left, right, center_y) in enumerate(lights.spans):
        $ is_lit = index == lights.lit
        $ span_width = right - left
        $ edge_color = "#ffdc93cb" if is_lit else "#9ab6d0bf"
        add Solid("#ffd78534" if is_lit else "#18263da3"):
            xpos left
            ycenter center_y
            xysize (span_width, 80)
        add Solid(edge_color) xpos left ycenter center_y xysize (3, 80)
        add Solid(edge_color) xpos (right - 3) ycenter center_y xysize (3, 80)
        text (td_ui("北棚", "North") if index == 0 else td_ui("南棚", "South")):
            xcenter ((left + right) // 2)
            ycenter (center_y + 58)
            size 21
            color ("#ffe6ab" if is_lit else "#dce9fa")
            outlines [(3, "#122135", 0, 0)]


screen td_night_market_controls(game, lights):
    if not game.victory and not game.game_over:
        frame:
            xalign 0.52
            ypos 16
            background Solid("#0d1727f2")
            padding (12, 9)
            vbox:
                spacing 5
                hbox:
                    spacing 8
                    for side, title in ((0, td_ui("北棚", "North")), (1, td_ui("南棚", "South"))):
                        $ current_lamp = side == lights.lit
                        $ lamp_label = (td_ui("%s亮燈", "%s: lit") % title) if current_lamp else (td_ui("照亮%s", "Light %s") % title)
                        textbutton lamp_label:
                            xysize (202, 61)
                            background Solid("#354b65")
                            hover_background Solid("#496b8d")
                            insensitive_background Solid("#5d4a28" if current_lamp else "#253244")
                            text_size 21
                            text_xalign 0.5
                            text_insensitive_color ("#ffe4a5" if current_lamp else "#aebcd2")
                            sensitive lights.can_switch(game, side)
                            action Function(lights.switch, game, side)
                if lights.cooldown > 0.0:
                    text (td_ui("巡夜燈恢復中　%.1f 秒", "Switch available in %.1fs") % lights.cooldown) size 18 color "#f1d298" xalign 0.5
                else:
                    text td_ui("暗棚斥候可由守軍攔截", "Guards can stop scouts in the shade.") size 18 color "#cfdfef" xalign 0.5


label td_night_market_briefing:
    call td_story_line(td_game.map_image, _("夜市攤販"), _("這張是我的。米還沒領到，後頭已經寫我領了兩袋。"),
        "td_story_hero_determined", None, "narrator", _("夜市對簿"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("借我看一下背面。咦，這印的左角缺一塊，你見過？"),
        "td_story_hero_determined", "td_story_crow", "right", _("夜市對簿"))
    call td_story_line(td_game.map_image, _("夜市攤販"), _("封街那晚就在這蓋的。到底誰借走那顆印，你讓我想一下……先把帳收起來。西口那幾個人又來了。"),
        "td_story_hero_determined", None, "narrator", _("夜市對簿"))
    call td_story_line(td_game.map_image, _("鴉"), _("巡夜的只留一盞燈，兩個棚輪著照。蒙臉的很會貼著暗處走，遠處射不準，讓守軍在棚口等。"),
        "td_story_hero_determined", "td_story_crow", "right", _("夜市對簿"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("把單子各自收好，往東門走。還沒核完的，明早來找我。"),
        "td_story_hero_determined", "td_story_crow", "left", _("夜市對簿"))
    return


label td_night_market_aftermath:
    call td_story_line(td_game.map_image, _("夜市攤販"), _("我想起來了。借印那個是老里正。他替我墊過攤租，也替夜班的人開過門。你們找他，記得先敲門。"),
        "td_story_hero_determined", None, "narrator", _("夜市對簿"))
    call td_story_line(td_game.map_image, _("鴉"), _("我敲過。白天沒人應。你知道他晚上去哪？"),
        "td_story_hero_determined", "td_story_crow", "right", _("夜市對簿"))
    call td_story_line(td_game.map_image, _("夜市攤販"), _("有時去舊鐘樓。斷牙的師傅在修鐘，他每回都幫忙送茶。"),
        "td_story_hero_determined", None, "narrator", _("夜市對簿"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("那就帶著這兩張去。先聽他怎麼說。"),
        "td_story_hero_determined", "td_story_crow", "left", _("夜市對簿"))
    jump start
