# Save migration, UI actions, inventory, rewards, and management helpers.

init python:
    def td_refresh_loaded_route_geometry():
        """Move enemies from obsolete saved splines onto the current painted roads."""
        global td_game
        if td_game is None or td_game.chapter not in TD_LEVELS:
            return False
        current_level = TD_ENDLESS_LEVEL if td_game.endless_mode else TD_LEVELS[td_game.chapter]
        if td_game.chapter == 27 and td_game.map_image == TD_ROASTERY_LEGACY_LEVEL["map"]:
            current_level = TD_ROASTERY_LEGACY_LEVEL
        revision = current_level.get("route_geometry_revision", TD_ROUTE_GEOMETRY_REVISION)
        if getattr(td_game, "route_geometry_revision", 0) >= revision:
            return False

        td_game.level = current_level
        td_game.map_image = td_game.level["map"]
        td_game.paths = td_game.level["paths"]
        td_game.path_data = []
        for path in td_game.paths:
            lengths, total = td_path_lengths(path)
            td_game.path_data.append((path, lengths, total))
        td_game.path = td_game.paths[0]
        td_game.lengths = td_game.path_data[0][1]
        td_game.total = td_game.path_data[0][2]

        for enemy in list(getattr(td_game, "enemies", [])):
            path_index = max(0, min(
                int(getattr(enemy, "path_index", 0)),
                len(td_game.path_data) - 1))
            old_total = max(0.001, float(getattr(enemy, "total", 1.0)))
            progress = max(0.0, min(
                1.0, float(getattr(enemy, "distance", 0.0)) / old_total))
            path, lengths, total = td_game.path_data[path_index]
            enemy.path_index = path_index
            enemy.path = path
            enemy.lengths = lengths
            enemy.total = total
            enemy.distance = progress * total
            enemy.lane_offset = enemy.lane * current_level.get("lane_spacing", TD_LANE_OFFSET)
            enemy.apply_world_scale(current_level.get("world_scale", 1.0))
            enemy.set_path_position()

        td_game.route_geometry_revision = revision
        renpy.log("Migrated chapter %d route geometry." % td_game.chapter)
        return True

    def td_refresh_loaded_site_geometry():
        """Move obsolete build sites onto the current hand-checked layout."""
        global td_game
        if td_game is None or getattr(td_game, "chapter", None) not in (4, 18, 20, 23, 25, 26, 27, 28, 29, 30, 34):
            return False
        current_level = TD_LEVELS[td_game.chapter]
        if td_game.chapter == 27 and td_game.map_image == TD_ROASTERY_LEGACY_LEVEL["map"]:
            current_level = TD_ROASTERY_LEGACY_LEVEL
        revision = current_level.get("site_geometry_revision", TD_SITE_GEOMETRY_REVISION)
        if getattr(td_game, "site_geometry_revision", 0) >= revision:
            return False

        positions = list(current_level["sites"])
        if td_game.chapter == 4 or td_game.chapter >= 26:
            # Keep towers at surviving positions; refund all investment for
            # foundations retired by the harder layout rather than losing it.
            old_sites = list(td_game.sites)
            refunded_gold = 0
            site_key_map = {}
            relocations = current_level.get("site_relocations", {})
            old_by_position = {relocations.get((site.x, site.y), (site.x, site.y)): site for site in old_sites}
            scale = current_level.get("world_scale", 1.0)
            td_game.sites = [TDBuildSite(i, x, y, world_scale=scale) for i, (x, y) in enumerate(positions)]
            for site in td_game.sites:
                previous = old_by_position.get((site.x, site.y))
                if previous is not None and previous.tower is not None:
                    site_key_map[previous.key] = site.key
                    site.tower = previous.tower
                    site.tower.site_key = site.key
                    site.tower.world_scale = scale
                    site.tower.x, site.tower.y = site.x, site.y
                    if site.tower.kind == "barracks":
                        tower = site.tower
                        if getattr(tower, "rally_x", None) is not None and getattr(tower, "rally_y", None) is not None:
                            tower.rally_x, tower.rally_y = td_limit_to_radius(tower.x, tower.y,
                                tower.rally_x, tower.rally_y, tower.attack_range())
            for old_site in old_sites:
                if old_site.tower is not None and old_site.key not in site_key_map:
                    tower = old_site.tower
                    refund = tower.build_cost()
                    probe = TDTower(tower.kind, old_site)
                    for level in range(1, tower.level):
                        probe.level = level
                        refund += probe.upgrade_cost()
                    td_game.gold += refund
                    refunded_gold += refund
            # Site numbers change when foundations are removed. Rebind living
            # defenders and refill timers before syncing, so a retired site's
            # old key cannot steal a surviving soldier or heal its commander.
            surviving_towers = [site.tower for site in td_game.sites if site.tower is not None]
            surviving_soldiers = []
            for soldier in td_game.soldiers:
                if soldier.tower in surviving_towers:
                    surviving_soldiers.append(soldier)
                else:
                    soldier.release_target(td_game)
            td_game.soldiers = surviving_soldiers
            td_game.soldier_respawns = {
                (site_key_map[old_key], index): remaining
                for (old_key, index), remaining in td_game.soldier_respawns.items()
                if old_key in site_key_map
            }
            surviving_commanders = []
            for commander in td_game.garrison_heroes:
                old_key = getattr(commander, "garrison_site_key", None)
                if old_key in site_key_map:
                    commander.garrison_site_key = site_key_map[old_key]
                    surviving_commanders.append(commander)
                else:
                    commander.release_target(td_game)
            td_game.garrison_heroes = surviving_commanders
            td_game.barracks_rally_targeting = False
            td_game.barracks_rally_site_key = None
            td_game.level = current_level
            td_game.selected_site = None
            td_game.sync_soldiers()
            td_game.sync_garrison_heroes()
            td_game.site_geometry_revision = revision
            if refunded_gold:
                td_game.message = td_ui("新版建塔點已調整；已退還取消位置的建造與升級費用：%d 金幣。", "Build sites updated. Refunded construction and upgrades at retired sites: %d gold.") % refunded_gold
            return True
        if td_game.chapter == 23 and all((site.x, site.y) in positions for site in td_game.sites):
            # A drafted layout already uses current coordinates in player-chosen order.
            td_game.site_geometry_revision = revision
            return False
        if td_game.chapter == 25:
            # Chapter 25 became the one-site finale. Preserve towers that fit.
            old_towers = [site.tower for site in getattr(td_game, "sites", [])
                if site.tower is not None]
            td_game.sites = [TDBuildSite(index, x, y)
                for index, (x, y) in enumerate(positions)]
            for site, old_tower in zip(td_game.sites, old_towers):
                site.tower = old_tower
                old_tower.site_key = site.key
                old_tower.x, old_tower.y = site.x, site.y
            td_game.selected_site = td_game.sites[0].key if td_game.sites else None
            td_game.sync_soldiers()
            td_game.sync_garrison_heroes()
            td_game.site_geometry_revision = TD_SITE_GEOMETRY_REVISION
            renpy.log("Migrated chapter %d to its corrected build-site layout." % td_game.chapter)
            return True
        for index, site in enumerate(list(getattr(td_game, "sites", []))):
            if index >= len(positions):
                break
            site.x, site.y = positions[index]
            if site.tower is not None:
                site.tower.x = site.x
                site.tower.y = site.y

        td_game.site_geometry_revision = TD_SITE_GEOMETRY_REVISION
        renpy.log("Migrated chapter %d build sites off enemy roads." % td_game.chapter)
        return True

    def td_create_game(chapter=1):
        global td_game
        if chapter not in TD_LEVELS or chapter > td_unlocked_chapter:
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
            return
        if td_chapter_stars.get(chapter, 0) > 0 and not td_has_overlord_seal():
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
            return
        td_game = TDGame(chapter)
        td_set_ambient(chapter)
        renpy.restart_interaction()

    def td_update_game(dt):
        if td_game is not None:
            if td_game.tutorial_mode and td_game.tutorial_dialogue is not None:
                return
            if td_game.boss_story_pending:
                return
            if td_game.game_speed <= 0.0:
                return
            td_game.update(dt * td_game.game_speed)

    def td_add_health_bar(layer, x, y, width, ratio, color):
        ratio = max(0.0, min(1.0, ratio))
        layer.add(Transform(
            Solid("#171b22", xysize=(width + 4, 10)),
            xpos=int(x - 2),
            ypos=int(y - 1),
        ))
        if ratio > 0:
            layer.add(Transform(
                Solid(color, xysize=(max(1, int(width * ratio)), 6)),
                xpos=int(x),
                ypos=int(y + 1),
            ))

    def td_battle_layer(st, at):
        """Redraw every moving combat object without screen-language list caching."""
        layer = Fixed()
        if td_game is None:
            return layer, TD_TICK
        lights = getattr(td_game, "market_lights", None)
        td_game.ensure_chapter25_finale_state()
        captain = getattr(td_game, "warehouse_captain", None)
        if captain is not None:
            layer.add(Transform(
                renpy.displayable("td_friendly_guard"),
                xcenter=int(captain.x), ypos=int(captain.y), yanchor=0.88,
                zoom=0.90 * captain.world_scale, xzoom=captain.facing))

        if td_game.hero is not None and td_game.hero_selected and not td_game.hero_autonomous:
            hero_radius_zoom = td_game.hero.attack_range() / TD_RANGE_ART_RADIUS
            layer.add(Transform(
                renpy.displayable("td_range_circle"),
                xcenter=int(td_game.hero.dest_x), ycenter=int(td_game.hero.dest_y), zoom=hero_radius_zoom))
            layer.add(Transform(
                Text(td_l10n("點一下設定移動目的地"), size=23, color="#ffffff",
                    outlines=[(4, "#244b78", 0, 0)]),
                xcenter=int(td_game.hero.dest_x), ycenter=int(td_game.hero.dest_y - 104)))

        for zone in td_game.tar_zones:
            layer.add(Transform(
                Text("●", size=int(zone.impact_radius * 2.25), color="#55311ecc", outlines=[(5, "#2b1a1477", 0, 0)]),
                xcenter=int(zone.x),
                ycenter=int(zone.y),
                alpha=zone.alpha,
            ))

        actors = []
        for soldier in td_game.soldiers:
            actors.append((soldier.render_y, "soldier", soldier))
        if td_game.hero is not None:
            actors.append((td_game.hero.render_y if td_game.hero.alive else td_game.hero.y,
                "hero" if td_game.hero.alive else "weakened", td_game.hero))
        for garrison_hero in td_game.garrison_heroes:
            actors.append((garrison_hero.render_y if garrison_hero.alive else garrison_hero.y,
                "garrison" if garrison_hero.alive else "weakened", garrison_hero))
        for ally in td_game.orc_allies:
            if ally.hp > 0:
                actors.append((ally.render_y, "orc_ally", ally))
        if getattr(td_game, "finale_protagonist", None) is not None:
            actors.append((td_game.finale_protagonist.render_y, "finale_protagonist", td_game.finale_protagonist))
        escort = getattr(td_game, "relief_escort", None)
        if escort is not None and escort.wagon is not None:
            actors.append((escort.wagon.y, "escort", escort.wagon))
        council = getattr(td_game, "council_escort", None)
        if council is not None:
            for cart in council.couriers.values():
                actors.append((cart.y, "escort", cart))
        skiff = getattr(td_game, "rescue_skiff", None)
        if skiff is not None:
            actors.append((skiff.y, "escort", skiff))
        for enemy in td_game.enemies:
            actors.append((enemy.y, "enemy", enemy))
        actors.sort(key=lambda item: item[0])

        for render_y, team, actor in actors:
            if team == "weakened":
                # Use each commander's idle artwork, not an attack frame or a
                # replacement prop. Deployed and garrison heroes share this style.
                layer.add(Transform(
                    renpy.displayable(actor.data["image"]),
                    xcenter=int(actor.x), ycenter=int(actor.y),
                    zoom=actor.idle_zoom, alpha=0.48,
                    matrixcolor=SaturationMatrix(0.0) * BrightnessMatrix(-0.08)))
                recovery_text = (td_l10n("重傷")
                    if td_game.chapter == 25 and actor is td_game.hero
                    else "%.1fs" % actor.respawn_timer)
                layer.add(Transform(
                    Text(recovery_text, text_align=0.5, size=21,
                        color="#cfe4ff", outlines=[(3, "#172238", 0, 0)]),
                    xcenter=int(actor.x), ycenter=int(actor.y - 82)))
            elif team == "soldier":
                layer.add(Transform(
                    renpy.displayable("td_elite_guard" if td_reward_equipped("elite_guard") else "td_friendly_guard"),
                    xcenter=int(actor.render_x),
                    ycenter=int(actor.render_y),
                    zoom=0.62 * getattr(actor.tower, "world_scale", 1.0),
                ))
                td_add_health_bar(layer, actor.bar_x, actor.bar_y, 68, actor.hp / float(actor.max_hp), "#6bbdff")
            elif team == "hero":
                if td_game.hero_autonomous:
                    # No blue/yellow control ring and no invisible click target: 魘刃
                    # is a fixed story combatant in Chapter 25.
                    layer.add(Transform(renpy.displayable(actor.image),
                        xcenter=int(actor.render_x), ycenter=int(actor.render_y), zoom=actor.zoom))
                else:
                    layer.add(Transform(
                        renpy.displayable("td_hero_control_marker"),
                        xcenter=int(actor.render_x), ycenter=int(actor.render_y + 19 * actor.world_scale),
                        zoom=(0.88 if getattr(td_game, "hero_intro_highlight", 0.0) > 0.0 else 0.68) * actor.world_scale,
                        alpha=(1.0 if getattr(td_game, "hero_intro_highlight", 0.0) > 0.0 else 0.62)))
                    hero_button = Button(
                        child=renpy.displayable(actor.image), action=Function(td_select_hero),
                        background=None, style="td_image_button", focus_mask=True)
                    layer.add(Transform(hero_button, xcenter=int(actor.render_x), ycenter=int(actor.render_y), zoom=actor.zoom))
                td_add_health_bar(layer, actor.bar_x, actor.bar_y, int(96 * actor.world_scale), actor.hp / float(actor.max_hp), "#ffd56a")
            elif team == "garrison":
                layer.add(Transform(
                    renpy.displayable(actor.image),
                    xcenter=int(actor.render_x), ycenter=int(actor.render_y), zoom=actor.zoom))
                td_add_health_bar(layer, actor.bar_x, actor.bar_y, int(96 * actor.world_scale),
                    actor.hp / float(actor.max_hp), "#f6cf72")
                layer.add(Transform(
                    Text(td_l10n("駐營"), size=17, color="#ffe8a8", outlines=[(3, "#33230d", 0, 0)]),
                    xcenter=int(actor.x), ycenter=int(actor.bar_y - 20)))
            elif team == "orc_ally":
                layer.add(Transform(
                    renpy.displayable(actor.image),
                    xcenter=int(actor.render_x), ycenter=int(actor.render_y), zoom=actor.zoom,
                    xzoom=(-1.0 if actor.kind == "orc_colossus" else 1.0)))
                td_add_health_bar(layer, actor.bar_x, actor.bar_y, 70,
                    actor.hp / float(actor.max_hp), "#8de27d")
            elif team == "finale_protagonist":
                layer.add(Transform(
                    renpy.displayable(actor.image),
                    xcenter=int(actor.render_x), ycenter=int(actor.render_y), zoom=actor.zoom))
                td_add_health_bar(layer, actor.bar_x, actor.bar_y, 104,
                    actor.hp / float(actor.max_hp), "#8ccfff")
                layer.add(Transform(
                    Text(td_l10n("九霄臨淵"), size=18, color="#e8f5ff", outlines=[(3, "#142b4a", 0, 0)]),
                    xcenter=int(actor.x), ycenter=int(actor.bar_y - 22)))
            elif team == "escort":
                actor.add_to_layer(layer)
            else:
                concealed = lights is not None and lights.conceals(actor)
                layer.add(Transform(
                    renpy.displayable(actor.render_image),
                    xcenter=int(actor.render_x),
                    ycenter=int(actor.render_y),
                    zoom=actor.zoom,
                    xzoom=getattr(actor, "sprite_xzoom", 1.0),
                    alpha=0.64 if concealed else 1.0,
                ))
                bar_width = 120 if actor.kind.startswith("boss_") or actor.kind in ("elf_sword_captain", "elf_spear_captain") else 76
                td_add_health_bar(layer, actor.bar_x, actor.bar_y, bar_width, actor.hp / float(actor.max_hp), "#62d66f")
                if concealed:
                    layer.add(Transform(Text(td_ui("藏身", "Hidden"), size=20, color="#deeaff",
                        outlines=[(3, "#17283d", 0, 0)]), xcenter=int(actor.x), ycenter=actor.bar_y - 17))
                if actor.kind == "night_seizer":
                    layer.add(Transform(Text(td_ui("截押隊", "Seizer"), size=20, color="#ffd487",
                        outlines=[(3, "#302112", 0, 0)]), xcenter=int(actor.x), ycenter=actor.bar_y - 17))
                elif actor.kind == "boat_plate_runner":
                    layer.add(Transform(Text(td_ui("船牌", "Plate"), size=20, color="#ffd487",
                        outlines=[(3, "#302112", 0, 0)]), xcenter=int(actor.x), ycenter=actor.bar_y - 17))

        for projectile in td_game.projectiles:
            layer.add(Transform(
                renpy.displayable(projectile.image),
                xcenter=int(projectile.x),
                ycenter=int(projectile.y),
                zoom=projectile.render_zoom,
                rotate=projectile.render_angle,
                rotate_pad=False,
            ))

        for meteor in td_game.meteors:
            layer.add(Transform(
                renpy.displayable("td_range_circle"),
                xcenter=int(meteor.target_x), ycenter=int(meteor.target_y),
                zoom=meteor.impact_radius / TD_RANGE_ART_RADIUS, alpha=0.52))
            layer.add(Transform(
                renpy.displayable("td_projectile_cannon"),
                xcenter=int(meteor.render_x),
                ycenter=int(meteor.render_y),
                zoom=meteor.render_zoom,
                rotate=56,
                rotate_pad=False,
            ))
            layer.add(Transform(
                Text(td_l10n("烈焰"), size=25, color="#ffb24a", outlines=[(3, "#5d1710", 0, 0)]),
                xcenter=int(meteor.target_x),
                ycenter=int(meteor.target_y - 74),
            ))

        for loot in td_game.loots:
            loot_image = (TD_LEVEL4_BLUEPRINTS[loot.chapter]["image"]
                if loot.chapter in TD_LEVEL4_BLUEPRINTS else "td_thief_drop")
            loot_button = Button(
                child=renpy.displayable(loot_image),
                action=Function(td_collect_loot, loot.uid),
                background=None,
                style="td_image_button",
                focus_mask=True,
            )
            layer.add(Transform(
                loot_button,
                xcenter=int(loot.x),
                ycenter=int(loot.bob_y),
                zoom=0.88,
            ))
            if loot.blueprint is not None:
                layer.add(Transform(
                    Text(td_l10n("點擊拾取：%s") % td_l10n(loot.blueprint_name), size=23, color="#fff2a8", outlines=[(3, "#281b10", 0, 0)]),
                    xcenter=int(loot.x),
                    ycenter=int(loot.bob_y - 72),
                ))

        for effect in td_game.effects:
            if effect.image is not None:
                displayable = renpy.displayable(effect.image)
            else:
                displayable = Text(
                    effect.glyph,
                    size=effect.size,
                    color=effect.color,
                    outlines=[(2, "#111722", 0, 0)],
                )
            layer.add(Transform(
                displayable,
                xcenter=int(effect.x),
                ycenter=int(effect.render_y),
                zoom=effect.render_zoom,
                alpha=effect.alpha,
            ))

        return layer, TD_TICK

    def td_select_site(key):
        if td_game is not None:
            td_game.select_site(key)
            renpy.restart_interaction()

    def td_clear_selection():
        if td_game is not None:
            td_game.clear_selection()
            renpy.restart_interaction()

    def td_select_hero():
        if (td_game is not None and td_game.hero is not None and td_game.hero.alive and
                not td_game.hero_autonomous):
            td_game.hero_selected = not td_game.hero_selected
            td_game.inferno_targeting = False
            td_game.barracks_rally_targeting = False
            td_game.barracks_rally_site_key = None
            td_game.selected_site = None
            td_game.message = _("已選取%s：再點地圖上的目的地。") % td_game.hero.name
            renpy.restart_interaction()

    def td_command_hero():
        if (td_game is not None and td_game.hero is not None and
                td_game.hero_selected and not td_game.hero_autonomous):
            x, y = renpy.get_mouse_pos()
            td_game.hero.command(x, y, td_game)
            td_game.hero_selected = False
            renpy.restart_interaction()

    def td_select_barracks_rally():
        if td_game is not None:
            td_game.select_barracks_rally()
            renpy.restart_interaction()

    def td_command_barracks_rally():
        if td_game is not None and td_game.barracks_rally_targeting:
            x, y = renpy.get_mouse_pos()
            td_game.command_barracks_rally(x, y)
            renpy.restart_interaction()

    def td_clear_barracks_rally():
        if td_game is not None:
            td_game.clear_barracks_rally()
            renpy.restart_interaction()

    def td_select_inferno():
        if td_game is not None:
            td_game.select_inferno()
            renpy.restart_interaction()

    def td_build_tower(kind):
        if td_game is not None:
            td_game.build_tower(kind)
            renpy.restart_interaction()

    def td_upgrade_selected():
        if td_game is not None:
            td_game.upgrade_selected()
            renpy.restart_interaction()

    def td_choose_specialization(specialization):
        if td_game is not None:
            td_game.choose_specialization(specialization)
            renpy.restart_interaction()

    def td_sell_selected():
        if td_game is not None:
            td_game.sell_selected()
            renpy.restart_interaction()

    def td_start_wave():
        if td_game is not None:
            td_game.start_wave()
            renpy.restart_interaction()

    def td_tutorial_continue():
        if td_game is not None:
            td_game.tutorial_continue()
            renpy.restart_interaction()

    def td_reveal_tutorial_text():
        if td_game is not None and td_game.tutorial_dialogue is not None:
            td_game.tutorial_text_revealed = True
            renpy.restart_interaction()

    def td_tutorial_dialogue_click():
        if td_game is None or td_game.tutorial_dialogue is None:
            return
        td_game.tutorial_continue()
        renpy.restart_interaction()

    def td_reveal_guide_text():
        if td_game is not None and td_game.guide_lines:
            td_game.guide_text_revealed = True
            renpy.restart_interaction()

    def td_guide_dialogue_click():
        if td_game is None or not td_game.guide_lines:
            return
        td_game.advance_guide()
        renpy.restart_interaction()

    def td_set_game_speed(speed):
        if td_game is None:
            return
        speed = float(speed)
        if speed not in (0.0, 1.0, 2.0, 4.0):
            return
        td_game.game_speed = speed
        if speed <= 0.0:
            td_game.message = _("遊戲已暫停。可建造、升級或直接切換其他速度。")
        else:
            td_game.message = _("遊戲速度已切換為 %g 倍。") % speed
        td_play_sfx("ui_click", "td_ui", cooldown=0.04, volume=0.66)
        renpy.restart_interaction()

    def td_collect_loot(uid):
        if td_game is not None:
            td_game.collect_loot(uid)
            renpy.restart_interaction()

    def td_accept_boss_story():
        if td_game is not None:
            td_game.accept_boss_story()
            renpy.restart_interaction()

    def td_advance_boss_story():
        if td_game is not None:
            td_game.advance_boss_story()
            renpy.restart_interaction()

    def td_reveal_boss_story_text():
        if td_game is not None and td_game.boss_story_pending:
            td_game.boss_story_text_revealed = True
            renpy.restart_interaction()

    def td_boss_story_click():
        if td_game is None or not td_game.boss_story_pending:
            return
        td_game.advance_boss_story()
        renpy.restart_interaction()

    def td_play_back():
        td_play_sfx("ui_back", "td_ui", cooldown=0.04, volume=0.76)

    def td_meta_level(kind):
        return {
            "arrow": td_meta_arrow, "barracks": td_meta_barracks,
            "cannon": td_meta_cannon, "magic": td_meta_magic,
        }.get(kind, 0)

    def td_meta_power(level):
        return 1.1 ** max(0, int(level))

    def td_meta_cost(kind):
        level = td_meta_level(kind)
        base = {"arrow": 5, "barracks": 5, "magic": 7, "cannon": 8}.get(kind, 6)
        return int(math.ceil(base * math.pow(1.8, level)))

    def td_meta_stat_text(kind):
        level = td_meta_level(kind)
        current, improved = td_meta_power(level) * 100, td_meta_power(level + 1) * 100
        if kind == "barracks":
            return td_ui("生命與攻擊 %.1f%% → %.1f%%（武將同步受益）",
                "Health and attack %.1f%% → %.1f%% (includes heroes)") % (current, improved)
        return td_ui("攻擊 %.1f%% → %.1f%%", "Attack %.1f%% → %.1f%%") % (current, improved)

    def td_tower_upgrade_preview(tower):
        preview = TDTower.__new__(TDTower)
        preview.__dict__.update(tower.__dict__)
        preview.level = min(4, tower.level + 1)
        return preview.stat_text()

    def td_specialization_stat_text(tower, specialization):
        preview = TDTower.__new__(TDTower)
        preview.__dict__.update(tower.__dict__)
        preview.level = 3
        preview.specialization = specialization
        return preview.stat_text()

    def td_upgrade_meta(kind):
        global td_meta_gold, td_meta_arrow, td_meta_barracks, td_meta_cannon, td_meta_magic
        if kind == "magic" and not td_blueprint_magic:
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
            return
        if kind == "cannon" and not td_blueprint_cannon:
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
            return
        cost = td_meta_cost(kind)
        if td_meta_gold < cost:
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
            return
        td_meta_gold -= cost
        if kind == "arrow":
            td_meta_arrow += 1
        elif kind == "barracks":
            td_meta_barracks += 1
        elif kind == "cannon":
            td_meta_cannon += 1
        elif kind == "magic":
            td_meta_magic += 1
        td_play_sfx("upgrade", "td_event", cooldown=0.08, volume=0.82)
        renpy.restart_interaction()

    def td_use_blacksmith_hearts():
        """Consume three Forge Hearts to permanently reinforce the gate."""
        # Read and write the Ren'Py store explicitly. Language changes can
        # recreate Python contexts, while the store remains the save authority.
        if renpy.store.td_blacksmith_hearts < 3:
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
            return False
        renpy.store.td_blacksmith_hearts -= 3
        renpy.store.td_gate_reinforcement += 1
        td_play_sfx("upgrade", "td_event", cooldown=0.08, volume=0.92)
        renpy.restart_interaction()
        return True

    def td_reinforce_gate():
        """Workshop action: keep the screen open after success or failure."""
        # A non-None result from a Ren'Py Function action ends the interaction.
        # Do not pass the backend's boolean result back to the menu action.
        td_use_blacksmith_hearts()

    def td_total_stars():
        return sum(td_chapter_stars.values())

    def td_mark_item_new(key):
        """Keep a reward highlighted until the player opens that exact item."""
        if key and td_item_owned(key) and key not in td_unread_item_keys:
            td_unread_item_keys.append(key)

    def td_item_is_new(key):
        return bool(key in td_unread_item_keys and td_item_owned(key))

    def td_has_new_items():
        return any(td_item_is_new(key) for key in tuple(td_unread_item_keys))

    def td_mark_item_seen(key):
        while key in td_unread_item_keys:
            td_unread_item_keys.remove(key)

    def td_item_category(key):
        """Player-facing inventory class used by both the box and reward reveal."""
        if td_item_is_equippable(key):
            return _("裝備")
        if td_level4_blueprint_chapter(key) is not None:
            return _("消耗道具・四階圖紙")
        if key in ("magic_blueprint", "cannon_blueprint"):
            return _("關鍵道具・製作圖紙")
        if key == "blacksmith_heart":
            return _("強化素材")
        return _("關鍵道具")

    def td_item_quantity(key):
        if key == "blacksmith_heart":
            return max(0, int(td_blacksmith_hearts))
        if key in ("sword", "armor", "boots"):
            return max(0, int(td_endless_gear.get(key, 0)))
        return 1 if td_item_owned(key) else 0

    def td_item_symbol(key):
        return {
            "overlord_seal": _("令"),
            "endless_permit": "∞",
            "blacksmith_heart": "♥",
        }.get(key, _("道具"))

    def td_announce_item_acquired(key, amount=1):
        """Queue a modal reward card. Multiple rewards are revealed one at a time."""
        if not key or not td_item_owned(key):
            return False
        try:
            amount = max(1, int(amount))
        except (TypeError, ValueError):
            amount = 1
        was_empty = not td_item_acquired_queue
        td_mark_item_new(key)
        td_item_acquired_queue.append({"key": key, "amount": amount})
        if was_empty:
            td_play_sfx("item_acquired", "td_reward", cooldown=0.05, volume=0.95)
        renpy.show_screen("td_item_acquired_popup")
        renpy.restart_interaction()
        return True

    def td_dismiss_item_acquired():
        if td_item_acquired_queue:
            td_item_acquired_queue.pop(0)
        if td_item_acquired_queue:
            # Recreate the screen so every queued reward gets its own complete
            # card and entrance animation instead of reusing the old widgets.
            renpy.hide_screen("td_item_acquired_popup")
            renpy.show_screen("td_item_acquired_popup")
            td_play_sfx("item_acquired", "td_reward", cooldown=0.05, volume=0.95)
        else:
            renpy.hide_screen("td_item_acquired_popup")
        renpy.restart_interaction()

    def td_has_overlord_seal():
        # td_prologue_seen keeps older save files compatible with the new explicit seal flag.
        return bool(td_overlord_seal_unlocked or td_prologue_seen)

    def td_special_reward_unlocked(chapter):
        return {
            5: td_elite_guard_unlocked,
            10: td_inferno_unlocked,
            15: td_endless_unlocked,
            25: td_faith_heir_unlocked,
        }.get(chapter, False)

    def td_reward_equipped(key):
        owned = {
            "elite_guard": td_elite_guard_unlocked,
            "inferno": td_inferno_unlocked,
            "yanwang_pen": td_elf_princess_recruited,
        }.get(key, False)
        return bool(owned and td_equipped_rewards.get(key, False))

    def td_gear_equipped(key):
        owned = (td_faith_heir_unlocked if key == "faith" else
            td_endless_gear.get(key, 0) > 0)
        return bool(
            td_recruited_bosses.get("crown_prince", False) and
            owned and
            td_equipped_gear.get(key, False))

    def td_item_owned(key):
        blueprint_chapter = td_level4_blueprint_chapter(key)
        if blueprint_chapter is not None:
            return td_level4_blueprint_inventory.get(blueprint_chapter, False)
        if key == "magic_blueprint":
            return td_blueprint_magic
        if key == "cannon_blueprint":
            return td_blueprint_cannon
        if key == "blacksmith_heart":
            return td_blacksmith_hearts > 0
        if key == "overlord_seal":
            return td_has_overlord_seal()
        if key == "elite_guard":
            return td_elite_guard_unlocked
        if key == "inferno":
            return td_inferno_unlocked
        if key == "endless_permit":
            return td_endless_unlocked
        if key == "outer_river_contract":
            return td_chapter_stars.get(50, 0) > 0
        if key == "yanwang_pen":
            return td_elf_princess_recruited
        if key == "faith":
            return td_faith_heir_unlocked
        return td_endless_gear.get(key, 0) > 0

    def td_item_name(key):
        blueprint_chapter = td_level4_blueprint_chapter(key)
        if blueprint_chapter is not None:
            return TD_LEVEL4_BLUEPRINTS[blueprint_chapter]["name"]
        return {
            "overlord_seal": _("中正霸王令"),
            "magic_blueprint": _("魔法台製作圖紙"),
            "cannon_blueprint": _("大砲塔製作圖紙"),
            "blacksmith_heart": _("鐵匠之心"),
            "elite_guard": _("黑鋼近衛軍契"),
            "inferno": _("皇室秘技・烈焰"),
            "endless_permit": _("無盡戰線通行令"),
            "outer_river_contract": _("外河補給合約"),
            "yanwang_pen": _("閻王筆"),
            "sword": _("戰線長劍"),
            "armor": _("戰線盔甲"),
            "boots": _("戰線長靴"),
            "faith": _("人類最強的唯一繼承"),
        }.get(key, "？？？")

    def td_item_image(key):
        blueprint_chapter = td_level4_blueprint_chapter(key)
        if blueprint_chapter is not None:
            return TD_LEVEL4_BLUEPRINTS[blueprint_chapter]["image"]
        return {
            "overlord_seal": "td_item_overlord_seal",
            "magic_blueprint": "td_thief_drop",
            "cannon_blueprint": "td_thief_drop",
            "elite_guard": "td_elite_guard",
            "inferno": "td_inferno_icon",
            "endless_permit": "td_item_endless_permit",
            "outer_river_contract": "td_item_outer_river_contract",
            "yanwang_pen": "td_item_yanwang_pen",
            "sword": "td_item_sword",
            "armor": "td_item_armor",
            "boots": "td_item_boots",
            "faith": "td_item_faith_heir",
        }.get(key, None)

    def td_item_effect(key):
        blueprint_chapter = td_level4_blueprint_chapter(key)
        if blueprint_chapter is not None:
            kind = TD_LEVEL4_BLUEPRINTS[blueprint_chapter]["kind"]
            return td_ui("限定研發：%s四階。\n通關第25關，且該工坊達Lv.8。\n固定順序：兵營→弓箭→魔法→大砲。\n研發後消耗圖紙，不能改選。", "Fixed research: Tier IV %s.\nClear Stage 25; this workshop needs Lv.8.\nOrder: Barracks > Archer > Magic > Cannon.\nResearch consumes this paper; no free choice.") % td_tower_label(kind)
        if key == "overlord_seal":
            return _("可重戰已通關戰役。")
        if key == "magic_blueprint":
            return _("永久解鎖魔法台；從第 4 關起可在戰鬥中建造。")
        if key == "cannon_blueprint":
            return _("永久解鎖大砲塔；從第 5 關起可在戰鬥中建造。")
        if key == "blacksmith_heart":
            return _("每關首次取得三星可獲得 1 顆。在升級工坊消耗 3 顆，可永久使城門生命 +1。道具箱僅供查看。")
        if key == "elite_guard":
            return _("兵營守軍生命、傷害、速度與補充效率 ×1.2。")
        if key == "inferno":
            return _("戰鬥中可施放烈焰隕石。")
        if key == "endless_permit":
            return _("可進入無盡戰線。")
        if key == "outer_river_contract":
            return td_ui("第 51 關起，每場可從第 5 波調撥一次 %d 戰鬥金錢。"
                "補給供當場使用，通關時另計可帶回的收入。",
                "From Stage 51 onward, request %d battle gold once per battle, starting at wave 5. "
                "Supplies are spent locally and do not count toward take-home earnings.") % TD_RIVER_SUPPLY_AMOUNT
        if key == "yanwang_pen":
            return td_ui("裝備後，閻王筆會持續回復脫離戰鬥的守軍與武將生命。", "While equipped, the Yanwang Pen gradually restores allied defenders and commanders out of combat.")
        level = td_endless_gear.get(key, 0)
        if key == "sword":
            return td_l10n("九霄臨淵攻擊 +%d%%。") % (level * 10)
        if key == "armor":
            return td_l10n("九霄臨淵生命 +%d%%。") % (level * 12)
        if key == "boots":
            return td_l10n("九霄臨淵速度 +%d%%。") % (level * 6)
        if key == "faith":
            return _("主角專屬信仰。九霄臨淵生命與攻擊皆提高 10%。")
        return "？？？"

    def td_available_item_keys():
        # 未取得的道具完全不顯示，避免名稱、圖示與欄位數量提前爆雷。
        ordered = ["overlord_seal", "magic_blueprint", "cannon_blueprint",
            "blacksmith_heart", "elite_guard", "inferno", "endless_permit", "outer_river_contract",
            "yanwang_pen", "sword", "armor", "boots", "faith"]
        keys = [key for key in ordered if td_item_owned(key)]
        for chapter in sorted(TD_LEVEL4_BLUEPRINTS):
            if td_level4_blueprint_inventory.get(chapter, False):
                keys.append(td_level4_blueprint_item_key(chapter))
        return tuple(keys)

    def td_level4_blueprint_can_assign(chapter, kind):
        return bool(td_level4_blueprint_inventory.get(chapter, False)
            and td_blueprint_research_ready(chapter, kind))

    def td_inventory_keys(tab=None):
        """Separate usable items from equipment, then sort within that category."""
        tab = td_item_box_tab if tab is None else tab
        keys = [key for key in td_available_item_keys()
            if td_item_is_equippable(key) == (tab == "equipment")]
        if td_item_box_sort == "name":
            return tuple(sorted(keys, key=lambda key: td_l10n(td_item_name(key)).casefold()))
        rank = {"blacksmith_heart": 0, "overlord_seal": 10, "endless_permit": 11, "outer_river_contract": 12,
            "magic_blueprint": 20, "cannon_blueprint": 21,
            "sword": 0, "armor": 1, "boots": 2, "faith": 3,
            "elite_guard": 10, "inferno": 11, "yanwang_pen": 12}
        return tuple(sorted(keys, key=lambda key: (
            rank.get(key, 30), td_level4_blueprint_chapter(key) or 0)))

    def td_select_inventory_tab(tab):
        global td_item_box_tab, td_item_detail_key, td_blueprint_use_chapter
        td_item_box_tab = "equipment" if tab == "equipment" else "items"
        keys = td_inventory_keys()
        if td_item_detail_key not in keys:
            td_item_detail_key = keys[0] if keys else None
        td_blueprint_use_chapter = None
        renpy.restart_interaction()

    def td_sort_inventory(mode):
        global td_item_box_sort
        td_item_box_sort = "name" if mode == "name" else "category"
        renpy.restart_interaction()

    def td_hero_slot_label(slot):
        return {"sword": _("劍"), "armor": _("盔甲"),
            "boots": _("靴子"), "faith": _("信仰")}.get(slot, _("裝備"))

    def td_hero_slot_candidates(slot):
        return tuple(key for key in td_available_item_keys()
            if key in ("sword", "armor", "boots", "faith") and key == slot)

    def td_open_hero_slot(slot):
        if slot not in ("sword", "armor", "boots", "faith"):
            return
        if not td_recruited_bosses.get("crown_prince", False):
            return
        renpy.show_screen("td_hero_equipment_picker", slot=slot)
        renpy.restart_interaction()

    def td_begin_level4_blueprint_use(chapter):
        """Open the confirmation for this blueprint's fixed tower research."""
        global td_blueprint_use_chapter
        if (chapter not in TD_LEVEL4_BLUEPRINTS or
                not td_level4_blueprint_inventory.get(chapter, False)):
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
            return False
        td_blueprint_use_chapter = chapter
        td_play_sfx("ui_click", "td_ui", cooldown=0.04, volume=0.66)
        renpy.restart_interaction()
        return True

    def td_item_is_equippable(key):
        return key in ("elite_guard", "inferno", "yanwang_pen", "sword", "armor", "boots", "faith")

    # Screen actions must not return the backend's boolean: Ren'Py interprets
    # any non-None Function result (even False) as ending the current screen.
    def td_begin_level4_blueprint_use_action(chapter):
        td_begin_level4_blueprint_use(chapter)

    def td_use_level4_blueprint_action(chapter, kind):
        td_use_level4_blueprint(chapter, kind)

    def td_item_is_equipped(key):
        if key in ("elite_guard", "inferno", "yanwang_pen"):
            return td_reward_equipped(key)
        return td_gear_equipped(key)

    def td_can_equip_item(key):
        if not td_item_owned(key):
            return False
        if key in ("sword", "armor", "boots", "faith"):
            return td_recruited_bosses.get("crown_prince", False)
        return td_item_is_equippable(key)

    def td_toggle_item_equipped(key):
        global td_equipment_tutorial_stage, td_equipment_tutorial_seen
        if not td_can_equip_item(key):
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
            return
        if key in ("elite_guard", "inferno", "yanwang_pen"):
            td_equipped_rewards[key] = not td_equipped_rewards.get(key, False)
        elif key in ("sword", "armor", "boots", "faith"):
            td_equipped_gear[key] = not td_equipped_gear.get(key, False)
        if (td_equipment_tutorial_stage == 3 and key == td_equipment_tutorial_item and
                td_item_is_equipped(key)):
            td_equipment_tutorial_stage = 0
            td_equipment_tutorial_seen = True
        td_play_sfx("upgrade", "td_event", cooldown=0.08, volume=0.78)
        renpy.restart_interaction()

    def td_show_item_detail(key):
        global td_item_detail_key, td_equipment_tutorial_stage, td_blueprint_use_chapter
        global td_item_box_tab
        if td_equipment_tutorial_stage == 2 and key != td_equipment_tutorial_item:
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
            return
        td_item_detail_key = key
        td_item_box_tab = "equipment" if td_item_is_equippable(key) else "items"
        td_blueprint_use_chapter = None
        td_mark_item_seen(key)
        if td_equipment_tutorial_stage == 2 and key == td_equipment_tutorial_item:
            td_equipment_tutorial_stage = 3
        td_play_sfx("ui_click", "td_ui", cooldown=0.04, volume=0.66)
        renpy.restart_interaction()

    def td_begin_equipment_tutorial(key):
        global td_equipment_tutorial_stage, td_equipment_tutorial_item
        if td_equipment_tutorial_seen or not td_item_is_equippable(key):
            return
        td_equipment_tutorial_item = key
        # Chapter 25 unlocks Lin-Yuan and his faith item in the same result
        # screen. Queue the equipment lesson until the hero-menu lesson ends;
        # two spotlight masks with different holes would otherwise block both.
        td_equipment_tutorial_stage = 0 if td_hero_menu_tutorial_stage > 0 else 1

    def td_repair_tutorial_overlap():
        """Recover saves left on a menu with two mutually blocking spotlights."""
        global td_equipment_tutorial_stage
        if td_hero_menu_tutorial_stage > 0 and td_equipment_tutorial_stage > 0:
            # td_equipment_tutorial_item remains queued and is resumed when the
            # protagonist tutorial is explicitly completed.
            td_equipment_tutorial_stage = 0

    def td_open_item_box():
        global td_item_detail_key, td_equipment_tutorial_stage, td_blueprint_use_chapter
        global td_item_box_tab
        td_blueprint_use_chapter = None
        if td_equipment_tutorial_stage == 1:
            td_equipment_tutorial_stage = 2
            if td_equipment_tutorial_item is not None:
                td_item_detail_key = td_equipment_tutorial_item
        elif td_unread_item_keys:
            td_item_detail_key = td_unread_item_keys[0]
        if td_item_owned(td_item_detail_key):
            td_item_box_tab = "equipment" if td_item_is_equippable(td_item_detail_key) else "items"

    def td_grant_endless_milestone(wave, announce=True):
        if wave <= 0 or wave % 5 != 0 or td_endless_claimed_milestones.get(wave):
            return None
        key = ("sword", "armor", "boots")[(wave // 5 - 1) % 3]
        td_endless_gear[key] = td_endless_gear.get(key, 0) + 1
        td_endless_claimed_milestones[wave] = key
        if announce:
            td_announce_item_acquired(key)
        else:
            td_mark_item_new(key)
        return td_item_name(key)

    def td_special_reward_answer_is_correct(chapter):
        reward = TD_SPECIAL_REWARDS.get(chapter)
        if reward is None:
            return False
        return td_story_choice_value(reward["choice_key"]) == reward["correct"]

    def td_special_reward_status(chapter):
        reward = TD_SPECIAL_REWARDS.get(chapter)
        if reward is None:
            return None
        state = td_l10n("已取得") if td_special_reward_unlocked(chapter) else td_l10n("未取得")
        return td_ui("%s：%s", "%s: %s") % (td_l10n(reward["name"]), state)

    def td_grant_special_reward(chapter):
        global td_elite_guard_unlocked, td_inferno_unlocked, td_endless_unlocked
        global td_faith_heir_unlocked
        reward = TD_SPECIAL_REWARDS.get(chapter)
        if reward is None or not td_special_reward_answer_is_correct(chapter):
            return None
        already_unlocked = td_special_reward_unlocked(chapter)
        if chapter == 5:
            td_elite_guard_unlocked = True
        elif chapter == 10:
            td_inferno_unlocked = True
        elif chapter == 15:
            td_endless_unlocked = True
        elif chapter == 25:
            td_faith_heir_unlocked = True
        reward_key = {
            5: "elite_guard", 10: "inferno", 15: "endless_permit",
            25: "faith",
        }.get(chapter)
        if not already_unlocked and reward_key is not None:
            td_announce_item_acquired(reward_key)
        if not already_unlocked and chapter in (5, 10, 25):
            tutorial_key = {5: "elite_guard", 10: "inferno", 25: "faith"}[chapter]
            td_begin_equipment_tutorial(tutorial_key)
        return None if already_unlocked else reward["name"]

    def td_migrate_save():
        """Keep older saves moving forward when a new campaign arc is appended."""
        global td_unlocked_chapter, td_boss_levels, td_barracks_boss_slots
        global td_equipped_rewards, td_endless_gear, td_equipped_gear
        global td_faith_heir_unlocked
        global td_endless_claimed_milestones, td_item_detail_key, td_unread_item_keys
        global td_item_acquired_queue
        global td_hero_menu_tutorial_stage, td_first_chapter_menu_tutorial_stage
        global td_level4_blueprints_claimed, td_level4_blueprint_inventory
        global td_level4_tower_unlocks, td_game
        # A brief development build placed the father-son finale in chapter 30.
        # Carry that decision forward to its corrected chapter-25 key so a
        # player's reward choice is not lost after loading the save.
        if ("emperor_final_25" not in td_story_choices and
                "emperor_final_30" in td_story_choices):
            td_story_choices["emperor_final_25"] = td_story_choices["emperor_final_30"]
        last_cleared = max((stage for stage, stars in td_chapter_stars.items()
            if stage in TD_LEVELS and stars > 0), default=0)
        td_unlocked_chapter = max(td_unlocked_chapter, min(TD_LAST_CHAPTER, last_cleared + 1))
        for key in ("warlord", "desert_princess", "shadow_general", "crown_prince", "elizabeth"):
            td_boss_levels.setdefault(key, 1)
        if not isinstance(td_barracks_boss_slots, list):
            td_barracks_boss_slots = [None, None, None]
        td_barracks_boss_slots = td_engineering_garrison_order()
        if not isinstance(td_equipped_rewards, dict):
            td_equipped_rewards = {}
        for key in ("elite_guard", "inferno", "yanwang_pen"):
            td_equipped_rewards.setdefault(key, False)
        if not isinstance(td_endless_gear, dict):
            td_endless_gear = {}
        if not isinstance(td_equipped_gear, dict):
            td_equipped_gear = {}
        for key in ("sword", "armor", "boots"):
            td_endless_gear.setdefault(key, 0)
            td_equipped_gear.setdefault(key, False)
        td_equipped_gear.setdefault("faith", False)
        if not isinstance(td_endless_claimed_milestones, dict):
            td_endless_claimed_milestones = {}
        if not isinstance(td_unread_item_keys, list):
            td_unread_item_keys = []
        if not isinstance(td_item_acquired_queue, list):
            td_item_acquired_queue = []
        td_item_acquired_queue[:] = [
            entry for entry in td_item_acquired_queue
            if isinstance(entry, dict) and td_item_owned(entry.get("key"))]
        if not isinstance(td_level4_blueprints_claimed, dict):
            td_level4_blueprints_claimed = {}
        if not isinstance(td_level4_blueprint_inventory, dict):
            td_level4_blueprint_inventory = {}
        if not isinstance(td_level4_tower_unlocks, dict):
            td_level4_tower_unlocks = {}
        for chapter in TD_LEVEL4_BLUEPRINTS:
            td_level4_blueprints_claimed.setdefault(chapter, False)
            td_level4_blueprint_inventory.setdefault(chapter, False)
        td_unread_item_keys[:] = [
            key for key in td_unread_item_keys
            if isinstance(key, str) and td_item_owned(key)]
        for kind in list(td_level4_tower_unlocks.keys()):
            if kind not in ("arrow", "barracks", "magic", "cannon"):
                del td_level4_tower_unlocks[kind]
        # Existing endless records keep their earned five-wave milestones.
        for milestone in range(5, td_endless_high_wave + 1, 5):
            td_grant_endless_milestone(milestone, announce=False)
        if (td_item_detail_key not in ("overlord_seal", "magic_blueprint", "cannon_blueprint", "blacksmith_heart", "elite_guard", "inferno", "endless_permit", "outer_river_contract", "yanwang_pen", "sword", "armor", "boots", "faith") and
                td_level4_blueprint_chapter(td_item_detail_key) is None):
            td_item_detail_key = "overlord_seal"
        if not td_item_owned(td_item_detail_key):
            visible_items = td_available_item_keys()
            td_item_detail_key = visible_items[0] if visible_items else None
        if (td_recruited_bosses.get("crown_prince", False) and
                not td_hero_menu_tutorial_seen and td_hero_menu_tutorial_stage == 0):
            td_hero_menu_tutorial_stage = 1
        # Saves made after the opening prologue but before completing the
        # first battle should enter the new, paced chapter-menu tutorial too.
        if (td_prologue_seen and not td_tutorial_completed and
                td_first_chapter_menu_tutorial_stage == 0 and
                (td_game is None or not getattr(td_game, "tutorial_mode", False))):
            td_first_chapter_menu_tutorial_stage = 1
        td_repair_tutorial_overlap()
        td_migrate_orc_engineering()

    def td_restore_unrestricted_sites():
        if td_game is None:
            return
        if (td_game.chapter == 1 and td_game.tutorial_mode and td_game.tutorial_step == 6
                and getattr(td_game, "tutorial_substage", 0) >= 4):
            # Resume the battle from the former supply-lock lesson.
            td_game.complete_tutorial()
        if td_game.chapter == 23:
            # Preserve each existing key for towers and garrisons, then add
            # approved foundations omitted by the retired nine-site draft.
            present_positions = {(site.x, site.y) for site in td_game.sites}
            next_index = max((site.index for site in td_game.sites), default=-1) + 1
            for x, y in TD_LEVELS[23]["sites"]:
                if (x, y) not in present_positions:
                    td_game.sites.append(TDBuildSite(next_index, x, y, world_scale=td_game.world_scale))
                    next_index += 1

    def td_can_enter_chapter(chapter):
        if chapter not in TD_LEVELS or chapter > td_unlocked_chapter:
            return False
        if td_chapter_stars.get(chapter, 0) > 0:
            return td_has_overlord_seal()
        return True

    def td_boss_upgrade_cost(key):
        level = max(1, td_boss_levels.get(key, 1))
        return int(math.ceil(10 * math.pow(1.9, level - 1)))

    def td_boss_stat_text(key):
        boss = TD_BOSS_ROSTER[key]
        level = max(1, td_boss_levels.get(key, 1))
        base_hp = (62 + 3 * 22) * td_meta_power(td_meta_barracks) * boss["hp_factor"]
        base_damage = (5 + 3 * 2) * td_meta_power(td_meta_barracks) * boss["damage_factor"]
        hp_now = int(base_hp * (1.0 + (level - 1) * 0.16))
        hp_next = int(base_hp * (1.0 + level * 0.16))
        damage_now = base_damage * (1.0 + (level - 1) * 0.12)
        damage_next = base_damage * (1.0 + level * 0.12)
        if key == "crown_prince":
            if td_gear_equipped("armor"):
                armor_factor = 1.0 + td_endless_gear.get("armor", 0) * 0.12
                hp_now = int(hp_now * armor_factor)
                hp_next = int(hp_next * armor_factor)
            if td_gear_equipped("sword"):
                sword_factor = 1.0 + td_endless_gear.get("sword", 0) * 0.10
                damage_now *= sword_factor
                damage_next *= sword_factor
            if td_gear_equipped("faith"):
                hp_now = int(hp_now * 1.10)
                hp_next = int(hp_next * 1.10)
                damage_now *= 1.10
                damage_next *= 1.10
        return td_l10n("生命 %d → %d　攻擊 %.1f → %.1f") % (hp_now, hp_next, damage_now, damage_next)

    def td_boss_current_stat_text(key):
        boss = TD_BOSS_ROSTER[key]
        level = max(1, td_boss_levels.get(key, 1))
        hp = (62 + 3 * 22) * td_meta_power(td_meta_barracks) * boss["hp_factor"]
        hp *= 1.0 + (level - 1) * 0.16
        damage = (5 + 3 * 2) * td_meta_power(td_meta_barracks) * boss["damage_factor"]
        damage *= 1.0 + (level - 1) * 0.12
        speed = float(boss["speed"])
        if key == "crown_prince":
            if td_gear_equipped("armor"):
                hp *= 1.0 + td_endless_gear.get("armor", 0) * 0.12
            if td_gear_equipped("sword"):
                damage *= 1.0 + td_endless_gear.get("sword", 0) * 0.10
            if td_gear_equipped("boots"):
                speed *= 1.0 + td_endless_gear.get("boots", 0) * 0.06
            if td_gear_equipped("faith"):
                hp *= 1.10
                damage *= 1.10
        return td_l10n("生命 %d　攻擊 %.1f　速度 %d　攻擊範圍 %d") % (
            int(hp), damage, int(speed), int(boss["range"]))

    def td_boss_ability_text(key):
        return td_l10n({
            "warlord": "穩定牽制一名地面敵人。",
            "desert_princess": "同時牽制兩名地面敵人，以雙段斬擊分別攻擊。",
            "shadow_general": "不攻擊空軍；每次出手有 5% 機率斬出有限距離的直線劍魔之氣，沿線地面敵人承受完整傷害。",
            "crown_prince": "可裝備無盡戰線取得的武器與防具。",
            "elizabeth": "血刃連擊兩名地面敵人，並吸收部分傷害恢復生命。",
        }.get(key, "自動迎擊攻擊範圍內的地面敵人。"))

    def td_open_crown_prince_menu():
        global td_hero_menu_tutorial_stage
        if not td_recruited_bosses.get("crown_prince", False):
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.65)
            return
        if td_hero_menu_tutorial_stage == 1:
            td_hero_menu_tutorial_stage = 2
        td_play_sfx("ui_click", "td_ui", cooldown=0.04, volume=0.72)

    def td_toggle_crown_prince_equipped():
        global td_selected_boss, td_barracks_boss_slots, td_hero_menu_tutorial_stage
        if not td_recruited_bosses.get("crown_prince", False):
            return
        if td_hero_menu_tutorial_stage == 2:
            td_select_boss("crown_prince")
            td_hero_menu_tutorial_stage = 3
            renpy.restart_interaction()
            return
        if td_selected_boss == "crown_prince":
            td_selected_boss = None
            td_play_sfx("ui_back", "td_ui", cooldown=0.04, volume=0.70)
        else:
            td_select_boss("crown_prince")
        renpy.restart_interaction()

    def td_finish_hero_menu_tutorial():
        global td_hero_menu_tutorial_stage, td_hero_menu_tutorial_seen
        global td_equipment_tutorial_stage
        td_hero_menu_tutorial_stage = 0
        td_hero_menu_tutorial_seen = True
        if (not td_equipment_tutorial_seen and td_equipment_tutorial_item is not None and
                td_item_owned(td_equipment_tutorial_item) and
                td_item_is_equippable(td_equipment_tutorial_item)):
            td_equipment_tutorial_stage = 1
        td_play_sfx("ui_click", "td_ui", cooldown=0.04, volume=0.72)
        renpy.restart_interaction()

    def td_finish_first_chapter_prologue_tutorial():
        """Advance onboarding only after the chapter prologue fully ends."""
        global td_first_chapter_menu_tutorial_stage
        if td_first_chapter_menu_tutorial_stage == 1:
            td_first_chapter_menu_tutorial_stage = 2
            renpy.restart_interaction()

    def td_finish_first_chapter_stage_tutorial():
        global td_first_chapter_menu_tutorial_stage
        td_first_chapter_menu_tutorial_stage = 0

    def td_select_boss(key):
        global td_selected_boss, td_barracks_boss_slots
        if td_recruited_bosses.get(key, False):
            # The same named fighter cannot be both the field leader and a barracks
            # commander in one battle.
            td_barracks_boss_slots = [
                None if item == key else item for item in td_barracks_boss_slots
            ]
            td_selected_boss = key
            td_play_sfx("ui_click", "td_ui", cooldown=0.04, volume=0.78)
            renpy.restart_interaction()

    def td_assign_barracks_boss(slot_index, key):
        global td_selected_boss, td_barracks_boss_slots
        if not td_boss_barracks_unlocked or not td_engineering_ready() or not 0 <= slot_index < TD_GARRISON_SLOT_COUNT:
            return
        slots = td_engineering_garrison_order()
        if key is None:
            slots[slot_index] = None
        elif td_recruited_bosses.get(key, False) and key in TD_BOSS_SLOTS:
            slots = [None if item == key else item for item in slots]
            slots[slot_index] = key
            if td_selected_boss == key:
                alternatives = [
                    boss_key for boss_key in TD_BOSS_SLOTS
                    if td_recruited_bosses.get(boss_key, False) and boss_key not in slots
                ]
                td_selected_boss = alternatives[0] if alternatives else None
        td_barracks_boss_slots = slots
        td_play_sfx("ui_click", "td_ui", cooldown=0.04, volume=0.78)
        renpy.restart_interaction()

    def td_upgrade_boss(key):
        global td_meta_gold
        if not td_recruited_bosses.get(key, False):
            return
        cost = td_boss_upgrade_cost(key)
        if td_meta_gold < cost:
            td_play_sfx("error", "td_event", cooldown=0.15, volume=0.70)
            return
        td_meta_gold -= cost
        td_boss_levels[key] = td_boss_levels.get(key, 1) + 1
        td_play_sfx("upgrade", "td_event", cooldown=0.08, volume=0.88)
        renpy.restart_interaction()
