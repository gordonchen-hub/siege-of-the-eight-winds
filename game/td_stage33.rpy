image td_map_relief_granary = "images/tower_defence/level_33_granary.png"
image td_grain_handcart = "images/tower_defence/grain_handcart.png"

init 2 python:
    TD_LEVELS[33] = dict(
        name="救濟倉的空白欄", map="td_map_relief_granary", start_gold=1080, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=470,
        paths=[
            [(959, 30), (959, 115), (952, 138), (935, 155), (903, 168), (873, 174),
             (842, 185), (803, 193), (759, 203), (710, 218), (666, 236), (620, 254),
             (579, 274), (541, 303), (513, 326), (487, 353), (466, 381), (450, 405),
             (435, 430), (427, 464), (425, 505), (428, 550), (436, 595), (446, 622),
             (457, 655), (489, 689), (511, 717), (541, 746), (576, 775), (620, 803),
             (680, 833), (756, 861), (827, 888), (888, 909), (928, 932), (951, 955),
             (959, 970), (959, 1017)],
            [(959, 30), (959, 115), (952, 138), (983, 155), (1015, 168), (1045, 174),
             (1076, 185), (1115, 193), (1159, 203), (1208, 218), (1252, 236), (1298, 254),
             (1339, 274), (1377, 303), (1404, 326), (1431, 353), (1451, 381), (1468, 405),
             (1482, 430), (1491, 464), (1493, 505), (1489, 550), (1481, 595), (1472, 622),
             (1461, 655), (1429, 689), (1407, 717), (1377, 746), (1341, 775), (1298, 803),
             (1238, 833), (1162, 861), (1091, 888), (1030, 909), (990, 932), (967, 955),
             (959, 970), (959, 1017)],
        ],
        sites=[(681, 106), (1245, 106), (298, 509), (1622, 509),
               (636, 688), (1280, 688), (960, 790)],
        stone_foundations=True, site_path_clearance=105.0, lane_spacing=22,
        briefing="td_relief_granary_briefing", aftermath="td_relief_granary_aftermath",
        spawn_interval=0.44, opening_routes=(0, 1, 1, 0, 1, 0, 0, 1, 1),
        waves=(
            ("ground", "sword", "ground", "ground", "sword", "sword", "ground", "ice_halberdier"),
            ("desert_lancer", "ground", "sword", "ice_halberdier", "ground", "sword", "ground", "sword", "ground", "ground"),
            ("ground", "flying", "sword", "ice_halberdier", "ice_halberdier", "ground", "sword", "desert_lancer", "flying", "ground", "sword"),
            ("desert_lancer", "sword", "ground", "ground", "sand_warlock", "ground", "ice_halberdier", "ice_halberdier", "flying", "sword", "ground", "sword"),
            ("ice_halberdier", "ground", "flying", "desert_lancer", "sword", "ground", "sword", "desert_lancer", "sword", "flying", "ice_halberdier", "sword", "ground"),
            ("sand_warlock", "ice_halberdier", "ground", "flying", "sword", "desert_lancer", "ground", "ground", "orc_boar_rider", "sword", "flying", "ice_halberdier", "ground", "sword"),
            ("orc_boar_rider", "ground", "sword", "desert_lancer", "desert_lancer", "flying", "ground", "ice_halberdier", "ground", "sword", "sand_warlock", "flying", "ground", "sword", "ice_halberdier"),
            ("ice_halberdier", "flying", "sword", "desert_lancer", "ice_halberdier", "flying", "ground", "orc_boar_rider", "sword", "ground", "sand_warlock", "ground", "sword", "flying", "desert_lancer", "ground"),
            ("orc_boar_rider", "ground", "ice_halberdier", "desert_lancer", "sword", "flying", "sand_warlock", "sword", "orc_boar_rider", "ground", "ice_halberdier", "desert_lancer", "flying", "flying", "ice_halberdier", "sword", "ground", "sword"),
        ))
    TD_LEVELS[33]["cart_paths"] = [
        [(959, 622)] + road[23:] for road in TD_LEVELS[33]["paths"]
    ]
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[33] = "Blank Lines at the Granary"
    TD_MAP_SURVEYS[33] = (
        _("城南救濟倉"), _("紅磚前庭與煙灰石路"),
        _("敵軍由北口分流，繞過倉房後從兩側逼近南門。糧車從倉前紅磚道接入兩側。"),
        _("第二波起每波可發一車，地面敵軍會攔車。最後一波結束前派出足夠車次，守住城門並送兩車出南門。"))

    class TDGrainWagon(object):
        MAX_HP = 100.0
        SPEED = 128.0
        THREAT_RADIUS = 86.0
        DAMAGE_PER_ENEMY = 12.0

        def __init__(self, route_index, path):
            self.route_index = route_index
            self.path = path
            self.lengths, self.total = td_path_lengths(path)
            self.distance = 0.0
            self.x, self.y = path[0]
            self.hp = self.MAX_HP
            self.blocked = False

        def update(self, enemies, dt):
            threats = sum(1 for enemy in enemies
                if enemy.hp > 0.0 and not enemy.reached_gate and not enemy.is_flying
                and td_point_in_radius(self.x, self.y, enemy.x, enemy.y, self.THREAT_RADIUS))
            self.blocked = bool(threats)
            if self.blocked:
                self.hp = max(0.0, self.hp - min(3, threats) * self.DAMAGE_PER_ENEMY * dt)
            else:
                self.distance = min(self.total, self.distance + self.SPEED * dt)
                self.x, self.y = td_point_on_path(self.path, self.lengths, self.distance)

        def add_to_layer(self, layer):
            ax, ay = td_point_on_path(self.path, self.lengths, max(0.0, self.distance - 12.0))
            bx, by = td_point_on_path(self.path, self.lengths, min(self.total, self.distance + 12.0))
            rotation = math.degrees(math.atan2(ax - bx, by - ay))
            layer.add(Transform("td_grain_handcart", xcenter=int(self.x), ycenter=int(self.y),
                zoom=0.066, rotate=rotation))
            color = "#ffc16b" if self.blocked else "#a2e4b6"
            td_add_health_bar(layer, self.x - 32, self.y - 44, 64, self.hp / self.MAX_HP, color)

    class TDReliefEscort(object):
        LOADS = 3
        REQUIRED = 2
        DELIVERY_REWARD = 80
        FIRST_DISPATCH_WAVE = 2

        def __init__(self):
            self.sent = 0
            self.delivered = 0
            self.last_dispatch_wave = 0
            self.wagon = None
            self.failure = None

        def can_dispatch(self, game):
            return (not game.victory and not game.game_over and not game.guide_lines
                and game.wave >= self.FIRST_DISPATCH_WAVE and game.wave != self.last_dispatch_wave
                and self.sent < self.LOADS and self.delivered < self.REQUIRED and self.wagon is None
                and (game.wave < game.max_waves or bool(game.enemies) or bool(game.spawn_queue)))

        def dispatch(self, game, route_index):
            if route_index not in (0, 1) or not self.can_dispatch(game):
                return
            self.wagon = TDGrainWagon(route_index, game.level["cart_paths"][route_index])
            self.sent += 1
            self.last_dispatch_wave = game.wave
            td_play_sfx("ui_click", "td_ui", cooldown=0.08, volume=0.75)

        def fail(self, game, reason):
            self.failure = reason
            game.game_over = True
            game.message = td_relief_failure_detail(reason)
            td_play_sfx("defeat", "td_event", cooldown=1.0, volume=0.96)

        def update(self, game, dt):
            wagon = self.wagon
            if wagon is None:
                return
            wagon.update(game.enemies, dt)
            if wagon.hp <= 0.0:
                self.wagon = None
                game.add_effect(wagon.x, wagon.y - 45, td_ui("糧車毀損", "Wagon lost"),
                    "#ffc482", 26, life=1.2, pop_in=False)
                td_play_sfx("soldier_die", "td_impact", cooldown=0.10, volume=0.78)
                if self.delivered + self.LOADS - self.sent < self.REQUIRED:
                    self.fail(game, "lost")
            elif wagon.distance >= wagon.total:
                self.wagon = None
                self.delivered += 1
                game.earn_gold(self.DELIVERY_REWARD)
                game.add_effect(wagon.x, wagon.y - 52, "+%d" % self.DELIVERY_REWARD,
                    "#e2ffac", 30, life=1.05, pop_in=False)
                td_play_sfx("loot_drop", "td_event", cooldown=0.12, volume=0.82)

        def ready_to_finish(self, game):
            if self.delivered >= self.REQUIRED:
                return True
            # An already dispatched final wagon may finish crossing after the last enemy.
            if self.delivered + int(self.wagon is not None) < self.REQUIRED:
                self.fail(game, "unfinished")
            return False

    def td_relief_failure_detail(reason):
        if reason == "lost":
            return td_ui("剩下的糧車不足兩車。", "Too few grain wagons remain.")
        return td_ui("敵軍最後一波已結束，送達的糧車不足兩車。", "The final wave ended before two wagons could arrive.")


