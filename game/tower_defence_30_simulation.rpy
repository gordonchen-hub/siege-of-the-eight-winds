# The per-battle TDGame simulation and progression state machine.

init python:
    class TDGame(object):
        def __init__(self, chapter=1, tutorial=False, endless=False):
            self.chapter = chapter
            self.endless_mode = bool(endless)
            self.tutorial_mode = bool(tutorial)
            self.tutorial_step = 1 if tutorial else 0
            self.tutorial_intro_stage = 1 if tutorial else 0
            self.tutorial_dialogue = None
            self.tutorial_expression = "serious"
            self.tutorial_speaker = _("長春真人")
            self.tutorial_image = "td_story_sage_serious"
            self.tutorial_reaction = None
            self.tutorial_text_revealed = True
            self.tutorial_substage = 0
            self.level = TD_ENDLESS_LEVEL if self.endless_mode else TD_LEVELS[chapter]
            self.name = self.level["name"] if self.endless_mode else td_stage_display_name(chapter)
            self.map_image = self.level["map"]
            self.paths = self.level["paths"]
            self.path_data = []
            for path in self.paths:
                lengths, total = td_path_lengths(path)
                self.path_data.append((path, lengths, total))
            self.path = self.paths[0]
            self.lengths = self.path_data[0][1]
            self.total = self.path_data[0][2]
            self.route_geometry_revision = self.level.get("route_geometry_revision", TD_ROUTE_GEOMETRY_REVISION)
            self.allowed = []
            for kind in self.level["allowed"]:
                if kind == "magic" and not td_blueprint_magic:
                    continue
                if kind == "cannon" and not td_blueprint_cannon:
                    continue
                self.allowed.append(kind)
            if self.tutorial_mode:
                # 教學只使用第一章已解鎖的弓箭塔與士兵營，不提前展示圖紙建築。
                self.allowed = ["arrow", "barracks"]
            site_positions = list(self.level["sites"])
            minimum_site_clearance = float(self.level.get("site_path_clearance", 0.0))
            if minimum_site_clearance > 0.0:
                safe_site_positions = []
                for x, y in site_positions:
                    nearest_path = min(
                        td_closest_path_distance(path, lengths, x, y)[0]
                        for path, lengths, total in self.path_data)
                    if nearest_path >= minimum_site_clearance:
                        safe_site_positions.append((x, y))
                    else:
                        renpy.log("Skipped unsafe build site at (%d, %d): %.1f px from enemy road" %
                            (x, y, nearest_path))
                site_positions = safe_site_positions
            if self.tutorial_mode and self.chapter == 1 and len(site_positions) >= 3:
                # 教學專用配置：第二個建造點改到第一座弓箭塔正下方。
                site_positions[1], site_positions[2] = site_positions[2], site_positions[1]
            self.sites = [
                TDBuildSite(i, x, y, world_scale=self.world_scale)
                for i, (x, y) in enumerate(site_positions)
            ]
            self.site_geometry_revision = self.level.get("site_geometry_revision", TD_SITE_GEOMETRY_REVISION)
            self.selected_site = None if self.tutorial_mode else self.sites[0].key
            self.gold = self.level["start_gold"]
            self.gate_hp = self.level["gate_hp"] + td_gate_reinforcement
            self.max_gate_hp = self.gate_hp
            if "south_gate_hp" in self.level:
                self.south_gate_hp = self.level["south_gate_hp"] + td_gate_reinforcement
                self.max_south_gate_hp = self.south_gate_hp
            if "east_gate_hp" in self.level:
                self.east_gate_hp = self.level["east_gate_hp"] + td_gate_reinforcement
                self.max_east_gate_hp = self.east_gate_hp
            if self.level.get("harbor_inspection"):
                self.harbor_inspection = TDHarborInspection()
            if "witness_hp" in self.level:
                self.witness_hp = self.level["witness_hp"]
            if "boat_plates_required" in self.level:
                self.boat_plates_recovered = 0
                self.boat_plate_objective_failed = False
            if "cart_paths" in self.level:
                self.relief_escort = TDReliefEscort()
            if "hearing_routes" in self.level:
                self.council_escort = TDCouncilEscort()
            if "skiff_path" in self.level:
                self.rescue_skiff = TDRescueSkiff(self.level, self.world_scale)
            if "lamp_spans" in self.level:
                self.market_lights = TDNightMarketLights(self.level["lamp_spans"])
            if "freight_barriers" in self.level:
                self.freight_barriers = TDFreightBarriers(self.path_data, self.level["freight_barriers"])
            if "sluice_release" in self.level:
                self.sluice_charges = self.level["sluice_release"]["charges"]
                self.sluice_remaining = 0.0
            if "storehouse_rail" in self.level:
                self.storehouse_rail = TDStorehouseRail(self.level["storehouse_rail"])
            if "captain_posts" in self.level:
                self.warehouse_captain = TDWarehouseCaptain(self.level["captain_posts"], self.world_scale)
            self.gate_was_hit = False
            self.boss_breached_gate = False
            self.max_waves = 999999 if self.endless_mode else self.level["max_waves"]
            self.wave = 0
            self.kills = 0
            self.uid = 0
            self.spawn_queue = []
            self.spawn_timer = 0.0
            self.spawn_index = 0
            self.route_deck = []
            self.current_batch_route = 0
            self.last_batch_route = None
            self.thief_spawned = False
            self.encounter_warned = set()
            self.thief_killed = False
            self.thief_loot_collected = False
            self.thief_escaped = False
            self.wave_active = False
            self.wave_countdown = None
            self.early_wave_practice_required = False
            self.intermission_duration = 20.0
            self.game_speed = 1.0
            self.game_over = False
            self.victory = False
            self.earned_stars = 0
            self.gold_earned = 0
            self.carry_gold = 0
            self.carry_divisor = self.level.get("carry_divisor", 5 if self.chapter >= 30 else 100)
            self.training_reward = 0
            self.new_heart = False
            self.new_special_reward = None
            self.special_reward_missed = False
            self.boss_story_pending = False
            self.boss_story_key = None
            self.boss_story_index = 0
            self.boss_story_text_revealed = True
            self.guide_lines = []
            self.guide_key = None
            self.guide_index = 0
            self.guide_text_revealed = True
            self.seen_guides = set()
            self.hero_selected = False
            self.hero_autonomous = self.chapter == 25
            self.finale_phase = "waiting" if self.chapter == 25 else None
            self.finale_orc_wave = 0
            self.finale_orc_hits = 0
            self.finale_orc_spawned = 0
            self.finale_orc_damage_remaining = {1: 0.01, 2: 0.02, 3: 0.03}
            self.finale_protagonist = None
            self.finale_finish_timer = 0.0
            self.barracks_rally_targeting = False
            self.barracks_rally_site_key = None
            self.message = _("先在圓圈加號上建造弓箭塔或士兵營，再按第一波。")
            self.enemies = []
            self.projectiles = []
            self.meteors = []
            self.soldiers = []
            self.garrison_heroes = []
            # Snapshot pre-battle preparation: later menu edits never affect this battle.
            self.barracks_boss_order = td_engineering_garrison_order()
            self.next_barracks_ordinal = 0
            self.orc_allies = []
            self.soldier_respawns = {}
            self.effects = []
            self.loots = []
            self.tar_zones = []
            self.inferno_cooldown = 0.0
            self.inferno_targeting = False
            self.inferno_tutorial_waiting_for_enemy = False
            self.inferno_tutorial_stage = 0
            self.inferno_tutorial_saved_speed = 1.0
            self.hero = None
            self.hero_intro_highlight = 0.0
            self.support = None
            if self.tutorial_mode:
                self.tutorial_dialogue = _("殿下，先看那條紅土路。敵人會一路走到城門；上面的城牆血量掉光，我們就輸了。")
                self.message = _("教學 1/6：先看畫面上方的城牆生命，再跟隨長春真人的指引。")
            # Chapter 25 deliberately overrides the normal deployment choice:
            # Yanren personally demanded the rematch with the late emperor.
            field_boss_key = "shadow_general" if self.chapter == 25 else td_selected_boss
            if ((self.chapter == 25 and field_boss_key == "shadow_general") or
                    (td_recruited_bosses.get(field_boss_key, False) and
                    field_boss_key in TD_BOSS_ROSTER and
                    (self.endless_mode or td_boss_allowed_in_chapter(field_boss_key, self.chapter)))):
                gate_x, gate_y = self.paths[0][-1]
                # Pick a readable start position close to the final road while
                # keeping the controllable hero clear of every build marker.
                hero_candidates = []
                for x_offset in (300, 400, 480, 560, 640):
                    for y_offset in (-240, -180, 180, 240):
                        candidate_x = max(120.0, min(1800.0, float(gate_x - x_offset)))
                        candidate_y = max(165.0, min(940.0, float(gate_y + y_offset)))
                        site_clearance = min(
                            [math.hypot(candidate_x - site.x, candidate_y - site.y) for site in self.sites] or [999.0])
                        road_clearance = min(
                            td_closest_path_distance(path, lengths, candidate_x, candidate_y)[0]
                            for path, lengths, total in self.path_data)
                        score = site_clearance - max(0.0, road_clearance - 135.0) * 1.8 - x_offset * 0.015
                        hero_candidates.append((score, candidate_x, candidate_y))
                hero_spawn_score, hero_spawn_x, hero_spawn_y = max(hero_candidates)
                self.hero = TDHero(self.next_id(), field_boss_key, hero_spawn_x, hero_spawn_y, self.world_scale)
                self.hero_intro_highlight = 8.0
                self.message = _("點選%s，再點地圖任意位置即可調動；它會自動迎擊。") % self.hero.name
                if self.chapter == 25:
                    self.hero.x = self.hero.dest_x = float(gate_x - 70)
                    self.hero.y = self.hero.dest_y = float(gate_y + 100)
                    self.hero_intro_highlight = 0.0
                    self.message = _("魘刃在城門下待命；半獸援軍全滅後自動迎戰，重傷後本關不再復活。")
            elif td_recruited_bosses.get(td_selected_boss, False):
                self.message = _("這一戰不能派出與敵方同一身分的武將。")
            if td_reward_equipped("yanwang_pen"):
                self.support = TDElfSupport()
                self.message += td_ui(" 閻王筆會替脫離戰鬥的守軍與武將持續療傷。", " The Yanwang Pen gradually heals defenders and commanders out of combat.")
            if self.chapter == 11 and td_reward_equipped("inferno"):
                self.open_guide("inferno_intro")
            if self.endless_mode:
                self.message = _("無盡戰線沒有最後一波；敵軍生命與攻擊會逐波指數成長。最高紀錄：第 %d 波。") % td_endless_high_wave

        def next_id(self):
            self.uid += 1
            return self.uid

        def selected(self):
            for site in self.sites:
                if site.key == self.selected_site:
                    return site
            return None

        def built_towers(self):
            return [site.tower for site in self.sites if site.tower is not None]

        def next_batch_route(self):
            """Keep one small batch on one road, then draw the next road from a shuffled deck."""
            route_count = len(self.path_data)
            if route_count <= 1:
                self.current_batch_route = 0
                return 0
            if not self.route_deck:
                self.route_deck = list(range(route_count))
                renpy.random.shuffle(self.route_deck)
                # Do not begin a fresh deck with the route that just appeared.
                if self.last_batch_route is not None and self.route_deck[-1] == self.last_batch_route:
                    self.route_deck[0], self.route_deck[-1] = self.route_deck[-1], self.route_deck[0]
            self.current_batch_route = self.route_deck.pop()
            self.last_batch_route = self.current_batch_route
            return self.current_batch_route

        @property
        def world_scale(self):
            return self.level.get("world_scale", 1.0)

        def restore_world_scale(self):
            # All of these retain authored lengths. Reapplying the map scale
            # after a load cannot shrink a battle twice.
            scale = self.world_scale
            if self.hero is not None:
                self.hero.world_scale = scale
            for group in (self.garrison_heroes, self.projectiles, self.meteors, self.tar_zones):
                for actor in group:
                    actor.world_scale = scale

        def build_cost(self, kind):
            return dict(arrow=75, barracks=90, cannon=220, magic=145).get(kind, 100)

        def tower_level_cap(self, kind=None):
            if self.chapter == 1:
                return 2
            if kind is not None and td_level4_tower_unlocked(kind):
                return 4
            return 3

        def earn_gold(self, amount):
            """Track gross in-battle income separately so spending never lowers carry-out rewards."""
            amount = max(0, int(amount))
            self.gold += amount
            self.gold_earned += amount

        def early_wave_reward(self):
            if self.wave_countdown is None or self.wave_countdown > 10.0:
                return 0
            bonus = 12 + int(math.ceil(max(0.0, self.wave_countdown))) * 5
            return int(bonus * self.level.get("early_bonus_factor", 1.0))

        def can_start_wave(self):
            if self.game_over or self.victory or self.tutorial_mode or self.wave_active:
                return False
            if self.wave >= self.max_waves:
                return False
            if self.wave == 0:
                return True
            if self.wave_countdown is None:
                return True
            return self.wave_countdown <= 10.0

        def wave_button_label(self):
            if self.wave_active:
                return td_l10n("戰鬥中")
            if self.wave >= self.max_waves:
                return td_l10n("最後一波交戰中")
            if self.wave == 0:
                return td_l10n("開始第一波")
            if self.wave_countdown is not None:
                seconds = max(0, int(math.ceil(self.wave_countdown)))
                if self.wave_countdown > 10.0:
                    return td_l10n("下一波 %d 秒") % seconds
                return td_l10n("下一波 %d 秒・提前 +%d") % (seconds, self.early_wave_reward())
            return td_l10n("開始下一波")

        def tutorial_target_site(self):
            if not self.tutorial_mode or self.tutorial_dialogue is not None:
                return None
            if self.tutorial_step == 1:
                return 0
            if self.tutorial_step == 4:
                return 1
            if self.tutorial_step == 5:
                return 0
            return None

        def interactive_tutorial_spotlight(self):
            """Return the one rectangle the player may use during a system lesson."""
            if self.tutorial_mode and self.tutorial_dialogue is None:
                target_index = self.tutorial_target_site()
                if target_index is not None:
                    site = self.sites[target_index]
                    if self.selected_site == site.key:
                        context_x = min(max(site.x, 390), 1530)
                        context_y = min(890, site.y - 180) if site.y >= 520 else max(285, site.y + 180)
                        if self.tutorial_step == 5:
                            label = _("點擊升級")
                        else:
                            label = _("選擇長春真人指定的建築")
                        return (int(context_x - 300), int(context_y - 100), 600, 200, label)
                    return (int(site.x - 82), int(site.y - 82), 164, 164, _("點擊發光陣地"))
            if getattr(self, "early_wave_practice_required", False) and not self.guide_lines:
                return (1290, 4, 250, 82, _("點擊『下一波』賺取提前迎擊金錢"))
            if getattr(self, "inferno_tutorial_stage", 0) == 1 and td_reward_equipped("inferno"):
                return (*td_battle_item_bounds("inferno"), None)
            if getattr(self, "inferno_tutorial_stage", 0) == 2:
                target = self.inferno_tutorial_target()
                if target is not None:
                    return (int(target.x - 95), int(target.y - 110), 190, 200, _("點擊發光的敵人召下隕石"))
            return None

        def inferno_tutorial_target(self):
            alive = [enemy for enemy in self.enemies if enemy.hp > 0 and not enemy.reached_gate]
            if not alive:
                return None
            return max(alive, key=lambda enemy: enemy.progress())

        def select_site(self, key):
            if self.tutorial_mode:
                target_index = self.tutorial_target_site()
                if target_index is not None and key != self.sites[target_index].key:
                    td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                    self.message = _("先完成發光標記上的教學目標。")
                    return
                if self.tutorial_dialogue is not None:
                    return
            if not self.tutorial_mode and self.selected_site == key:
                site = self.selected()
                if site is not None and site.tower is not None:
                    self.selected_site = None
                    self.hero_selected = False
                    self.inferno_targeting = False
                    self.message = _("已收起%s的範圍與操作選單。") % site.tower.name
                    return
            self.selected_site = key
            self.hero_selected = False
            self.inferno_targeting = False
            self.barracks_rally_targeting = False
            self.barracks_rally_site_key = None

        def clear_selection(self):
            self.selected_site = None
            self.hero_selected = False
            self.inferno_targeting = False
            self.barracks_rally_targeting = False
            self.barracks_rally_site_key = None

        def site_by_key(self, key):
            for site in self.sites:
                if site.key == key:
                    return site
            return None

        def select_barracks_rally(self):
            site = self.selected()
            if site is None or site.tower is None or site.tower.kind != "barracks":
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
                self.message = _("請先選取一座士兵營。")
                return
            self.barracks_rally_targeting = True
            self.barracks_rally_site_key = site.key
            self.hero_selected = False
            self.inferno_targeting = False
            self.message = _("正在指派士兵營守備點：請點擊兵營射程內任意位置。")

        def command_barracks_rally(self, x, y):
            if not self.barracks_rally_targeting:
                return
            site = self.site_by_key(self.barracks_rally_site_key)
            if site is None or site.tower is None or site.tower.kind != "barracks":
                self.barracks_rally_targeting = False
                self.barracks_rally_site_key = None
                return
            tower = site.tower
            target_x = max(70.0, min(1845.0, float(x)))
            target_y = max(135.0, min(1010.0, float(y)))
            tower.rally_x, tower.rally_y = td_limit_to_radius(tower.x, tower.y,
                target_x, target_y, tower.attack_range())
            self.barracks_rally_targeting = False
            self.barracks_rally_site_key = None
            self.sync_garrison_heroes()
            self.message = _("%s已改守新位置；士兵會往你指定的點集結。") % tower.name
            td_play_sfx("ui_click", "td_ui", cooldown=0.08, volume=0.70)

        def clamp_barracks_rallies(self):
            for tower in self.built_towers():
                if (tower.kind == "barracks" and getattr(tower, "rally_x", None) is not None
                        and getattr(tower, "rally_y", None) is not None):
                    radius = tower.attack_range()
                    if not td_point_in_radius(tower.x, tower.y, tower.rally_x, tower.rally_y, radius):
                        tower.rally_x, tower.rally_y = td_limit_to_radius(
                            tower.x, tower.y, tower.rally_x, tower.rally_y, radius)

        def clamp_barracks_rallies(self):
            for tower in self.built_towers():
                if tower.kind == "barracks" and getattr(tower, "rally_x", None) is not None:
                    radius = tower.attack_range()
                    if not td_point_in_radius(tower.x, tower.y, tower.rally_x, tower.rally_y, radius):
                        tower.rally_x, tower.rally_y = td_limit_to_radius(
                            tower.x, tower.y, tower.rally_x, tower.rally_y, radius)

        def clear_barracks_rally(self):
            site = self.selected()
            if site is None or site.tower is None or site.tower.kind != "barracks":
                return
            site.tower.rally_x = None
            site.tower.rally_y = None
            self.barracks_rally_targeting = False
            self.barracks_rally_site_key = None
            self.sync_garrison_heroes()
            self.message = _("%s已恢復自動守備，士兵會回到系統判定的攔截位置。") % site.tower.name

        def set_tutorial_dialogue(self, text, expression="serious", speaker=_("長春真人"), image=None, reaction=None):
            self.tutorial_dialogue = text
            self.tutorial_expression = expression
            self.tutorial_speaker = speaker
            self.tutorial_image = image or ("td_story_sage_%s" % expression)
            self.tutorial_reaction = reaction
            self.tutorial_text_revealed = True

        def open_guide(self, key, force=False):
            global td_seen_guides
            lines = TD_GUIDE_DIALOGUES.get(key, [])
            if (self.tutorial_mode or self.guide_lines or not lines or
                    (not force and (key in self.seen_guides or td_seen_guides.get(key, False)))):
                return False
            self.seen_guides.add(key)
            td_seen_guides[key] = True
            if key == "magic_unlock":
                self.seen_guides.add("magic_intro")
                td_seen_guides["magic_intro"] = True
            elif key == "cannon_unlock":
                self.seen_guides.add("cannon_intro")
                td_seen_guides["cannon_intro"] = True
            self.guide_lines = list(lines)
            self.guide_key = key
            self.guide_index = 0
            self.guide_text_revealed = True
            td_play_sfx("ui_click", "td_ui", cooldown=0.05, volume=0.72)
            return True

        def current_guide_line(self):
            if not self.guide_lines:
                return None
            index = max(0, min(self.guide_index, len(self.guide_lines) - 1))
            return self.guide_lines[index]

        def advance_guide(self):
            if not self.guide_lines:
                return
            if self.guide_index < len(self.guide_lines) - 1:
                self.guide_index += 1
                self.guide_text_revealed = True
            else:
                finished_key = self.guide_key
                self.guide_lines = []
                self.guide_key = None
                self.guide_index = 0
                self.guide_text_revealed = True
                if finished_key == "inferno_intro":
                    self.inferno_tutorial_waiting_for_enemy = True
                    self.message = _("烈焰教學已備妥；第一名敵人進場時，長春真人會暫停戰場帶您實際操作。")

        def thief_chest_status(self):
            blueprint_name = td_blueprint_name_for_chapter(self.chapter)
            if self.chapter in TD_LEVEL4_BLUEPRINTS and td_level4_blueprints_claimed.get(self.chapter, False):
                return (td_l10n("%s：已獲得") % blueprint_name, "#9dffb3")
            if self.thief_loot_collected:
                return (td_l10n("%s：已獲得") % blueprint_name, "#9dffb3")
            if self.loots or self.thief_killed:
                return (td_l10n("%s：已掉落，請點擊拾取") % blueprint_name, "#ffe18a")
            if self.thief_escaped:
                return (td_l10n("%s：未獲得（盜賊已逃走）") % blueprint_name, "#ff9d9d")
            return (td_l10n("%s：尚未獲得") % blueprint_name, "#dbe7ff")

        def start_tutorial_wave(self):
            self.wave = 1
            self.spawn_queue = ["ground"]
            self.spawn_timer = 0.12
            self.spawn_index = 0
            self.route_deck = []
            self.last_batch_route = None
            self.next_batch_route()
            self.wave_active = True
            self.message = _("教學 3/6：一名落單先鋒正在接近，觀察弓箭塔自動瞄準與擊殺獎勵。")
            td_play_sfx("wave_start", "td_event", cooldown=0.25, volume=0.86)

        def tutorial_continue(self):
            if not self.tutorial_mode or self.tutorial_dialogue is None:
                return
            if self.tutorial_step == 1 and self.tutorial_intro_stage == 1:
                self.tutorial_intro_stage = 2
                self.set_tutorial_dialogue(_("再來看上面的金錢。點藍光的位置，花 75 金錢蓋一座『神臂弩陣』。先照著做一次。"), "gentle")
                self.message = _("教學 2/6：看清金錢數量，接著建造弓箭塔。")
                return
            if self.tutorial_step == 1:
                self.tutorial_dialogue = None
                self.message = _("教學 2/6：點擊藍光陣地，選擇『弓箭塔』。")
                return
            if self.tutorial_step == 2:
                self.tutorial_dialogue = None
                self.tutorial_step = 3
                self.start_tutorial_wave()
                return
            if self.tutorial_step == 4:
                self.tutorial_dialogue = None
                self.selected_site = None
                return
            if self.tutorial_step == 5:
                if self.tutorial_substage == 1:
                    self.tutorial_substage = 2
                    self.set_tutorial_dialogue(
                        _("好，位置沒問題。現在點神臂弩陣，再按上面的『升級』，把它升到二級。"),
                        "serious")
                    return
                self.tutorial_dialogue = None
                self.selected_site = None
                return
            if self.tutorial_step == 6:
                if self.tutorial_substage == 1:
                    self.tutorial_substage = 2
                    self.set_tutorial_dialogue(
                        _("最後一件事。正式開戰後，上一批敵人就算還沒死完，下一波也會照樣倒數。剩最後十秒時，右上角的『下一波』會亮起。"),
                        "serious")
                    return
                if self.tutorial_substage == 2:
                    self.tutorial_substage = 3
                    self.set_tutorial_dialogue(
                        _("那時可以提早按。剩的秒數越多，拿到的額外金錢越多；但兩波敵人會疊在一起。等一下倒數進十秒，老臣會再提醒您親自試一次。"),
                        "gentle", reaction="sinister")
                    return
                self.complete_tutorial()

        def complete_tutorial(self):
            global td_tutorial_completed
            self.tutorial_dialogue = None
            self.tutorial_mode = False
            self.tutorial_step = 0
            self.tutorial_substage = 0
            self.selected_site = None
            td_tutorial_completed = True
            self.allowed = []
            for kind in self.level["allowed"]:
                if kind == "magic" and not td_blueprint_magic:
                    continue
                if kind == "cannon" and not td_blueprint_cannon:
                    continue
                self.allowed.append(kind)
            self.message = _("新手教學完成！吹響戰角，按『開始 / 下一波』迎接正式攻勢。")
            td_play_sfx("specialize", "td_event", cooldown=0.15, volume=0.90)

        def build_tower(self, kind):
            site = self.selected()
            if site is None or site.tower is not None:
                return
            if self.tutorial_mode:
                valid = ((self.tutorial_step == 1 and site.index == 0 and kind == "arrow") or
                    (self.tutorial_step == 4 and site.index == 1 and kind == "barracks"))
                if not valid:
                    td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                    self.message = _("請先依照長春真人的標記完成這一步。")
                    return
            if kind not in self.allowed:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                self.message = _("這一關還不能建造這種塔。")
                return
            cost = self.build_cost(kind)
            if self.gold < cost:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                self.message = _("金錢不足，需要 %d。") % cost
                return
            self.gold -= cost
            site.tower = TDTower(kind, site)
            if kind == "barracks":
                slot_index = self.next_barracks_ordinal
                self.next_barracks_ordinal += 1
                site.tower.garrison_slot = slot_index
                if slot_index < len(self.barracks_boss_order):
                    site.tower.garrison_key = self.barracks_boss_order[slot_index]
            td_play_sfx("build", "td_event", cooldown=0.08, volume=0.86)
            self.message = _("已建造%s。") % site.tower.name
            self.sync_soldiers()
            self.sync_garrison_heroes()
            if self.tutorial_mode and self.tutorial_step == 1:
                self.tutorial_step = 2
                self.set_tutorial_dialogue(
                    _("殿下，我是凌弦。弩陣會自己找人射；打倒敵人也會拿到金錢。先放一個過來，您看一次就懂。"),
                    speaker=_("神臂教頭・凌弦"), image="td_story_instructor_archer", reaction="sinister")
                self.message = _("教學 3/6：準備觀察弓箭塔攻擊與獲得資源。")
            elif self.tutorial_mode and self.tutorial_step == 4:
                self.tutorial_step = 5
                self.tutorial_substage = 1
                self.selected_site = self.sites[0].key
                self.set_tutorial_dialogue(
                    _("對，就是這裡。弟兄在下面擋，上面的弩陣就能一直射。以後也是一樣，別讓人白白站著挨打。"),
                    speaker=_("禁軍教頭・武峰"), image="td_story_instructor_warrior", reaction="deadpan")
                self.message = _("教學 5/6：學習讓兵營的牽制點與弓箭塔火力互相配合。")
            elif not self.tutorial_mode and kind in ("magic", "cannon"):
                self.open_guide("%s_intro" % kind)

        def upgrade_selected(self):
            site = self.selected()
            if site is None or site.tower is None:
                return
            tower = site.tower
            if self.tutorial_mode and not (self.tutorial_step == 5 and site.index == 0 and tower.kind == "arrow"):
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                self.message = _("這一步請升級第一座弓箭塔。")
                return
            level_cap = self.tower_level_cap(tower.kind)
            if tower.level >= level_cap:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
                if level_cap == 2:
                    self.message = _("第一章第 1 關的防禦建築最高為 2 級；第 2 關將開放 3 級強化。")
                elif tower.level == 3 and not td_level4_tower_unlocked(tower.kind):
                    self.message = td_ui("通關第25關、工坊八級，並使用%s專用圖紙後才可升四階。", "Clear Stage 25, reach Workshop Lv.8 and research the fixed %s blueprint first.") % td_tower_label(tower.kind)
                else:
                    self.message = _("已經是最高等級。")
                return
            if tower.level == 2 and tower.kind in TD_SPECIALIZATIONS:
                self.message = _("請選擇%s的三階專精。") % tower.name
                return
            cost = tower.upgrade_cost()
            if self.gold < cost:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                self.message = _("金錢不足，需要 %d。") % cost
                return
            self.gold -= cost
            tower.level += 1
            tower.cooldown = 0.0
            td_play_sfx("upgrade", "td_event", cooldown=0.08, volume=0.85)
            self.message = _("%s升級到 %d 級。") % (tower.name, tower.level)
            self.sync_soldiers()
            self.sync_garrison_heroes()
            self.refresh_barracks_after_upgrade(tower)
            if tower.kind == "barracks":
                self.message += _(" 守軍生命已全部回滿。")
            if self.tutorial_mode and self.tutorial_step == 5:
                self.tutorial_step = 6
                self.tutorial_substage = 1
                self.set_tutorial_dialogue(
                    _("差不多了。建造、升級，還有兵營怎麼配火力，殿下都試過了。其他東西解鎖再學，一次塞太多也沒用。"),
                    "gentle", reaction="awkward")
                self.message = _("教學 6/6：升級完成，聽取長春真人最後的叮嚀。")
            elif not self.tutorial_mode and self.tower_level_cap(tower.kind) >= 3:
                if tower.kind == "barracks" and tower.level == 3:
                    self.open_guide("barracks_lv3")
                elif tower.kind in ("arrow", "cannon", "magic") and tower.level == 2:
                    self.open_guide("%s_lv3" % tower.kind)

        def choose_specialization(self, specialization):
            site = self.selected()
            if site is None or site.tower is None:
                return
            tower = site.tower
            if self.tower_level_cap(tower.kind) < 3:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                self.message = _("第一章第 1 關尚未開放 3 級強化。")
                return
            valid = [item[0] for item in TD_SPECIALIZATIONS.get(tower.kind, [])]
            if tower.level != 2 or specialization not in valid:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                self.message = _("目前不能選擇這項專精。")
                return
            cost = tower.upgrade_cost()
            if self.gold < cost:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                self.message = _("金錢不足，需要 %d。") % cost
                return
            self.gold -= cost
            tower.level = 3
            tower.specialization = specialization
            tower.cooldown = 0.0
            td_play_sfx("specialize", "td_event", cooldown=0.08, volume=0.88)
            info = td_specialization_info(tower.kind, specialization)
            self.message = _("%s升級為「%s」。") % (tower.name, info[1])
            self.sync_soldiers()
            self.sync_garrison_heroes()

        def sell_selected(self):
            site = self.selected()
            if site is None or site.tower is None:
                return
            refund = 35 + site.tower.level * 25
            site.tower = None
            self.gold += refund
            td_play_sfx("sell", "td_event", cooldown=0.08, volume=0.78)
            self.message = _("拆除建築，退回 %d 金錢。") % refund
            self.sync_soldiers()
            self.sync_garrison_heroes()

        def start_wave(self, automatic=False):
            global td_endless_high_wave
            if self.game_over or self.victory:
                return
            if self.tutorial_mode:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
                self.message = _("先完成長春真人目前的教學指引。")
                return
            if self.wave_active or self.spawn_queue:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
                self.message = _("目前這一波的敵軍還在出場。")
                return
            if self.wave >= self.max_waves:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
                self.message = _("這一章已經完成。")
                return
            if self.wave == 0 and not self.built_towers():
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
                self.message = _("先在圓圈加號上至少建一座塔。")
                return
            early_reward = 0
            if self.wave_countdown is not None:
                if not automatic and self.wave_countdown > 10.0:
                    td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
                    self.message = _("敵軍尚未進入可提前迎擊的範圍；倒數剩 10 秒時才能手動開始。")
                    return
                if not automatic:
                    early_reward = self.early_wave_reward()
                    self.earn_gold(early_reward)
                self.early_wave_practice_required = False
                self.wave_countdown = None
            previous_endless_high = td_endless_high_wave
            endless_reward = None
            self.wave += 1
            if self.endless_mode:
                td_endless_high_wave = max(td_endless_high_wave, self.wave)
                if self.wave > previous_endless_high:
                    endless_reward = td_grant_endless_milestone(self.wave)
            ground_count = 3 + min(3, self.wave) + min(3, max(0, self.chapter - 2) // 3)
            sword_count = 0 if self.chapter == 1 else min(5, 1 + self.wave // 2 + self.chapter // 5)
            flying_count = 0
            if self.chapter >= 3 and self.wave >= 3:
                flying_count = min(4, 1 + self.wave // 4 + self.chapter // 8)
            if self.chapter >= 16:
                # The eastern forest army has its own roster; human and red-wing units
                # must not leak into the elven campaign.
                ground_count = 0
                sword_count = 0
                flying_count = 0

            wolf_count = 0
            lion_count = 0
            bear_count = 0
            scorpion_count = 0
            lancer_count = 0
            warlock_count = 0
            elf_blade_count = 0
            elf_archer_count = 0
            guardian_count = 0
            thorn_drake_count = 0
            orc_raider_count = 0
            orc_shaman_count = 0
            orc_boar_count = 0
            vampire_guard_count = 0
            blood_bat_count = 0
            coffee_golem_count = 0
            if self.chapter == 5 and self.wave >= 3:
                # The three approaches get small, progressively larger packs.
                wolf_count = 3 + self.wave
            elif 6 <= self.chapter <= 10 and self.wave >= 3:
                lion_count = 1 + self.wave // 3 + max(0, self.chapter - 7) // 2
                scorpion_count = 1 + self.wave // 3 + max(0, self.chapter - 6) // 2
                if self.chapter >= 7:
                    lancer_count = 1 + self.wave // 4 + max(0, self.chapter - 8) // 2
                if self.chapter >= 8 and self.wave >= 4:
                    warlock_count = 1 + self.wave // 5 + max(0, self.chapter - 9)
            elif 11 <= self.chapter <= 15 and self.wave >= 3:
                bear_count = 1 + self.wave // 4 + max(0, self.chapter - 12) // 2
            elif 16 <= self.chapter <= 20:
                elf_blade_count = 4 + self.wave + (self.chapter - 16)
                elf_archer_count = 2 + self.wave // 2 + max(0, self.chapter - 17)
                if self.wave >= 3:
                    guardian_count = 1 + self.wave // 4 + max(0, self.chapter - 18)
                    thorn_drake_count = 1 + self.wave // 4 + max(0, self.chapter - 17) // 2
            elif 21 <= self.chapter <= 24:
                # The first two waves teach the new ground roster with basic
                # axe troops.  Support and heavy cavalry enter later, then
                # grow steadily instead of flooding the opening minutes.
                orc_raider_count = 3 + self.wave + (self.chapter - 21)
                if self.wave >= 3:
                    orc_shaman_count = 1 + (self.wave - 3) // 4 + max(0, self.chapter - 22) // 2
                if self.wave >= 4:
                    orc_boar_count = 1 + (self.wave - 4) // 3 + max(0, self.chapter - 22) // 2
                if self.chapter == 21 and self.wave in (5, 9):
                    # Only two small airborne probes appear in this chapter;
                    # players can prioritise the ground line without being
                    # allowed to ignore anti-air completely.
                    flying_count = 1
            elif 26 <= self.chapter <= 30:
                vampire_guard_count = 4 + self.wave + (self.chapter - 26)
                blood_bat_count = 1 + self.wave // 3 + max(0, self.chapter - 27)
                if self.wave >= 2:
                    coffee_golem_count = 1 + self.wave // 4 + max(0, self.chapter - 27) // 2

            groups = [["ground"] * ground_count, ["sword"] * sword_count,
                ["flying"] * flying_count, ["wolf"] * wolf_count,
                ["lion"] * lion_count, ["polar_bear"] * bear_count,
                ["desert_scorpion"] * scorpion_count,
                ["desert_lancer"] * lancer_count,
                ["sand_warlock"] * warlock_count,
                ["elf_blade"] * elf_blade_count,
                ["elf_archer"] * elf_archer_count,
                ["ancient_guardian"] * guardian_count,
                ["thorn_drake"] * thorn_drake_count,
                ["orc_raider"] * orc_raider_count,
                ["orc_shaman"] * orc_shaman_count,
                ["orc_boar_rider"] * orc_boar_count,
                ["vampire_guard"] * vampire_guard_count,
                ["blood_bats"] * blood_bat_count,
                ["coffee_golem"] * coffee_golem_count]
            queue = td_interleave_groups(groups)
            routed_waves = self.level.get("route_waves")
            if routed_waves:
                columns = routed_waves[self.wave - 1]
                # Fixed travel lanes keep opposing traffic apart on shared paving.
                route_lanes = self.level.get("route_spawn_lanes")
                route_columns = [
                    [(kind, route_index, route_lanes[route_index] if route_lanes else (1 if index % 2 else -1))
                        for index, kind in enumerate(column)]
                    for route_index, column in enumerate(columns)]
                arrivals = self.level.get("route_arrivals")
                if arrivals:
                    self.route_wave_age = 0.0
                    delays = arrivals[self.wave - 1]
                    interval = self.level["spawn_interval"]
                    schedule = [(delay + index * interval, route, entry)
                        for route, (delay, column) in enumerate(zip(delays, route_columns))
                        for index, entry in enumerate(column)]
                    queue = [entry for ready_time, route, entry in sorted(schedule)]
                else:
                    queue = td_interleave_groups(route_columns)
                flying_count = sum(column.count("flying") for column in columns)
            elif "waves" in self.level:
                queue = list(self.level["waves"][self.wave - 1])
                flying_count = queue.count("flying")
            # Rare elites, not a flood: two total in each of Stages 23 and 24.
            if self.chapter in (23, 24) and self.wave in ((5, 10) if self.chapter == 23 else (4, 9)):
                queue.insert(len(queue) // 2, "orc_colossus")
            if self.chapter == 25:
                # The finale is a single advancing enemy. Half-orcs appear as allied
                # interceptors, not as part of the hostile queue.
                queue = []

            thief_this_wave = (td_blueprint_thief_should_spawn(self.chapter) and
                self.wave == self.max_waves and not self.thief_spawned)
            if thief_this_wave:
                shortcut = self.level.get("thief_shortcut_route")
                if shortcut is None:
                    queue.insert(self.level.get("thief_opening_index", len(queue)), "thief")
                else:
                    # Follow the first escort pairs out of the foundry.
                    queue.insert(4, ("thief", shortcut, 0))
                self.thief_spawned = True

            boss_kind = None
            if self.wave == self.max_waves:
                boss_kind = {
                    5: "boss_warlord", 10: "boss_princess", 15: "boss_shadow",
                    25: "boss_possessed_emperor",
                    28: "boss_lilith", 29: "boss_carmilla", 30: "boss_elizabeth",
                }.get(self.chapter)

            self.spawn_queue = queue if routed_waves else td_spawn_in_batches(queue)
            if boss_kind is not None:
                # Put the boss inside the final batch after its first escort instead of
                # creating a lonely post-wave batch that can be surrounded immediately.
                last_break = -1
                for index, queued_kind in enumerate(self.spawn_queue):
                    if queued_kind is None:
                        last_break = index
                insert_at = min(len(self.spawn_queue), last_break + 2)
                self.spawn_queue.insert(insert_at, boss_kind)
            if self.chapter == 20 and self.wave == 13:
                # 奧蕾莉絲在第十三波親自出陣。她排在本波最後一批護衛
                # 之中，因此不會孤身登場，也會先觸發專屬對話再進場。
                self.spawn_queue.append("elf_sword_captain")
            if self.chapter == 20 and self.wave == self.max_waves:
                # 伊蘭迪雅是精靈篇唯一的關底將領，與末批護衛一同進攻。
                self.spawn_queue.append("elf_spear_captain")
            self.spawn_timer = 0.12
            self.route_deck = []
            if "opening_routes" in self.level:
                opening_route = self.level["opening_routes"][self.wave - 1]
                self.route_deck = [route for route in range(len(self.paths)) if route != opening_route]
                renpy.random.shuffle(self.route_deck)
                self.route_deck.append(opening_route)
            self.last_batch_route = None
            if not routed_waves:
                self.next_batch_route()
            self.wave_active = True
            route_text = {1: _("道路雙排"), 2: _("兩路匯流到同一座城門"), 3: _("三路匯流到同一座城門")}.get(len(self.paths), _("多路匯流"))
            route_description = self.level.get("route_description")
            if route_description:
                route_text = td_ui(*route_description)
            elif "east_gate_hp" in self.level:
                route_text = td_ui("三路各自往守備據點", "three roads toward separate defenses")
            elif self.level.get("route_gate_indices"):
                route_text = td_ui("三路分往兩處據點", "three routes toward two defenses")
            elif "south_gate_hp" in self.level:
                route_text = td_ui("兩路分別往兩處據點", "two routes toward separate defenses")
            elif self.level.get("shared_road_entries"):
                route_text = td_ui("沿同一條運道", "along the shared road")
            special_text = ""
            if flying_count > 0 or thorn_drake_count > 0 or blood_bat_count > 0:
                special_text += _(" 飛行敵軍會越過守軍。")
            if thief_this_wave:
                special_text += _(" 本關唯一的圖紙竊賊攜帶%s，守軍無法攔截。") % td_blueprint_name_for_chapter(self.chapter)
            seizer_count = queue.count("night_seizer")
            if seizer_count:
                special_text += td_ui(" 這波有 %d 名截押隊，勿讓他們過橋頭。", " This wave has %d seizers. Hold the crossing.") % seizer_count
            if boss_kind is not None:
                special_text += _(" Boss 將與最後一批護衛同時進攻。")
            if self.chapter == 25:
                special_text = _(" 本戰只有一波、一座建築。半獸人援軍會從右側城門衝出，先替防線攔截附身先帝。")
            if self.chapter == 20 and self.wave == self.max_waves:
                special_text += _(" 伊蘭迪雅將率領最後一批精靈部隊進攻。")
            elif self.chapter == 20 and self.wave == 13:
                special_text += _(" 森刃侍衛奧蕾莉絲將隨本波最後一批護衛親自出陣。")
            arrival_text = _("倒數結束，敵軍自行發動攻勢。") if automatic else ""
            if early_reward > 0:
                arrival_text = _("提早迎擊獲得 %d 金錢。") % early_reward
            self.message = _("第 %d/%d 波開始：%s進軍。%s%s") % (self.wave, self.max_waves, route_text, arrival_text, special_text)
            if endless_reward is not None:
                self.message += _(" 抵達第 %d 波，獲得「%s」。") % (self.wave, endless_reward)
            td_play_sfx("wave_start", "td_event", cooldown=0.25, volume=0.86)
            if flying_count > 0 or thorn_drake_count > 0 or blood_bat_count > 0:
                self.open_guide("flying_warning")

        def route_arrival_remaining(self, route):
            delays = self.level["route_arrivals"][self.wave - 1]
            return max(0.0, delays[route] - getattr(self, "route_wave_age", 0.0))

        def enemy_by_uid(self, uid):
            for enemy in self.enemies:
                if enemy.uid == uid:
                    return enemy
            return None

        def soldier_by_uid(self, uid):
            for soldier in self.soldiers:
                if soldier.uid == uid:
                    return soldier
            return None

        def defender_by_uid(self, uid):
            soldier = self.soldier_by_uid(uid)
            if soldier is not None:
                return soldier
            if self.hero is not None and self.hero.uid == uid and self.hero.alive:
                return self.hero
            for hero in self.garrison_heroes:
                if hero.uid == uid and hero.alive:
                    return hero
            for ally in self.orc_allies:
                if ally.uid == uid and ally.hp > 0:
                    return ally
            if (self.finale_protagonist is not None and
                    self.finale_protagonist.uid == uid and self.finale_protagonist.hp > 0):
                return self.finale_protagonist
            return None

        def all_defenders(self):
            defenders = [soldier for soldier in self.soldiers if soldier.hp > 0]
            defenders.extend(hero for hero in self.garrison_heroes if hero.alive and hero.hp > 0)
            if self.hero is not None and self.hero.alive and self.hero.hp > 0:
                defenders.append(self.hero)
            defenders.extend(ally for ally in self.orc_allies if ally.hp > 0)
            if self.finale_protagonist is not None and self.finale_protagonist.hp > 0:
                defenders.append(self.finale_protagonist)
            return defenders

        def spawn_chapter25_orc_wave(self):
            """Send one of three five/six-unit formations out of the gate."""
            if self.chapter != 25 or self.finale_orc_wave >= 3:
                return
            start_x, start_y = self.paths[0][-1]
            wave_number = self.finale_orc_wave + 1
            formation_size = (5, 6, 5)[wave_number - 1]
            y_offsets = (-62, -38, -14, 14, 38, 62)
            for slot in range(formation_size):
                index = self.finale_orc_spawned
                ally = TDOrcAlly(self.next_id(), index, start_x + 95, start_y,
                    batch_number=wave_number, giant=(wave_number == 3 and slot == 0))
                ally.x = float(start_x + 72 + (slot % 3) * 28)
                ally.y = float(start_y + y_offsets[slot])
                self.orc_allies.append(ally)
                self.finale_orc_spawned += 1
            self.finale_orc_wave = wave_number
            self.finale_orc_hits = 0
            self.add_effect(start_x - 36, start_y - 28, _("援"), "#9dff9d", 48,
                image="td_effect_spawn", life=0.92, zoom=1.05)
            self.message = _("半獸援軍第 %d 隊從城門衝出，接替前線阻擋！") % wave_number
            if wave_number == 3:
                self.message += td_ui(" 雙斧巨獸人領隊，最後一批援軍壓上！", " The twin-axe colossus leads the final reinforcement!")
            td_play_sfx("soldier_spawn", "td_event", cooldown=0.10, volume=0.82)

        def apply_chapter25_orc_batch_damage(self, emperor, batch_number, requested_ratio):
            """Keep each whole reinforcement batch within its 1/2/3% budget."""
            batch_number = max(1, min(3, int(batch_number)))
            total_ratio = batch_number * 0.01
            if not hasattr(self, "finale_orc_damage_remaining"):
                self.finale_orc_damage_remaining = {1: 0.01, 2: 0.02, 3: 0.03}
            remaining = max(0.0, min(total_ratio,
                float(self.finale_orc_damage_remaining.get(batch_number, total_ratio))))
            ratio = min(remaining, max(0.0, float(requested_ratio)))
            if ratio <= 0.000000001:
                self.finale_orc_damage_remaining[batch_number] = 0.0
                return 0.0
            damage = emperor.apply_chapter25_orc_damage(ratio)
            applied_ratio = damage / emperor.max_hp if emperor.max_hp > 0.0 else 0.0
            remaining = max(0.0, remaining - applied_ratio)
            self.finale_orc_damage_remaining[batch_number] = (
                0.0 if remaining <= 0.000000001 else remaining)
            return damage

        def ensure_chapter25_finale_state(self):
            """Upgrade an in-progress Chapter 25 save made before the staged duel."""
            if self.chapter != 25:
                return
            if not hasattr(self, "finale_phase"):
                self.finale_phase = "waiting"
                self.orc_allies = []
            defaults = {
                "finale_orc_wave": 0,
                "finale_orc_hits": 0,
                "finale_orc_spawned": 0,
                "finale_orc_damage_remaining": {1: 0.01, 2: 0.02, 3: 0.03},
                "finale_protagonist": None,
                "finale_finish_timer": 0.0,
            }
            for key, value in defaults.items():
                if not hasattr(self, key):
                    setattr(self, key, value)
            for ally in self.orc_allies:
                if not hasattr(ally, "batch_number"):
                    ally.batch_number = 1
                ally.batch_number = max(1, min(3, int(ally.batch_number)))
                if not hasattr(ally, "batch_total_ratio"):
                    ally.batch_total_ratio = ally.batch_number * 0.01
                ally.strike_ratio = ally.batch_total_ratio / float((5, 6, 5)[ally.batch_number - 1])
                if not hasattr(ally, "batch_damage_applied"):
                    ally.batch_damage_applied = False
            protagonist = self.finale_protagonist
            if protagonist is not None:
                old_max_hp = max(1.0, float(getattr(protagonist, "max_hp", 1240.0)))
                old_hp_ratio = max(0.0, min(1.0,
                    float(getattr(protagonist, "hp", old_max_hp)) / old_max_hp))
                protagonist.max_hp = 1240.0
                protagonist.hp = max(1.0, protagonist.max_hp * old_hp_ratio)
                if not hasattr(protagonist, "duel_start_boss_hp"):
                    protagonist.duel_start_boss_hp = None
                if not hasattr(protagonist, "duel_strikes"):
                    protagonist.duel_strikes = 0
                if not hasattr(protagonist, "duel_strike_goal"):
                    protagonist.duel_strike_goal = 24
                emperor = self.chapter25_emperor()
                if emperor is not None and self.finale_phase in ("hero_entry", "duel"):
                    emperor.finale_vulnerable = True
                    emperor.finale_duel_locked = True
            # Keep manual commands disabled after loading an older finale save.
            self.hero_autonomous = True
            self.hero_selected = False
            self.hero_intro_highlight = 0.0
            if (self.finale_phase == "approach" and self.hero is not None and
                    self.hero.alive and self.finale_protagonist is None and
                    not self.boss_story_pending):
                self.finale_phase = "shadow"

        def chapter25_emperor_attacked(self, victims):
            """Two completed strikes against orcs summon the next authored batch."""
            if self.chapter != 25 or self.finale_phase != "orc":
                return
            if not any(isinstance(victim, TDOrcAlly) for victim in victims):
                return
            self.finale_orc_hits += 1
            if self.finale_orc_hits >= 2 and self.finale_orc_wave < 3:
                self.spawn_chapter25_orc_wave()

        def chapter25_emperor(self):
            return next((enemy for enemy in self.enemies
                if enemy.kind == "boss_possessed_emperor"), None)

        def begin_chapter25_protagonist_duel(self, emperor):
            if (self.chapter != 25 or emperor is None or
                    self.finale_phase not in ("approach", "hero_entry")):
                return
            if self.finale_protagonist is None:
                gate_x, gate_y = self.paths[0][-1]
                self.finale_protagonist = TDFinaleProtagonist(self.next_id(), gate_x, gate_y)
                emperor.finale_vulnerable = True
                emperor.finale_duel_locked = True
                self.finale_phase = "hero_entry"
                self.add_effect(gate_x - 20, gate_y - 42, _("臨淵"), "#d9efff", 35,
                    image="td_effect_spawn", life=1.0, zoom=1.15)
                self.message = _("附身先帝逼近城門。九霄臨淵從城內走出，親自接下最後一戰。")
                td_play_sfx("story_reveal", "td_event", cooldown=0.2, volume=0.90)
                td_set_final_duel_music()

        def begin_chapter25_pre_duel_story(self, emperor):
            """Pause at the gate for lines 1-12 before Lin-Yuan appears."""
            if (self.chapter != 25 or emperor is None or self.boss_story_pending or
                    self.finale_phase not in ("approach", "orc", "shadow")):
                return
            emperor.blocker_uid = None
            self.finale_phase = "pre_duel_story"
            self.boss_story_key = "possessed_emperor"
            self.boss_story_index = 0
            self.boss_story_text_revealed = True
            self.boss_story_pending = True
            td_story_apply_cue(self.current_boss_story_line().get("cue"))
            self.message = _("附身先帝逼近城門。先播放父子決戰前 12 句對話，主角尚未登場。")

        def finish_chapter25_duel(self, emperor):
            """Only the visible father-son duel may open the finale dialogue."""
            if self.chapter != 25 or self.boss_story_pending:
                return
            if emperor is not None and emperor in self.enemies:
                self.enemies.remove(emperor)
            self.spawn_queue = []
            self.wave_active = False
            self.finale_phase = "complete"
            self.boss_story_key = "possessed_emperor"
            # Lines 1-12 played before the duel. Resume exactly at line 13.
            self.boss_story_index = 12
            self.boss_story_text_revealed = True
            self.boss_story_pending = True
            td_set_finale_aftermath_music()
            td_play_sfx("story_shatter", "td_story_fx", cooldown=0.2, volume=0.72)
            td_story_apply_cue(self.current_boss_story_line().get("cue"))
            self.message = _("九霄臨淵親手擊敗附身先帝；父親倒下後，從第 13 句繼續最後的對話。")

        def update_chapter25_finale(self, dt):
            if self.chapter != 25 or self.finale_phase in (None, "complete"):
                return
            emperor = self.chapter25_emperor()
            if emperor is None:
                return
            if self.finale_phase == "waiting":
                self.finale_phase = "orc"
                self.spawn_chapter25_orc_wave()
            if (self.finale_phase == "orc" and self.finale_orc_wave >= 3 and
                    not any(ally.hp > 0 for ally in self.orc_allies)):
                self.finale_phase = "shadow"
                emperor.blocker_uid = None
                self.message = _("最後一隊半獸援軍停止回應。魘刃為雪當年一刀之恥，走上第二道防線。")
            if (self.finale_phase == "shadow" and
                    (self.hero is None or not self.hero.alive)):
                self.finale_phase = "approach"
                emperor.blocker_uid = None
                self.message = _("魘刃重傷退下，本關無法再戰。附身先帝繼續向城門逼近。")
            if self.finale_phase == "approach" and emperor.progress() >= 0.82:
                self.begin_chapter25_pre_duel_story(emperor)
            if self.finale_protagonist is not None and self.finale_phase in ("hero_entry", "duel"):
                self.finale_protagonist.update(self, emperor, dt)
                if (self.finale_phase in ("hero_entry", "duel") and
                        emperor.blocker_uid == self.finale_protagonist.uid):
                    self.finale_phase = "duel"
            if self.finale_phase == "father_falling":
                self.finale_finish_timer = max(0.0, self.finale_finish_timer - dt)
                if self.finale_finish_timer <= 0.0:
                    self.finish_chapter25_duel(emperor)

        def hero_magic_levels(self):
            return sum(tower.level for tower in self.built_towers() if tower.kind == "magic")

        def hero_magic_multiplier(self):
            # Magic support now scales linearly: every combined tower level adds
            # exactly +0.1x instead of compounding as 1.1 to a power.
            return 1.0 + self.hero_magic_levels() * 0.1

        def targets_in_range(self, x, y, radius):
            targets = []
            for enemy in self.enemies:
                if enemy.hp > 0.0 and not enemy.reached_gate and td_point_in_radius(x, y, enemy.x, enemy.y, radius):
                    targets.append(enemy)
            targets.sort(key=self.target_progress, reverse=True)
            return targets

        def target_progress(self, enemy):
            if self.level.get("shared_road_entries"):
                # Both entrances use the same gate. Distance left is comparable
                # even if one enemy started halfway down the road.
                return enemy.distance - enemy.total
            crossing = self.level.get("witness_crossing")
            if crossing is None or enemy.kind != "night_seizer":
                return enemy.progress()
            # The marked squad stops on the final eastbound straight before
            # the gate. Its remaining time to the nearer objective matters.
            distance_to_post = enemy.total - (enemy.path[-1][0] - crossing)
            return enemy.distance / distance_to_post

        def nearest_enemy(self, x, y, radius):
            targets = self.targets_in_range(x, y, radius)
            if targets:
                return targets[0]
            return None

        def blockable_enemy_near(self, x, y, radius, soldier_uid, tower_x, tower_y, reach):
            targets = []
            for enemy in self.enemies:
                if not enemy.blockable or enemy.is_flying or enemy.hp <= 0 or enemy.reached_gate:
                    continue
                if enemy.blocker_uid not in (None, soldier_uid):
                    continue
                if not td_point_in_radius(tower_x, tower_y, enemy.x, enemy.y, reach):
                    continue
                separation = td_distance((x, y), (enemy.x, enemy.y))
                if separation <= radius:
                    priority = self.target_progress(enemy) if self.level.get("shared_road_entries") else enemy.progress()
                    targets.append((separation, -priority, enemy))
            if not targets:
                return None
            targets.sort(key=lambda item: (item[0], item[1]))
            return targets[0][2]

        def barracks_guard_point(self, tower, index):
            scale = getattr(tower, "world_scale", 1.0)
            if getattr(tower, "rally_x", None) is not None and getattr(tower, "rally_y", None) is not None:
                formation = [(-42, -18), (-14, 20), (16, -20), (44, 18)]
                ox, oy = formation[index % len(formation)]
                return td_limit_to_radius(tower.x, tower.y,
                    tower.rally_x + ox * scale, tower.rally_y + oy * scale, tower.attack_range())

            closest = None
            selected = None
            for path_index, (path, lengths, total) in enumerate(self.path_data):
                candidate = td_closest_path_distance(path, lengths, tower.x, tower.y)
                if closest is None or candidate[0] < closest[0]:
                    closest = candidate
                    selected = (path_index, path, lengths, total)

            path_index, path, lengths, total = selected
            stagger = [-30, -8, 14, 36][index % 4]
            site_number = int(tower.site_key.split("_")[-1])
            tower_shift = ((site_number % 3) - 1) * 44
            guard_distance = max(70.0, min(total - 90.0, closest[1] + (78.0 + tower_shift + stagger) * scale))
            lane_offset = [-44, -15, 15, 44][index % 4] * scale
            x, y = td_point_on_lane(path, lengths, guard_distance, lane_offset)
            return td_limit_to_radius(tower.x, tower.y, x, y, tower.attack_range())

        def can_release_sluice(self):
            return (getattr(self, "sluice_charges", 0) > 0 and self.sluice_remaining <= 0.0
                and not self.victory and not self.game_over and not self.guide_lines
                and (self.wave_active or bool(self.enemies)))

        def release_sluice(self):
            if self.can_release_sluice():
                self.sluice_charges -= 1
                self.sluice_remaining = self.level["sluice_release"]["duration"]
                td_play_sfx("wave_start", "td_event", cooldown=0.40, volume=0.62)

        def enemy_speed_multiplier(self, enemy):
            if enemy.is_flying:
                return 1.0
            if getattr(self, "sluice_remaining", 0.0) > 0.0:
                sluice = self.level["sluice_release"]
                if enemy.path_index == sluice["route"] and sluice["start_x"] <= enemy.x <= sluice["end_x"]:
                    return sluice["speed"]
            barriers = getattr(self, "freight_barriers", None)
            if barriers is not None and barriers.slows(enemy):
                return 0.30
            for zone in self.tar_zones:
                if td_point_in_radius(zone.x, zone.y, enemy.x, enemy.y, zone.impact_radius):
                    return 0.6
            slow_bridge = self.level.get("slow_bridge")
            if slow_bridge:
                route, start_x, end_x, multiplier = slow_bridge
                if enemy.path_index == route and start_x <= enemy.x <= end_x:
                    return multiplier
            return td_flood_speed_multiplier(self, enemy)

        def add_effect(self, x, y, glyph="*", color="#ffffff", size=36, image=None,
                life=0.45, zoom=1.0, pop_in=True):
            self.effects.append(TDEffect(x, y, glyph, color, size, life, image, zoom, pop_in))

        def inferno_damage(self):
            return 240 + max(0, td_boss_levels.get("desert_princess", 1) - 1) * 28

        def inferno_button_label(self):
            if self.inferno_cooldown > 0.0:
                return _("烈焰 %.1f 秒") % self.inferno_cooldown
            return _("烈焰 可用")

        def select_inferno(self):
            if not td_reward_equipped("inferno"):
                return
            if self.inferno_tutorial_waiting_for_enemy:
                self.message = _("先讓敵人進場。目標出現後，長春真人會暫停戰場教您施放。")
                return
            if self.inferno_targeting:
                self.inferno_targeting = False
                if self.inferno_tutorial_stage == 2:
                    self.inferno_tutorial_stage = 1
                self.message = _("已取消『烈焰』落點選擇。")
                td_play_sfx("ui_back", "td_ui", cooldown=0.08, volume=0.66)
                return
            if self.inferno_cooldown > 0.0:
                td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
                self.message = _("烈焰尚在冷卻，還需 %.1f 秒。") % self.inferno_cooldown
                return
            self.inferno_targeting = True
            self.hero_selected = False
            self.barracks_rally_targeting = False
            self.barracks_rally_site_key = None
            self.selected_site = None
            if self.inferno_tutorial_stage == 1:
                self.inferno_tutorial_stage = 2
            self.message = _("點擊戰場指定『烈焰』落點，再點裝備欄裡的火球可取消。")

        def cast_inferno(self, x, y):
            if not self.inferno_targeting or self.inferno_cooldown > 0.0:
                return
            if self.inferno_tutorial_stage == 2:
                tutorial_target = self.inferno_tutorial_target()
                if tutorial_target is None:
                    self.message = _("教學目標已離場，烈焰教學將在下一名敵人進場時繼續。")
                    self.inferno_targeting = False
                    self.inferno_tutorial_stage = 0
                    self.inferno_tutorial_waiting_for_enemy = True
                    self.game_speed = self.inferno_tutorial_saved_speed
                    return
                if td_distance((float(x), float(y)), (tutorial_target.x, tutorial_target.y)) > 120.0:
                    td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
                    self.message = _("請點擊箭頭所指、正在發光的敵人。")
                    return
                x, y = tutorial_target.x, tutorial_target.y
            target_x = max(70.0, min(1845.0, float(x)))
            target_y = max(115.0, min(1010.0, float(y)))
            self.meteors.append(TDMeteor(target_x, target_y, self.inferno_damage(),
                friendly=True, radius=155, world_scale=self.world_scale))
            self.inferno_targeting = False
            self.inferno_cooldown = 30.0
            if self.inferno_tutorial_stage == 2:
                self.inferno_tutorial_stage = 0
                self.game_speed = self.inferno_tutorial_saved_speed
            self.message = _("皇室秘技『烈焰』發動！隕石即將墜落，技能將於 30 秒後恢復。")
            td_play_sfx("cannon_shot", "td_weapon", cooldown=0.08, volume=0.96)

        def cast_enemy_inferno(self, enemy):
            defenders = self.all_defenders()
            if defenders:
                target = min(defenders, key=lambda actor: td_distance((enemy.x, enemy.y), (actor.x, actor.y)))
                x, y = target.x, target.y
                target_gate = False
            else:
                x, y = self.paths[0][-1]
                target_gate = True
            damage = max(28.0, enemy.damage * 1.25)
            self.meteors.append(TDMeteor(x, y, damage, friendly=False, radius=135,
                target_gate=target_gate, world_scale=self.world_scale))
            enemy.special_cd = 30.0
            self.message = _("赤金郡主施展『烈焰』！隕石正朝我軍防線墜落。")
            td_play_sfx("cannon_shot", "td_weapon", cooldown=0.08, volume=0.96)

        def impact_meteor(self, meteor):
            radius = meteor.impact_radius
            if meteor.friendly:
                for enemy in list(self.enemies):
                    if td_point_in_radius(meteor.target_x, meteor.target_y, enemy.x, enemy.y, radius):
                        enemy.apply_damage(meteor.damage, pierce=True)
                color = "#ffb24a"
                self.message = _("烈焰隕石命中，範圍內敵軍受到 %d 點傷害。") % int(meteor.damage)
            else:
                for soldier in list(self.soldiers):
                    if td_point_in_radius(meteor.target_x, meteor.target_y, soldier.x, soldier.y, radius):
                        soldier.apply_damage(meteor.damage)
                for hero in list(self.garrison_heroes) + ([self.hero] if self.hero is not None else []):
                    if (hero.alive and
                            td_point_in_radius(meteor.target_x, meteor.target_y, hero.x, hero.y, radius)):
                        hero.apply_damage(meteor.damage)
                for ally in self.orc_allies:
                    if (ally.hp > 0 and
                            td_point_in_radius(meteor.target_x, meteor.target_y, ally.x, ally.y, radius)):
                        ally.apply_damage(meteor.damage)
                if meteor.target_gate:
                    self.gate_hp = max(0, self.gate_hp - 1)
                    self.gate_was_hit = True
                color = "#ff6752"
                self.message = _("敵方烈焰隕石砸入防線，我軍受到範圍傷害！")
            self.add_effect(meteor.target_x, meteor.target_y, "O", color, 82,
                image="td_effect_cannon", life=1.10, zoom=2.30 * meteor.world_scale)
            self.add_effect(meteor.target_x, meteor.target_y - 92, _("烈焰"), color, 34, life=1.05)
            td_play_sfx("cannon_explosion", "td_impact", cooldown=0.08, volume=1.0)

        def queue_soldier_respawn(self, soldier):
            """Barracks refill one fallen slot at a time, never the whole squad together."""
            tower_key = soldier.tower.site_key
            queued_waits = [remaining for (site_key, index), remaining in self.soldier_respawns.items()
                if site_key == tower_key]
            next_wait = max(queued_waits + [0.0]) + soldier.tower.respawn_time()
            self.soldier_respawns[(tower_key, soldier.index)] = next_wait
            return next_wait

        def refresh_barracks_after_upgrade(self, tower):
            if tower.kind != "barracks":
                return
            tower_key = tower.site_key
            queued = sorted(
                [key for key in self.soldier_respawns if key[0] == tower_key],
                key=lambda key: self.soldier_respawns[key])
            for order, key in enumerate(queued, 1):
                self.soldier_respawns[key] = order * tower.respawn_time()
            for soldier in self.soldiers:
                if soldier.tower.site_key == tower_key:
                    soldier.refresh_stats()
                    soldier.hp = soldier.max_hp

        def sync_soldiers(self, dt=0.0):
            desired = []
            for tower in self.built_towers():
                if tower.kind != "barracks":
                    continue
                for index in range(tower.soldier_count()):
                    if index == 3 and self.barracks_commander_key(tower) is not None:
                        continue
                    desired.append((tower, index))

            current = {(s.tower.site_key, s.index): s for s in self.soldiers}
            desired_keys = set((tower.site_key, index) for tower, index in desired)

            for soldier in list(self.soldiers):
                key = (soldier.tower.site_key, soldier.index)
                if key not in desired_keys:
                    soldier.release_target(self)

            new_soldiers = []
            for tower, index in desired:
                key = (tower.site_key, index)
                soldier = current.get(key)
                if soldier is None:
                    remaining = self.soldier_respawns.get(key, 0.0)
                    if remaining > 0:
                        self.soldier_respawns[key] = max(0.0, remaining - dt)
                        continue
                    soldier = TDSoldier(self.next_id(), tower, index)
                    gx, gy = self.barracks_guard_point(tower, index)
                    self.add_effect(gx, gy, "o", "#9eefff", 34, image="td_effect_spawn", life=0.85, zoom=0.90)
                    td_play_sfx("soldier_spawn", "td_event", cooldown=0.10, volume=0.58)
                    self.soldier_respawns.pop(key, None)
                soldier.tower = tower
                soldier.refresh_stats()
                new_soldiers.append(soldier)
            self.soldiers = new_soldiers

            for key in list(self.soldier_respawns.keys()):
                if key not in desired_keys:
                    del self.soldier_respawns[key]

        def barracks_commander_key(self, tower):
            key = getattr(tower, "garrison_key", None)
            field_key = self.hero.boss_key if self.hero is not None else None
            if (tower.kind == "barracks" and tower.level >= 4 and td_engineering_ready()
                    and td_level4_tower_unlocked("barracks") and self.chapter != 25
                    and key and key != field_key and td_recruited_bosses.get(key, False)
                    and (self.endless_mode or td_boss_allowed_in_chapter(key, self.chapter))):
                return key
            return None

        def sync_garrison_heroes(self):
            desired = []
            if self.chapter == 25:
                # Yanren's demanded rematch is exclusive. Barracks still refill
                # ordinary guards normally, but cannot deploy another named general.
                for hero in self.garrison_heroes:
                    hero.release_target(self)
                self.garrison_heroes = []
                return
            field_key = self.hero.boss_key if self.hero is not None else None
            for tower in self.built_towers():
                if tower.kind != "barracks":
                    continue
                boss_key = self.barracks_commander_key(tower)
                if boss_key and boss_key not in [key for existing_tower, key in desired]:
                    desired.append((tower, boss_key))

            current = {
                getattr(hero, "garrison_site_key", None): hero
                for hero in self.garrison_heroes
            }
            desired_sites = set(tower.site_key for tower, boss_key in desired)
            for hero in list(self.garrison_heroes):
                if getattr(hero, "garrison_site_key", None) not in desired_sites:
                    hero.release_target(self)

            new_heroes = []
            for tower, boss_key in desired:
                hero = current.get(tower.site_key)
                guard_post = self.barracks_guard_point(tower, 3)
                if hero is None or hero.boss_key != boss_key:
                    if hero is not None:
                        hero.release_target(self)
                    hero = TDHero(self.next_id(), boss_key, tower.x, tower.y, self.world_scale)
                    hero.garrison_site_key = tower.site_key
                    hero.garrison_slot = getattr(tower, "garrison_slot", None)
                    self.add_effect(guard_post[0], guard_post[1], _("將"), "#ffe7a3", 40,
                        image="td_effect_spawn", life=0.90, zoom=0.92)
                if (hero.dest_x, hero.dest_y) != guard_post:
                    hero.release_target(self)
                    hero.dest_x, hero.dest_y = guard_post
                new_heroes.append(hero)
            self.garrison_heroes = new_heroes

        def collect_loot(self, uid):
            global td_blueprint_magic, td_blueprint_cannon
            for loot in list(self.loots):
                if loot.uid == uid:
                    self.loots.remove(loot)
                    self.thief_loot_collected = True
                    if loot.blueprint == "magic":
                        td_blueprint_magic = True
                        td_announce_item_acquired("magic_blueprint")
                        self.message = _("已拾取第一章第 3 關圖紙竊賊的掉落物：魔法台製作圖紙。第 4 關起可建造魔法台。")
                        self.open_guide("magic_unlock")
                    elif loot.blueprint == "cannon":
                        td_blueprint_cannon = True
                        td_announce_item_acquired("cannon_blueprint")
                        self.message = _("已拾取第一章第 4 關圖紙竊賊的掉落物：大砲塔製作圖紙。第 5 關起可建造大砲塔。")
                        self.open_guide("cannon_unlock")
                    elif td_level4_blueprint_chapter(loot.blueprint) is not None:
                        chapter = td_level4_blueprint_chapter(loot.blueprint)
                        if not td_level4_blueprints_claimed.get(chapter, False):
                            td_level4_blueprints_claimed[chapter] = True
                            td_level4_blueprint_inventory[chapter] = True
                            td_announce_item_acquired(td_level4_blueprint_item_key(chapter))
                            self.message = td_ui("已取得%s。用途固定；通關第25關且對應工坊達八級後，可到道具箱研發。", "Obtained %s. Its role is fixed; research it in Items after Stage 25 and Workshop Lv.8.") % loot.blueprint_name
                            self.open_guide("level4_blueprint_unlock_%d" % chapter)
                        else:
                            self.message = _("這張圖紙已經登記過，無法重複取得。")
                    else:
                        self.message = _("這件掉落物沒有可辨識的圖紙。")
                    return

        def accept_boss_story(self):
            global td_selected_boss, td_boss_barracks_unlocked
            global td_hero_menu_tutorial_stage
            if not self.boss_story_pending or self.boss_story_key is None:
                return
            key = self.boss_story_key
            if key == "possessed_emperor":
                first_recruit = not td_recruited_bosses.get("crown_prince", False)
                td_recruited_bosses["crown_prince"] = True
                td_boss_levels.setdefault("crown_prince", 1)
                td_selected_boss = "crown_prince"
                td_boss_barracks_unlocked = True
                if first_recruit and not td_hero_menu_tutorial_seen:
                    td_hero_menu_tutorial_stage = 1
                self.boss_story_pending = False
                self.message = _("九霄臨淵已解鎖為可出戰武將；武將駐兵營功能已開放。")
                td_play_sfx("specialize", "td_event", cooldown=0.08, volume=0.95)
                return
            if key in ("lilith", "carmilla"):
                self.boss_story_pending = False
                self.message = _("%s已停止迎戰；卡菲莊園更深處的道路已經開啟。") % TD_BOSS_ROSTER[key]["name"]
                td_play_sfx("specialize", "td_event", cooldown=0.08, volume=0.85)
                return
            td_recruited_bosses[key] = True
            if not td_recruited_bosses.get(td_selected_boss, False):
                td_selected_boss = key
            self.boss_story_pending = False
            if key == "desert_princess":
                self.message = _("赤金郡主加入軍隊。若戰前判斷正確並守住本關，她會傳授皇室秘技『烈焰』。")
            else:
                self.message = _("已招募%s！從下一場戰鬥起可在 Boss 選單選用。") % TD_BOSS_ROSTER[key]["name"]
            td_play_sfx("specialize", "td_event", cooldown=0.08, volume=0.95)

        def boss_story_lines(self):
            return TD_BOSS_STORIES.get(self.boss_story_key, [])

        def current_boss_story_line(self):
            lines = self.boss_story_lines()
            if not lines:
                return dict(speaker="？？？", image="td_story_enemy_calm", text="……")
            index = max(0, min(self.boss_story_index, len(lines) - 1))
            return td_resolve_story_line(lines[index])

        def advance_boss_story(self):
            lines = self.boss_story_lines()
            if not self.boss_story_pending or not lines:
                return
            if (self.boss_story_key == "possessed_emperor" and
                    self.finale_phase == "pre_duel_story" and
                    self.boss_story_index >= 11):
                # The twelfth line has finished. Close the dialogue, bring
                # Lin-Yuan out through the gate, and let the duel play visibly.
                self.boss_story_pending = False
                self.boss_story_index = 12
                self.finale_phase = "approach"
                self.begin_chapter25_protagonist_duel(self.chapter25_emperor())
                return
            if self.boss_story_index < len(lines) - 1:
                self.boss_story_index += 1
                self.boss_story_text_revealed = True
                td_story_apply_cue(self.current_boss_story_line().get("cue"))
            else:
                self.accept_boss_story()

        def dual_gate_name(self, route):
            names = self.level.get("gate_names", (("北門", "North Gate"), ("南院", "South Yard")))
            return td_ui(*names[route])

        def defense_states(self):
            states = [(self.gate_hp, self.max_gate_hp)]
            if hasattr(self, "south_gate_hp"):
                states.append((self.south_gate_hp, self.max_south_gate_hp))
            if hasattr(self, "east_gate_hp"):
                states.append((self.east_gate_hp, self.max_east_gate_hp))
            return states

        def breached_gate_route(self):
            if getattr(self, "east_gate_hp", 1) <= 0:
                return 2
            if getattr(self, "south_gate_hp", 1) <= 0:
                return 1
            if self.gate_hp <= 0:
                return 0
            return None

        def can_request_river_supplies(self):
            return (not self.endless_mode and self.chapter > 50 and td_item_owned("outer_river_contract")
                and self.wave >= 5 and not getattr(self, "river_supplies_received", False)
                and not self.victory and not self.game_over and not self.guide_lines)

        def request_river_supplies(self):
            if self.can_request_river_supplies():
                self.river_supplies_received = True
                # The cargo is spent locally. It does not become post-battle income.
                self.gold += TD_RIVER_SUPPLY_AMOUNT
                self.message = td_ui("外河補給送達，獲得 %d 戰鬥金錢。", "River supplies arrived. Received %d battle gold.") % TD_RIVER_SUPPLY_AMOUNT
                td_play_sfx("loot_drop", "td_event", cooldown=0.12, volume=0.75)

        def calculate_stars(self):
            stars = 1
            if all(hp == maximum for hp, maximum in self.defense_states()):
                stars += 1
            if self.gold >= self.level["star_gold"]:
                stars += 1
            return stars

        def begin_next_wave_countdown_if_deployed(self):
            if (self.tutorial_mode or not self.wave_active or self.spawn_queue or
                    self.wave >= self.max_waves or self.victory or self.game_over):
                return
            self.wave_active = False
            self.wave_countdown = self.intermission_duration
            td_play_sfx("batch_warning", "td_event", cooldown=0.30, volume=0.64)
            self.message = _("第 %d/%d 波已全數進場；敵人不必全部倒下，下一波仍會在 20 秒後自動來襲。倒數剩 10 秒時可手動提前並獲得額外金錢。") % (self.wave, self.max_waves)

        def trigger_final_duel(self, emperor):
            """Compatibility entry point that preserves the pre-duel dialogue."""
            if self.chapter != 25 or self.boss_story_pending:
                return
            self.finale_phase = "approach"
            self.begin_chapter25_pre_duel_story(emperor)

        def trigger_chapter25_duel(self, emperor):
            """Compatibility alias for older saves and tests made before the finale moved."""
            self.trigger_final_duel(emperor)

        def finish_wave_if_clear(self):
            global td_meta_gold, td_unlocked_chapter, td_blacksmith_hearts
            if (self.tutorial_mode and self.wave_active and not self.spawn_queue and not self.enemies and
                    not self.loots and not self.meteors and self.gate_hp > 0):
                self.wave_active = False
                if self.tutorial_step == 3:
                    self.earn_gold(55)
                    self.tutorial_step = 4
                    self.selected_site = self.sites[1].key
                    self.set_tutorial_dialogue(
                        _("末將武峰。請在弩陣正下方蓋『士兵營』。我們會把人擋在路上，讓上面的弩手多射幾箭。"),
                        speaker=_("禁軍教頭・武峰"), image="td_story_instructor_warrior", reaction="rage")
                    self.message = _("教學 4/6：獲得 55 金錢補給；在弓箭塔正下方建造士兵營。")
                    td_play_sfx("upgrade", "td_event", cooldown=0.35, volume=0.72)
                    return
            if (not self.tutorial_mode and not self.game_over and
                    self.wave >= self.max_waves and not self.spawn_queue and
                    not self.enemies and not self.loots and not self.meteors and
                    not self.boss_story_pending and self.breached_gate_route() is None and not self.victory):
                escort = getattr(self, "relief_escort", None)
                if escort is not None and not escort.ready_to_finish(self):
                    return
                council = getattr(self, "council_escort", None)
                if council is not None and not council.ready_to_finish(self):
                    return
                skiff = getattr(self, "rescue_skiff", None)
                if skiff is not None and not skiff.ready_to_finish(self):
                    return
                inspection = getattr(self, "harbor_inspection", None)
                if inspection is not None and not inspection.ready_to_finish(self):
                    return
                if getattr(self, "boat_plates_recovered", 0) < self.level.get("boat_plates_required", 0):
                    self.wave_active = False
                    self.game_over = True
                    self.boat_plate_objective_failed = True
                    td_play_sfx("defeat", "td_event", cooldown=1.0, volume=0.96)
                    return
                self.wave_active = False
                self.victory = True
                self.earned_stars = self.calculate_stars()
                previous = td_chapter_stars.get(self.chapter, 0)
                td_chapter_stars[self.chapter] = max(previous, self.earned_stars)
                if not hasattr(self, "carry_divisor"):
                    self.carry_divisor = self.level.get("carry_divisor", 5 if self.chapter >= 30 else 100)
                self.carry_gold = self.gold_earned // self.carry_divisor
                self.training_reward = self.carry_gold
                td_meta_gold += self.carry_gold
                if self.earned_stars == 3 and not td_heart_claimed.get(self.chapter, False):
                    td_heart_claimed[self.chapter] = True
                    td_blacksmith_hearts += 1
                    self.new_heart = True
                    td_announce_item_acquired("blacksmith_heart")
                next_chapter = min(TD_LAST_CHAPTER, self.chapter + 1)
                if td_unlocked_chapter < next_chapter:
                    td_unlocked_chapter = next_chapter
                self.new_special_reward = td_grant_special_reward(self.chapter)
                if self.chapter == 50 and not previous:
                    td_announce_item_acquired("outer_river_contract")
                self.special_reward_missed = (
                    self.chapter in TD_SPECIAL_REWARDS and
                    not td_special_reward_unlocked(self.chapter))
                if self.chapter in (5, 10, 15, 20, 25, 30) or self.chapter % 10 == 0:
                    # Chapter 25 already played its flourish on the final blow.
                    td_set_victory_music(fanfare=self.chapter != 25)
                else:
                    td_play_sfx("victory", "td_event", cooldown=1.0, volume=0.96)
                self.message = _("%s 完成：累計賺取 %d，帶回 %d 王城金幣。") % (self.name, self.gold_earned, self.carry_gold)

        def update(self, dt):
            self.ensure_chapter25_finale_state()
            if (self.game_over or self.guide_lines or
                    (self is td_game and td_item_acquired_queue)):
                return

            self.inferno_cooldown = max(0.0, self.inferno_cooldown - dt)
            lights = getattr(self, "market_lights", None)
            if lights is not None and not self.victory:
                lights.update(dt)
            barriers = getattr(self, "freight_barriers", None)
            if barriers is not None and not self.victory:
                barriers.update(dt)
            if getattr(self, "sluice_remaining", 0.0) > 0.0 and not self.victory:
                self.sluice_remaining = max(0.0, self.sluice_remaining - dt)
            self.hero_intro_highlight = max(0.0, getattr(self, "hero_intro_highlight", 0.0) - dt)

            if (not self.wave_active and self.wave_countdown is not None and
                    not self.victory and not self.tutorial_mode):
                if getattr(self, "early_wave_practice_required", False):
                    self.message = _("教學：請按右上角『下一波』，領取提前迎擊的額外金錢。")
                    return
                previous_countdown = self.wave_countdown
                self.wave_countdown = max(0.0, self.wave_countdown - dt)
                if (self.chapter == 1 and previous_countdown > 10.0 and
                        self.wave_countdown <= 10.0 and self.open_guide("early_wave")):
                    self.early_wave_practice_required = True
                    self.message = _("教學：右上角『下一波』已亮起；提早按下可獲得額外金錢。")
                    return
                if self.wave_countdown <= 0.0:
                    self.start_wave(automatic=True)
                    if self.guide_lines:
                        return

            if self.wave_active and self.spawn_queue:
                self.spawn_timer -= dt
                route_wait = 0.0
                if self.level.get("route_arrivals"):
                    self.route_wave_age = getattr(self, "route_wave_age", 0.0) + dt
                    next_entry = self.spawn_queue[0]
                    if isinstance(next_entry, tuple):
                        route_wait = self.route_arrival_remaining(next_entry[1])
                if self.spawn_timer <= 0 and route_wait <= 0:
                    entry = self.spawn_queue.pop(0)
                    if entry is None:
                        self.spawn_timer = 2.25
                        self.next_batch_route()
                        td_play_sfx("batch_warning", "td_event", cooldown=0.30, volume=0.70)
                        if len(self.path_data) == 3:
                            route_label = [_("上路"), _("中路"), _("下路")][self.current_batch_route]
                        elif len(self.path_data) == 2:
                            route_label = [_("上路"), _("下路")][self.current_batch_route]
                        else:
                            route_label = _("主路")
                        self.message = _("下一批正在集結，這次會改從%s進軍。") % route_label
                    else:
                        if isinstance(entry, tuple):
                            kind, path_index, lane = entry
                        else:
                            kind = entry
                            path_index = self.current_batch_route
                            lane = -1 if self.spawn_index % 2 == 0 else 1
                        warning_key = {
                            "thief": "thief_warning_%d" % self.chapter,
                            "boss_warlord": "boss_warning_warlord",
                            "boss_princess": "boss_warning_princess",
                            "boss_shadow": "boss_warning_shadow",
                            "boss_lilith": "boss_warning_lilith",
                            "boss_carmilla": "boss_warning_carmilla",
                            "boss_elizabeth": "boss_warning_elizabeth",
                            "elf_sword_captain": "elf_sword_warning",
                            "elf_spear_captain": "elf_spear_warning",
                        }.get(kind)
                        if warning_key is not None and kind not in self.encounter_warned:
                            # Put the unit back. Combat remains frozen while the warning is read;
                            # the same unit enters immediately after the dialogue closes.
                            self.encounter_warned.add(kind)
                            self.spawn_queue.insert(0, entry)
                            self.spawn_timer = 0.10
                            if self.open_guide(warning_key, force=True):
                                return
                        if kind.startswith("boss_"):
                            lane = 0
                            td_set_boss_music()
                            self.message = _("%s登場！移動緩慢，但生命與攻擊力極高。") % TDEnemy.DATA[kind]["name"]
                        path, lengths, total = self.path_data[path_index]
                        spawned_enemy = TDEnemy(
                            self.next_id(), kind, self.wave, self.chapter,
                            path_index, path, lengths, total, lane, endless=self.endless_mode,
                            battle_level=self.level)
                        if self.endless_mode:
                            # Both survivability and lethality grow exponentially.
                            # Speed rises gently and is capped so every wave remains readable.
                            hp_factor = 1.12 ** max(0, self.wave - 1)
                            damage_factor = 1.09 ** max(0, self.wave - 1)
                            speed_factor = min(1.45, 1.012 ** max(0, self.wave - 1))
                            spawned_enemy.max_hp *= hp_factor
                            spawned_enemy.hp = float(spawned_enemy.max_hp)
                            spawned_enemy.damage *= damage_factor
                            spawned_enemy.speed *= speed_factor
                            spawned_enemy.reward = int(round(spawned_enemy.reward * (1.04 ** max(0, self.wave - 1))))
                        self.enemies.append(spawned_enemy)
                        self.spawn_index += 1
                        self.spawn_timer = self.level["spawn_interval"]

            if self.inferno_tutorial_waiting_for_enemy and self.enemies:
                self.inferno_tutorial_waiting_for_enemy = False
                self.inferno_tutorial_stage = 1
                self.inferno_tutorial_saved_speed = self.game_speed if self.game_speed > 0.0 else 1.0
                self.game_speed = 0.0
                self.message = _("教學：戰場已暫停。先點右側裝備欄裡的『烈焰』，再點發光的敵人。")
                td_play_sfx("story_reveal", "td_event", cooldown=0.2, volume=0.80)
                return

            self.begin_next_wave_countdown_if_deployed()

            for enemy in list(self.enemies):
                enemy.update(self, dt)
                if td_north_post_crossing(self, enemy):
                    self.enemies.remove(enemy)
                    self.witness_hp = max(0, self.witness_hp - 1)
                    self.message = td_ui("截押隊越過橋頭，證人站失去 1 點耐久。", "A seizer crossed the bridge. Witness post integrity -1.")
                    td_play_sfx("gate_hit", "td_event", cooldown=0.12, volume=0.90)
                    if self.witness_hp == 0:
                        self.game_over = True
                        td_play_sfx("defeat", "td_event", cooldown=1.0, volume=0.96)
                        return
                    continue
                if enemy.kind == "boss_princess" and enemy.hp > 0:
                    enemy.special_cd = max(0.0, enemy.special_cd - dt)
                    if enemy.special_cd <= 0.0:
                        self.cast_enemy_inferno(enemy)
                if enemy.reached_gate:
                    self.enemies.remove(enemy)
                    boss_reached = enemy.kind.startswith("boss_")
                    route_gates = self.level.get("route_gate_indices")
                    defense = route_gates[enemy.path_index] if route_gates else enemy.path_index
                    gate_field = "gate_hp"
                    if defense == 1 and hasattr(self, "south_gate_hp"):
                        gate_field = "south_gate_hp"
                    elif defense == 2 and hasattr(self, "east_gate_hp"):
                        gate_field = "east_gate_hp"
                    if enemy.kind == "thief":
                        self.thief_escaped = True
                    if boss_reached:
                        self.boss_breached_gate = True
                    setattr(self, gate_field, 0 if boss_reached else max(0, getattr(self, gate_field) - 1))
                    self.gate_was_hit = True
                    td_play_sfx("gate_hit", "td_impact", cooldown=0.12, volume=0.90)
                    if boss_reached:
                        self.message = _("%s突破城門，防線立即潰敗！") % enemy.name
                    elif hasattr(self, "south_gate_hp") or self.level.get("gate_names"):
                        target_name = self.dual_gate_name(defense if hasattr(self, "south_gate_hp") else 0)
                        self.message = td_ui("敵軍抵達%s，耐久 -1。", "Enemies reached %s. Integrity -1.") % target_name
                    else:
                        self.message = _("%s 進入城門，城門 -1。") % enemy.name

            rail = getattr(self, "storehouse_rail", None)
            if rail is not None and not self.victory:
                rail.advance_timer(dt)
            captain = getattr(self, "warehouse_captain", None)
            if captain is not None and not self.victory and self.breached_gate_route() is None:
                captain.update(self, dt)

            for tower in self.built_towers():
                tower.update(self, dt)

            self.sync_soldiers(dt)
            for soldier in list(self.soldiers):
                soldier.update(self, dt)

            self.sync_garrison_heroes()
            for garrison_hero in self.garrison_heroes:
                garrison_hero.update(self, dt)

            if self.hero is not None:
                self.hero.update(self, dt)

            for ally in self.orc_allies:
                ally.update(self, dt)

            self.update_chapter25_finale(dt)

            support = getattr(self, "support", None)
            if support is not None:
                support.update(self, dt)

            for projectile in list(self.projectiles):
                projectile.update(self, dt)
                if projectile.done:
                    self.projectiles.remove(projectile)

            for meteor in list(self.meteors):
                if meteor.update(dt):
                    self.meteors.remove(meteor)
                    self.impact_meteor(meteor)

            for enemy in list(self.enemies):
                if enemy.hp <= 0:
                    if self.chapter == 25 and enemy.kind == "boss_possessed_emperor":
                        # Keep the fading body on the road until the authored death
                        # pause finishes; update_chapter25_finale removes it afterward.
                        continue
                    td_play_sfx("enemy_die", "td_impact", cooldown=0.08, volume=0.64)
                    self.add_effect(enemy.x, enemy.y - 18, "X", "#ffd56a", 48, image="td_effect_hit", life=0.72, zoom=0.82)
                    self.add_effect(enemy.x, enemy.y - 70, "+%d" % enemy.reward, "#ffe680", 27, life=0.84)
                    self.enemies.remove(enemy)
                    self.kills += 1
                    self.earn_gold(enemy.reward)
                    if enemy.kind == "boat_plate_runner":
                        self.boat_plates_recovered += 1
                        td_play_sfx("loot_drop", "td_event", cooldown=0.12, volume=0.86)
                        self.message = td_ui("已截獲船牌。繼續守住卸貨棚。", "Boat plate recovered. Keep holding the cargo shed.")
                    elif enemy.kind == "thief":
                        self.thief_killed = True
                        loot = TDLoot(self.next_id(), enemy.x, enemy.y, self.chapter, enemy.name)
                        self.loots.append(loot)
                        td_play_sfx("loot_drop", "td_event", cooldown=0.12, volume=0.86)
                        self.message = _("%s被擊倒，掉落「%s」；請點擊拾取。") % (enemy.name, loot.blueprint_name)
                    elif enemy.kind.startswith("boss_"):
                        self.boss_story_key = {
                            "boss_warlord": "warlord", "boss_princess": "desert_princess",
                            "boss_shadow": "shadow_general",
                            "boss_lilith": "lilith", "boss_carmilla": "carmilla",
                            "boss_elizabeth": "elizabeth",
                            "boss_possessed_emperor": "possessed_emperor",
                        }[enemy.kind]
                        self.boss_story_index = 0
                        self.boss_story_text_revealed = True
                        self.boss_story_pending = True
                        td_story_apply_cue(self.current_boss_story_line().get("cue"))
                        self.message = _("%s已被擊敗，一段新的故事即將開始。") % enemy.name
                    else:
                        self.message = _("擊倒%s：+%d 金錢。") % (enemy.name, enemy.reward)

            for soldier in list(self.soldiers):
                if soldier.hp <= 0:
                    td_play_sfx("soldier_die", "td_impact", cooldown=0.10, volume=0.72)
                    soldier.release_target(self)
                    self.add_effect(soldier.x, soldier.y - 12, "X", "#9ecfff", 46, image="td_effect_hit", life=0.68, zoom=0.76)
                    self.add_effect(soldier.x, soldier.y - 62, _("倒下"), "#cde8ff", 25, life=0.80)
                    self.soldiers.remove(soldier)
                    wait = self.queue_soldier_respawn(soldier)
                    self.message = _("%s的一名守軍倒下；兵營將逐隻補充，下一個空位 %.1f 秒後完成。") % (soldier.tower.name, wait)

            for effect in list(self.effects):
                effect.life -= dt
                if effect.life <= 0:
                    self.effects.remove(effect)

            for loot in list(self.loots):
                loot.age += dt

            for zone in list(self.tar_zones):
                zone.life -= dt
                if zone.burn_dps > 0.0:
                    for enemy in self.enemies:
                        if (not enemy.is_flying and enemy.hp > 0.0 and
                                td_point_in_radius(zone.x, zone.y, enemy.x, enemy.y, zone.impact_radius)):
                            # Refresh only a short burn while the enemy remains in burning tar.
                            enemy.apply_burn(zone.burn_dps, max(0.30, zone.burn_duration))
                if zone.life <= 0:
                    self.tar_zones.remove(zone)

            escort = getattr(self, "relief_escort", None)
            if escort is not None and self.gate_hp > 0:
                escort.update(self, dt)
            council = getattr(self, "council_escort", None)
            if council is not None and self.gate_hp > 0:
                council.update(self, dt)
            skiff = getattr(self, "rescue_skiff", None)
            if skiff is not None and self.gate_hp > 0:
                skiff.update(self, dt)
            lost_gate = self.breached_gate_route()
            inspection = getattr(self, "harbor_inspection", None)
            if inspection is not None and lost_gate is None:
                inspection.update(self, dt)
            self.finish_wave_if_clear()

            if lost_gate is not None and not self.victory:
                self.game_over = True
                td_play_sfx("defeat", "td_event", cooldown=1.0, volume=0.96)
                if self.boss_breached_gate:
                    self.message = _("Boss 已闖入王城，戰役立即失敗。")
                elif hasattr(self, "south_gate_hp"):
                    target_name = self.dual_gate_name(lost_gate)
                    self.message = td_ui("%s被攻破了。", "%s was breached.") % target_name
                else:
                    self.message = _("城門被攻破了。")


