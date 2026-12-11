image td_map_escort_quays = "images/tower_defence/level_49_escort_quays.png"
image td_escort_skiff = "images/tower_defence/escort_skiff.png"

init 2 python:
    TD_LEVELS[49] = dict(
        name="浮樁留燈", map="td_map_escort_quays", start_gold=350, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=235,
        paths=[[
            (21, 202), (91, 199), (183, 203), (262, 213), (319, 235), (355, 267),
            (376, 305), (389, 357), (393, 427), (395, 494), (407, 554), (424, 605),
            (451, 650), (494, 682), (543, 702), (594, 710), (638, 699), (678, 677),
            (714, 638), (742, 586), (768, 525), (791, 457), (819, 386), (854, 327),
            (898, 293), (953, 272), (1013, 262), (1066, 270), (1113, 289), (1145, 318),
            (1168, 364), (1189, 428), (1205, 488), (1226, 554), (1257, 622), (1287, 658),
            (1333, 692), (1383, 709), (1433, 712), (1476, 701), (1515, 678), (1540, 640),
            (1563, 592), (1587, 551), (1620, 518), (1659, 499), (1698, 494), (1742, 498),
            (1781, 515), (1804, 524), (1829, 520),
        ]],
        sites=[(176, 336), (547, 545), (969, 445), (1058, 687), (1375, 523), (1711, 651)],
        tower_menu_position=(1040, 138),
        stone_foundations=True, site_path_clearance=110, lane_spacing=12,
        world_scale=0.74, follow_path_facing=True,
        skiff_path=[
            (142, 919), (342, 920), (553, 912), (696, 918), (838, 920),
            (1031, 933), (1241, 930), (1427, 931), (1633, 931), (1751, 935),
        ],
        route_names=(("岸路", "Bank road"),),
        skiff_mooring=4,
        skiff_shore=((662, 708), (1422, 711)),
        spawn_interval=0.53, battle_music="market", bounty_factor=0.69,
        early_bonus_factor=0.61, carry_divisor=4, opening_health_scale=0.42, enemy_health_scale=0.58,
        briefing="td_skiff_briefing", aftermath="td_skiff_aftermath",
        route_waves=(
            (("ground", "sword", "ground", "grass_spearman", "sword", "ground"),),
            (("ice_halberdier", "ground", "steppe_archer", "sword", "grass_spearman", "ground", "desert_lancer"),),
            (("ground", "steppe_archer", "ice_halberdier", "flying", "sword", "sand_warlock", "ground", "sword"),),
            (("sword", "ice_halberdier", "steppe_archer", "ground", "flying", "flying", "desert_lancer", "steppe_archer", "sword"),),
            (("sand_warlock", "orc_boar_rider", "ice_halberdier", "ground", "sand_warlock", "flying", "flying", "sword", "desert_lancer", "ground"),),
            (("orc_colossus", "sword", "ground", "flying", "ice_halberdier", "sand_warlock", "steppe_archer", "flying", "desert_lancer", "sword", "ground"),),
            (("ice_halberdier", "steppe_archer", "steppe_archer", "orc_boar_rider", "flying", "flying",
              "desert_lancer", "ice_halberdier", "sand_warlock", "ground", "sword", "grass_spearman"),),
            (("ground", "sand_warlock", "orc_boar_rider", "steppe_archer", "flying", "ice_halberdier",
              "sword", "desert_lancer", "sword", "flying", "ground", "flying", "desert_lancer"),),
            (("orc_colossus", "ice_halberdier", "sand_warlock", "steppe_archer", "flying", "ice_halberdier",
              "orc_boar_rider", "sword", "desert_lancer", "flying", "steppe_archer", "ground", "flying", "sword", "flying"),),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[49] = "Lights at the Mooring Posts"
    TD_MAP_SURVEYS[49] = (
        _("外河避風屋"), _("高坡、兩處低岸與水路"),
        _("敵軍沿岸路走兩個大彎。小船走獨立水路，在中央繫樁停一次。"),
        _("第 2 波起可送到中央繫樁，第 5 波起可駛往避風屋。留意兩處低岸的遠程敵軍。"))

    class TDRescueSkiff(object):
        FIRST_WAVES = (2, 5)
        MAX_HP = 100.0
        SPEED = 142.0
        SHORE_RADIUS = 230.0
        SHOT_RANGE = 344.0
        SHOT_DAMAGE_PER_SECOND = 17.0
        RANGED_RAIDERS = ("steppe_archer", "sand_warlock")

        def __init__(self, level, world_scale):
            self.path = level["skiff_path"]
            self.lengths, self.total = td_path_lengths(self.path)
            self.stops = (sum(self.lengths[:level["skiff_mooring"]]), self.total)
            self.shore = level["skiff_shore"]
            self.world_scale = world_scale
            self.distance = 0.0
            self.x, self.y = self.path[0]
            self.angle = 0.0
            self.hp = self.MAX_HP
            self.arrivals = 0
            self.sailing = False
            self.under_fire = False
            self.failure = None

        def arrived(self):
            return self.arrivals == len(self.stops)

        def can_launch(self, battle):
            return (not self.sailing and not self.arrived() and not self.failure
                and not battle.victory and not battle.game_over and not battle.guide_lines
                and battle.wave >= self.FIRST_WAVES[self.arrivals]
                and bool(battle.spawn_queue or battle.enemies))

        def launch(self, battle):
            if self.can_launch(battle):
                self.sailing = True
                td_play_sfx("ui_click", "td_ui", cooldown=0.08, volume=0.75)

        def shore_archers(self, enemies):
            if self.arrived():
                return []
            sx, sy = self.shore[self.arrivals]
            return [enemy for enemy in enemies if enemy.hp > 0 and not enemy.reached_gate
                and not enemy.is_flying and enemy.kind in self.RANGED_RAIDERS
                and enemy.blocker_uid is None
                and td_point_in_radius(sx, sy, enemy.x, enemy.y, self.SHORE_RADIUS * self.world_scale)]

        def update(self, battle, dt):
            if not self.sailing:
                return
            raiders = self.shore_archers(battle.enemies)
            shooters = sum(td_point_in_radius(self.x, self.y, enemy.x, enemy.y,
                self.SHOT_RANGE * self.world_scale) for enemy in raiders)
            self.under_fire = shooters > 0
            self.hp = max(0.0, self.hp - min(2, shooters) * self.SHOT_DAMAGE_PER_SECOND * dt)
            if self.hp <= 0.0:
                self.fail(battle, "lost")
                return

            target = self.stops[self.arrivals]
            self.distance = min(target, self.distance + self.SPEED * self.world_scale * dt)
            self.x, self.y, tx, ty = td_point_and_tangent_on_path(self.path, self.lengths, self.distance)
            self.angle = math.degrees(math.atan2(ty, tx))
            if self.distance >= target:
                self.arrivals += 1
                self.sailing = False
                self.under_fire = False
                td_play_sfx("loot_drop", "td_event", cooldown=0.12, volume=0.65)

        def ready_to_finish(self, battle):
            if self.arrived():
                return True
            if not self.sailing or self.arrivals == 0:
                self.fail(battle, "unfinished")
            return False

        def fail(self, battle, reason):
            self.sailing = False
            self.under_fire = False
            self.failure = reason
            battle.wave_active = False
            battle.game_over = True
            battle.message = self.failure_detail()
            td_play_sfx("defeat", "td_event", cooldown=1.0, volume=0.96)

        def failure_detail(self):
            if self.failure == "lost":
                return td_ui("小船在低岸受損沉沒。", "The skiff sank under fire by the riverbank.")
            return td_ui("末波已清場，小船還沒駛過兩處低岸。", "The final wave ended before the skiff began its last leg.")

        def add_to_layer(self, layer):
            if self.hp <= 0.0:
                return
            size = (int(157 * self.world_scale), int(79 * self.world_scale))
            layer.add(Transform("td_escort_skiff", xysize=size, xcenter=int(self.x),
                ycenter=int(self.y), rotate=self.angle))
            td_add_health_bar(layer, self.x - 30 * self.world_scale, self.y - 41 * self.world_scale,
                int(60 * self.world_scale), self.hp / self.MAX_HP, "#ffab71" if self.under_fire else "#b2dcbf")


screen td_skiff_controls(game, skiff):
    if not game.victory and not game.game_over:
        frame:
            xpos 717
            ypos 960
            background Solid("#12242ef5")
            padding (12, 8)
            vbox:
                spacing 4
                text (td_ui("小船耐久 %d%%　靠岸 %d/2", "Skiff hull %d%%   Landings %d/2") %
                    (int(math.ceil(skiff.hp)), skiff.arrivals)) size 22 color "#e3eef0"
                if skiff.arrived():
                    text td_ui("人已上岸，守住避風屋。", "The witness is ashore. Hold the shelter.") size 20 color "#a7e4bd"
                elif skiff.sailing:
                    if skiff.under_fire:
                        text td_ui("小船正受岸上射手攻擊！", "Shore archers are hitting the skiff!") size 20 color "#ffb37e"
                    else:
                        text td_ui("航行中", "Under way") size 20 color "#add8ef"
                elif game.wave < skiff.FIRST_WAVES[skiff.arrivals]:
                    text (td_ui("第 %d 波起可解繩。", "Cast off from wave %d.") % skiff.FIRST_WAVES[skiff.arrivals]) size 20 color "#add8ef"
                else:
                    hbox:
                        spacing 10
                        textbutton (td_ui("解繩去中央繫樁", "Cast off to midriver") if skiff.arrivals == 0 else
                            td_ui("解繩去避風屋", "Cast off to the shelter")):
                            style "td_button"
                            text_size 22
                            sensitive skiff.can_launch(game)
                            action Function(skiff.launch, game)
                        if skiff.shore_archers(game.enemies):
                            text td_ui("岸上有射手", "Archers on the bank") size 20 color "#ffb37e" yalign 0.5

label td_skiff_briefing:
    call td_story_line(td_game.map_image, _("鴉"), _("那根樁還亮著。船夫說，有人拿了兩盞燈上去，只剩一盞在閃。"),
        "td_story_hero_determined", "td_story_crow", "right", _("浮樁留燈"))
    call td_story_line(td_game.map_image, _("船夫"), _("風從東面打。我能先到中間繫住船，等第二聲哨再走。你得看看岸上有沒有弓。"),
        None, None, "narrator", _("浮樁留燈"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("我吹哨。鴉，去避風屋找乾布。能上岸再問他。"),
        "td_story_hero_determined", "td_story_crow", "left", _("浮樁留燈"))
    return

label td_skiff_aftermath:
    call td_story_line(td_game.map_image, _("量船人"), _("我爹記得我拿了燈嗎？我爬上樁以後，他們把量尺折了，一半還纏在我袖子上。"),
        None, None, "narrator", _("浮樁留燈"))
    call td_story_line(td_game.map_image, _("鴉"), _("記得。他叫我們來。你先暖手，那半把尺我在這裡收。"),
        "td_story_hero_determined", "td_story_crow", "right", _("浮樁留燈"))
    call td_story_line(td_game.map_image, _("量船人"), _("有兩艘掛四號。一艘幾乎空的，過樁還怕撞淺。吃水深那艘，舵往外河去了。"),
        None, None, "narrator", _("浮樁留燈"), cue="document")
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("叫外河的守船人留燈。鴉，你跟我上船，拿那半把尺去找另一半。"),
        "td_story_hero_determined", "td_story_crow", "left", _("浮樁留燈"))
    jump start