screen td_relief_escort_status(game, escort):
    if not game.victory and not game.game_over:
        frame:
            xpos 16
            ypos 78
            background Solid("#18271cf0")
            padding (14, 10)
            vbox:
                spacing 6
                text (td_ui("糧車送達 %d/%d　待發 %d", "Delivered %d/%d   In reserve %d") %
                    (escort.delivered, escort.REQUIRED, escort.LOADS - escort.sent)) size 22 color "#ecf4cc"
                if escort.wagon is not None:
                    $ cart_side = td_ui("西道", "West road") if escort.wagon.route_index == 0 else td_ui("東道", "East road")
                    $ cart_state = td_ui("遇敵停車", "Blocked") if escort.wagon.blocked else td_ui("行進中", "On the road")
                    text (td_ui("%s・%s", "%s  ·  %s") % (cart_side, cart_state)) size 19 color ("#ffd394" if escort.wagon.blocked else "#b6e8c2")
                elif escort.delivered >= escort.REQUIRED:
                    text td_ui("糧車已送達，繼續守城", "Grain delivered. Hold the gate.") size 19 color "#b6e8c2"
                elif game.wave < escort.FIRST_DISPATCH_WAVE:
                    text td_ui("第二波可發車，每波一車", "Dispatch from wave 2, one per wave") size 19 color "#f1d5a2"
                elif game.wave == escort.last_dispatch_wave:
                    text td_ui("下一波可再發車", "Next wagon available next wave") size 19 color "#f1d5a2"
                else:
                    hbox:
                        spacing 8
                        for side, caption in ((0, td_ui("西道發車", "Send west")), (1, td_ui("東道發車", "Send east"))):
                            textbutton caption:
                                xysize (153, 71)
                                background Solid("#304e39")
                                hover_background Solid("#487451")
                                insensitive_background Solid("#28352b")
                                text_size 22
                                text_xalign 0.5
                                sensitive escort.can_dispatch(game)
                                action Function(escort.dispatch, game, side)


