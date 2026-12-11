# Effects, projectiles, enemies, towers, soldiers, and hero entities.

init python:
    class TDEffect(object):
        def __init__(self, x, y, glyph="*", color="#ffffff", size=36, life=0.45,
                image=None, zoom=1.0, pop_in=True):
            self.x = x
            self.y = y
            self.glyph = glyph
            self.color = color
            self.size = size
            self.life = life
            self.max_life = life
            self.image = image
            self.zoom = zoom
            self.pop_in = pop_in

        @property
        def alpha(self):
            if self.max_life <= 0:
                return 0.0
            fade_time = self.max_life * 0.35
            return max(0.0, min(1.0, self.life / fade_time))

        @property
        def progress(self):
            if self.max_life <= 0:
                return 1.0
            return max(0.0, min(1.0, 1.0 - self.life / self.max_life))

        @property
        def render_zoom(self):
            if not getattr(self, "pop_in", True):
                return self.zoom
            burst = min(1.0, self.progress * 5.0)
            return self.zoom * (0.55 + burst * 0.65)

        @property
        def render_y(self):
            if self.image is not None:
                return self.y
            return self.y - self.progress * 54.0

    class TDProjectile(object):
        world_scale = 1.0

        def __init__(self, x, y, target_uid, image, damage, speed=520, pierce=False,
                color="#ffffff", splash=0, effect_image="td_effect_hit",
                ground_only=False, stun=0.0, create_tar=False, hit_sound="arrow_hit",
                crit_chance=0.0, crit_multiplier=2.0,
                freeze_chance=0.0, freeze_duration=0.75,
                tar_burn_dps=0.0, tar_burn_duration=0.0, world_scale=1.0):
            self.x = x
            self.y = y
            self.target_uid = target_uid
            self.image = image
            self.damage = damage
            self.speed = speed
            self.pierce = pierce
            self.color = color
            self.splash = splash
            self.effect_image = effect_image
            self.ground_only = ground_only
            self.stun = stun
            self.create_tar = create_tar
            self.hit_sound = hit_sound
            self.crit_chance = float(crit_chance)
            self.crit_multiplier = float(crit_multiplier)
            self.freeze_chance = float(freeze_chance)
            self.freeze_duration = float(freeze_duration)
            self.tar_burn_dps = float(tar_burn_dps)
            self.tar_burn_duration = float(tar_burn_duration)
            self.done = False
            self.angle = 0.0
            self.world_scale = world_scale

        @property
        def render_angle(self):
            return self.angle if self.image == "td_projectile_arrow_real" else 0.0

        @property
        def render_zoom(self):
            return (0.042 if self.image == "td_projectile_arrow_real" else 0.56) * self.world_scale

        def update(self, game, dt):
            target = game.enemy_by_uid(self.target_uid)
            if target is None or target.hp <= 0.0 or target.reached_gate:
                self.done = True
                return
            dx = target.x - self.x
            dy = target.y - self.y
            dist = math.hypot(dx, dy)
            if dist > 0.001:
                # The generated arrow sprite points right at 0 degrees.
                # Screen-space Y grows downward, matching Ren'Py's clockwise rotation.
                self.angle = math.degrees(math.atan2(dy, dx))
            step = self.speed * dt * self.world_scale
            if dist <= max(28 * self.world_scale, step):
                self.x = target.x
                self.y = target.y
                impact_damage = self.damage
                critical = self.crit_chance > 0.0 and renpy.random.random() < self.crit_chance
                if critical:
                    impact_damage *= self.crit_multiplier
                if self.splash > 0:
                    for enemy in list(game.enemies):
                        if self.ground_only and enemy.is_flying:
                            continue
                        if td_point_in_radius(target.x, target.y, enemy.x, enemy.y, self.splash * self.world_scale):
                            enemy.apply_damage(impact_damage, self.pierce)
                    game.add_effect(target.x, target.y, "O", self.color, 50, image="td_effect_cannon", life=0.72, zoom=0.74)
                    game.add_effect(target.x, target.y - 64, "-%d" % int(impact_damage), self.color, 27, life=0.72)
                else:
                    target.apply_damage(impact_damage, self.pierce)
                    if self.stun > 0:
                        target.apply_stun(self.stun)
                    if self.freeze_chance > 0.0 and renpy.random.random() < self.freeze_chance:
                        target.apply_stun(self.freeze_duration)
                        game.add_effect(target.x, target.y - 30, "❄", "#bff5ff", 42,
                            life=0.78)
                    game.add_effect(target.x, target.y - 12, "*", self.color, 40, image=self.effect_image, life=0.60, zoom=0.68)
                    game.add_effect(target.x, target.y - 64, "-%d" % int(impact_damage), self.color, 27, life=0.72)
                if critical:
                    game.add_effect(target.x, target.y - 94, td_l10n("爆擊！"), "#fff27a", 30, life=0.82)
                if self.create_tar:
                    game.tar_zones.append(TDTarZone(
                        target.x, target.y,
                        burn_dps=self.tar_burn_dps,
                        burn_duration=self.tar_burn_duration,
                        world_scale=self.world_scale))
                    game.add_effect(target.x, target.y, "O", "#5b321e", 46, image="td_effect_cannon", life=0.62, zoom=0.64)
                td_play_sfx(self.hit_sound, "td_impact", cooldown=0.045, volume=0.82)
                self.done = True
                return
            self.x += dx / dist * step
            self.y += dy / dist * step

    class TDLoot(object):
        def __init__(self, uid, x, y, chapter, source_name=_("小偷")):
            self.uid = uid
            self.x = x
            self.y = y
            self.age = 0.0
            self.chapter = chapter
            self.source_name = source_name
            if chapter == 3:
                self.blueprint = "magic"
            elif chapter == 4:
                self.blueprint = "cannon"
            elif chapter in TD_LEVEL4_BLUEPRINTS:
                self.blueprint = td_level4_blueprint_item_key(chapter)
            else:
                self.blueprint = None
            self.value = 0

        @property
        def blueprint_name(self):
            chapter = td_level4_blueprint_chapter(self.blueprint)
            if chapter is not None:
                return TD_LEVEL4_BLUEPRINTS[chapter]["name"]
            return {"magic": _("魔法台製作圖紙"), "cannon": _("大砲塔製作圖紙")}.get(self.blueprint, _("未知圖紙"))

        @property
        def bob_y(self):
            return self.y + math.sin(self.age * 5.0) * 7

    class TDTarZone(object):
        world_scale = 1.0

        def __init__(self, x, y, radius=108, life=6.0, burn_dps=0.0, burn_duration=0.0, world_scale=1.0):
            self.x = x
            self.y = y
            self.radius = radius
            self.life = life
            self.max_life = life
            self.burn_dps = float(burn_dps)
            self.burn_duration = float(burn_duration)
            self.world_scale = world_scale

        @property
        def impact_radius(self):
            return self.radius * self.world_scale

        @property
        def alpha(self):
            return max(0.0, min(0.62, self.life / self.max_life))

    class TDMeteor(object):
        world_scale = 1.0

        def __init__(self, x, y, damage, friendly=True, radius=150, target_gate=False, world_scale=1.0):
            self.target_x = float(x)
            self.target_y = float(y)
            self.damage = float(damage)
            self.friendly = bool(friendly)
            self.radius = float(radius)
            self.target_gate = bool(target_gate)
            self.life = 0.72
            self.max_life = self.life
            self.world_scale = world_scale

        @property
        def impact_radius(self):
            return self.radius * self.world_scale

        @property
        def progress(self):
            return max(0.0, min(1.0, 1.0 - self.life / self.max_life))

        @property
        def render_x(self):
            return self.target_x - 300.0 * (1.0 - self.progress) * self.world_scale

        @property
        def render_y(self):
            return self.target_y - 620.0 * (1.0 - self.progress) * self.world_scale

        @property
        def render_zoom(self):
            return (0.72 + self.progress * 0.70) * self.world_scale

        def update(self, dt):
            self.life = max(0.0, self.life - dt)
            return self.life <= 0.0

    class TDEnemy(object):
        GROUND_FOOT_X_OFFSETS = {}
        # Distance from the source image centre to the grounded silhouette's
        # contact row. Rendering applies zoom; simulation uses the road point.
        GROUND_FOOT_OFFSETS = {
            "td_enemy_ground": 88, "td_enemy_sword": 86, "td_enemy_thief": 81,
            "td_enemy_wolf": 440, "td_enemy_lion": 457, "td_enemy_polar_bear": 507,
            "td_enemy_grass_spearman": 519, "td_enemy_steppe_archer": 451,
            "td_enemy_boar_raider": 469, "td_enemy_desert_scorpion": 475,
            "td_enemy_desert_lancer": 519, "td_enemy_sand_warlock": 660,
            "td_enemy_frost_wolf": 442, "td_enemy_ice_halberdier": 669,
            "td_enemy_snow_leopard": 322, "td_enemy_elf_blade": 342,
            "td_enemy_elf_archer": 346, "td_enemy_ancient_guardian": 495,
            "td_enemy_orc_raider": 608, "td_enemy_orc_shaman": 733,
            "td_enemy_orc_boar_rider": 597, "td_enemy_orc_colossus": 591,
            "td_enemy_boss_possessed_emperor": 883, "td_story_possessed_emperor_rage": 838,
            "td_story_possessed_emperor_fading": 859, "td_enemy_boss_warlord": 571,
            "td_enemy_boss_desert_princess": 757, "td_story_enemy_rage": 627,
            "td_story_elf_sword_captain": 731, "td_story_elf_spear_captain": 728,
            "td_elf_sword_captain_attack_1": 690, "td_elf_sword_captain_attack_2": 642,
            "td_elf_spear_captain_attack_1": 507, "td_elf_spear_captain_attack_2": 544,
            "td_enemy_vampire_guard": 472, "td_enemy_coffee_golem": 480,
            "td_vampire_lilith": 657, "td_vampire_lilith_attack": 654,
            "td_vampire_carmilla": 648, "td_vampire_carmilla_attack_1": 648,
            "td_vampire_carmilla_attack_2": 544, "td_vampire_elizabeth": 696,
            "td_vampire_elizabeth_attack_1": 674, "td_vampire_elizabeth_attack_2": 663,
        }
        DATA = {
            "ground": dict(name=_("斧盾兵"), image="td_enemy_ground", hp=92, speed=48, reward=14, armor=0.8, zoom=0.66, damage=8, attack_time=1.05, blockable=True, bar_offset=76),
            "sword": dict(name=_("刀兵"), image="td_enemy_sword", hp=82, speed=56, reward=16, armor=0.4, zoom=0.66, damage=11, attack_time=0.86, blockable=True, bar_offset=76),
            "flying": dict(name=_("赤翼飛龍"), image="td_enemy_wyvern", hp=98, speed=69, reward=20, armor=0.2, zoom=0.105, damage=0, attack_time=1.0, blockable=False, bar_offset=94),
            # 圖紙竊賊是關卡內唯一一次的追捕目標：不能比普通步兵更脆弱。
            "thief": dict(name=_("圖紙竊賊"), image="td_enemy_thief", hp=216, speed=186, reward=28, armor=0.0, zoom=0.64, damage=0, attack_time=1.0, blockable=False, bar_offset=74),
            "wolf": dict(name=_("草原狼群"), image="td_enemy_wolf", hp=66, speed=86, reward=9, armor=0.0, zoom=0.068, damage=7, attack_time=0.76, blockable=True, bar_offset=57),
            "lion": dict(name=_("沙漠雄獅"), image="td_enemy_lion", hp=185, speed=63, reward=27, armor=1.2, zoom=0.080, damage=17, attack_time=0.86, blockable=True, bar_offset=65),
            "polar_bear": dict(name=_("冰甲北極熊"), image="td_enemy_polar_bear", hp=315, speed=37, reward=42, armor=4.5, zoom=0.086, damage=23, attack_time=1.12, blockable=True, bar_offset=76),
            "boss_warlord": dict(name=_("黑鋼統帥"), image="td_enemy_boss_warlord", hp=1450, speed=38, reward=180, armor=6.0, zoom=0.135, damage=48, attack_time=1.0, blockable=True, bar_offset=142, sweep_radius=126),
            "boss_princess": dict(name=_("赤金郡主"), image="td_enemy_boss_desert_princess", hp=2850, speed=28, reward=300, armor=8.0, zoom=0.090, damage=62, attack_time=0.72, blockable=True, bar_offset=150, sweep_radius=132),
            "boss_shadow": dict(name=_("影鎧大將・魘刃"), image="td_story_enemy_rage", hp=4600, speed=25, reward=430, armor=11.0, zoom=0.190, damage=82, attack_time=0.68, blockable=True, bar_offset=158, sweep_radius=140),

            # Candidate roster: art and stats are ready, but these do not enter waves until selected.
            "grass_spearman": dict(name=_("草原長矛兵"), image="td_enemy_grass_spearman", hp=88, speed=52, reward=16, armor=0.5, zoom=0.105, damage=12, attack_time=0.92, blockable=True, bar_offset=82),
            "steppe_archer": dict(name=_("蒼狼騎射手"), image="td_enemy_steppe_archer", hp=76, speed=82, reward=22, armor=0.2, zoom=0.098, damage=13, attack_time=0.82, blockable=True, bar_offset=88),
            "boar_raider": dict(name=_("披甲野豬騎"), image="td_enemy_boar_raider", hp=168, speed=60, reward=25, armor=2.4, zoom=0.092, damage=19, attack_time=0.98, blockable=True, bar_offset=80),
            "desert_scorpion": dict(name=_("赤砂巨蠍"), image="td_enemy_desert_scorpion", hp=138, speed=45, reward=23, armor=3.0, zoom=0.090, damage=16, attack_time=1.05, blockable=True, bar_offset=68),
            "desert_lancer": dict(name=_("瀚海長騎"), image="td_enemy_desert_lancer", hp=154, speed=58, reward=27, armor=2.0, zoom=0.095, damage=21, attack_time=0.90, blockable=True, bar_offset=94),
            "sand_warlock": dict(name=_("流沙術士"), image="td_enemy_sand_warlock", hp=112, speed=42, reward=31, armor=0.4, zoom=0.105, damage=24, attack_time=1.18, blockable=True, bar_offset=90),
            "frost_wolf": dict(name=_("霜牙狼"), image="td_enemy_frost_wolf", hp=118, speed=75, reward=24, armor=1.0, zoom=0.078, damage=15, attack_time=0.80, blockable=True, bar_offset=64),
            "ice_halberdier": dict(name=_("寒鐵戟士"), image="td_enemy_ice_halberdier", hp=230, speed=33, reward=35, armor=5.2, zoom=0.103, damage=26, attack_time=1.22, blockable=True, bar_offset=92),
            "snow_leopard": dict(name=_("雪嶺魔豹"), image="td_enemy_snow_leopard", hp=104, speed=79, reward=25, armor=0.6, zoom=0.082, damage=17, attack_time=0.74, blockable=True, bar_offset=63),
            "elf_blade": dict(name=_("翠葉刀衛"), image="td_enemy_elf_blade", hp=128, speed=67, reward=24, armor=1.1, zoom=0.165, damage=18, attack_time=0.72, blockable=True, bar_offset=124),
            "elf_archer": dict(name=_("森語長弓手"), image="td_enemy_elf_archer", hp=108, speed=59, reward=27, armor=0.4, zoom=0.160, damage=21, attack_time=0.88, blockable=True, bar_offset=132),
            "ancient_guardian": dict(name=_("古樹守衛"), image="td_enemy_ancient_guardian", hp=430, speed=29, reward=48, armor=7.0, zoom=0.220, damage=31, attack_time=1.25, blockable=True, bar_offset=190),
            "thorn_drake": dict(name=_("荊翼龍"), image="td_enemy_thorn_drake", hp=164, speed=77, reward=32, armor=0.8, zoom=0.155, damage=0, attack_time=1.0, blockable=False, bar_offset=128, flying=True),
            "elf_sword_captain": dict(name=_("森刃侍衛・奧蕾莉絲"), image="td_story_elf_sword_captain", hp=2350, speed=47, reward=190, armor=7.5, zoom=0.092, damage=50, attack_time=0.78, blockable=True, bar_offset=158, sweep_radius=118),
            "elf_spear_captain": dict(name=_("翠槍侍衛・伊蘭迪雅"), image="td_story_elf_spear_captain", hp=2750, speed=43, reward=230, armor=8.5, zoom=0.090, damage=56, attack_time=0.84, blockable=True, bar_offset=162, sweep_radius=124),
            "orc_raider": dict(name=_("斷牙劈斧手"), image="td_enemy_orc_raider", hp=196, speed=71, reward=28, armor=1.4, zoom=0.090, damage=17, attack_time=0.77, blockable=True, bar_offset=92),
            "orc_shaman": dict(name=_("引魂薩滿"), image="td_enemy_orc_shaman", hp=270, speed=41, reward=38, armor=1.1, zoom=0.082, damage=22, attack_time=1.09, blockable=True, bar_offset=100),
            "orc_boar_rider": dict(name=_("玄鬃重騎"), image="td_enemy_orc_boar_rider", hp=545, speed=65, reward=55, armor=5.8, zoom=0.095, damage=31, attack_time=0.93, blockable=True, bar_offset=108),
            "orc_colossus": dict(name=_("雙斧山豬巨獸人"), image="td_enemy_orc_colossus", hp=1680, speed=34, reward=125, armor=10.5, zoom=0.160, damage=72, attack_time=1.24, blockable=True, bar_offset=176, sweep_radius=102),
            "vampire_guard": dict(name=_("卡菲血衛"), image="td_enemy_vampire_guard", hp=238, speed=61, reward=32, armor=2.6, zoom=0.082, damage=24, attack_time=0.78, blockable=True, bar_offset=98),
            "blood_bats": dict(name=_("緋夜蝠群"), image="td_enemy_blood_bats", hp=148, speed=88, reward=29, armor=0.3, zoom=0.090, damage=0, attack_time=1.0, blockable=False, bar_offset=80, flying=True),
            "coffee_golem": dict(name=_("深焙機關"), image="td_enemy_coffee_golem", hp=585, speed=32, reward=60, armor=9.0, zoom=0.082, damage=36, attack_time=1.18, blockable=True, bar_offset=106),
            "boss_lilith": dict(name=_("黑書魔女・莉莉絲"), image="td_vampire_lilith", hp=6200, speed=39, reward=460, armor=10.5, zoom=0.090, damage=76, attack_time=0.82, blockable=True, bar_offset=158, sweep_radius=185),
            "boss_carmilla": dict(name=_("雙刃處刑者・卡蜜拉"), image="td_vampire_carmilla", hp=8500, speed=54, reward=560, armor=12.0, zoom=0.085, damage=92, attack_time=0.62, blockable=True, bar_offset=162, sweep_radius=150),
            "boss_elizabeth": dict(name=_("卡菲領主・伊莉莎白"), image="td_vampire_elizabeth", hp=11800, speed=44, reward=720, armor=14.0, zoom=0.082, damage=108, attack_time=0.70, blockable=True, bar_offset=168, sweep_radius=205),
            "boss_possessed_emperor": dict(name=_("附身先帝・九霄鎮嶽"), image="td_enemy_boss_possessed_emperor",
                hp=18000, speed=31, reward=0, armor=58.0, zoom=0.105, damage=185,
                attack_time=0.58, blockable=True, bar_offset=175, sweep_radius=245),
        }

        def __init__(self, uid, kind, wave, chapter, path_index, path, lengths, total, lane, endless=False,
                battle_level=None):
            data = self.DATA[kind]
            self.uid = uid
            self.kind = kind
            self.name = data["name"]
            self.image = data["image"]
            boss = kind.startswith("boss_")
            level = TD_LEVELS.get(chapter, {}) if battle_level is None else battle_level
            growth_waves = level.get("max_waves", 1) if chapter >= 4 and not endless else 1
            self.max_hp = self.wave_stat(data["hp"] + chapter * (12 if boss else 6), 24 if boss else 10, wave, growth_waves)
            if not endless:
                # The later arenas were tuned with longer workshop reach.
                # Set their baseline health independently of wave growth.
                baseline_scale = 0.67 if chapter >= 31 else 1.0
                enemy_scale = level.get("enemy_health_scale", baseline_scale)
                if boss:
                    self.max_hp *= level.get("boss_health_scale", enemy_scale)
                else:
                    opening_scale = level.get("opening_health_scale", enemy_scale)
                    progress = min(1.0, (wave - 1.0) / max(1, growth_waves - 1))
                    self.max_hp *= opening_scale * (enemy_scale / opening_scale) ** progress
            self.hp = float(self.max_hp)
            self.speed = data["speed"] + wave * (0.35 if boss else 0.75)
            if kind == "thief":
                # The old chapter-3 thief reached 153 speed on wave 7. All
                # blueprint thieves now use 83% of that value, with no wave
                # or chapter scaling.
                self.speed = 126.99
            self.reward = int(round((data["reward"] + wave) * (1.0 if endless else level.get("bounty_factor", 1.0))))
            self.armor = data["armor"] + wave * 0.04
            self.zoom = data["zoom"]
            self.damage = self.wave_stat(data["damage"], 1.0 if boss else 0.7, wave, growth_waves)
            self.attack_time = data["attack_time"]
            self.sweep_radius = data.get("sweep_radius", 0)
            self.blockable = data["blockable"]
            self.is_flying = bool(data.get("flying", kind == "flying"))
            self.bar_offset = data["bar_offset"]
            self.path_index = path_index
            self.sprite_xzoom = -1.0 if path_index in level.get("mirrored_routes", ()) else 1.0
            self.follow_path_facing = level.get("follow_path_facing", False)
            self.path = path
            self.lengths = lengths
            self.total = total
            self.lane = lane
            self.lane_offset = lane * level.get("lane_spacing", TD_LANE_OFFSET)
            rail_spec = level.get("storehouse_rail")
            if rail_spec is not None:
                self.fork_distance = sum(lengths[:path.index(rail_spec["fork"])])
            self.distance = 0.0
            self.age = 0.0
            self.reached_gate = False
            self.blocker_uid = None
            self.attack_cd = 0.0
            self.attack_anim = 0.0
            self.stun_timer = 0.0
            self.burn_timer = 0.0
            self.burn_dps = 0.0
            self.unstoppable_timer = 0.0
            self.special_cd = 30.0 if kind == "boss_princess" else 0.0
            self.facing_x = -1.0
            self.facing_y = 0.0
            self.x, self.y = path[0]
            self.apply_world_scale(level.get("world_scale", 1.0))
            self.set_path_position()

        @staticmethod
        def wave_stat(base, increment, wave, total_waves):
            # Preserve the authored first and final wave strengths, with a
            # constant proportional increase between them.
            if wave <= 1 or wave >= total_waves:
                return base + wave * increment
            first = base + increment
            last = base + total_waves * increment
            return first * (last / first) ** ((wave - 1) / (total_waves - 1))

        def apply_world_scale(self, scale):
            factor = scale / getattr(self, "world_scale", 1.0)
            self.world_scale = scale
            self.speed *= factor
            self.zoom *= factor
            self.bar_offset *= factor
            self.sweep_radius *= factor

        def set_path_position(self):
            lane_offset = self.lane_offset
            fork = getattr(self, "fork_distance", None)
            if fork is not None:
                lane_offset *= min(1.0, abs(self.distance - fork) / (52.0 * self.world_scale))
            self.x, self.y = td_point_on_lane(self.path, self.lengths, self.distance, lane_offset)
            if getattr(self, "follow_path_facing", False):
                segment, _along = td_path_segment_at(self.lengths, self.distance)
                dx = self.path[segment + 1][0] - self.path[segment][0]
                if dx:
                    self.sprite_xzoom = 1.0 if dx > 0 else -1.0

        def advance_on_path(self, game, dt):
            destination = self.distance + self.speed * game.enemy_speed_multiplier(self) * dt
            rail = getattr(game, "storehouse_rail", None)
            if rail is not None:
                rail.divert_at_fork(self, game.path_data[1], destination, dt)
            self.distance = min(self.total, destination)
            self.set_path_position()
            self.reached_gate = self.distance >= self.total

        @property
        def bob_y(self):
            return self.y + math.sin(self.age * 9.0 + self.uid) * 3

        @property
        def render_x(self):
            if not self.is_flying:
                return self.x - self.GROUND_FOOT_X_OFFSETS.get(self.render_image, 0) * self.zoom * getattr(self, "sprite_xzoom", 1.0)
            if self.attack_anim <= 0:
                return self.x
            return self.x + self.facing_x * 11.0 * min(1.0, self.attack_anim / 0.16)

        @property
        def render_y(self):
            if self.is_flying:
                return self.bob_y
            return self.y - self.ground_foot_shift()

        def ground_foot_shift(self):
            return self.GROUND_FOOT_OFFSETS.get(self.render_image, 0) * self.zoom

        @property
        def bar_x(self):
            return int(self.x - 48)

        @property
        def bar_y(self):
            return int(self.render_y - self.bar_offset)

        @property
        def render_image(self):
            """Use authored attack poses for major story combatants."""
            if self.kind == "boss_possessed_emperor":
                if self.hp <= 0.0:
                    return "td_story_possessed_emperor_fading"
                if self.attack_anim > 0.0:
                    return "td_story_possessed_emperor_rage"
            if self.attack_anim > 0.0:
                if self.kind == "elf_sword_captain":
                    return "td_elf_sword_captain_attack_1" if self.attack_anim > 0.17 else "td_elf_sword_captain_attack_2"
                if self.kind == "elf_spear_captain":
                    return "td_elf_spear_captain_attack_1" if self.attack_anim > 0.17 else "td_elf_spear_captain_attack_2"
                if self.kind == "boss_lilith":
                    return "td_vampire_lilith_attack"
                if self.kind == "boss_carmilla":
                    return "td_vampire_carmilla_attack_1" if self.attack_anim > 0.17 else "td_vampire_carmilla_attack_2"
                if self.kind == "boss_elizabeth":
                    return "td_vampire_elizabeth_attack_1" if self.attack_anim > 0.17 else "td_vampire_elizabeth_attack_2"
            return self.image

        def progress(self):
            return self.distance / self.total

        def update(self, game, dt):
            if self.hp <= 0.0:
                return
            self.age += dt
            self.attack_cd -= dt
            self.attack_anim = max(0.0, self.attack_anim - dt)
            self.stun_timer = max(0.0, getattr(self, "stun_timer", 0.0) - dt)
            if getattr(self, "burn_timer", 0.0) > 0.0:
                burn_dt = min(dt, self.burn_timer)
                if self.kind == "boss_possessed_emperor":
                    self.apply_damage(self.burn_dps * burn_dt, pierce=True)
                else:
                    self.hp -= self.burn_dps * burn_dt
                self.burn_timer = max(0.0, self.burn_timer - dt)
                if self.hp <= 0.0:
                    return
            self.unstoppable_timer = max(0.0, getattr(self, "unstoppable_timer", 0.0) - dt)
            if self.stun_timer > 0:
                return

            elite = self.kind.startswith("boss_") or self.kind in ("elf_sword_captain", "elf_spear_captain")
            if elite and self.kind != "boss_possessed_emperor" and self.unstoppable_timer > 0:
                blocker = game.defender_by_uid(self.blocker_uid)
                if blocker is not None and blocker.target_uid == self.uid:
                    blocker.target_uid = None
                self.blocker_uid = None
                self.advance_on_path(game, dt)
                return

            if self.blockable and self.blocker_uid is not None:
                blocker = game.defender_by_uid(self.blocker_uid)
                if blocker is None or blocker.hp <= 0 or blocker.target_uid != self.uid:
                    self.blocker_uid = None
                else:
                    dx = blocker.x - self.x
                    dy = blocker.y - self.y
                    dist = math.hypot(dx, dy)
                    if dist > 92:
                        self.blocker_uid = None
                    else:
                        if dist > 0.001:
                            self.facing_x = dx / dist
                            self.facing_y = dy / dist
                        if dist <= 78 and self.attack_cd <= 0:
                            victims = [blocker]
                            if elite:
                                for defender in game.all_defenders():
                                    if (defender.hp > 0 and defender not in victims and
                                            td_distance((self.x, self.y), (defender.x, defender.y)) <= self.sweep_radius):
                                        victims.append(defender)
                            impact_image = "td_effect_magic" if self.kind == "boss_lilith" else "td_effect_slash"
                            impact_color = "#b78cff" if self.kind == "boss_lilith" else "#ff8a78"
                            for victim in victims:
                                victim.apply_damage(self.damage)
                                game.add_effect(victim.x, victim.y - 8, "X", impact_color, 50, image=impact_image, life=0.55, zoom=0.92)
                                game.add_effect(victim.x, victim.y - 64, "-%d" % int(self.damage), "#ffaaa0", 28, life=0.70)
                            td_play_sfx("enemy_attack", "td_impact", cooldown=0.13, volume=0.72)
                            if elite and len(victims) > 1:
                                game.message = _("%s橫掃近身守軍，一擊命中 %d 人！") % (self.name, len(victims))
                            if elite and self.kind != "boss_possessed_emperor":
                                # Every sweep breaks the current formation and guarantees forward
                                # progress, preventing one-by-one respawns from pinning a boss forever.
                                self.unstoppable_timer = 1.5
                            if self.kind == "boss_possessed_emperor":
                                # The finale is staged as a sequence of visible duels.  Unlike
                                # ordinary bosses, the possessed emperor must finish whoever has
                                # intercepted him before he is allowed to continue toward the gate.
                                game.chapter25_emperor_attacked(victims)
                            self.attack_cd = self.attack_time
                            authored_attack = self.kind in (
                                "elf_sword_captain", "elf_spear_captain",
                                "boss_lilith", "boss_carmilla", "boss_elizabeth")
                            self.attack_anim = 0.34 if authored_attack else 0.16
                        return

            self.advance_on_path(game, dt)

        def apply_damage(self, amount, pierce=False):
            if self.kind == "boss_possessed_emperor":
                # Once the father-son duel begins, the distant tower stops
                # firing into the melee. Lin-Yuan's authored exchange is the
                # only source that can finish the possessed body.
                if getattr(self, "finale_duel_locked", False):
                    return 0.0
                # Every ordinary hit is capped at exactly one percent.  Until the
                # emperor reaches the final fifth of the road, the allied line can
                # only wound him; Lin-Yuan must personally end the possession.
                actual = min(self.max_hp * 0.01, max(1.0, float(amount)))
                floor_hp = self.max_hp * 0.55 if not getattr(self, "finale_vulnerable", False) else 0.0
                self.hp = max(floor_hp, self.hp - actual)
                return actual
            actual = amount if pierce else max(1.0, amount - self.armor)
            self.hp -= actual
            return actual

        def apply_chapter25_hero_damage(self, ratio):
            """Apply the deployed Boss character's percentage strike."""
            if self.kind != "boss_possessed_emperor":
                return self.apply_damage(self.max_hp * float(ratio), pierce=True)
            ratio = max(0.0, min(0.10, float(ratio)))
            before = self.hp
            floor_hp = self.max_hp * 0.55
            self.hp = max(floor_hp, self.hp - self.max_hp * ratio)
            return before - self.hp

        def apply_chapter25_orc_damage(self, ratio):
            """Apply one share of a reinforcement team's total damage budget."""
            ratio = max(0.0, min(0.03, float(ratio)))
            before = self.hp
            floor_hp = self.max_hp * 0.55
            self.hp = max(floor_hp, self.hp - self.max_hp * ratio)
            return before - self.hp

        def apply_stun(self, duration):
            if self.kind.startswith("boss_"):
                # Stasis remains a brief interrupt, never a way to permanently
                # pin a boss while every tower unloads.
                duration = min(0.22, duration * 0.24)
            elif self.kind in ("elf_sword_captain", "elf_spear_captain"):
                duration *= 0.55
            self.stun_timer = max(getattr(self, "stun_timer", 0.0), duration)

        def apply_burn(self, damage_per_second, duration):
            """Refresh a non-stacking burn; the strongest active flame wins."""
            self.burn_dps = max(getattr(self, "burn_dps", 0.0), float(damage_per_second))
            self.burn_timer = max(getattr(self, "burn_timer", 0.0), float(duration))

    class TDBuildSite(object):
        def __init__(self, index, x, y, world_scale=1.0):
            self.index = index
            self.key = "site_%d" % index
            self.x = x
            self.y = y
            self.tower = None
            self.world_scale = world_scale

    class TDTower(object):
        BATTLE_RANGE_BY_LEVEL = {
            "arrow": (315, 330, 350, 385),
            "barracks": (205, 212, 220, 235),
            "cannon": (295, 305, 320, 345),
            "magic": (330, 340, 360, 390),
        }
        ARROW_SPECIALIZATION_RANGE = {"sniper": (570, 605), "piercing": (365, 400)}
        def __init__(self, kind, site, level=1):
            self.kind = kind
            self.site_key = site.key
            self.x = site.x
            self.y = site.y
            self.level = level
            self.world_scale = getattr(site, "world_scale", 1.0)
            self.specialization = None
            self.cooldown = 0.0
            self.garrison_key = None
            self.garrison_slot = None
            self.rally_x = None
            self.rally_y = None

        @property
        def name(self):
            return td_tower_label(self.kind)

        def image(self):
            specialization = getattr(self, "specialization", None)
            if self.kind == "arrow":
                if self.level >= 4:
                    return {
                        "triple": "td_arrow_triple_4",
                        "sniper": "td_arrow_sniper_4",
                        "piercing": "td_arrow_piercing_4",
                    }.get(specialization, "td_arrow_triple_4")
                if self.level >= 3:
                    return {
                        "triple": "td_arrow_triple",
                        "sniper": "td_arrow_sniper",
                        "piercing": "td_arrow_piercing",
                    }.get(specialization, "td_arrow_triple")
                if self.level >= 2:
                    return "td_arrow_tower_2"
                return "td_arrow_tower"
            if self.kind == "barracks":
                if self.level >= 4:
                    return "td_barracks_4"
                if self.level >= 3:
                    return "td_barracks_3"
                if self.level >= 2:
                    return "td_barracks_2"
                return "td_barracks"
            if self.kind == "cannon":
                if self.level >= 4:
                    return {
                        "ice": "td_cannon_ice_4",
                        "lightning": "td_cannon_lightning_4",
                        "tar": "td_cannon_tar_4",
                    }.get(specialization, "td_cannon_lightning_4")
                if self.level >= 3:
                    return {
                        "ice": "td_cannon_ice",
                        "lightning": "td_cannon_lightning",
                        "tar": "td_cannon_tar",
                    }.get(specialization, "td_cannon_lightning")
                if self.level >= 2:
                    return "td_cannon_tower_2"
                return "td_cannon_tower"
            if self.kind == "magic":
                if self.level >= 4:
                    return {
                        "arcane": "td_magic_arcane_4",
                        "chain": "td_magic_chain_4",
                        "stasis": "td_magic_stasis_4",
                    }.get(specialization, "td_magic_arcane_4")
                if self.level >= 3:
                    return {
                        "arcane": "td_magic_platform_3",
                        "chain": "td_magic_chain_3",
                        "stasis": "td_magic_stasis_3",
                    }.get(specialization, "td_magic_platform_3")
                if self.level >= 2:
                    return "td_magic_platform_2"
                return "td_magic_platform"
            return "td_arrow_tower"

        def zoom(self):
            scale = getattr(self, "world_scale", 1.0)
            if self.kind == "magic" and self.level == 3 and getattr(self, "specialization", None) in ("chain", "stasis"):
                return 0.14 * scale
            return 0.82 * scale

        def foundation_anchor(self):
            # Upright towers sit almost at the visible base; broad isometric
            # buildings use the centre of their ground footprint.
            if self.level >= 4:
                return 0.89
            if self.kind == "magic" and self.level == 3 and self.specialization in ("chain", "stasis"):
                return 0.89
            return 0.87 if self.kind == "arrow" else 0.81

        def upgrade_cost(self):
            if self.level >= 4:
                return 9999
            base = dict(arrow=95, barracks=105, cannon=180, magic=125).get(self.kind, 100)
            return base + self.level * 55

        def build_cost(self):
            return dict(arrow=75, barracks=90, cannon=220, magic=145).get(self.kind, 100)

        def damage(self):
            specialization = getattr(self, "specialization", None)
            power = td_meta_power(td_meta_level(self.kind))
            level_four = 1.5 if self.level >= 4 else 1.0
            if self.kind == "arrow":
                level_two = 16 * power
                if self.level >= 3 and specialization == "triple":
                    return level_two * 0.8 * level_four
                if self.level >= 3 and specialization == "sniper":
                    return level_two * 1.50 * level_four
                if self.level >= 3 and specialization == "piercing":
                    return level_two * 2.4 * level_four
                return (8 + self.level * 4) * power
            if self.kind == "barracks":
                barracks_damage = 7 * (9.0 / 7.0) ** (min(self.level, 3) - 1) * power
                return barracks_damage * level_four * (1.2 if td_reward_equipped("elite_guard") else 1.0)
            if self.kind == "cannon":
                level_two = 36.0 * power
                if self.level >= 3 and specialization == "lightning":
                    return level_two * 2.2 * level_four
                if self.level >= 3 and specialization == "tar":
                    return 26.0 * level_four * power
                if self.level >= 3 and specialization == "ice":
                    return level_two * level_four
                return level_two if self.level >= 2 else 27.0 * power
            if self.kind == "magic":
                level_two = 28.0 * power
                if self.level >= 3 and specialization == "arcane":
                    return level_two * 1.9 * level_four
                if self.level >= 3 and specialization == "chain":
                    return level_two * 0.85 * level_four
                if self.level >= 3 and specialization == "stasis":
                    return level_two * level_four
                return level_two if self.level >= 2 else 21.0 * power
            return 1

        def arrow_air_multiplier(self):
            return 1.75 if getattr(self, "specialization", None) == "sniper" else 1.3

        def damage_against(self, enemy):
            """Target-specific air/ground role multiplier."""
            base = self.damage()
            if self.kind == "arrow":
                if enemy.is_flying:
                    return base * self.arrow_air_multiplier()
                return base
            if self.kind == "magic":
                return base * (0.8 if enemy.is_flying else 1.2)
            return base

        def attack_range(self):
            level = min(self.level, 4)
            radius = self.BATTLE_RANGE_BY_LEVEL[self.kind][level - 1]
            if self.kind == "arrow" and level >= 3:
                branch = self.ARROW_SPECIALIZATION_RANGE.get(getattr(self, "specialization", None))
                if branch is not None:
                    radius = branch[level - 3]
            return radius * getattr(self, "world_scale", 1.0)

        def cooldown_time(self):
            specialization = getattr(self, "specialization", None)
            if self.kind == "arrow":
                if specialization == "sniper":
                    return 0.56
                # 二級原為 0.71 秒、三級三連發為 0.68 秒。兩者統一採
                # 中間值，升到三級不會因分支而突然變成慢速射擊。
                if self.level >= 2:
                    return 0.695
                return 0.83
            if self.kind == "cannon":
                if self.level >= 3:
                    return dict(ice=1.35, lightning=1.80, tar=2.00).get(specialization, 1.80)
                return max(0.85, 1.65 - self.level * 0.18)
            if self.kind == "magic":
                if self.level >= 3:
                    return dict(arcane=1.25, chain=0.95, stasis=1.40).get(specialization, 1.25)
                return max(0.55, 1.15 - self.level * 0.12)
            return 0.0

        def barracks_leash(self):
            return self.attack_range() + 75 * getattr(self, "world_scale", 1.0)

        def soldier_count(self):
            if self.kind != "barracks":
                return 0
            return 4 if self.level >= 3 else 3

        def soldier_hp(self):
            barracks_hp = (62 + min(self.level, 3) * 22) * td_meta_power(td_meta_barracks)
            return int(round(barracks_hp * (1.2 if td_reward_equipped("elite_guard") else 1.0)))

        def respawn_time(self):
            base_time = 3.0 if self.level <= 1 else 2.0
            return base_time / (1.2 if td_reward_equipped("elite_guard") else 1.0)

        def can_target(self, enemy):
            if enemy.is_flying:
                return self.kind in ("arrow", "magic")
            return True

        def stat_text(self):
            specialization = getattr(self, "specialization", None)
            if self.kind == "barracks":
                return td_l10n("守軍 %d / 每人生命 %d / 傷害 %d / 逐隻復活 %.1fs / 集結 %d / 活動 %d") % (
                    self.soldier_count(), self.soldier_hp(), self.damage(), self.respawn_time(),
                    self.attack_range(), self.barracks_leash())
            branch = ""
            if specialization:
                branch = " / %s" % td_l10n(td_specialization_info(self.kind, specialization)[1])
            role = ""
            if self.kind == "arrow":
                role = td_l10n(" / 對空 ×%g") % self.arrow_air_multiplier()
            elif self.kind == "magic":
                role = td_l10n(" / 對地 ×1.2 / 對空 ×0.8")
            return td_l10n("傷害 %d / 範圍 %d / 冷卻 %.2fs%s%s") % (self.damage(), self.attack_range(), self.cooldown_time(), branch, role)

        def update(self, game, dt):
            if self.kind == "barracks":
                return
            self.cooldown -= dt
            if self.cooldown > 0:
                return
            lights = getattr(game, "market_lights", None)
            targets = [enemy for enemy in game.targets_in_range(self.x, self.y, self.attack_range())
                if self.can_target(enemy) and (lights is None or not lights.conceals(enemy))]
            if not targets:
                return
            target = targets[0]
            specialization = getattr(self, "specialization", None)
            scale = getattr(self, "world_scale", 1.0)
            if self.kind == "arrow":
                if specialization == "sniper":
                    targets = sorted(targets, key=lambda enemy: not enemy.is_flying)
                shots = 3 if self.level >= 3 and specialization == "triple" else 1
                for item in targets[:shots]:
                    game.projectiles.append(TDProjectile(
                        self.x, self.y - 72 * scale, item.uid, "td_projectile_arrow_real", self.damage_against(item),
                        speed=560 if specialization == "sniper" else 500,
                        pierce=specialization == "piercing", color="#ffd56a", effect_image="td_effect_hit",
                        world_scale=scale))
                td_play_sfx("arrow_shot", "td_weapon", cooldown=0.055, volume=0.70)
                game.add_effect(self.x, self.y - 74 * scale, ">", "#ffe680", 36, image="td_effect_hit", life=0.48, zoom=0.82 * scale)
            elif self.kind == "cannon":
                if self.level >= 3 and specialization == "ice":
                    for item in targets[:2]:
                        game.projectiles.append(TDProjectile(
                            self.x, self.y - 62 * scale, item.uid, "td_projectile_cannon", self.damage(),
                            speed=430, color="#a9ecff", ground_only=True,
                            effect_image="td_effect_magic", hit_sound="ice_hit",
                            freeze_chance=0.15 if self.level >= 4 else 0.0,
                            freeze_duration=0.75, world_scale=scale))
                else:
                    cannon_hit_sound = "tar_splash" if specialization == "tar" else ("lightning" if specialization == "lightning" else "cannon_explosion")
                    game.projectiles.append(TDProjectile(
                        self.x, self.y - 62 * scale, target.uid, "td_projectile_cannon", self.damage(),
                        speed=430, color="#ff9a38", splash=0, effect_image="td_effect_cannon",
                        ground_only=True,
                        create_tar=self.level >= 3 and specialization == "tar",
                        hit_sound=cannon_hit_sound,
                        crit_chance=0.15 if self.level >= 4 and specialization == "lightning" else 0.0,
                        crit_multiplier=2.0,
                        tar_burn_dps=self.damage() * 0.20 if self.level >= 4 and specialization == "tar" else 0.0,
                        tar_burn_duration=1.0 if self.level >= 4 and specialization == "tar" else 0.0,
                        world_scale=scale))
                td_play_sfx("lightning" if specialization == "lightning" else "cannon_shot", "td_weapon", cooldown=0.09, volume=0.88)
                game.add_effect(self.x, self.y - 66 * scale, "O", "#ffb45a", 44, image="td_effect_cannon", life=0.58, zoom=0.86 * scale)
            elif self.kind == "magic":
                shots = 3 if self.level >= 3 and specialization == "chain" else 1
                magic_hit_sound = "stasis" if specialization == "stasis" else "magic_hit"
                for item in targets[:shots]:
                    game.projectiles.append(TDProjectile(
                        self.x, self.y - 68 * scale, item.uid, "td_projectile_magic", self.damage_against(item),
                        speed=470, pierce=specialization == "arcane", color="#bb8cff",
                        effect_image="td_effect_magic", stun=0.90 if specialization == "stasis" else 0.0,
                        hit_sound=magic_hit_sound, world_scale=scale))
                td_play_sfx("magic_shot", "td_weapon", cooldown=0.065, volume=0.72)
                game.add_effect(self.x, self.y - 72 * scale, "*", "#bb8cff", 40, image="td_effect_magic", life=0.62, zoom=0.90 * scale)
            self.cooldown = self.cooldown_time()

    class TDSoldier(object):
        DETECT_RADIUS = 165
        CHASE_RADIUS = 185
        MELEE_RANGE = 74

        def __init__(self, uid, tower, index):
            self.uid = uid
            self.tower = tower
            self.index = index
            self.x = tower.x
            self.y = tower.y
            self.max_hp = tower.soldier_hp()
            self.hp = float(self.max_hp)
            self.attack_cd = 0.0
            self.attack_anim = 0.0
            self.age = 0.0
            self.target_uid = None
            self.facing_x = 1.0
            self.facing_y = 0.0

        def refresh_stats(self):
            new_max = self.tower.soldier_hp()
            if new_max > self.max_hp:
                self.hp += new_max - self.max_hp
            self.hp = min(self.hp, new_max)
            self.max_hp = new_max

        def guard_point(self, game):
            return game.barracks_guard_point(self.tower, self.index)

        @property
        def bob_y(self):
            return self.y + math.sin(self.age * 8.0 + self.uid) * 4

        @property
        def render_x(self):
            if self.attack_anim <= 0:
                return self.x
            return self.x + self.facing_x * 12.0 * min(1.0, self.attack_anim / 0.16)

        @property
        def render_y(self):
            return self.bob_y + self.facing_y * 8.0 * min(1.0, self.attack_anim / 0.16)

        @property
        def bar_x(self):
            return int(self.x - 34)

        @property
        def bar_y(self):
            return int(self.y - 84 * getattr(self.tower, "world_scale", 1.0))

        def release_target(self, game):
            target = game.enemy_by_uid(self.target_uid)
            if target is not None and target.blocker_uid == self.uid:
                target.blocker_uid = None
            self.target_uid = None

        def apply_damage(self, amount):
            self.hp -= max(1.0, amount)

        def update(self, game, dt):
            if self.hp <= 0:
                return
            self.age += dt
            self.attack_cd -= dt
            self.attack_anim = max(0.0, self.attack_anim - dt)
            gx, gy = self.guard_point(game)
            tower = self.tower
            scale = getattr(tower, "world_scale", 1.0)
            melee_range = self.MELEE_RANGE * scale
            leash = tower.barracks_leash()
            inside_leash = td_point_in_radius(tower.x, tower.y, self.x, self.y, leash)
            reach = leash + melee_range

            target = game.enemy_by_uid(self.target_uid)
            if (not inside_leash or target is None or target.hp <= 0 or target.reached_gate or
                    target.is_flying or not target.blockable or
                    not td_point_in_radius(gx, gy, target.x, target.y, self.CHASE_RADIUS * scale) or
                    not td_point_in_radius(tower.x, tower.y, target.x, target.y, reach) or
                    target.blocker_uid not in (None, self.uid)):
                self.release_target(game)
                target = None

            if target is None and inside_leash:
                target = game.blockable_enemy_near(gx, gy, self.DETECT_RADIUS * scale, self.uid,
                    tower.x, tower.y, reach)
                if target is not None:
                    self.target_uid = target.uid

            tx, ty = (target.x, target.y) if target is not None else (gx, gy)

            dx = tx - self.x
            dy = ty - self.y
            dist = math.hypot(dx, dy)
            if dist > 0.001:
                self.facing_x = dx / dist
                self.facing_y = dy / dist

            stop_distance = 58 * scale if target is not None else 3
            if dist > stop_distance:
                guard_speed = 185.0 * scale * (1.2 if td_reward_equipped("elite_guard") else 1.0)
                step = min(dist - stop_distance, guard_speed * dt)
                next_x, next_y = self.x + dx / dist * step, self.y + dy / dist * step
                if inside_leash:
                    next_x, next_y = td_limit_to_radius(tower.x, tower.y, next_x, next_y, leash)
                self.x, self.y = next_x, next_y

            if target is not None and td_point_in_radius(self.x, self.y, target.x, target.y, melee_range):
                if target.blocker_uid is None:
                    target.blocker_uid = self.uid
                if target.blocker_uid != self.uid:
                    self.release_target(game)
                    return

            if target is not None and td_point_in_radius(self.x, self.y, target.x, target.y, melee_range) and self.attack_cd <= 0:
                damage = self.tower.damage()
                target.apply_damage(damage, pierce=self.tower.level >= 3)
                td_play_sfx("sword_slash", "td_weapon", cooldown=0.075, volume=0.66)
                game.add_effect(target.x - 8, target.y - 18, "X", "#bfe6ff", 54, image="td_effect_slash", life=0.44, zoom=0.72)
                number_offset = [-36, -12, 12, 36][self.index % 4]
                game.add_effect(target.x + number_offset, target.y - 76, "-%d" % int(damage), "#eaf7ff", 27, life=0.64)
                self.attack_cd = max(0.48, 0.80 - min(self.tower.level, 3) * 0.08)
                self.attack_anim = 0.16

    class TDOrcAlly(object):
        """Chapter-25 half-orc volunteers who run out from the gate to intercept him."""
        def __init__(self, uid, index, start_x, start_y, batch_number=1, giant=False):
            self.uid = uid
            self.index = index
            self.batch_number = max(1, min(3, int(batch_number)))
            self.batch_total_ratio = self.batch_number * 0.01
            self.strike_ratio = self.batch_total_ratio / float((5, 6, 5)[self.batch_number - 1])
            self.batch_damage_applied = False
            self.kind = "orc_colossus" if giant else ("orc_raider", "orc_boar_rider", "orc_shaman")[index % 3]
            data = TDEnemy.DATA[self.kind]
            self.image = data["image"]
            self.zoom = data["zoom"]
            self.x = float(start_x - index * 26)
            self.y = float(start_y + [-78, -42, -12, 20, 52, 82][index % 6])
            # Raiders fall to two sweeps; shamans and armored riders withstand
            # a third. This keeps the reinforcement scene brief but readable.
            self.max_hp = {
                "orc_raider": 370.0,
                "orc_shaman": 430.0,
                "orc_boar_rider": 555.0,
                "orc_colossus": 925.0,
            }[self.kind]
            self.hp = self.max_hp
            self.target_uid = None
            self.attack_cd = 0.0
            self.attack_anim = 0.0
            self.age = 0.0
            self.facing_x = 1.0

        @property
        def render_x(self):
            return self.x + (9.0 if self.attack_anim > 0.0 else 0.0)

        @property
        def render_y(self):
            return self.y - (45 if self.kind == "orc_colossus" else 0) + math.sin(self.age * 7.0 + self.index) * 3.0

        @property
        def bar_x(self):
            return int(self.x - 35)

        @property
        def bar_y(self):
            return int(self.y - (176 if self.kind == "orc_colossus" else 88))

        def apply_damage(self, amount):
            self.hp -= max(1.0, amount)

        def update(self, game, dt):
            if self.hp <= 0:
                return
            self.age += dt
            self.attack_cd -= dt
            self.attack_anim = max(0.0, self.attack_anim - dt)
            emperor = None
            for enemy in game.enemies:
                if enemy.kind == "boss_possessed_emperor" and enemy.hp > 0:
                    emperor = enemy
                    break

            if emperor is None:
                target_x = 325.0 + (self.index % 3) * 35.0
                target_y = game.paths[0][0][1] + [-70, -35, 0, 35, 70, 10][self.index % 6]
            else:
                # Run past him, then turn and hold his front.
                # Every formation slot stays inside the emperor's 78 px attack
                # reach. The old outer slots could block him from 89 px away,
                # creating an invulnerable deadlock.
                target_x = emperor.x + 52.0 + (self.index % 3) * 6.0
                target_y = emperor.y + [-38, -22, -8, 8, 22, 38][self.index % 6]
                self.target_uid = emperor.uid

            dx = target_x - self.x
            dy = target_y - self.y
            dist = math.hypot(dx, dy)
            if dist > 5.0:
                step = min(dist, 228.0 * dt)
                self.x += dx / dist * step
                self.y += dy / dist * step

            if emperor is not None and td_distance((self.x, self.y), (emperor.x, emperor.y)) <= 112:
                if emperor.blocker_uid is None:
                    emperor.blocker_uid = self.uid
                if self.attack_cd <= 0.0:
                    damage = 0.0
                    if not self.batch_damage_applied:
                        damage = game.apply_chapter25_orc_batch_damage(
                            emperor, self.batch_number, self.strike_ratio)
                        self.batch_damage_applied = True
                    game.add_effect(emperor.x + (self.index - 2) * 8, emperor.y - 45,
                        "X", "#ffd090", 34, image="td_effect_slash", life=0.32, zoom=0.42)
                    if damage > 0.0:
                        game.add_effect(emperor.x + (self.index % 5 - 2) * 20,
                            emperor.y - 92, "-%d" % int(damage),
                            "#ffe6a3", 24, life=0.62)
                    self.attack_cd = 0.72 + (self.index % 3) * 0.08
                    self.attack_anim = 0.20

    class TDFinaleProtagonist(object):
        """The non-player-controlled Lin-Yuan used only for Chapter 25's last duel."""
        def __init__(self, uid, gate_x, gate_y):
            self.uid = uid
            self.x = float(gate_x + 42.0)
            self.y = float(gate_y)
            # The duel remains dangerous, but Lin-Yuan should finish visibly
            # wounded rather than surviving on an artificial single hit point.
            self.max_hp = 1240.0
            self.hp = self.max_hp
            self.attack_cd = 0.0
            self.attack_anim = 0.0
            self.age = 0.0
            self.target_uid = None
            self.facing_x = -1.0
            self.facing_y = 0.0
            self.zoom = 0.108
            self.duel_start_boss_hp = None
            self.duel_strikes = 0
            self.duel_strike_goal = 24

        @property
        def image(self):
            return "td_story_hero_determined" if self.attack_anim > 0.0 else "td_story_hero_neutral"

        @property
        def render_x(self):
            return self.x + self.facing_x * (16.0 if self.attack_anim > 0.0 else 0.0)

        @property
        def render_y(self):
            return self.y + math.sin(self.age * 6.0) * 2.0

        @property
        def bar_x(self):
            return int(self.x - 52)

        @property
        def bar_y(self):
            return int(self.y - 124)

        def apply_damage(self, amount):
            # Lin-Yuan wins the authored duel, but every return stroke remains visible.
            self.hp = max(1.0, self.hp - max(8.0, float(amount) * 0.125))

        def update(self, game, emperor, dt):
            self.age += dt
            self.attack_cd -= dt
            self.attack_anim = max(0.0, self.attack_anim - dt)
            if emperor is None or emperor.hp <= 0.0:
                return

            self.target_uid = emperor.uid
            dx = emperor.x - self.x
            dy = emperor.y - self.y
            dist = math.hypot(dx, dy)
            if dist > 0.001:
                self.facing_x = dx / dist
                self.facing_y = dy / dist

            # He is visibly born at the gate, walks onto the straight road, then
            # locks the emperor in place like every other person in this battle.
            if dist > 72.0:
                step = min(dist - 72.0, 236.0 * dt)
                self.x += dx / dist * step
                self.y += dy / dist * step
                return

            emperor.blocker_uid = self.uid
            emperor.finale_vulnerable = True
            if self.attack_cd <= 0.0:
                if self.duel_start_boss_hp is None:
                    self.duel_start_boss_hp = float(emperor.hp)
                damage = self.duel_start_boss_hp / float(self.duel_strike_goal)
                emperor.hp = max(0.0, emperor.hp - damage)
                self.duel_strikes += 1
                self.attack_cd = 0.92
                self.attack_anim = 0.40
                td_play_sfx("sword_slash", "td_weapon", cooldown=0.075, volume=0.98)
                game.add_effect(emperor.x - 22, emperor.y - 30, "X", "#d9efff", 72,
                    image="td_effect_slash", life=0.46, zoom=1.02)
                game.add_effect(emperor.x + 18, emperor.y - 8, "X", "#80bfff", 54,
                    image="td_effect_slash", life=0.34, zoom=0.74)
                game.add_effect(emperor.x, emperor.y - 112, "-%d" % int(damage),
                    "#edf7ff", 29, life=0.68)
                game.message = _("九霄臨淵與附身先帝正面交鋒；必須真正擊倒對方，本關才會結束。")
                if self.duel_strikes >= self.duel_strike_goal or emperor.hp <= 0.0:
                    emperor.hp = 0.0
                    emperor.blocker_uid = self.uid
                    game.finale_phase = "father_falling"
                    game.finale_finish_timer = 1.8
                    game.message = _("最後一擊斬碎魔魂。九霄鎮嶽的身體終於停止揮刀。")
                    td_set_victory_music(fanfare=True)
                    td_play_sfx("enemy_die", "td_impact", cooldown=0.08, volume=0.88)

    class TDHero(object):
        """A recruited boss the player can reposition throughout a battle."""
        MELEE_RANGE = 82.0
        world_scale = 1.0

        def __init__(self, uid, boss_key, x, y, world_scale=1.0):
            self.uid = uid
            self.boss_key = boss_key
            self.data = TD_BOSS_ROSTER[boss_key]
            self.world_scale = world_scale
            self.x = float(x)
            self.y = float(y)
            self.dest_x = float(x)
            self.dest_y = float(y)
            self.target_uid = None
            self.secondary_target_uid = None
            self.combo_target_uid = None
            self.combo_timer = 0.0
            self.attack_cd = 0.0
            self.attack_anim = 0.0
            self.age = 0.0
            self.respawn_timer = 0.0
            self.alive = True
            self.defense_multiplier = 1.0
            self.max_hp = 1.0
            self.hp = 1.0
            self.refresh_stats(None, full_heal=True)

        @property
        def name(self):
            return self.data["name"]

        @property
        def image(self):
            attack_images = self.data.get("attack_images", ())
            if len(attack_images) >= 2 and self.attack_anim > 0.0:
                return attack_images[0] if self.attack_anim > 0.18 else attack_images[1]
            return self.data["image"]

        @property
        def idle_zoom(self):
            return self.data["zoom"] * self.world_scale

        @property
        def zoom(self):
            if self.boss_key == "desert_princess" and self.attack_anim > 0.0:
                # Her first attack frame is a landscape canvas while the idle and
                # second frames are portrait canvases. Compensate their visible
                # figure heights so the princess does not pulse smaller on every hit.
                return self.idle_zoom * (1.78 if self.attack_anim > 0.18 else 1.10)
            return self.idle_zoom

        @property
        def bob_y(self):
            return self.y + math.sin(self.age * 6.5 + self.uid) * 3.0 * self.world_scale

        @property
        def render_x(self):
            return self.x + (6.0 * self.world_scale if self.attack_anim > 0 else 0.0)

        @property
        def render_y(self):
            return self.bob_y

        @property
        def bar_x(self):
            return int(self.x - 48 * self.world_scale)

        @property
        def bar_y(self):
            return int(self.y - 118 * self.world_scale)

        def level(self):
            return max(1, td_boss_levels.get(self.boss_key, 1))

        def chapter25_strike_ratio(self):
            """Lv.1 deals 4%; each upgrade follows the normal +12% growth."""
            return min(0.10, 0.04 * (1.0 + (self.level() - 1) * 0.12))

        def magic_multiplier(self, game):
            return game.hero_magic_multiplier() if game is not None else 1.0

        def base_soldier_hp(self):
            return (62 + 3 * 22) * td_meta_power(td_meta_barracks)

        def refresh_stats(self, game, full_heal=False):
            old_max = self.max_hp
            self.defense_multiplier = self.magic_multiplier(game)
            growth = 1.0 + (self.level() - 1) * 0.16
            self.max_hp = self.base_soldier_hp() * self.data["hp_factor"] * growth
            if self.boss_key == "crown_prince" and td_gear_equipped("armor"):
                self.max_hp *= 1.0 + td_endless_gear.get("armor", 0) * 0.12
            if self.boss_key == "crown_prince" and td_gear_equipped("faith"):
                self.max_hp *= 1.10
            if full_heal:
                self.hp = float(self.max_hp)
            elif self.max_hp > old_max:
                self.hp += self.max_hp - old_max
            else:
                self.hp = min(self.hp, self.max_hp)

        def damage(self, game):
            base = (5 + 3 * 2) * td_meta_power(td_meta_barracks) * self.data["damage_factor"]
            value = base * (1.0 + (self.level() - 1) * 0.12) * self.magic_multiplier(game)
            if self.boss_key == "crown_prince" and td_gear_equipped("sword"):
                value *= 1.0 + td_endless_gear.get("sword", 0) * 0.10
            if self.boss_key == "crown_prince" and td_gear_equipped("faith"):
                value *= 1.10
            return value

        def warlord_base_damage(self, game):
            """Shared baseline used by the princess's explicit 0.8 + 0.6 combo."""
            base = (5 + 3 * 2) * td_meta_power(td_meta_barracks)
            return base * (1.0 + (self.level() - 1) * 0.12) * self.magic_multiplier(game)

        def move_speed(self, game):
            value = self.data["speed"] * self.magic_multiplier(game) * self.world_scale
            if self.boss_key == "crown_prince" and td_gear_equipped("boots"):
                value *= 1.0 + td_endless_gear.get("boots", 0) * 0.06
            return value

        def attack_range(self):
            return self.data["range"] * self.world_scale

        def command(self, x, y, game):
            if game.hero_autonomous and self is game.hero:
                return
            if not self.alive:
                game.message = _("%s正在復活，還要 %.1f 秒。") % (self.name, self.respawn_timer)
                return
            self.dest_x = max(70.0, min(1845.0, float(x)))
            self.dest_y = max(100.0, min(1010.0, float(y)))
            self.release_target(game)
            game.message = _("%s移動到新位置，會自動迎擊範圍內的地面敵人。") % self.name

        def release_target(self, game):
            for uid in (self.target_uid, self.secondary_target_uid):
                target = game.enemy_by_uid(uid)
                if target is not None and target.blocker_uid == self.uid:
                    target.blocker_uid = None
            self.target_uid = None
            self.secondary_target_uid = None
            self.combo_target_uid = None
            self.combo_timer = 0.0

        def can_engage(self, target, detect_radius, garrison=None):
            return (target is not None and target.hp > 0.0 and not target.reached_gate
                and target.blockable and target.blocker_uid in (None, self.uid)
                and (self.boss_key != "shadow_general" or not target.is_flying)
                and td_point_in_radius(self.dest_x, self.dest_y, target.x, target.y, detect_radius)
                and (garrison is None or td_point_in_radius(
                    garrison.x, garrison.y, target.x, target.y,
                    garrison.barracks_leash() + self.MELEE_RANGE * self.world_scale)))

        def valid_target(self, game, uid, garrison=None):
            target = game.enemy_by_uid(uid)
            return target if self.can_engage(target, self.attack_range() + 135 * self.world_scale, garrison) else None

        def acquire_targets(self, game, garrison=None):
            old_primary = game.enemy_by_uid(self.target_uid)
            old_secondary = game.enemy_by_uid(self.secondary_target_uid)
            primary = self.valid_target(game, self.target_uid, garrison)
            secondary = self.valid_target(game, self.secondary_target_uid, garrison)
            if primary is None and old_primary is not None and old_primary.blocker_uid == self.uid:
                old_primary.blocker_uid = None
            if secondary is None and old_secondary is not None and old_secondary.blocker_uid == self.uid:
                old_secondary.blocker_uid = None
            if primary is None:
                self.target_uid = None
            if secondary is None:
                self.secondary_target_uid = None
            if primary is None and secondary is not None:
                primary = secondary
                self.target_uid = secondary.uid
                self.secondary_target_uid = None
                secondary = None

            wanted = max(1, int(self.data.get("target_count", 1)))
            detect_radius = self.attack_range()
            candidates = [enemy for enemy in game.enemies if self.can_engage(enemy, detect_radius, garrison)]
            candidates.sort(key=lambda enemy: (td_distance((enemy.x, enemy.y), (self.dest_x, self.dest_y)), -enemy.progress()))

            if primary is None and candidates:
                primary = candidates.pop(0)
                self.target_uid = primary.uid
            if wanted >= 2 and secondary is None:
                for candidate in candidates:
                    if primary is None or candidate.uid != primary.uid:
                        secondary = candidate
                        self.secondary_target_uid = candidate.uid
                        break
            if wanted < 2 and secondary is not None:
                if secondary.blocker_uid == self.uid:
                    secondary.blocker_uid = None
                secondary = None
                self.secondary_target_uid = None
            return primary, secondary

        def add_attack_effect(self, game, target, damage, phase=1):
            colors = {
                "warlord": ("#ffe0a0", "#fff3c4"),
                "desert_princess": (("#ffb36b", "#fff0bc") if phase == 1 else ("#ff6f88", "#ffd2df")),
                "shadow_general": ("#bc8cff", "#eadcff"),
                "elizabeth": (("#ff5977", "#ffd4dc") if phase == 1 else ("#c82455", "#ffadbf")),
            }
            slash_color, number_color = colors.get(self.boss_key, ("#ffe5a0", "#fff3c4"))
            direction = -18 if phase == 1 else 18
            game.add_effect(target.x + direction, target.y - 20, "X", slash_color, 56,
                image="td_effect_slash", life=0.44, zoom=0.78)
            game.add_effect(target.x - direction, target.y - 10, "X", slash_color, 44,
                image="td_effect_slash", life=0.34, zoom=0.52)
            game.add_effect(target.x, target.y - 78, "-%d" % int(damage), number_color, 27, life=0.68)

        def shadow_sword_aura_targets(self, game, target, length=360.0, half_width=62.0):
            """Ground targets inside Yàn-Rèn's finite forward sword-aura corridor."""
            length *= self.world_scale
            half_width *= self.world_scale
            dx = target.x - self.x
            dy = target.y - self.y
            magnitude = math.hypot(dx, dy)
            if magnitude <= 0.001:
                dx, dy, magnitude = 1.0, 0.0, 1.0
            ux, uy = dx / magnitude, dy / magnitude
            hits = []
            for enemy in game.enemies:
                if enemy.hp <= 0 or enemy.is_flying:
                    continue
                rx, ry = enemy.x - self.x, enemy.y - self.y
                forward = rx * ux + ry * uy
                sideways = abs(rx * uy - ry * ux)
                if 0.0 <= forward <= length + 0.000001 and sideways <= half_width + 0.000001:
                    hits.append((forward, enemy))
            hits.sort(key=lambda pair: pair[0])
            return ux, uy, [enemy for forward, enemy in hits]

        def unleash_shadow_sword_aura(self, game, target, damage):
            ux, uy, targets = self.shadow_sword_aura_targets(game, target)
            for enemy in targets:
                enemy.apply_damage(damage, pierce=True)
                game.add_effect(enemy.x, enemy.y - 78, "-%d" % int(damage), "#eadcff", 27, life=0.72)
            # Three brief slashes make the finite direction and reach legible;
            # this is a ground shockwave, never a flying transformation.
            scale = self.world_scale
            for distance, size, zoom in ((92, 48, 0.62), (205, 56, 0.76), (322, 64, 0.90)):
                game.add_effect(self.x + ux * distance * scale, self.y + (uy * distance - 24) * scale,
                    "X", "#ad77ff", size, image="td_effect_slash", life=0.48, zoom=zoom * scale)
            self.attack_anim = 0.42
            game.message = _("%s斬出一道劍魔之氣，貫穿前方地面敵軍！") % self.name
            return targets

        def apply_damage(self, amount):
            # All magic tower levels compound the hero's defense as well.
            self.hp -= max(1.0, amount / self.defense_multiplier)

        def fall(self, game):
            self.release_target(game)
            self.alive = False
            self.respawn_timer = 0.0 if game.chapter == 25 and self is game.hero else 30.0
            self.hp = 0.0
            self.attack_anim = 0.0
            self.combo_timer = 0.0
            self.combo_target_uid = None
            game.hero_selected = False
            if game.chapter == 25 and self is game.hero:
                game.message = _("%s重傷，已無法繼續迎戰；本關不再復活。") % self.name
            else:
                game.message = _("%s倒下，進入虛弱狀態；30 秒後復活。") % self.name
            td_play_sfx("soldier_die", "td_impact", cooldown=0.10, volume=0.88)

        def update(self, game, dt):
            self.age += dt
            self.refresh_stats(game)
            if self.alive and self.hp <= 0:
                self.fall(game)
            if not self.alive:
                if game.chapter == 25 and self is game.hero:
                    self.respawn_timer = 0.0
                    return
                self.respawn_timer = max(0.0, self.respawn_timer - dt)
                if self.respawn_timer <= 0:
                    self.alive = True
                    self.refresh_stats(game, full_heal=True)
                    game.add_effect(self.x, self.y, "*", "#fff0a0", 70, image="td_effect_spawn", life=1.0, zoom=1.3)
                    game.message = _("%s已復活，可以再次點選調動。") % self.name
                    td_play_sfx("soldier_spawn", "td_event", cooldown=0.10, volume=0.90)
                return

            if game.chapter == 25 and self is game.hero:
                if game.finale_phase != "shadow":
                    self.release_target(game)
                    self.attack_anim = 0.0
                    if game.finale_phase in ("waiting", "orc"):
                        gate_x, gate_y = game.paths[0][-1]
                        self.x = self.dest_x = float(gate_x - 70)
                        self.y = self.dest_y = float(gate_y + 100)
                    return
                emperor = game.chapter25_emperor()
                if emperor is not None:
                    self.dest_x, self.dest_y = emperor.x, emperor.y

            self.attack_cd -= dt
            self.attack_anim = max(0.0, self.attack_anim - dt)
            garrison = None
            retreat_to_garrison = False
            garrison_site_key = getattr(self, "garrison_site_key", None)
            if garrison_site_key is not None:
                site = game.site_by_key(garrison_site_key)
                if site is None or site.tower is None or site.tower.kind != "barracks":
                    self.release_target(game)
                    return
                garrison = site.tower
                retreat_to_garrison = not td_point_in_radius(garrison.x, garrison.y, self.x, self.y, garrison.barracks_leash())
                if retreat_to_garrison:
                    self.release_target(game)

            if self.combo_timer > 0.0:
                old_combo_timer = self.combo_timer
                self.combo_timer = max(0.0, self.combo_timer - dt)
                if old_combo_timer > 0.0 and self.combo_timer <= 0.0:
                    combo_target = self.valid_target(game, self.combo_target_uid, garrison)
                    if (combo_target is not None and combo_target.uid != self.target_uid and
                            td_point_in_radius(self.x, self.y, combo_target.x, combo_target.y, 104 * self.world_scale)):
                        combo_damage = self.warlord_base_damage(game) * 0.6
                        combo_target.apply_damage(combo_damage, pierce=True)
                        self.add_attack_effect(game, combo_target, combo_damage, phase=2)
                        td_play_sfx("sword_slash", "td_weapon", cooldown=0.075, volume=0.94)
                    self.combo_target_uid = None

            target, secondary = (None, None) if retreat_to_garrison else self.acquire_targets(game, garrison)

            tx, ty = (target.x, target.y) if target is not None else (self.dest_x, self.dest_y)
            dx = tx - self.x
            dy = ty - self.y
            dist = math.hypot(dx, dy)
            stop = (64 if target is not None else 4) * self.world_scale
            if dist > stop and dist > 0.001:
                step = min(dist - stop, self.move_speed(game) * dt)
                next_x, next_y = self.x + dx / dist * step, self.y + dy / dist * step
                if garrison is not None and not retreat_to_garrison:
                    next_x, next_y = td_limit_to_radius(garrison.x, garrison.y,
                        next_x, next_y, garrison.barracks_leash())
                self.x, self.y = next_x, next_y

            if target is not None and td_point_in_radius(self.x, self.y, target.x, target.y, self.MELEE_RANGE * self.world_scale):
                if target.blocker_uid is None:
                    target.blocker_uid = self.uid
                if (secondary is not None and
                        td_point_in_radius(self.x, self.y, secondary.x, secondary.y, 104 * self.world_scale) and
                        secondary.blocker_uid is None):
                    secondary.blocker_uid = self.uid
                if target.blocker_uid == self.uid and self.attack_cd <= 0:
                    finale_boss_strike = (game.chapter == 25 and
                        target.kind == "boss_possessed_emperor")
                    damage = self.warlord_base_damage(game) * 0.8 if self.boss_key == "desert_princess" else self.damage(game)
                    td_play_sfx("sword_slash", "td_weapon", cooldown=0.075, volume=0.90)
                    if finale_boss_strike:
                        damage = target.apply_chapter25_hero_damage(
                            self.chapter25_strike_ratio())
                        self.add_attack_effect(game, target, damage, phase=1)
                    elif self.boss_key == "shadow_general" and renpy.random.random() < 0.05:
                        self.unleash_shadow_sword_aura(game, target, damage)
                    else:
                        target.apply_damage(damage, pierce=True)
                        self.add_attack_effect(game, target, damage, phase=1)
                    if (self.boss_key == "desert_princess" and secondary is not None and
                            secondary.blocker_uid == self.uid and secondary.uid != target.uid):
                        self.combo_target_uid = secondary.uid
                        self.combo_timer = 0.18
                    elif (self.boss_key == "elizabeth" and secondary is not None and
                            secondary.blocker_uid == self.uid and secondary.uid != target.uid):
                        blood_damage = damage * 0.65
                        secondary.apply_damage(blood_damage, pierce=True)
                        self.add_attack_effect(game, secondary, blood_damage, phase=2)
                        self.hp = min(self.max_hp, self.hp + (damage + blood_damage) * 0.12)
                        game.add_effect(self.x, self.y - 92, _("吸血"), "#ff91ac", 22, life=0.62)
                    self.attack_cd = 0.82 if self.boss_key == "desert_princess" else 0.72
                    self.attack_anim = 0.36

    class TDElfSupport(object):
        """Yanwang Pen recovery under its original save-compatible class name."""
        def __init__(self):
            self.effect_cd = 0.0
            self.healing = False
            self.heal_feedback = {}

        def update(self, game, dt):
            if dt <= 0.0:
                return
            self.effect_cd = max(0.0, self.effect_cd - dt)
            # Older saves predate accumulated, numeric healing feedback.
            pending = getattr(self, "heal_feedback", {})
            healed = []
            for soldier in game.soldiers:
                if soldier.hp > 0 and soldier.hp < soldier.max_hp and soldier.target_uid is None and soldier.attack_anim <= 0.0:
                    before = soldier.hp
                    soldier.hp = min(float(soldier.max_hp), soldier.hp + soldier.max_hp * 0.035 * dt)
                    pending[soldier.uid] = pending.get(soldier.uid, 0.0) + soldier.hp - before
                    healed.append(soldier)
            heroes = list(game.garrison_heroes)
            if game.hero is not None:
                heroes.append(game.hero)
            for hero in heroes:
                if (hero.alive and hero.hp < hero.max_hp and hero.target_uid is None and
                        hero.attack_anim <= 0.0):
                    before = hero.hp
                    hero.hp = min(float(hero.max_hp), hero.hp + hero.max_hp * 0.025 * dt)
                    pending[hero.uid] = pending.get(hero.uid, 0.0) + hero.hp - before
                    healed.append(hero)
            self.healing = bool(healed)
            active_uids = set(target.uid for target in healed)
            self.heal_feedback = {uid: amount for uid, amount in pending.items() if uid in active_uids}
            if healed and self.effect_cd <= 0.0:
                # Defer numbers for crowded units. Pending amounts give those
                # units priority on the next pass.
                ordered = sorted(healed, key=lambda target: -self.heal_feedback.get(target.uid, 0.0))
                positions = []
                for target in ordered:
                    amount = int(self.heal_feedback[target.uid])
                    if amount < 1:
                        continue
                    x, y = target.x, target.bar_y - 28
                    if any(abs(x - other_x) < 78 and abs(y - other_y) < 40
                           for other_x, other_y in positions):
                        continue
                    game.add_effect(x, y, "+%d" % amount, "#a6ffb9", 36,
                        life=0.90, pop_in=False)
                    self.heal_feedback[target.uid] -= amount
                    positions.append((x, y))
                    if len(positions) >= 4:
                        break
                if positions:
                    self.effect_cd = 1.0

    def td_tower_label(kind):
        return td_l10n({
            "arrow": "弓箭塔",
            "barracks": "士兵營",
            "cannon": "大砲塔",
            "magic": "魔法台",
        }.get(kind, "建築"))


