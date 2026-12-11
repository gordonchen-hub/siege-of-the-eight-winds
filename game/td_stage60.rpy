image td_map_open_warehouses = "images/tower_defence/level_60_open_warehouses.png"

init 2 python:
    TD_LEVELS[60] = dict(
        name="開庫那天", map="td_map_open_warehouses", start_gold=395, gate_hp=6, south_gate_hp=6,
        max_waves=10, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=282,
        paths=[
            [
                (1913, 204), (1850, 204), (1784, 203), (1712, 203), (1643, 209), (1596, 222),
                (1551, 238), (1505, 259), (1463, 279), (1415, 292), (1357, 300), (1309, 296),
                (1257, 282), (1207, 261), (1154, 241), (1117, 230), (1076, 224), (1031, 230),
                (978, 244), (932, 277), (891, 309), (852, 342), (811, 378), (774, 399),
                (740, 412), (698, 430), (659, 446), (618, 458), (575, 467), (541, 472),
                (474, 474), (401, 473), (323, 472), (241, 472),
            ],
            [
                (6, 815), (70, 811), (134, 808), (189, 806), (233, 810), (279, 818),
                (332, 832), (385, 846), (435, 861), (487, 870), (537, 867), (587, 860),
                (634, 847), (681, 824), (728, 798), (773, 774), (815, 751), (865, 722),
                (901, 706), (946, 701), (993, 708), (1036, 721), (1078, 732), (1130, 748),
                (1178, 762), (1223, 768), (1272, 764), (1321, 756), (1365, 746), (1416, 730),
                (1458, 707), (1495, 689), (1544, 671), (1596, 665), (1647, 661), (1700, 661),
            ],
        ],
        sites=[(1636, 381), (1229, 114), (1033, 411), (574, 652), (330, 302), (303, 958), (1161, 593), (1525, 831)],
        world_scale=0.65, lane_spacing=10, follow_path_facing=True,
        stone_foundations=True, site_path_clearance=128, tower_menu_position=(978, 932),
        route_names=(("北車道", "North Road"), ("南車道", "South Road")),
        gate_names=(("西庫", "West Warehouse"), ("東庫", "East Warehouse")),
        route_entry_markers=((0, 1785, 278), (1, 160, 761)),
        route_arrivals=((0, 5), (5, 0), (0, 6), (7, 0), (0, 9),
                        (10, 0), (0, 7), (4, 0), (0, 4), (0, 2)),
        route_entry_countdown=("%s・%d 秒後出兵", "%s: arriving in %ds"),
        captain_posts=((426, 572), (934, 534), (1493, 528)),
        spawn_interval=0.70, battle_music="boss", bounty_factor=0.64,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.29, enemy_health_scale=0.49,
        briefing="td_open_warehouses_briefing", aftermath="td_open_warehouses_aftermath",
        route_waves=(
            (("ground", "ground", "sword", "ground"),
             ("ground", "sword", "ground")),
            (("sword", "grass_spearman", "ground", "ground"),
             ("sword", "ground", "sword", "ground")),
            (("ice_halberdier", "sword", "ground", "flying"),
             ("desert_lancer", "sword", "grass_spearman", "ground")),
            (("desert_lancer", "ice_halberdier", "sword", "ground", "flying"),
             ("ice_halberdier", "sand_warlock", "sword", "ground", "ground")),
            (("orc_boar_rider", "grass_spearman", "sword", "flying", "ground"),
             ("desert_lancer", "sand_warlock", "sword", "ground", "flying")),
            (("ice_halberdier", "vampire_guard", "sword", "flying", "ground", "sword"),
             ("orc_boar_rider", "grass_spearman", "desert_lancer", "ground", "sword", "ground")),
            (("orc_boar_rider", "sword", "desert_lancer", "vampire_guard", "flying", "sword"),
             ("orc_colossus", "ground", "sand_warlock", "sword", "ice_halberdier", "flying")),
            (("orc_colossus", "sand_warlock", "sword", "flying", "ground", "desert_lancer", "ground"),
             ("orc_boar_rider", "ice_halberdier", "sword", "grass_spearman", "vampire_guard", "flying", "ground")),
            (("orc_boar_rider", "ice_halberdier", "sand_warlock", "flying", "ground", "sword", "flying"),
             ("orc_colossus", "vampire_guard", "desert_lancer", "flying", "sword", "ground", "ground")),
            (("orc_colossus", "orc_boar_rider", "ice_halberdier", "sand_warlock", "ground", "flying", "sword", "flying"),
             ("orc_colossus", "desert_lancer", "vampire_guard", "ice_halberdier", "sword", "flying", "grass_spearman", "ground")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[60] = "The Warehouses Open"
    TD_MAP_SURVEYS[60] = (
        _("兩座開門安置居民的倉庫"),
        _("相向車道、中間便道、三處藍色路標"),
        _("北車道從東向西攻西庫，南車道從西向東攻東庫。兩座倉庫各有耐久。"),
        _("點藍色路標指揮隊長。兩側射得快，中央能支援上下兩路，移動時暫停射擊。"))
    TD_WAREHOUSE_POST_NAMES = (("西哨", "West Post"), ("中哨", "Central Post"), ("東哨", "East Post"))
    TD_OPEN_WAREHOUSES_CHOICES = (
        dict(value="residents", title=_("先聽居民"), detail=_("請三個在場的人各說自己看見的事。")),
        dict(value="ledger", title=_("先攤開原件"), detail=_("讓庫門外的人看清楚運單的空欄和簽名。")),
    )

    class TDWarehouseCaptain(object):
        SPEED = 135.0
        RANGE = 350.0

        def __init__(self, posts, world_scale):
            self.posts = posts
            self.lengths, total = td_path_lengths(posts)
            self.post_distances = (0.0, self.lengths[0], total)
            self.world_scale = world_scale
            self.destination = 1
            self.distance = self.post_distances[1]
            self.x, self.y = self.posts[1]
            self.cooldown = 0.0
            self.facing = 1

        def at_post(self):
            return self.distance == self.post_distances[self.destination]

        def attack_range(self):
            return self.RANGE * self.world_scale

        def travel_time(self):
            return abs(self.post_distances[self.destination] - self.distance) / (self.SPEED * self.world_scale)

        def order(self, battle, post):
            if (battle.victory or battle.game_over or battle.guide_lines or
                    post == self.destination or not 0 <= post < len(self.posts)):
                return
            self.destination = post

        def update(self, battle, dt):
            self.cooldown = max(0.0, self.cooldown - dt)
            if not self.at_post():
                goal = self.post_distances[self.destination]
                stride = self.SPEED * self.world_scale * dt
                self.facing = 1 if goal > self.distance else -1
                if abs(goal - self.distance) <= stride:
                    self.distance = goal
                else:
                    self.distance += self.facing * stride
                self.x, self.y = td_point_on_path(self.posts, self.lengths, self.distance)
                return
            if self.cooldown > 0.0:
                return
            targets = battle.targets_in_range(self.x, self.y, self.attack_range())
            if not targets:
                return
            enemy = targets[0]
            self.facing = 1 if enemy.x >= self.x else -1
            central = self.destination == 1
            battle.projectiles.append(TDProjectile(
                self.x, self.y - 49 * self.world_scale, enemy.uid, "td_projectile_arrow_real",
                35 if central else 46, speed=560, world_scale=self.world_scale))
            td_play_sfx("arrow_shot", "td_weapon", cooldown=0.055, volume=0.64)
            self.cooldown = 1.25 if central else 0.84

screen td_warehouse_captain_controls(battle, captain):
    if not battle.victory and not battle.game_over and not battle.guide_lines and not battle.inferno_targeting and not battle.hero_selected and not battle.barracks_rally_targeting:
        for index, (x, y) in enumerate(captain.posts):
            $ assigned = captain.destination == index
            button:
                xcenter x
                ycenter y
                xysize (96, 88)
                background None
                action Function(captain.order, battle, index)
                text td_ui(*TD_WAREHOUSE_POST_NAMES[index]):
                    xalign 0.5
                    yalign 1.0
                    color ("#ffe39a" if assigned else "#e1efff")
                    hover_color "#ffffff"
                    size 22
                    outlines [(3, "#101f38", 0, 0)]
        frame:
            xalign 0.50
            ypos 121
            background Solid("#101d30e8")
            padding (16, 7)
            if captain.at_post():
                text (td_ui("守城隊長在%s", "Captain at %s") % td_ui(*TD_WAREHOUSE_POST_NAMES[captain.destination])) color "#e7f4ff" size 19
            else:
                text (td_ui("隊長前往%s・%.1f 秒", "Captain heading to %s / %.1fs") % (td_ui(*TD_WAREHOUSE_POST_NAMES[captain.destination]), captain.travel_time())) color "#ffe2a2" size 19

label td_open_warehouses_briefing:
    call td_story_line(td_game.map_image, _("阿樹"), _("西庫的小孩都進去了。東庫還有人等自己的家人。"),
        None, None, "narrator", _("開庫那天"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("讓他們在裡面等。我答應今天開庫，門口這張桌子留下。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("開庫那天"))
    call td_story_line(td_game.map_image, _("守城隊長"), _("藍石標的是弩手站的位置。先叫我去哪一哨，我走過去。"),
        None, None, "narrator", _("開庫那天"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("你先在中哨。北邊的車道通西庫，南邊通東庫。兩邊來人都報給我。"),
        "td_story_hero_determined", None, "left", _("開庫那天"))
    return

label td_open_warehouses_aftermath:
    call td_story_line(td_game.map_image, _("鴉"), _("兩邊都守住了。原件在桌上，外面的人也都到了。"),
        "td_story_hero_determined", "td_story_crow", "right", _("開庫那天"))
    call screen td_story_choice(td_game.map_image, _("先讓街上的人聽誰說？"),
        TD_OPEN_WAREHOUSES_CHOICES, _("開庫那天"), show_reward_hint=False)
    $ td_story_choices["open_warehouses"] = _return
    if _return == "residents":
        call td_story_line(td_game.map_image, _("看守"), _("我站北門那晚，只看得到車進東門。我把我看得到的寫出來。"),
            None, None, "narrator", _("開庫那天"), cue="document")
    else:
        call td_story_line(td_game.map_image, _("鴉"), _("把石頭壓在紙角。這是原來那張，這個簽名也看得到。"),
            "td_story_hero_determined", "td_story_crow", "right", _("開庫那天"), cue="document")
    call td_story_line(td_game.map_image, _("嚴師傅"), _("那車換過輪，木圈少一塊。進西庫前，北邊的貨棧在我這張籤背面按了記號。"),
        None, None, "narrator", _("開庫那天"))
    call td_story_line(td_game.map_image, _("阿樹"), _("我秤的是兩個空匣。單子另有兩筆濕布，我沒經手。"),
        None, None, "narrator", _("開庫那天"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("這是我的字。以前我讓他們先拿簽過的運單，到了再填。這張也是我簽的。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("開庫那天"), cue="document")
    call td_story_line(td_game.map_image, _("看守"), _("扣走的工錢呢？我替東庫值了三夜，名字到現在還不在上面。"),
        None, None, "narrator", _("開庫那天"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("今天就補。少算的，另列一張。還沒領到的也留著，我每天來看。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("開庫那天"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("抄三份。一份給庫裡，一份貼街口，剩下那份讓出車的人帶回去。"),
        "td_story_hero_determined", None, "left", _("開庫那天"), cue="resolve")
    call td_story_line(td_game.map_image, _("鴉"), _("北邊那枚記號，我在凜河糧棧見過。現在連守堤的人也在借糧。"),
        "td_story_hero_determined", "td_story_crow", "right", _("開庫那天"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("先把今天的工錢結了。鴉，凜河那張留給我，我跟你去。"),
        "td_story_hero_determined", None, "left", _("開庫那天"))
    jump start