label td_relief_granary_briefing:
    call td_story_line(td_game.map_image, _("鴉"), _("阿伯，水關貨單上是你的名字。你昨天去收過一船銀？"),
        "td_story_hero_determined", "td_story_crow", "right", _("救濟倉的空白欄"), cue="document")
    call td_story_line(td_game.map_image, _("救濟倉管事"), _("我昨天就在這發米。你看這袋，磨掉一個里名，又補印一個。兩邊都拿著印來領，我只發得出一袋。"),
        "td_story_hero_determined", None, "narrator", _("救濟倉的空白欄"))
    call td_story_line(td_game.map_image, _("斷牙戰主・格魯罕"), _("巷口還有三輛車。你叫我走哪邊，我就沿哪邊送。人擠上來我得停，米也得放著挨搶。"),
        "td_story_hero_determined", "td_story_orc_warchief", "right", _("救濟倉的空白欄"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("先開南門給街坊。兩車米要送出去。抄本分開放，管事跟撤下來的街坊走。"),
        "td_story_hero_determined", "td_story_orc_warchief", "left", _("救濟倉的空白欄"))
    return


label td_relief_granary_aftermath:
    call td_story_line(td_game.map_image, _("救濟倉管事"), _("兩車都過門了。那張領糧欄我沒簽，因為那幾戶根本沒領到。空白的也要給你嗎？"),
        "td_story_hero_determined", None, "narrator", _("救濟倉的空白欄"))
    call td_story_line(td_game.map_image, _("鴉"), _("要。軍帳上一戶不漏，全代簽完了。把你這張拿去對，他們得當面說是誰簽的。"),
        "td_story_hero_determined", "td_story_crow", "right", _("救濟倉的空白欄"), cue="document")
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("找來領過糧的人一起核。請他們挑地方，飯由我們帶。"),
        "td_story_hero_determined", "td_story_crow", "left", _("救濟倉的空白欄"))
    jump start
