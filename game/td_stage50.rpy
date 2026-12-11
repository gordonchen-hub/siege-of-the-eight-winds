image td_map_outer_river = "images/tower_defence/level_50_outer_river.png"

init 2 python:
    TD_LEVELS[50] = dict(
        name="渡口不收空印", map="td_map_outer_river", start_gold=365, gate_hp=5,
        south_gate_hp=5, east_gate_hp=4,
        allowed=["arrow", "barracks", "magic", "cannon"], max_waves=10, star_gold=245,
        paths=[
            [
                (20, 227), (73, 224), (124, 213), (177, 202), (231, 194), (282, 185),
                (340, 180), (397, 184), (451, 195), (500, 210), (537, 228), (563, 255),
                (578, 288), (584, 328), (583, 366), (578, 404), (566, 434), (545, 459),
                (518, 481), (482, 496), (435, 510), (389, 518), (342, 521), (300, 522),
                (261, 529), (223, 543), (188, 560), (160, 586), (138, 617), (134, 652),
                (145, 685), (167, 715), (201, 738), (235, 748), (268, 759), (296, 770),
                (317, 782),
            ],
            [
                (1075, 25), (1070, 72), (1063, 109), (1051, 137), (1028, 157), (991, 173),
                (953, 188), (920, 209), (892, 235), (872, 265), (852, 296), (841, 329),
                (842, 366), (852, 402), (867, 429), (893, 452), (922, 468), (950, 480),
                (991, 490), (1039, 497), (1090, 502), (1133, 511), (1172, 527), (1201, 544),
                (1216, 585), (1206, 625), (1191, 669), (1158, 696), (1118, 717), (1075, 740),
                (1048, 762), (1035, 785), (1024, 814), (1015, 847), (1009, 868),
            ],
            [
                (1899, 380), (1853, 383), (1807, 380), (1763, 382), (1712, 388), (1665, 403),
                (1616, 424), (1576, 449), (1540, 480), (1520, 512), (1504, 550), (1487, 585),
                (1460, 619), (1427, 645), (1399, 671), (1384, 705), (1385, 737), (1398, 770),
                (1412, 801), (1431, 831), (1433, 852),
            ],
        ],
        sites=[(323, 314), (397, 643), (702, 382), (1048, 614), (1651, 553), (1563, 711)],
        tower_menu_position=(1240, 240), route_forecast_x=704,
        stone_foundations=True, site_path_clearance=108, lane_spacing=12,
        world_scale=0.72, follow_path_facing=True,
        harbor_inspection=True,
        route_names=(("西堤", "West Dike"), ("北坡", "North Slope"), ("東岸", "East Bank")),
        gate_names=(("對簿屋", "Record House"), ("量船碼頭", "Ferry Quay"), ("引航燈", "Beacon")),
        route_entry_markers=((0, 145, 273), (1, 1138, 143), (2, 1788, 315)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        route_arrivals=((0, 3, 0), (2, 0, 0), (0, 0, 12), (0, 3, 8), (0, 0, 14),
            (3, 0, 10), (0, 6, 12), (0, 0, 13), (4, 0, 11), (0, 3, 16)),
        spawn_interval=0.78, battle_music="boss", bounty_factor=0.69,
        early_bonus_factor=0.61, carry_divisor=4, opening_health_scale=0.30, enemy_health_scale=0.48,
        briefing="td_outer_river_briefing", aftermath="td_outer_river_aftermath",
        route_waves=(
            (("ground", "sword", "ground"), ("sword", "ground"), ()),
            (("sword", "grass_spearman", "ground"), ("ground", "ice_halberdier", "ground"), ()),
            (("ground", "ice_halberdier", "sword"), ("sword", "ground", "steppe_archer"), ("sword",)),
            (("sword", "ground", "flying", "sand_warlock"),
             ("ground", "ice_halberdier", "ground", "desert_lancer"), ("sword", "grass_spearman")),
            (("ground", "desert_lancer", "sword", "flying"),
             ("ice_halberdier", "ice_halberdier", "ground", "sword"), ("ground", "flying", "sword")),
            (("orc_boar_rider", "ground", "sand_warlock", "flying", "sword"),
             ("ice_halberdier", "sword", "flying", "ground", "steppe_archer"), ("sword", "desert_lancer", "ground")),
            (("flying", "ice_halberdier", "sword", "orc_boar_rider", "ground"),
             ("orc_colossus", "sword", "ground", "sand_warlock", "flying"), ("flying", "ground", "sword", "desert_lancer", "ground")),
            (("ice_halberdier", "sword", "flying", "sand_warlock", "ground", "desert_lancer"),
             ("orc_boar_rider", "flying", "ice_halberdier", "ground", "sword"), ("ground", "sword", "flying", "desert_lancer", "sword")),
            (("ice_halberdier", "ground", "orc_boar_rider", "flying", "steppe_archer", "sword"),
             ("ground", "desert_lancer", "flying", "sword", "ice_halberdier", "sand_warlock"),
             ("desert_lancer", "ground", "ice_halberdier", "flying", "ground", "sword")),
            (("orc_colossus", "ice_halberdier", "ground", "flying", "sand_warlock", "orc_boar_rider", "sword"),
             ("ice_halberdier", "desert_lancer", "sword", "orc_boar_rider", "flying", "ground", "ice_halberdier"),
             ("desert_lancer", "flying", "ice_halberdier", "ground", "sword", "desert_lancer", "flying")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[50] = "No Blank Seals at the Ferry"
    TD_MAP_SURVEYS[50] = (
        _("外河查驗港"), _("西堤、北坡、東岸與三座獨立據點"),
        _("西堤逼近對簿屋，北坡通向量船碼頭，東岸短路直取引航燈。"),
        _("第 3 波可查原簿，第 5 波可驗吃水。清開路末才會累計查驗時間，三處都要守住。"))

    TD_RIVER_SUPPLY_AMOUNT = 75

    TD_OUTER_RIVER_CHOICES = (
        dict(value="ledger", title=_("請守簿人讀原簿"), detail=_("漲潮前的簽收聯有船名和時刻。")),
        dict(value="measure", title=_("請量船人指水線"), detail=_("兩艘同名，吃水卻差了半尺。")),
        dict(value="pilot", title=_("請引航人帶真船出去"), detail=_("讓等候的乘客先看到船動。")),
    )

    TD_OUTER_RIVER_RESPONSES = {
        "ledger": (
            _("守簿人"), _("可以。我念到哪一行，你的副本就劃到哪一行。"),
            _("鴉"), _("原簿留你手上。這份副本我帶去給黑鋼對。")),
        "measure": (
            _("量船人"), _("你們看船腰那圈線。漲潮會抬兩艘，抬不平兩條線。"),
            _("鴉"), _("我畫下來。黑鋼若問差多深，我請他自己來靠岸看。")),
        "pilot": (
            _("引航人"), _("往左那艘先放。我去拿燈，岸上想過河的人看得見。"),
            _("鴉"), _("第一船的時刻我寫好了。等他們到，再請對岸簽。")),
    }

    class TDHarborInspection(object):
        FIRST_WAVES = (3, 5)
        DURATION = 8.0
        END_ZONE = 250.0

        def __init__(self):
            self.active = None
            self.seconds = [0.0, 0.0]
            self.failed = False

        def completed(self, route):
            return self.seconds[route] >= self.DURATION

        def contested(self, battle, route):
            zone_start = battle.path_data[route][2] - self.END_ZONE * battle.world_scale
            return any(enemy.path_index == route and enemy.hp > 0 and not enemy.reached_gate
                and enemy.distance >= zone_start for enemy in battle.enemies)

        def can_assign(self, battle, route):
            return (route in (0, 1) and self.active != route and not self.completed(route)
                and not battle.victory and not battle.game_over and not battle.guide_lines
                and battle.wave >= self.FIRST_WAVES[route])

        def assign(self, battle, route):
            if self.can_assign(battle, route):
                self.active = route
                td_play_sfx("ui_click", "td_ui", cooldown=0.08, volume=0.75)

        def update(self, battle, dt):
            route = self.active
            if route is None or self.contested(battle, route):
                return
            self.seconds[route] = min(self.DURATION, self.seconds[route] + dt)
            if self.completed(route):
                self.active = None
                td_play_sfx("loot_drop", "td_event", cooldown=0.12, volume=0.65)

        def ready_to_finish(self, battle):
            pending = [route for route in (0, 1) if not self.completed(route)]
            if not pending:
                return True
            if pending != [self.active]:
                self.failed = True
                battle.wave_active = False
                battle.game_over = True
                battle.message = td_ui("末波已清場，仍有查驗尚未安排。", "The last wave ended before an inspection was assigned.")
                td_play_sfx("defeat", "td_event", cooldown=1.0, volume=0.96)
            return False

screen td_harbor_inspection(battle, inspection):
    if not battle.victory and not battle.game_over:
        frame:
            xcenter 960
            yalign 0.985
            background Solid("#0e1a29f2")
            padding (14, 9)
            vbox:
                spacing 5
                text td_ui("同一批人輪流查驗。敵軍逼近會暫停，清場前安排最後一項。",
                    "One crew handles both checks. Enemies at a site pause work. Assign the last check before the final wave is clear.") size 19 color "#ffe2ac" xalign 0.5
                hbox:
                    spacing 12
                    for route, name in enumerate((td_ui("查原簿", "Read the register"), td_ui("驗吃水", "Measure the draft"))):
                        $ pressure = inspection.contested(battle, route)
                        $ done = inspection.completed(route)
                        $ progress = "%.1f/%g" % (inspection.seconds[route], inspection.DURATION)
                        if done:
                            $ label = td_ui("%s・完成", "%s: done") % name
                        elif battle.wave < inspection.FIRST_WAVES[route]:
                            $ label = td_ui("%s・第 %d 波", "%s: wave %d") % (name, inspection.FIRST_WAVES[route])
                        elif inspection.active == route:
                            $ label = td_ui("%s・敵軍逼近 %s", "%s: contested %s") % (name, progress) if pressure else "%s  %s" % (name, progress)
                        else:
                            $ label = td_ui("%s・待命 %s", "%s: ready %s") % (name, progress)
                        textbutton label:
                            xysize (366, 58)
                            text_size 20
                            text_xalign 0.5
                            text_insensitive_color ("#c3f2d4" if done else ("#ffd09e" if pressure else "#d9e4f2"))
                            background Solid("#315070")
                            hover_background Solid("#506e92")
                            insensitive_background Solid("#204438" if done else "#243850")
                            sensitive inspection.can_assign(battle, route)
                            action Function(inspection.assign, battle, route)

label td_outer_river_briefing:
    call td_story_line(td_game.map_image, _("量船人"), _("我拿走半把尺。另一半卡在那艘深吃水的船邊，回來時我看見它剪了錨繩。"),
        "td_story_hero_determined", None, "narrator", _("渡口不收空印"))
    call td_story_line(td_game.map_image, _("守簿人"), _("兩艘都說自己是四號。真正的四號還拴在中間，我把它進港那張留著。"),
        None, None, "narrator", _("渡口不收空印"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("借我你的人，先抄簿再去量船。哪邊有人逼近，就換另一頭。"),
        "td_story_hero_determined", "td_story_crow", "right", _("渡口不收空印"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("東燈也守住。天一亮，岸上這些人就指著它過河。"),
        "td_story_hero_determined", "td_story_crow", "left", _("渡口不收空印"))
    return

label td_outer_river_aftermath:
    call td_story_line(td_game.map_image, _("鴉"), _("原簿抄了，水線也畫了。外面的人還在等。你想先讓他們看哪件事？"),
        "td_story_hero_determined", "td_story_crow", "right", _("渡口不收空印"))
    call screen td_story_choice(td_game.map_image, _("先讓岸上的人看什麼？"),
        TD_OUTER_RIVER_CHOICES, _("渡口不收空印"), show_reward_hint=False)
    $ td_story_choices["outer_river"] = _return
    $ river_response = TD_OUTER_RIVER_RESPONSES[_return]
    call td_story_line(td_game.map_image, river_response[0], river_response[1],
        "td_story_hero_determined", None, "narrator", _("渡口不收空印"))
    call td_story_line(td_game.map_image, _("守簿人"), _("四號四更入港，船上是人跟兩袋米。另一張寫五更出港，那時真正的四號還拴在這裡。"),
        None, None, "narrator", _("渡口不收空印"), cue="document")
    call td_story_line(td_game.map_image, _("量船人"), _("偷掛牌的那艘吃水深半尺。我上次量到那麼深，船底堆的是鐵。"),
        None, None, "narrator", _("渡口不收空印"))
    call td_story_line(td_game.map_image, river_response[2], river_response[3],
        "td_story_hero_determined", "td_story_crow", "right", _("渡口不收空印"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("讓四號載人走。以後補給要兩頭簽，留一份給船家。鴉，把夾帶的帳送去給黑鋼。"),
        "td_story_hero_determined", "td_story_crow", "left", _("渡口不收空印"), cue="resolve")
    jump start
