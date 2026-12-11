init python:
    import copy
    import os

    def td_test_disk_save_enabled():
        return os.environ.get("TD_VERIFY_BATTLE_SAVES") == "1"

    def td_assert_isolated_save_slot(slot):
        audit_dir = os.path.realpath(config.basedir)
        assert os.path.basename(os.path.dirname(audit_dir)) == "campaign-tests"
        for location in renpy.loadsave.location.locations:
            assert os.path.commonpath([os.path.realpath(location.directory), audit_dir]) == audit_dir
        assert not renpy.can_load(slot)

    def td_test_legacy_north_dike():
        current = TD_LEVELS[44]
        try:
            TD_LEVELS[44] = TD_NORTH_DIKE_LEGACY_LEVEL
            return TDGame(44)
        finally:
            TD_LEVELS[44] = current

    def td_test_spend_next(battle, orders):
        index, action = orders[0]
        site = battle.sites[index]
        battle.selected_site = site.key
        if site.tower is None:
            assert action in battle.allowed
            if battle.gold < battle.build_cost(action):
                return
            battle.build_tower(action)
            assert site.tower is not None
        else:
            tower = site.tower
            if battle.gold < tower.upgrade_cost():
                return
            previous = tower.level
            if action == "upgrade":
                battle.upgrade_selected()
            else:
                battle.choose_specialization(action)
            assert tower.level == previous + 1, (index, action, previous)
        orders.pop(0)

    def td_test_granary_stone(pixel):
        r, g, b, alpha = pixel
        return r >= 130 and g >= 94 and b >= 66 and r - g <= 57 and g - b <= 47

    def td_test_granary_brick(pixel):
        r, g, b, alpha = pixel
        return r >= 109 and 50 <= r - g <= 145 and 11 <= g - b <= 69

    def td_test_contains_cjk(value):
        return any("\u3400" <= char <= "\u9fff" for char in str(value))

    def td_assert_cjk_tree_translates(value):
        if isinstance(value, dict):
            for nested in value.values():
                td_assert_cjk_tree_translates(nested)
        elif isinstance(value, (list, tuple)):
            for nested in value:
                td_assert_cjk_tree_translates(nested)
        elif isinstance(value, str) and td_test_contains_cjk(value):
            assert not td_test_contains_cjk(td_l10n(value)), value

    # Every testcase runs in the same Ren'Py process. Keep failures in visual
    # assertions from leaking campaign progress, mutable dictionaries, or the
    # selected language into the next testcase.
    TD_TEST_STATE_KEYS = (
        "td_game", "td_chapter_menu_page", "td_meta_gold", "td_meta_arrow",
        "td_meta_barracks", "td_meta_cannon", "td_meta_magic",
        "td_unlocked_chapter", "td_blueprint_magic", "td_blueprint_cannon",
        "td_level4_blueprints_claimed", "td_level4_blueprint_inventory",
        "td_level4_tower_unlocks", "td_chapter_stars", "td_blacksmith_hearts",
        "td_heart_claimed", "td_gate_reinforcement", "td_recruited_bosses",
        "td_boss_levels", "td_selected_boss", "td_inferno_unlocked",
        "td_overlord_seal_unlocked", "td_elite_guard_unlocked",
        "td_endless_unlocked", "td_faith_heir_unlocked", "td_endless_high_wave",
        "td_equipped_rewards", "td_endless_gear", "td_equipped_gear",
        "td_endless_claimed_milestones", "td_item_detail_key", "td_item_box_tab", "td_item_box_sort",
        "td_blueprint_use_chapter", "td_unread_item_keys",
        "td_item_acquired_queue", "td_seen_guides",
        "td_elf_princess_recruited", "td_boss_barracks_unlocked",
        "td_barracks_boss_slots", "td_equipment_tutorial_stage",
        "td_equipment_tutorial_item", "td_equipment_tutorial_seen",
        "td_hero_menu_tutorial_stage", "td_hero_menu_tutorial_seen",
        "td_first_chapter_menu_tutorial_stage", "td_arc_prologues_seen",
        "td_prologue_seen", "td_tutorial_completed", "td_story_choices",
        "td_story_portrait_memory", "td_story_skipping", "quick_menu",
        "td_orc_engineering_rules_version", "td_orc_engineering_tutorial_seen",
    )

    TD_TEST_SCREEN_NAMES = (
        "tower_defence_game", "td_story_scene", "td_story_choice",
        "td_world_map_scene", "td_ch23_site_selection", "td_chapter_menu",
        "td_item_box", "td_item_acquired_popup", "td_upgrade_menu", "td_boss_menu",
        "td_barracks_garrison_menu", "td_crown_prince_menu", "td_hero_equipment_picker",
        "td_frontend_menu", "td_opening_card_screen",
        "td_opening_cinematic_screen", "td_opening_skip_finisher_screen",
        "td_skip_story_confirm", "td_orc_engineering_tutorial",
    )

    def td_capture_test_state():
        state = {}
        for key in TD_TEST_STATE_KEYS:
            if hasattr(renpy.store, key):
                state[key] = copy.deepcopy(getattr(renpy.store, key))
        state["__language__"] = getattr(_preferences, "language", None)
        state["__text_cps__"] = getattr(_preferences, "text_cps", 0)
        return state

    def td_restore_test_state(state):
        if not state:
            return
        language = state.get("__language__")
        text_cps = state.get("__text_cps__", 0)
        for key, value in state.items():
            if key not in ("__language__", "__text_cps__"):
                setattr(renpy.store, key, copy.deepcopy(value))
        if getattr(_preferences, "language", None) != language:
            renpy.change_language(language)
        _preferences.text_cps = text_cps
        td_frontend_unlock()

    def td_cleanup_test_screens():
        for screen_name in TD_TEST_SCREEN_NAMES:
            renpy.hide_screen(screen_name)


testsuite global:
    before testcase:
        $ _test.transition_timeout = 0.1
        $ _test.timeout = 15.0
        $ _test.td_state = td_capture_test_state()
        $ renpy.change_language(None)
        $ renpy.session["td_opening_sequence_shown"] = True
        if screen "td_opening_card_screen" or screen "td_opening_cinematic_screen" or screen "td_opening_skip_finisher_screen":
            run MainMenu(confirm=False)

    after testcase:
        $ td_cleanup_test_screens()
        $ td_restore_test_state(getattr(_test, "td_state", None))

    teardown:
        exit

testcase td_mobile_settings_and_story_skip:
    pause 0.8
    $ td_frontend_unlock()
    $ td_prologue_seen = False
    $ renpy.restart_interaction()
    click "設定"
    assert screen "td_pause_menu"
    screenshot "td_touch_settings_zh" max_pixel_difference 0.001
    click "儲存"
    screenshot "td_touch_save_zh" max_pixel_difference 0.001
    click "讀取"
    screenshot "td_touch_load_zh" max_pixel_difference 0.001
    click "設定"
    click "English"
    assert screen "td_pause_menu"
    screenshot "td_touch_settings_en" max_pixel_difference 0.001
    click "Save"
    screenshot "td_touch_save_en" max_pixel_difference 0.001
    click "Resume Game"
    assert screen "td_title_menu"
    $ renpy.change_language(None)
    $ renpy.restart_interaction()
    click "開始主線・序章"
    assert screen "td_story_scene"
    click "跳過劇情"
    assert screen "td_skip_story_confirm"
    click "繼續閱讀"
    assert screen "td_story_scene"
    click "跳過劇情"
    click "確認跳過"
    pause 0.3
    assert screen "td_story_choice"
    assert eval (not td_story_skipping)
    assert eval (not td_overlord_seal_unlocked)
    click "不怕。該怕的是他們。"
    assert screen "td_story_scene"
    click "跳過劇情"
    click "確認跳過"
    pause 0.3
    assert screen "td_item_acquired_popup"
    assert eval td_overlord_seal_unlocked
    assert eval (not td_story_skipping)
    run MainMenu(confirm=False)


testcase td_boss_skip_preserves_duel_and_recruitment:
    pause 0.2
    python:
        renpy.store.td_game = TDGame(5)
        td_game.boss_story_pending = True
        td_game.boss_story_key = "warlord"
        td_game.boss_story_index = 0
        td_recruited_bosses.pop("warlord", None)
        td_skip_boss_dialogue()
        assert td_game.boss_story_pending
        assert td_game.boss_story_index == len(td_game.boss_story_lines()) - 1
        assert not td_recruited_bosses.get("warlord", False)
        td_game.advance_boss_story()
        assert td_recruited_bosses.get("warlord", False)
        renpy.store.td_game = TDGame(25)
        td_game.boss_story_pending = True
        td_game.boss_story_key = "possessed_emperor"
        td_game.finale_phase = "pre_duel_story"
        td_game.boss_story_index = 0
        td_skip_boss_dialogue()
        assert td_game.boss_story_index == 11
        assert td_game.finale_phase == "pre_duel_story"
        assert td_game.boss_story_pending
        assert not td_game.victory


testcase td_campaign_geometry_audit:
    python:
        import pygame_sdl2 as pygame
        painted_maps = {
            1: "images/tower_defence/level_1_extended.png",
            2: "images/tower_defence/level_2_winding.png",
            3: "images/tower_defence/level_3_merged_gate.png",
            4: "images/tower_defence/level_4_grass_s_curve_five_sites.png",
            26: "images/tower_defence/vampire_campaign/level_26_khafi_six_sites_v3.png",
            27: "images/tower_defence/vampire_campaign/level_27_roastery_spiral.png",
            31: "images/tower_defence/level_31_north_post.png",
            32: "images/tower_defence/level_32_floodgate.png",
            33: "images/tower_defence/level_33_granary.png",
            34: "images/tower_defence/level_34_night_market.png",
            35: "images/tower_defence/level_35_old_bell_tower.png",
            36: "images/tower_defence/level_36_dye_works.png",
            37: "images/tower_defence/level_37_foundry.png",
            38: "images/tower_defence/level_38_east_store.png",
            39: "images/tower_defence/level_39_council_porticoes.png",
            40: "images/tower_defence/level_40_council_hearing.png",
            41: "images/tower_defence/level_41_impounded_ferry.png",
            42: "images/tower_defence/level_42_ferry_landing.png",
            43: "images/tower_defence/level_43_salt_weighhouse.png",
            44: "images/tower_defence/level_44_north_dike_spiral.png",
            45: "images/tower_defence/level_45_abandoned_boatyard.png",
            46: "images/tower_defence/level_46_tide_gauge.png",
            47: "images/tower_defence/level_47_lower_shoal.png",
            48: "images/tower_defence/level_48_upper_sluice_independent.png",
            49: "images/tower_defence/level_49_escort_quays.png",
            50: "images/tower_defence/level_50_outer_river.png",
            51: "images/tower_defence/level_51_old_depot.png",
            52: "images/tower_defence/level_52_mine_crossing.png",
            53: "images/tower_defence/level_53_wax_foundry.png",
            54: "images/tower_defence/level_54_seal_archive.png",
            55: "images/tower_defence/level_55_transfer_hall.png",
            56: "images/tower_defence/level_56_east_storehouse.png",
            57: "images/tower_defence/level_57_cloth_yard.png",
            58: "images/tower_defence/level_58_wagon_yard.png",
            59: "images/tower_defence/level_59_west_warehouse.png",
            60: "images/tower_defence/level_60_open_warehouses.png",
            61: "images/tower_defence/level_61_frost_pond.png",
            62: "images/tower_defence/level_62_measuring_house.png",
        }
        for audit_stage in range(1, TD_LAST_CHAPTER + 1):
            audit_game = TDGame(audit_stage)
            assert audit_game.path_data and audit_game.sites, audit_stage
            assert audit_game.level["start_gold"] > 0 and audit_game.max_waves > 0, audit_stage
            assert len(audit_game.sites) == len(audit_game.level["sites"]), audit_stage
            assert len({(site.x, site.y) for site in audit_game.sites}) == len(audit_game.sites), audit_stage
            road_image = None
            if audit_stage in painted_maps:
                with renpy.file(painted_maps[audit_stage]) as map_file:
                    road_image = pygame.image.load(map_file, painted_maps[audit_stage])
                image_width, image_height = road_image.get_size()
            for road, lengths, total in audit_game.path_data:
                assert min(lengths) > 0, (audit_stage, road)
                assert all(0 <= x <= 1920 and 0 <= y <= 1080 for x, y in road), (audit_stage, road)
                spacing = audit_game.level.get("lane_spacing", TD_LANE_OFFSET)
                for lane_offset in (-spacing, 0, spacing):
                    assert td_distance(td_point_on_lane(road, lengths, 0, lane_offset), road[0]) < 0.001
                    assert td_distance(td_point_on_lane(road, lengths, total, lane_offset), road[-1]) < 0.001
                    walked = 0.0
                    for length in lengths[:-1]:
                        walked += length
                        left = td_point_on_lane(road, lengths, walked - 0.001, lane_offset)
                        right = td_point_on_lane(road, lengths, walked + 0.001, lane_offset)
                        assert td_distance(left, right) < 0.05, (audit_stage, walked, lane_offset)
                    if road_image is not None:
                        # Maps from the floodgate onward have a fully visible threshold.
                        stop = int(total) if audit_stage in (26, 27) or audit_stage >= 32 else int(total) - 42
                        for offset in range(0, stop, 3):
                            x, y = td_point_on_lane(road, lengths, offset, lane_offset)
                            r, g, b, alpha = road_image.get_at((int(x * image_width / 1920), int(y * image_height / 1080)))
                            if audit_stage >= 26:
                                # Gate approach is verified visually because the
                                # lantern shifts the same stone to a warm palette.
                                if audit_stage == 31 and x >= 1600:
                                    continue
                                stone_hits = 0
                                cross = 7 if audit_stage == 36 else 4 if audit_stage in (26, 27) or audit_stage >= 37 else 3
                                for dx, dy in ((0, 0), (-cross, 0), (cross, 0), (0, -cross), (0, cross)):
                                    mr, mg, mb, ma = road_image.get_at((int((x + dx) * image_width / 1920), int((y + dy) * image_height / 1080)))
                                    if audit_stage == 26:
                                        blue_stone = mb >= 57 and mg >= 42 and mr >= 27 and mb - mr >= 5 and mb - mg <= 93 and mg - mr <= 45
                                        lit_stone = mr >= 101 and mg >= 75 and mb >= 69 and 0 <= mr - mg <= 70 and mg - mb <= 65
                                        dark_grout = mr >= 62 and mg >= 52 and mb >= 64 and mr - mg <= 33 and mb - mg <= 40 and mg - mb <= 17
                                        stone_hits += blue_stone or lit_stone or dark_grout
                                    elif audit_stage == 27:
                                        blue_stone = mr >= 55 and mg >= 56 and mb >= 65 and abs(mr - mg) <= 28 and -10 <= mb - mg <= 45
                                        lit_door = 925 <= x + dx <= 974 and 469 <= y + dy <= 499 and mr >= 79 and mg >= 62 and mb >= 51 and 0 <= mr - mg <= 43 and 0 <= mg - mb <= 26
                                        stone_hits += blue_stone or lit_door
                                    elif audit_stage == 31:
                                        stone_hits += mr >= 74 and mb >= mr + 3 and mg < mr + 35
                                    elif audit_stage == 32:
                                        pale_stone = mr >= 96 and mg >= 88 and mb >= 79 and max(mr, mg, mb) - min(mr, mg, mb) <= 49
                                        lit_threshold = x >= 1840 and mr >= 150 and mg >= 115 and mb >= 80 and 0 < mr - mg < 50 and 0 < mg - mb < 65
                                        stone_hits += pale_stone or lit_threshold
                                    elif audit_stage == 33:
                                        stone_hits += td_test_granary_stone((mr, mg, mb, ma))
                                    elif audit_stage == 35:
                                        pale_stone = mr >= 121 and mg >= 104 and mb >= 100 and max(mr, mg, mb) - min(mr, mg, mb) <= 54
                                        lit_threshold = x + dx >= 1705 and mr >= 151 and mg >= 119 and mb >= 100 and mr - mg <= 78 and mg - mb <= 63
                                        stone_hits += pale_stone or lit_threshold
                                    elif audit_stage == 36:
                                        pale_stone = mr >= 86 and mg >= 80 and mb >= 74 and max(mr, mg, mb) - min(mr, mg, mb) <= 40
                                        warm_stone = mr >= 80 and mg >= 73 and mb >= 56 and mr - mg <= 23 and mg - mb <= 23
                                        stone_hits += pale_stone or warm_stone
                                    elif audit_stage == 37:
                                        gray_stone = mr >= 100 and mg >= 88 and mb >= 74 and mr - mg <= 42 and mg - mb <= 44
                                        near_door = x + dx > 1740 or (x + dx <= 638 and y + dy > 890)
                                        lit_stone = near_door and mr >= 112 and mg >= 82 and mb >= 50 and mr - mg <= 90 and mg - mb <= 73
                                        stone_hits += gray_stone or lit_stone
                                    elif audit_stage == 38:
                                        stone_hits += mr >= 98 and mg >= 89 and mb >= 79 and mr - mg <= 39 and mg - mb <= 39
                                    elif audit_stage == 39:
                                        pale_stone = mr >= 82 and mg >= 87 and mb >= 94 and mr - mg <= 34 and mg - mb <= 35
                                        lit_threshold = x > 1650 and mr >= 115 and mg >= 77 and mb >= 54 and mr - mg <= 85 and mg - mb <= 70
                                        shadowed_grout = x > 1650 and mr >= 78 and mg >= 71 and mb >= 67 and mr - mg <= 35 and mg - mb <= 35
                                        stone_hits += pale_stone or lit_threshold or shadowed_grout
                                    elif audit_stage == 40:
                                        pale_stone = mr >= 103 and mg >= 93 and mb >= 83 and mr - mg <= 35 and mg - mb <= 39
                                        lit_terrace = x > 1440 and mr >= 115 and mg >= 77 and mb >= 54 and mr - mg <= 85 and mg - mb <= 70
                                        shadowed_grout = 1425 < x < 1468 and mr >= 80 and mg >= 70 and mb >= 62 and mr - mg <= 24 and mg - mb <= 25
                                        stone_hits += pale_stone or lit_terrace or shadowed_grout
                                    elif audit_stage == 41:
                                        pale_stone = mr >= 101 and mg >= 94 and mb >= 80 and mr - mg <= 45 and mg - mb <= 42
                                        lit_stair = x > 1720 and 319 < y < 383 and mr >= 78 and mg >= 68 and mb >= 61 and mr - mg <= 54 and mg - mb <= 54
                                        dry_deck = y > 742 and mr >= 78 and mg >= 52 and mb >= 35 and mr - mg <= 64 and mg - mb <= 51 and mb <= mr + 9
                                        stone_hits += pale_stone or lit_stair or dry_deck
                                    elif audit_stage == 42:
                                        pale_stone = mr >= 95 and mg >= 88 and mb >= 86 and mr - mg <= 37 and mg - mb <= 34
                                        by_shelter = x > 1680 or (x < 280 and y > 717)
                                        lit_stone = by_shelter and mr >= 115 and mg >= 77 and mb >= 54 and mr - mg <= 85 and mg - mb <= 70
                                        stone_hits += pale_stone or lit_stone
                                    elif audit_stage == 43:
                                        pale_stone = mr >= 95 and mg >= 88 and mb >= 86 and mr - mg <= 37 and mg - mb <= 35
                                        lit_threshold = x > 1740 and y < 456 and mr >= 115 and mg >= 77 and mb >= 54 and mr - mg <= 85 and mg - mb <= 70
                                        stone_hits += pale_stone or lit_threshold
                                    elif audit_stage == 44:
                                        pale_stone = mr >= 97 and mg >= 81 and mb >= 62 and 0 <= mr - mg <= 46 and 0 <= mg - mb <= 50
                                        lit_threshold = x > 1072 and 495 <= y <= 556 and mr >= 85 and mg >= 60 and mb >= 27 and 0 <= mr - mg <= 93 and 0 <= mg - mb <= 115
                                        stone_hits += pale_stone or lit_threshold
                                    elif audit_stage == 45:
                                        paving = mr >= 78 and mg >= 76 and mb >= 72 and mr - mg <= 37 and mg - mb <= 31
                                        grout = mr >= 56 and mg >= 54 and mb >= 56 and abs(mr - mg) <= 8 and mb >= mr - 2 and mb - mg <= 18
                                        lit_threshold = x > 1540 and y > 725 and mr >= 115 and mg >= 77 and mb >= 54 and mr - mg <= 85 and mg - mb <= 70
                                        stone_hits += paving or grout or lit_threshold
                                    elif audit_stage == 46:
                                        stone = mr >= 72 and mg >= 68 and mb >= 66 and abs(mr - mg) <= 25 and abs(mg - mb) <= 25
                                        deck = 578 < x < 980 and 724 < y < 788 and mr >= 39 and 7 <= mr - mg <= 70 and 5 <= mg - mb <= 60
                                        threshold = x >= 1590 and 525 <= y <= 609 and mr >= 47 and mg >= 42 and mb >= 35 and mr - mg <= 72 and mg - mb <= 65
                                        bridge_approach = 990 < x < 1170 and 545 < y < 738 and mr >= 67 and mg >= 61 and mb >= 48 and 0 <= mr - mg <= 26 and 0 <= mg - mb <= 22
                                        stone_hits += stone or deck or threshold or bridge_approach
                                    elif audit_stage == 47:
                                        stone = mr >= 113 and mg >= 94 and mb >= 77 and 0 <= mr - mg <= 44 and 0 <= mg - mb <= 44
                                        near_target = x >= 1645 or (x >= 1500 and y <= 310)
                                        lit_stone = near_target and mr >= 119 and mg >= 88 and mb >= 45 and 0 <= mr - mg <= 95 and 0 <= mg - mb <= 91
                                        shadow = x >= 1610 and (225 <= y <= 305 or 650 <= y <= 715) and mr >= 60 and mg >= 45 and mb >= 29 and 0 <= mr - mg <= 55 and 0 <= mg - mb <= 45
                                        curb = 1210 <= x <= 1375 and 218 <= y <= 241 and mr >= 83 and mg >= 64 and mb >= 42 and 0 <= mr - mg <= 38 and 0 <= mg - mb <= 54
                                        stone_hits += stone or lit_stone or shadow or curb
                                    elif audit_stage == 48:
                                        stone = mr >= 85 and mg >= 75 and mb >= 60 and abs(mr - mg) <= 32 and abs(mg - mb) <= 38
                                        at_gate = (x >= 1570 and 240 <= y <= 315) or (x <= 290 and 895 <= y <= 955)
                                        threshold = at_gate and mr >= 62 and mg >= 53 and mb >= 42 and 0 <= mr - mg <= 44 and 0 <= mg - mb <= 45
                                        warm_paving = mr >= 95 and mg >= 78 and mb >= 53 and 0 <= mr - mg <= 49 and 0 <= mg - mb <= 56
                                        grout = mr >= 77 and mg >= 63 and mb >= 40 and 0 <= mr - mg <= 30 and 0 <= mg - mb <= 31
                                        lantern = at_gate and mr >= 112 and mg >= 74 and mb >= 26 and 0 <= mr - mg <= 100 and 0 <= mg - mb <= 110
                                        gate_shadow = at_gate and mr >= 75 and mg >= 52 and mb >= 18 and 0 <= mr - mg <= 74 and 0 <= mg - mb <= 82
                                        deck = 812 <= x <= 900 and 259 <= y <= 297 and mr >= 54 and mg >= 41 and mb >= 25 and 0 <= mr - mg <= 47 and 0 <= mg - mb <= 51
                                        stone_hits += stone or warm_paving or grout or threshold or lantern or gate_shadow or deck
                                    elif audit_stage == 49:
                                        paving = mr >= 122 and mg >= 110 and mb >= 91 and 0 <= mr - mg <= 38 and 0 <= mg - mb <= 46
                                        grout = mr >= 109 and mg >= 89 and mb >= 70 and 0 <= mr - mg <= 36 and 0 <= mg - mb <= 43
                                        threshold = x >= 1760 and 482 <= y <= 557 and mr >= 72 and mg >= 56 and mb >= 30 and 0 <= mr - mg <= 92 and 0 <= mg - mb <= 82
                                        stone_hits += paving or grout or threshold
                                    elif audit_stage == 50:
                                        stone = mr >= 84 and mg >= 76 and mb >= 63 and -5 <= mr - mg <= 32 and -9 <= mg - mb <= 36
                                        near_target = x >= 303 and y >= 768
                                        threshold = near_target and mr >= 77 and mg >= 58 and mb >= 40 and 0 <= mr - mg <= 58 and 0 <= mg - mb <= 57
                                        stone_hits += stone or threshold
                                    elif audit_stage == 51:
                                        stone = mr >= 72 and mg >= 69 and mb >= 68 and -18 <= mr - mg <= 14 and -36 <= mg - mb <= 7
                                        archive = x >= 1650 and y >= 845 and mr >= 105 and mg >= 87 and mb >= 70 and 0 <= mr - mg <= 67 and 0 <= mg - mb <= 61
                                        portal = 1165 <= x <= 1210 and 533 <= y <= 575 and mr >= 80 and mg >= 68 and mb >= 55 and mr - mg <= 40 and abs(mg - mb) <= 33
                                        stone_hits += stone or archive or portal
                                    elif audit_stage == 52:
                                        stone = mr >= 93 and mg >= 87 and mb >= 77 and abs(mr - mg) <= 30 and abs(mg - mb) <= 33
                                        near_shelter = (x <= 340 and y >= 883) or (x >= 1570 and y >= 785)
                                        apron = near_shelter and mr >= 93 and mg >= 72 and mb >= 53 and 0 <= mr - mg <= 49 and 0 <= mg - mb <= 54
                                        stone_hits += stone or apron
                                    elif audit_stage == 53:
                                        stone = mr >= 81 and mg >= 76 and mb >= 73 and abs(mr - mg) <= 30 and abs(mg - mb) <= 33
                                        near_door = x >= 1650 and (140 <= y <= 248 or 736 <= y <= 831)
                                        apron = near_door and mr >= 93 and mg >= 72 and mb >= 53 and 0 <= mr - mg <= 49 and 0 <= mg - mb <= 54
                                        stone_hits += stone or apron
                                    elif audit_stage == 54:
                                        stone_hits += mr >= 89 and mg >= 80 and mb >= 75 and abs(mr - mg) <= 28 and abs(mg - mb) <= 32
                                    elif audit_stage == 55:
                                        stone = mr >= 82 and mg >= 80 and mb >= 78 and abs(mr - mg) <= 29 and abs(mg - mb) <= 35
                                        near_door = (x <= 283 or x >= 1620) and y >= 795
                                        apron = near_door and mr >= 91 and mg >= 70 and mb >= 51 and 0 <= mr - mg <= 68 and 0 <= mg - mb <= 86
                                        stone_hits += stone or apron
                                    elif audit_stage == 56:
                                        stone = mr >= 85 and mg >= 80 and mb >= 75 and abs(mr - mg) <= 30 and abs(mg - mb) <= 33
                                        apron = x >= 1705 and y >= 550 and mr >= 96 and mg >= 73 and mb >= 50 and 0 <= mr - mg <= 72 and 0 <= mg - mb <= 74
                                        stone_hits += stone or apron
                                    elif audit_stage == 61:
                                        gray = mr >= 85 and mg >= 80 and mb >= 75 and abs(mr - mg) <= 30 and abs(mg - mb) <= 33
                                        doorway = 475 <= x + dx <= 532 and y + dy <= 166 and mr >= 135 and mg >= 102 and mb >= 65 and 0 <= mr - mg <= 69 and 0 <= mg - mb <= 63
                                        stone_hits += gray or doorway
                                    elif audit_stage in (57, 58, 59, 60, 62):
                                        stone_hits += mr >= 85 and mg >= 80 and mb >= 75 and abs(mr - mg) <= 30 and abs(mg - mb) <= 33
                                    else:
                                        gray_stone = mr >= 120 and mg >= 94 and mb >= 71 and mr - mg <= 60 and mg - mb <= 46
                                        warm_stone = mr >= 133 and mg >= 98 and mb >= 50 and mr - mg <= 89 and mg - mb <= 87
                                        stone_hits += gray_stone or warm_stone
                                assert stone_hits >= 3, (audit_stage, lane_offset, x, y, r, g, b)
                            else:
                                assert r > 120 and r - g > 15 and g - b > 23, (audit_stage, lane_offset, x, y, r, g, b)
            if audit_stage == 33:
                for cart_path, road in zip(audit_game.level["cart_paths"], audit_game.paths):
                    assert cart_path[-1] == road[-1] and cart_path[1:] == road[23:]
                    lengths, total = td_path_lengths(cart_path)
                    for distance in range(0, int(total), 3):
                        x, y = td_point_on_path(cart_path, lengths, distance)
                        paved_points = 0
                        for dx, dy in ((0, 0), (-3, 0), (3, 0), (0, -3), (0, 3)):
                            pixel = road_image.get_at((int((x + dx) * image_width / 1920),
                                                       int((y + dy) * image_height / 1080)))
                            paved_points += td_test_granary_stone(pixel) or td_test_granary_brick(pixel)
                        assert paved_points >= 3, (cart_path[1], distance, x, y)
            if audit_stage == 49:
                skiff = audit_game.rescue_skiff
                for offset in (-17, 0, 17):
                    for distance in range(0, int(skiff.total), 5):
                        x, y = td_point_on_lane(skiff.path, skiff.lengths, distance, offset)
                        r, g, b, alpha = road_image.get_at((int(x * image_width / 1920), int(y * image_height / 1080)))
                        water = b >= g - 8 and g >= r - 5 and r <= 135 and g >= 38
                        reflection = (139 <= x <= 240 or 756 <= x <= 848 or 1676 <= x <= 1721) and 895 < y < 945 and r <= 149 and r - g <= 33 and g - b <= 27
                        assert water or reflection, (audit_stage, offset, x, y, r, g, b)
            for site in audit_game.sites:
                assert 48 <= site.x <= 1872 and 48 <= site.y <= 1032, (audit_stage, site.key, site.x, site.y)
                if road_image is not None:
                    # The centre of every clickable early pad lands on the gold disc.
                    r, g, b, alpha = road_image.get_at((int(site.x * image_width / 1920), int(site.y * image_height / 1080)))
                    if audit_stage == 4:
                        assert g > r and g > b, (audit_stage, site.key, r, g, b)
                    elif audit_stage == 26:
                        for dx, dy in ((0, 0), (-42, 0), (42, 0), (0, -36), (0, 36),
                                       (-29, -29), (29, -29), (-29, 29), (29, 29)):
                            r, g, b, alpha = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                             int((site.y + dy) * image_height / 1080)))
                            assert r >= 23 and g >= 27 and b >= 40 and b - r >= 10, (audit_stage, site.key, dx, dy, r, g, b)
                    elif audit_stage == 27:
                        for dx, dy in ((0, 0), (-42, 0), (42, 0), (0, -42), (0, 42),
                                       (-29, -29), (29, -29), (-29, 29), (29, 29)):
                            r, g, b, alpha = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                             int((site.y + dy) * image_height / 1080)))
                            assert 70 <= r <= 115 and 18 <= r - g <= 35 and 4 <= g - b <= 17, (audit_stage, site.key, dx, dy, r, g, b)
                    elif audit_stage == 31:
                        assert g >= r and g - b > 3, (audit_stage, site.key, r, g, b)
                    elif audit_stage == 32:
                        for dx, dy in ((0, 0), (-42, 0), (42, 0), (0, -42), (0, 42),
                                       (-29, -29), (29, -29), (-29, 29), (29, 29)):
                            r, g, b, alpha = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                             int((site.y + dy) * image_height / 1080)))
                            assert r >= 65 and g - b > 18 and r - b > 12, (audit_stage, site.key, dx, dy, r, g, b)
                    elif audit_stage == 33:
                        for dx, dy in ((0, 0), (-38, 0), (38, 0), (0, -38), (0, 38),
                                       (-27, -27), (27, -27), (-27, 27), (27, 27)):
                            pixel = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                       int((site.y + dy) * image_height / 1080)))
                            assert td_test_granary_brick(pixel), (audit_stage, site.key, dx, dy, pixel)
                    elif audit_stage == 59:
                        for dx, dy in ((0, 0), (-36, 0), (36, 0), (0, -36), (0, 36),
                                       (-25, -25), (25, -25), (-25, 25), (25, 25)):
                            r, g, b, alpha = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                             int((site.y + dy) * image_height / 1080)))
                            assert 109 <= r <= 215 and 44 <= r - g <= 76 and 30 <= g - b <= 68, (audit_stage, site.key, dx, dy, r, g, b)
                    elif audit_stage == 60:
                        for dx, dy in ((0, 0), (-38, 0), (38, 0), (0, -38), (0, 38),
                                       (-27, -27), (27, -27), (-27, 27), (27, -27)):
                            r, g, b, alpha = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                             int((site.y + dy) * image_height / 1080)))
                            assert 127 <= r <= 216 and 34 <= r - g <= 70 and 21 <= g - b <= 60, (audit_stage, site.key, dx, dy, r, g, b)
                    elif audit_stage == 61:
                        for dx, dy in ((0, 0), (-37, 0), (37, 0), (0, -37), (0, 37),
                                       (-26, -26), (26, -26), (-26, 26), (26, -26)):
                            r, g, b, alpha = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                             int((site.y + dy) * image_height / 1080)))
                            assert 89 <= r <= 225 and 35 <= r - g <= 75 and 15 <= g - b <= 54, (audit_stage, site.key, dx, dy, r, g, b)
                    elif audit_stage == 62:
                        for dx, dy in ((0, 0), (-37, 0), (37, 0), (0, -37), (0, 37),
                                       (-26, -26), (26, 26), (-26, 26), (26, -26)):
                            r, g, b, alpha = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                             int((site.y + dy) * image_height / 1080)))
                            assert 87 <= r <= 216 and 34 <= r - g <= 79 and 15 <= g - b <= 51, (audit_stage, site.key, dx, dy, r, g, b)
                    elif 34 <= audit_stage <= 58:
                        for dx, dy in ((0, 0), (-42, 0), (42, 0), (0, -42), (0, 42),
                                       (-29, -29), (29, -29), (-29, 29), (29, 29)):
                            r, g, b, alpha = road_image.get_at((int((site.x + dx) * image_width / 1920),
                                                             int((site.y + dy) * image_height / 1080)))
                            if audit_stage == 35:
                                assert 60 <= r <= 150 and g - r >= -25 and g - b >= 5 and r >= b, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 36:
                                assert 66 <= r <= 165 and 0 <= r - g <= 33 and 0 <= g - b <= 50, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 37:
                                assert 75 <= r <= 195 and 0 <= r - g <= 53 and 0 <= g - b <= 46, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 38:
                                assert 135 <= r <= 215 and 0 <= r - g <= 35 and 0 <= g - b <= 44, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 39:
                                assert 100 <= r <= 150 and 10 <= r - g <= 25 and 7 <= g - b <= 25, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 40:
                                assert 160 <= r <= 210 and 40 <= r - g <= 58 and 34 <= g - b <= 52, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 41:
                                assert 140 <= r <= 215 and 25 <= r - g <= 60 and 22 <= g - b <= 52, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 42:
                                assert 125 <= r <= 180 and 20 <= r - g <= 42 and 13 <= g - b <= 34, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 43:
                                assert 155 <= r <= 212 and 34 <= r - g <= 50 and 30 <= g - b <= 43, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 44:
                                assert 105 <= r <= 200 and 20 <= r - g <= 67 and 20 <= g - b <= 64, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 45:
                                assert 107 <= r <= 160 and 24 <= r - g <= 42 and 15 <= g - b <= 28, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 46:
                                assert 55 <= r <= 175 and 7 <= r - g <= 42 and 8 <= g - b <= 46, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 47:
                                assert 127 <= r <= 238 and 30 <= r - g <= 82 and 22 <= g - b <= 65, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 48:
                                assert 140 <= r <= 205 and 32 <= r - g <= 53 and 46 <= g - b <= 70, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 49:
                                assert 145 <= r <= 193 and 37 <= r - g <= 54 and 36 <= g - b <= 57, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 50:
                                assert 130 <= r <= 183 and 28 <= r - g <= 44 and 24 <= g - b <= 39, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 51:
                                assert 103 <= r <= 144 and 6 <= r - g <= 18 and -2 <= g - b <= 9, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 52:
                                assert 130 <= r <= 192 and 24 <= r - g <= 47 and 25 <= g - b <= 49, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 53:
                                assert 118 <= r <= 172 and 29 <= r - g <= 46 and 20 <= g - b <= 35, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 54:
                                assert 122 <= r <= 181 and 37 <= r - g <= 53 and 24 <= g - b <= 44, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 55:
                                assert 122 <= r <= 190 and 35 <= r - g <= 54 and 26 <= g - b <= 46, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 56:
                                assert 116 <= r <= 177 and 31 <= r - g <= 49 and 22 <= g - b <= 35, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 57:
                                assert 115 <= r <= 190 and 35 <= r - g <= 56 and 25 <= g - b <= 48, (audit_stage, site.key, dx, dy, r, g, b)
                            elif audit_stage == 58:
                                assert 132 <= r <= 192 and 40 <= r - g <= 61 and 36 <= g - b <= 61, (audit_stage, site.key, dx, dy, r, g, b)
                            else:
                                assert 54 <= r <= 175 and g >= 46 and b >= 35 and b - r <= 9 and r - g <= 46 and g - b <= 29, (audit_stage, site.key, dx, dy, r, g, b)
                    else:
                        assert r - g > 12 and g - b > 12, (audit_stage, site.key, r, g, b)
                tower = TDTower("barracks", site)
                for guard_index in range(4):
                    x, y = audit_game.barracks_guard_point(tower, guard_index)
                    assert td_point_in_radius(site.x, site.y, x, y, tower.attack_range()), (audit_stage, site.key, guard_index)

testcase td_campaign_economy_audit:
    python:
        renpy.store.td_game = None
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        for chapter in range(1, TD_LAST_CHAPTER + 1):
            renpy.random.seed(46000 + chapter)
            renpy.store.td_blueprint_magic = chapter >= 4
            renpy.store.td_blueprint_cannon = chapter >= 5
            renpy.store.td_meta_gold = 0
            reference = TDGame(chapter)
            renpy.store.td_meta_gold = 100000
            battle = TDGame(chapter)
            assert battle.gold == reference.gold and battle.gold_earned == 0, chapter
            assert battle.carry_divisor > 0, chapter

            first_wave_kind = min(battle.allowed, key=battle.build_cost)
            cheapest_site_cost = battle.build_cost(first_wave_kind)
            first_wave_site = battle.sites[0]
            assert battle.gold >= cheapest_site_cost, chapter
            first_wave_site.tower = TDTower(first_wave_kind, first_wave_site)
            all_sites_cost = cheapest_site_cost * len(battle.sites)
            opening_towers = min(battle.gold // cheapest_site_cost, len(battle.sites))

            # Count the engine's authored spawn queue before kills. This is a
            # bounty ceiling for the chosen seed, not an observed player payout.
            bounty_by_wave = []
            for wave_number in range(1, battle.max_waves + 1):
                battle.wave_active = False
                battle.start_wave(automatic=True)
                assert battle.wave == wave_number, chapter
                bounty = 0
                for entry in battle.spawn_queue:
                    kind = entry[0] if isinstance(entry, tuple) else entry
                    if kind is not None:
                        road, lengths, total = battle.path_data[0]
                        enemy = TDEnemy(0, kind, wave_number, chapter, 0, road, lengths, total, 0)
                        bounty += enemy.reward
                bounty_by_wave.append(bounty)
                battle.spawn_queue.clear()
            route_lengths = [round(data[2]) for data in battle.path_data]
            print("Economy %d opening %d sites %d/%d cheapest-all %d route-lengths %s scale %.2f bounty-by-wave %s carry-ceiling %d" %
                (chapter, battle.gold, opening_towers, len(battle.sites), all_sites_cost, route_lengths,
                    battle.level.get("world_scale", 1.0), bounty_by_wave, sum(bounty_by_wave) // battle.carry_divisor))

testcase td_greenfield_balance:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = False
        renpy.store.td_selected_boss = None
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        renpy.store.td_meta_arrow = 0
        renpy.store.td_meta_barracks = 0
        renpy.store.td_meta_magic = 0
        plans = (
            (4, ((0, "arrow"), (2, "barracks"), (3, "arrow")),
                ((0, "triple"), (3, "piercing"), (2, None), (1, "triple"), (4, "piercing"))),
            (404, ((0, "arrow"), (2, "arrow"), (4, "barracks")),
                ((2, "triple"), (0, "piercing"), (4, None), (1, "sniper"), (3, "piercing"))),
        )
        for seed, opening, priority in plans:
            renpy.random.seed(seed)
            battle = TDGame(4)
            assert battle.gold == 285 and len(battle.sites) == 5
            assert len(battle.sites) * battle.build_cost("arrow") > battle.gold
            for site_number, kind in opening:
                site = battle.sites[site_number]
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None
            battle.start_wave()
            for tick in range(10000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if battle.loots:
                    battle.collect_loot(battle.loots[0].uid)
                if tick % 20 == 0:
                    for site_number, branch in priority:
                        site = battle.sites[site_number]
                        battle.selected_site = site.key
                        if site.tower is None and battle.gold >= battle.build_cost("arrow"):
                            battle.build_tower("arrow")
                            break
                        if site.tower is not None and site.tower.level < 3 and battle.gold >= site.tower.upgrade_cost():
                            if site.tower.level == 2 and branch is not None:
                                battle.choose_specialization(branch)
                            else:
                                battle.upgrade_selected()
                            break
                battle.update(0.1)
            print("Stage 4 seed %d wave %d gate %d gold %d earned %d carry %d kills %d blueprint %s towers %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.gold_earned, battle.carry_gold,
                battle.kills, battle.thief_loot_collected, [tower.level for tower in battle.built_towers()]))
            assert battle.victory and battle.wave == 8 and battle.carry_gold == battle.gold_earned // 25, seed
            assert battle.thief_loot_collected
            assert sum(tower.level == 3 for tower in battle.built_towers()) < len(battle.sites)

testcase td_greenfield_scaled_map_view:
    pause 0.8
    python:
        renpy.store.td_game = TDGame(4)
        td_game.clear_selection()
        td_game.game_speed = 0.0
        renpy.show_screen("tower_defence_game")
        renpy.set_physical_size((1100, 660))
        renpy.restart_interaction()
    pause 0.3
    click pos (258, 663)
    assert eval td_game.selected_site is None
    click pos (247, 223)
    click "弓箭塔 75 金錢"
    click pos (954, 602)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 120
    click "開始第一波"
    python:
        td_game.clear_selection()
        for step in range(125):
            td_game.update(0.05)
        assert td_game.enemies and td_game.soldiers
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_greenfield_scaled_map" max_pixel_difference 0.001
    keysym "K_F7"
    $ renpy.set_physical_size((1600, 900))
    run MainMenu(confirm=False)

testcase td_workshop_scaling_and_greenfield_save_upgrade:
    python:
        renpy.store.td_meta_gold = 15000
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        for kind in ("arrow", "barracks", "magic", "cannon"):
            setattr(renpy.store, "td_meta_" + kind, 0)
            towers = [TDTower(kind, TDBuildSite(0, 0, 0), level) for level in range(1, 5)]
            if kind == "arrow":
                towers[-1].specialization = "sniper"
            before = [(tower.damage(), tower.attack_range(), tower.cooldown_time()) for tower in towers]
            for workshop_level in range(1, 6):
                td_upgrade_meta(kind)
                assert td_meta_level(kind) == workshop_level
                for tower, (base, radius, cooldown) in zip(towers, before):
                    assert math.isclose(tower.damage() / base, 1.1 ** workshop_level)
                    assert tower.attack_range() == radius and tower.cooldown_time() == cooldown
        stage = TDGame(4)
        road, lengths, total = stage.path_data[0]
        assert total > 2050
        enemy = TDEnemy(stage.next_id(), "ground", 3, 4, 0, road, lengths, total, 1)
        earlier = TDEnemy(stage.next_id(), "ground", 2, 4, 0, road, lengths, total, 1)
        later = TDEnemy(stage.next_id(), "ground", 4, 4, 0, road, lengths, total, 1)
        assert later.max_hp > enemy.max_hp > earlier.max_hp
        assert math.isclose(enemy.max_hp / earlier.max_hp, later.max_hp / enemy.max_hp)
        assert later.damage > enemy.damage > earlier.damage
        assert math.isclose(enemy.damage / earlier.damage, later.damage / enemy.damage)
        assert math.isclose(enemy.speed, (48 + 3 * 0.75) * 0.86)
        assert math.isclose(enemy.zoom, 0.66 * 0.86)
        assert math.isclose(TDTower("arrow", stage.sites[0]).attack_range(), 315 * 0.86)
        stage.enemies.append(enemy)
        enemy.distance = enemy.total / 2
        stage.route_geometry_revision = 6
        stage.site_geometry_revision = 9
        retired = TDBuildSite(7, 1636, 707)
        retired.tower = TDTower("arrow", retired, level=2)
        stage.sites.append(retired)
        survivor = stage.sites[2]
        survivor.tower = TDTower("barracks", survivor)
        renpy.store.td_game = stage
        assert td_refresh_loaded_route_geometry() and td_refresh_loaded_site_geometry()
        assert len(stage.sites) == 5 and stage.sites[2].tower is survivor.tower
        assert math.isclose(enemy.distance, enemy.total / 2) and math.isclose(enemy.zoom, 0.66 * 0.86)
        assert stage.gold == 285 + 75 + 150
        assert not td_refresh_loaded_route_geometry() and not td_refresh_loaded_site_geometry()

testcase td_scaled_combat_geometry:
    python:
        renpy.store.td_selected_boss = "shadow_general"
        td_recruited_bosses["shadow_general"] = True
        battle = TDGame(47)
        scale = battle.world_scale
        assert scale == 0.82
        hero = battle.hero
        assert hero is not None and hero.world_scale == scale
        assert math.isclose(hero.zoom, hero.data["zoom"] * scale)
        assert math.isclose(hero.attack_range(), hero.data["range"] * scale)
        assert math.isclose(hero.move_speed(battle), hero.data["speed"] * hero.magic_multiplier(battle) * scale)
        hero.x, hero.y = hero.dest_x, hero.dest_y = 850, 540
        road, lengths, total = battle.path_data[0]
        inside = TDEnemy(battle.next_id(), "ground", 1, 47, 0, road, lengths, total, 0)
        outside = TDEnemy(battle.next_id(), "ground", 1, 47, 0, road, lengths, total, 0)
        inside.x, inside.y = hero.x + 360 * scale, hero.y
        outside.x, outside.y = inside.x + 0.1, hero.y
        battle.enemies = [inside, outside]
        assert hero.shadow_sword_aura_targets(battle, inside)[2] == [inside]

        tower = TDTower("arrow", battle.sites[2])
        inside.x, inside.y = tower.x + 155, tower.y
        outside.x = 1800
        tower.update(battle, 0.01)
        shot = battle.projectiles[0]
        assert math.isclose(shot.y, tower.y - 72 * scale)
        assert math.isclose(shot.render_zoom, 0.042 * scale)
        launch = (shot.x, shot.y)
        shot.update(battle, 0.1)
        assert math.isclose(td_distance((shot.x, shot.y), launch), 50 * scale)

        battle.inferno_targeting = True
        battle.cast_inferno(1000, 500)
        meteor = battle.meteors[0]
        inside.x, inside.y = 1000 + 155 * scale, 500
        outside.x, outside.y = inside.x + 0.1, 500
        inside_hp, outside_hp = inside.hp, outside.hp
        battle.impact_meteor(meteor)
        assert inside.hp < inside_hp and outside.hp == outside_hp
        tar = TDTarZone(1000, 500, world_scale=scale)
        battle.tar_zones.append(tar)
        inside.x, outside.x = 1000 + 108 * scale, 1000 + 108 * scale + 0.1
        assert battle.enemy_speed_multiplier(inside) == 0.6
        assert battle.enemy_speed_multiplier(outside) == 1.0
        for actor in (hero, shot, meteor, tar):
            del actor.world_scale
            assert actor.world_scale == 1.0
        battle.restore_world_scale()
        battle.restore_world_scale()
        assert hero.world_scale == shot.world_scale == scale
        assert math.isclose(meteor.impact_radius, 155 * scale)
        assert math.isclose(tar.impact_radius, 108 * scale)

testcase td_combat_range_boundaries:
    python:
        battle_ranges = {
            "arrow": (315, 330, 350, 385),
            "cannon": (295, 305, 320, 345),
            "magic": (330, 340, 360, 390),
        }
        arrow_ranges = {"sniper": (570, 605), "piercing": (365, 400)}
        for combat_stage in (2, 4, 13, 26, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45):
            distance_game = TDGame(combat_stage)
            test_site = distance_game.sites[0]
            road, lengths, total = distance_game.path_data[0]
            enemy = TDEnemy(distance_game.next_id(), "ground", 1, combat_stage, 0, road, lengths, total, 0)
            enemy.hp = 9999.0
            distance_game.enemies = [enemy]
            for kind, ranges in battle_ranges.items():
                for level, unscaled_radius in enumerate(ranges, 1):
                    tower = TDTower(kind, test_site, level=level)
                    radius = tower.attack_range()
                    assert math.isclose(radius, unscaled_radius * distance_game.world_scale)
                    for specialization, title, description in TD_SPECIALIZATIONS[kind]:
                        tower.specialization = specialization
                        branch = arrow_ranges.get(specialization)
                        branch_radius = branch[level - 3] if branch is not None and level >= 3 else unscaled_radius
                        assert math.isclose(tower.attack_range(), branch_radius * distance_game.world_scale)
                    tower.specialization = None
                    distance_game.projectiles = []
                    enemy.x, enemy.y = tower.x + radius, tower.y
                    tower.update(distance_game, 0.01)
                    assert len(distance_game.projectiles) == 1, (combat_stage, kind, level)
                    shot = distance_game.projectiles[0]
                    enemy.x += 0.1
                    tower.cooldown = 0.0
                    tower.update(distance_game, 0.01)
                    assert len(distance_game.projectiles) == 1, (combat_stage, kind, level)
                    hp = enemy.hp
                    shot.update(distance_game, 5.0)
                    assert enemy.hp < hp, (combat_stage, kind, level)
                    enemy.x -= 0.2
                    tower.update(distance_game, 0.01)
                    assert len(distance_game.projectiles) == 2, (combat_stage, kind, level)
        enemy.reached_gate = True
        assert not distance_game.targets_in_range(tower.x, tower.y, radius)

        barracks = TDTower("barracks", test_site, level=3)
        test_site.tower = barracks
        for level, rally in enumerate((205, 212, 220, 235), 1):
            probe = TDTower("barracks", test_site, level=level)
            assert math.isclose(probe.attack_range(), rally * distance_game.world_scale)
            assert math.isclose(probe.barracks_leash(), (rally + 75) * distance_game.world_scale)
        barracks.rally_x, barracks.rally_y = barracks.x + 300, barracks.y
        distance_game.clamp_barracks_rallies()
        assert barracks.rally_x == barracks.x + barracks.attack_range()
        barracks.rally_x = barracks.x + barracks.attack_range()
        barracks.rally_y = barracks.y - 18
        soldier = TDSoldier(distance_game.next_id(), barracks, 3)
        gx, gy = soldier.guard_point(distance_game)
        soldier.x, soldier.y = gx, gy
        enemy.reached_gate = False
        edge = barracks.x + barracks.barracks_leash() + soldier.MELEE_RANGE
        enemy.x, enemy.y = edge, barracks.y
        enemy.hp = 9999.0
        soldier.update(distance_game, 3.0)
        assert soldier.target_uid == enemy.uid and enemy.blocker_uid == soldier.uid
        assert td_point_in_radius(barracks.x, barracks.y, soldier.x, soldier.y, barracks.barracks_leash())
        assert enemy.hp < 9999.0
        enemy.x += 0.01
        hp = enemy.hp
        soldier.update(distance_game, 3.0)
        assert soldier.target_uid is None and enemy.blocker_uid is None and enemy.hp == hp
        assert td_distance((gx, gy), (soldier.x, soldier.y)) <= 3.001

        sniper = TDTower("arrow", test_site, level=3)
        sniper.specialization = "sniper"
        flier = TDEnemy(distance_game.next_id(), "flying", 1, 45, 0, road, lengths, total, 0)
        flier.x, flier.y = sniper.x + sniper.attack_range(), sniper.y
        enemy.x, enemy.y = sniper.x, sniper.y
        distance_game.enemies = [enemy, flier]
        distance_game.projectiles = []
        sniper.update(distance_game, 0.01)
        assert len(distance_game.projectiles) == 1 and distance_game.projectiles[0].target_uid == flier.uid
        assert math.isclose(sniper.damage_against(flier), sniper.damage() * 1.75)
        assert flier not in distance_game.targets_in_range(sniper.x, sniper.y, TDTower("arrow", test_site).attack_range())
        flier.x += 0.1
        sniper.cooldown = 0.0
        distance_game.enemies = [flier]
        sniper.update(distance_game, 0.01)
        assert len(distance_game.projectiles) == 1

testcase td_sniper_specialization_range_visual:
    pause 0.4
    python:
        battle = TDGame(2)
        site = battle.sites[0]
        battle.selected_site = site.key
        battle.game_speed = 0.0
        battle.gold = 1000
        td_chapter_stars[25] = 2
        renpy.store.td_meta_arrow = 8
        td_level4_tower_unlocks["arrow"] = 27
        battle.build_tower("arrow")
        assert site.tower.attack_range() == 315
        battle.upgrade_selected()
        assert site.tower.level == 2 and site.tower.attack_range() == 330
        assert "570" in td_specialization_stat_text(site.tower, "sniper")
        while battle.guide_lines:
            battle.advance_guide()
        renpy.store.td_game = battle
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_sniper_before_upgrade" max_pixel_difference 0.001
    click "鷹眼狙擊"
    pause 0.2
    python:
        tower = td_game.selected().tower
        assert tower.level == 3 and tower.specialization == "sniper" and tower.attack_range() == 570
        assert "570" in tower.stat_text() and "×1.75" in tower.stat_text()
        assert "605" in td_tower_upgrade_preview(tower)
    screenshot "td_sniper_after_upgrade" max_pixel_difference 0.001
    click expression ("升級 %d 金錢" % td_game.selected().tower.upgrade_cost())
    assert eval td_game.selected().tower.level == 4 and td_game.selected().tower.attack_range() == 605
    screenshot "td_sniper_tier_four" max_pixel_difference 0.001

testcase td_garrison_boundaries_and_rally_reset:
    python:
        td_chapter_stars[25] = 2
        td_level4_tower_unlocks["barracks"] = 23
        renpy.store.td_meta_barracks = 8
        td_recruited_bosses["warlord"] = True
        renpy.store.td_selected_boss = None
        battle = TDGame(33)
        site = battle.sites[4]
        tower = TDTower("barracks", site, level=4)
        site.tower = tower
        tower.garrison_key = "warlord"
        battle.sync_garrison_heroes()
        commander = battle.garrison_heroes[0]
        auto_post = (commander.dest_x, commander.dest_y)
        battle.selected_site = site.key
        battle.select_barracks_rally()
        battle.command_barracks_rally(tower.x + tower.attack_range(), tower.y)
        manual_post = (commander.dest_x, commander.dest_y)
        assert manual_post != auto_post and manual_post == battle.barracks_guard_point(tower, 3)
        road, lengths, total = battle.path_data[0]
        actor = TDEnemy(battle.next_id(), "ground", 2, 33, 0, road, lengths, total, 0)
        actor.hp = 10000
        battle.enemies = [actor]
        edge = tower.x + tower.barracks_leash()
        commander.x, commander.y = edge, tower.y
        actor.x, actor.y = edge + commander.MELEE_RANGE, tower.y
        commander.target_uid = actor.uid
        actor.blocker_uid = commander.uid
        commander.update(battle, 0.1)
        assert td_point_in_radius(tower.x, tower.y, commander.x, commander.y, tower.barracks_leash())
        assert actor.hp < 10000

        actor.x += 0.05
        hp_at_edge = actor.hp
        commander.attack_cd = 0
        commander.update(battle, 0.3)
        assert actor.hp == hp_at_edge and actor.blocker_uid is None and commander.target_uid is None
        assert td_point_in_radius(tower.x, tower.y, commander.x, commander.y, tower.barracks_leash())

        commander.x, commander.y = edge + 75, tower.y
        actor.x, actor.y = commander.x + 30, commander.y
        commander.target_uid = actor.uid
        actor.blocker_uid = commander.uid
        battle.clear_barracks_rally()
        assert (commander.dest_x, commander.dest_y) == auto_post
        assert actor.blocker_uid is None and commander.target_uid is None
        commander.update(battle, 1.0)
        assert td_point_in_radius(tower.x, tower.y, commander.x, commander.y, tower.barracks_leash())
        assert commander.target_uid is None

        free_hero = TDHero(battle.next_id(), "warlord", actor.x - 75, actor.y)
        battle.hero = free_hero
        free_hero.update(battle, 0.1)
        assert free_hero.target_uid == actor.uid and actor.blocker_uid == free_hero.uid
        assert free_hero.x > edge and actor.hp < hp_at_edge

testcase td_early_map_geometry_visual:
    python:
        renpy.store.td_game = TDGame(1)
        td_game.game_speed = 0.0
        td_game.sites[0].tower = TDTower("arrow", td_game.sites[0])
        td_game.selected_site = td_game.sites[0].key
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    keysym "K_F7"
    screenshot "td_geometry_stage_01" max_pixel_difference 0.001
    python:
        renpy.store.td_game = TDGame(2)
        td_game.game_speed = 0.0
        td_game.sites[2].tower = TDTower("barracks", td_game.sites[2])
        td_game.selected_site = td_game.sites[2].key
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_geometry_stage_02" max_pixel_difference 0.001
    python:
        renpy.store.td_game = TDGame(3)
        td_game.game_speed = 0.0
        td_game.clear_selection()
        for route_index, (road, lengths, total) in enumerate(td_game.path_data):
            for lane in (-1, 1):
                runner = TDEnemy(td_game.next_id(), "ground", 1, 3, route_index, road, lengths, total, lane)
                runner.distance = total * (0.42 + lane * 0.045 + route_index * 0.07)
                runner.set_path_position()
                td_game.enemies.append(runner)
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_geometry_stage_03" max_pixel_difference 0.001
    keysym "K_F7"
    run MainMenu(confirm=False)

testcase td_north_post_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 30
        td_chapter_stars[30] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        td_migrate_save()
        assert td_unlocked_chapter == 31
        assert td_can_enter_chapter(31) and not td_can_enter_chapter(32)
        assert td_campaign_arc(30) == 6 and td_campaign_arc(31) == 7
        assert td_stage_display_name(30).startswith("第3章・第10關")
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    screenshot "td_north_post_campaign_menu" max_pixel_difference 0.001
    click pos (444, 560)
    pause 0.7
    assert screen "td_story_scene"
    keysym "K_RETURN" until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 31 and td_game.witness_hp == 3 and len(td_game.sites) == 7
    python:
        td_game.game_speed = 0.0
        seizer_road, seizer_lengths, seizer_total = td_game.path_data[0]
        marked_enemy = TDEnemy(td_game.next_id(), "night_seizer", 2, 31, 0, seizer_road, seizer_lengths, seizer_total, -1)
        marked_enemy.distance = seizer_total * 0.62
        marked_enemy.set_path_position()
        td_game.enemies.append(marked_enemy)
        td_game.clear_selection()
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_north_post_battle" max_pixel_difference 0.001
    keysym "K_F7"
    screenshot "td_north_post_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        old_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.3
    click pos (441, 527)
    assert eval td_game.selected_site == "site_1"
    click "弓箭塔 75 金錢"
    assert eval td_game.sites[1].tower.kind == "arrow"
    screenshot "td_north_post_small_window" max_pixel_difference 0.001
    python:
        renpy.set_physical_size(old_window_size)
        import io
        td_game.witness_hp = 2
        save_buffer = io.BytesIO()
        renpy.loadsave.dump(td_game, save_buffer)
        restored_game = renpy.loadsave.loads(save_buffer.getvalue())
        assert restored_game.witness_hp == 2 and restored_game.sites[1].tower.kind == "arrow"
        assert len(restored_game.enemies) == 1 and restored_game.enemies[0].kind == "night_seizer"
        td_game.enemies = []
        td_game.wave = td_game.max_waves
        td_game.gate_hp -= 1
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[31] > 0
        renpy.restart_interaction()
    pause 0.3
    click "回目錄"
    assert screen "td_story_scene"
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_north_post_witness_rules:
    python:
        witness_test = TDGame(31)
        assert witness_test.level["waves"][0].count("night_seizer") == 0
        assert witness_test.level["waves"][1].count("night_seizer") == 1
        assert witness_test.level["waves"][-1].count("night_seizer") == 3
        gate_before = witness_test.gate_hp
        road, lengths, total = witness_test.path_data[0]
        ordinary = TDEnemy(witness_test.next_id(), "ground", 1, 31, 0, road, lengths, total, 0)
        ordinary.distance = total - 560
        ordinary.set_path_position()
        witness_test.enemies = [ordinary]
        witness_test.update(0.01)
        assert witness_test.witness_hp == 3 and ordinary in witness_test.enemies
        for remaining in (2, 1, 0):
            seizer = TDEnemy(witness_test.next_id(), "night_seizer", 2, 31, 0, road, lengths, total, 0)
            seizer.distance = total - (road[-1][0] - witness_test.level["witness_crossing"])
            seizer.set_path_position()
            witness_test.enemies.append(seizer)
            witness_test.update(0.01)
            assert witness_test.witness_hp == remaining
            assert seizer not in witness_test.enemies and witness_test.gate_hp == gate_before
        assert witness_test.game_over and not witness_test.victory
        witness_test.enemies = []
        witness_test.wave = witness_test.max_waves
        witness_test.finish_wave_if_clear()
        assert not witness_test.victory and not td_chapter_stars.get(31)

testcase td_north_post_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        for seed, field_plan in ((31, ("arrow", "barracks", "arrow", "magic", "arrow", "arrow", "barracks")),
                                 (417, ("barracks", "arrow", "arrow", "cannon", "magic", "arrow", "arrow"))):
            renpy.random.seed(seed)
            renpy.store.td_meta_arrow = 5
            renpy.store.td_meta_barracks = 5
            renpy.store.td_meta_magic = 4
            renpy.store.td_meta_cannon = 4
            battle = TDGame(31)
            for site, kind in zip(battle.sites, field_plan):
                battle.select_site(site.key)
                if battle.selected_site != site.key:
                    battle.select_site(site.key)
                battle.build_tower(kind)
                assert site.tower is not None, (seed, kind, battle.gold)
            for site_number in (3, 4):
                battle.selected_site = battle.sites[site_number].key
                battle.upgrade_selected()
            battle.start_wave()
            for tick in range(7000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 30 == 0:
                    for site_number in (3, 4, 1, 0, 2, 5, 6):
                        tower = battle.sites[site_number].tower
                        if tower.level == 1 and battle.gold >= tower.upgrade_cost():
                            battle.selected_site = battle.sites[site_number].key
                            battle.upgrade_selected()
                            break
                battle.update(0.10)
            print("Stage 31 seed %d, wave %d, gate %d, witness %d, gold %d, kills %d" %
                (seed, battle.wave, battle.gate_hp, battle.witness_hp, battle.gold, battle.kills))
            assert battle.victory and not battle.game_over, (seed, battle.wave, battle.gate_hp, battle.witness_hp)
            assert td_chapter_stars.get(31, 0) > 0

testcase td_floodgate_tide_boundaries:
    python:
        flood_test = TDGame(32)
        left_edge, right_edge = flood_test.level["flood_span"]
        for wave in (1, 2, 9):
            flood_test.wave = wave
            for route, (road, lengths, total) in enumerate(flood_test.path_data):
                infantry = TDEnemy(flood_test.next_id(), "ground", wave, 32, route, road, lengths, total, 1)
                active = route == (wave - 1) % 2
                for x in (left_edge - 0.01, left_edge, right_edge, right_edge + 0.01):
                    infantry.x = x
                    expected = 0.7 if active and left_edge <= x <= right_edge else 1.0
                    assert flood_test.enemy_speed_multiplier(infantry) == expected
                infantry.distance = (left_edge + right_edge) / 2 - road[0][0]
                infantry.set_path_position()
                distance_before = infantry.distance
                infantry.advance_on_path(flood_test, 0.25)
                assert abs(infantry.distance - distance_before - 0.25 * infantry.speed * (0.7 if active else 1.0)) < 0.0001
                flier = TDEnemy(flood_test.next_id(), "flying", wave, 32, route, road, lengths, total, 0)
                flier.x = infantry.x
                assert flood_test.enemy_speed_multiplier(flier) == 1.0
        flood_test.wave = 0
        assert flood_test.enemy_speed_multiplier(infantry) == 1.0

testcase td_floodgate_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        plans = (
            (32, (5, 5, 4, 4), ("arrow", "barracks", "arrow", "magic", "cannon", "arrow", "arrow"),
                (3, 6, 0, 4, 2, 5, 1), ()),
            (448, (4, 4, 5, 4), ("magic", "arrow", "barracks", "arrow", "magic", "arrow", "cannon"),
                (3, 4, 0, 6, 5, 2, 1), ((3, "sniper"), (4, "arcane"), (6, "lightning"))),
        )
        for seed, workshops, towers, upgrades, branches in plans:
            renpy.random.seed(seed)
            (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
                renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = workshops
            td_level4_blueprints_claimed[32] = False
            td_level4_blueprint_inventory[32] = False
            battle = TDGame(32)
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, kind, battle.gold)
            thief_routes = set()
            battle.start_wave()
            for tick in range(9500):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                battle.update(0.10)
                thief_routes.update(enemy.path_index for enemy in battle.enemies if enemy.kind == "thief")
                if battle.loots:
                    battle.collect_loot(battle.loots[0].uid)
            print("Stage 32 seed %d wave %d gate %d gold %d kills %d paper %s thief routes %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills,
                  battle.thief_loot_collected, thief_routes))
            assert battle.victory and not battle.game_over and battle.wave == 9
            assert thief_routes == {1}
            assert battle.thief_loot_collected and td_level4_blueprint_inventory[32]
            assert td_chapter_stars.get(32, 0) > 0 and not td_blueprint_thief_should_spawn(32)
        td_chapter_stars[25] = 2
        td_level4_tower_unlocks["barracks"] = 23
        renpy.store.td_meta_magic = 8
        assert not td_use_level4_blueprint(32, "magic")
        td_level4_tower_unlocks["arrow"] = 27
        renpy.store.td_meta_magic = 7
        assert not td_use_level4_blueprint(32, "magic")
        renpy.store.td_meta_magic = 8
        assert not td_use_level4_blueprint(32, "cannon")
        assert td_use_level4_blueprint(32, "magic")
        assert td_level4_tower_unlocks["magic"] == 32 and not td_level4_blueprint_inventory[32]
        assert TDGame(32).tower_level_cap("magic") == 4 and TDGame(32).tower_level_cap("cannon") == 3

testcase td_floodgate_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 31
        td_chapter_stars[31] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        td_migrate_save()
        assert td_unlocked_chapter == 32 and td_can_enter_chapter(32)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (702, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 32 and td_game.wave == 0 and len(td_game.sites) == 7
    click pos (848, 534)
    assert eval td_game.selected_site == "site_3"
    click "弓箭塔 75 金錢"
    assert eval td_game.sites[3].tower.kind == "arrow"
    click "開始第一波"
    assert eval td_game.wave == 1 and td_game.current_batch_route == 0
    python:
        import io
        td_game.game_speed = 0.0
        td_game.clear_selection()
        td_game.enemies = []
        for index, (road, lengths, total) in enumerate(td_game.path_data):
            for kind, d, lane in (("ground", 740, -1), ("sword", 880, 1)):
                unit = TDEnemy(td_game.next_id(), kind, 1, 32, index, road, lengths, total, lane)
                unit.distance = d
                unit.set_path_position()
                td_game.enemies.append(unit)
        buffer = io.BytesIO()
        renpy.loadsave.dump(td_game, buffer)
        restored = renpy.loadsave.loads(buffer.getvalue())
        assert restored.wave == 1 and restored.sites[3].tower.kind == "arrow"
        assert restored.enemy_speed_multiplier(restored.enemies[0]) == 0.7
        assert restored.enemy_speed_multiplier(restored.enemies[2]) == 1.0
        assert restored.level["flood_span"] == td_game.level["flood_span"]
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_floodgate_battle" max_pixel_difference 0.001
    keysym "K_F7"
    screenshot "td_floodgate_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("1-1")
        click "設定"
        click "儲存"
        click "欄位 1"
        assert eval renpy.can_load("1-1")
        python:
            disk_battle = renpy.loadsave.get_save_data("1-1")["td_game"]
            assert disk_battle.wave == 1 and disk_battle.sites[3].tower.kind == "arrow" and disk_battle.gold == 1045
        click "返回遊戲"
        $ td_game.gold -= 17
        click "設定"
        click "讀取"
        click "欄位 1"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval (td_game.gold == 1045 and td_game.wave == 1 and td_game.sites[3].tower.kind == "arrow")
        assert eval td_game.enemy_speed_multiplier(td_game.enemies[0]) == 0.7
    python:
        td_game.wave = td_game.max_waves
        td_game.enemies = []
        td_game.spawn_queue = []
        td_game.gate_hp -= 1
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[32]
        renpy.restart_interaction()
    pause 0.3
    click "回目錄"
    assert screen "td_story_scene"
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_granary_escort_rules:
    python:
        battle = TDGame(33)
        escort = battle.relief_escort
        escort.dispatch(battle, 0)
        assert escort.sent == 0 and escort.wagon is None
        battle.wave = 2
        escort.dispatch(battle, 0)
        wagon = escort.wagon
        assert escort.sent == 1 and wagon.path == battle.level["cart_paths"][0]
        road, lengths, total = battle.path_data[0]
        guard = TDEnemy(battle.next_id(), "ground", 2, 33, 0, road, lengths, total, 0)
        flier = TDEnemy(battle.next_id(), "flying", 2, 33, 0, road, lengths, total, 0)
        flier.x, flier.y = wagon.x, wagon.y
        guard.x, guard.y = wagon.x - wagon.THREAT_RADIUS, wagon.y
        battle.enemies = [guard, flier]
        escort.update(battle, 1.0)
        assert wagon.blocked and wagon.distance == 0 and wagon.hp == 88
        guard.x -= 0.01
        escort.update(battle, 0.25)
        assert not wagon.blocked and wagon.distance == 32 and wagon.hp == 88
        guard.x, guard.y = wagon.x, wagon.y
        guard.reached_gate = True
        escort.update(battle, 0.25)
        assert not wagon.blocked and wagon.distance == 64
        guard.reached_gate = False
        guard.x, guard.y = wagon.x, wagon.y
        escort.update(battle, 8.0)
        assert escort.wagon is None and not battle.game_over and escort.delivered == 0
        escort.dispatch(battle, 1)
        assert escort.sent == 1
        battle.enemies = []
        battle.wave = 3
        escort.dispatch(battle, 1)
        escort.update(battle, 10.0)
        assert escort.delivered == 1 and battle.gold_earned == escort.DELIVERY_REWARD
        battle.wave = battle.max_waves
        assert not escort.can_dispatch(battle)
        battle.spawn_queue = ["ground"]
        escort.dispatch(battle, 0)
        assert escort.sent == 3 and escort.wagon.route_index == 0
        battle.spawn_queue = []
        battle.gate_hp -= 1
        battle.finish_wave_if_clear()
        assert not battle.victory and not battle.game_over
        escort.update(battle, 10.0)
        battle.finish_wave_if_clear()
        assert battle.victory and escort.delivered == 2 and battle.gold_earned == 2 * escort.DELIVERY_REWARD

        lost = TDGame(33)
        for wave in (2, 3):
            lost.wave = wave
            lost.relief_escort.dispatch(lost, 0)
            guard.x, guard.y = lost.relief_escort.wagon.x, lost.relief_escort.wagon.y
            lost.enemies = [guard]
            lost.relief_escort.update(lost, 9.0)
        assert lost.game_over and lost.gate_hp == lost.max_gate_hp and lost.relief_escort.failure == "lost"

        late = TDGame(33)
        late.wave = late.max_waves
        late.finish_wave_if_clear()
        assert late.game_over and not late.victory and late.relief_escort.failure == "unfinished"
        breached = TDGame(33)
        breached.gate_hp = 0
        breached.update(TD_TICK)
        assert breached.game_over and breached.relief_escort.failure is None

testcase td_granary_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        plans = (
            (33, (5, 5, 4, 4), ("arrow", "barracks", "magic", "arrow", "arrow", "cannon", "arrow"),
                (6, 5, 4, 3, 0, 2, 1), (), ((2, 0, False), (4, 1, True))),
            (451, (4, 4, 5, 4), ("magic", "arrow", "arrow", "magic", "cannon", "barracks", "arrow"),
                (6, 4, 3, 5, 2, 0, 1), ((6, "sniper"), (4, "lightning"), (3, "arcane")),
                ((3, 1, True), (6, 0, False))),
        )
        for seed, workshops, towers, upgrades, branches, launches in plans:
            renpy.random.seed(seed)
            (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
                renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = workshops
            battle = TDGame(33)
            escort = battle.relief_escort
            dispatches = []
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, kind, battle.gold)
            battle.start_wave()
            for tick in range(9000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if escort.sent < len(launches):
                    wave, side, wait_for_deployment = launches[escort.sent]
                    if (battle.wave == wave and (not wait_for_deployment or not battle.wave_active)
                            and escort.can_dispatch(battle)):
                        escort.dispatch(battle, side)
                        dispatches.append((wave, side))
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                battle.update(0.10)
            print("Stage 33 seed %d wave %d gate %d gold %d kills %d wagons %d/%d dispatches %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills,
                    escort.delivered, escort.sent, dispatches))
            assert battle.victory and not battle.game_over and battle.wave == 9
            assert escort.delivered == 2 and escort.sent == 2
            assert dispatches == [(wave, side) for wave, side, wait in launches]
            assert td_chapter_stars.get(33, 0) > 0

testcase td_granary_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 32
        td_chapter_stars[32] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        td_migrate_save()
        assert td_unlocked_chapter == 33 and td_can_enter_chapter(33)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (959, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 33 and td_game.wave == 0 and len(td_game.sites) == 7
    click pos (960, 790)
    assert eval td_game.selected_site == "site_6"
    click "弓箭塔 75 金錢"
    assert eval td_game.sites[6].tower.kind == "arrow"
    $ td_game.game_speed = 0.0
    click "開始第一波"
    assert eval td_game.wave == 1 and not td_game.relief_escort.can_dispatch(td_game)
    python:
        td_game.clear_selection()
        td_game.spawn_queue = []
        td_game.wave_active = False
        td_game.start_wave(automatic=True)
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_granary_dispatch" max_pixel_difference 0.001
    python:
        granary_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.35
    assert eval renpy.get_physical_size() == (1100, 660)
    screenshot "td_granary_dispatch_small_window" max_pixel_difference 0.001
    click "西道發車"
    assert eval td_game.relief_escort.wagon.route_index == 0 and td_game.relief_escort.sent == 1
    $ renpy.set_physical_size(granary_window_size)
    pause 0.3
    python:
        import io
        escort = td_game.relief_escort
        td_game.enemies = []
        escort.update(td_game, 450.0 / escort.wagon.SPEED)
        for index, (road, lengths, total) in enumerate(td_game.path_data):
            traveler = TDEnemy(td_game.next_id(), "ground" if index == 0 else "ice_halberdier", 2, 33, index, road, lengths, total, 0)
            traveler.distance = td_closest_path_distance(road, lengths, *road[23 if index == 0 else 17])[1]
            traveler.set_path_position()
            td_game.enemies.append(traveler)
        escort.update(td_game, 1.0)
        assert escort.wagon.blocked and escort.wagon.hp == 88 and escort.wagon.distance == 450
        buffer = io.BytesIO()
        renpy.loadsave.dump(td_game, buffer)
        restored = renpy.loadsave.loads(buffer.getvalue())
        assert restored.relief_escort.sent == 1 and restored.relief_escort.wagon.blocked
        assert restored.relief_escort.wagon.distance == 450 and restored.relief_escort.wagon.hp == 88
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_granary_escort" max_pixel_difference 0.001
    keysym "K_F7"
    screenshot "td_granary_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("1-2")
        click "設定"
        click "儲存"
        click "欄位 2"
        assert eval renpy.can_load("1-2")
        python:
            disk_battle = renpy.loadsave.get_save_data("1-2")["td_game"]
            assert disk_battle.relief_escort.wagon.route_index == 0 and disk_battle.relief_escort.wagon.hp == 88
        click "返回遊戲"
        $ td_game.relief_escort.wagon.hp = 4.0
        click "設定"
        click "讀取"
        click "欄位 2"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval (td_game.wave == 2 and td_game.sites[6].tower.kind == "arrow")
        assert eval (td_game.relief_escort.wagon.blocked and td_game.relief_escort.wagon.hp == 88 and td_game.relief_escort.wagon.distance == 450)
        assert eval td_game.relief_escort.sent == 1
        assert eval td_distance((td_game.relief_escort.wagon.x, td_game.relief_escort.wagon.y), (509, 622)) < 0.001
    python:
        td_game.enemies = []
        td_game.spawn_queue = []
        td_game.relief_escort.update(td_game, 10.0)
        assert td_game.relief_escort.delivered == 1
        td_game.wave_active = False
        td_game.start_wave(automatic=True)
        # The test fixture has no active enemies, but the live wave queues them.
        for line in list(td_game.guide_lines):
            td_game.advance_guide()
        renpy.restart_interaction()
    pause 0.2
    click "東道發車"
    assert eval td_game.relief_escort.wagon.route_index == 1
    python:
        td_game.spawn_queue = []
        td_game.enemies = []
        td_game.wave = td_game.max_waves
        td_game.gate_hp -= 1
        td_game.relief_escort.update(td_game, 10.0)
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[33]
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_granary_victory" max_pixel_difference 0.001
    click "回目錄"
    assert screen "td_story_scene"
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_night_market_lamp_boundaries:
    python:
        battle = TDGame(34)
        lights = battle.market_lights
        assert lights.lit == 0 and lights.cooldown == 0
        assert not lights.can_switch(battle, 0) and not lights.can_switch(battle, 2)
        lights.switch(battle, 1)
        assert lights.lit == 1 and lights.cooldown == 12.0 and not lights.can_switch(battle, 0)
        renpy.store.td_game = battle
        battle.game_speed = 0
        td_update_game(4.0)
        assert lights.cooldown == 12.0
        battle.update(11.99)
        lights.switch(battle, 0)
        assert lights.lit == 1
        battle.update(0.02)
        lights.switch(battle, 0)
        assert lights.lit == 0 and lights.cooldown == 12.0
        renpy.store.td_game = None

        road, lengths, total = battle.path_data[0]
        scout = TDEnemy(battle.next_id(), "masked_scout", 4, 34, 0, road, lengths, total, 0)
        ordinary = TDEnemy(battle.next_id(), "ground", 4, 34, 0, road, lengths, total, 0)
        for side, (left, right, y) in enumerate(lights.spans):
            lights.lit = 1 - side
            scout.y = ordinary.y = y
            for x, concealed in ((left - 0.01, False), (left, True),
                    (right, True), (right + 0.01, False)):
                scout.x = ordinary.x = x
                assert lights.conceals(scout) == concealed and not lights.conceals(ordinary)
            lights.lit = side
            scout.x = (left + right) / 2
            assert not lights.conceals(scout)

        lights.lit = 0
        scout.x, scout.y = 1160, 679
        ordinary.x, ordinary.y = 1150, 679
        assert abs(scout.render_x + 311.5 * scout.zoom - scout.x) < 0.001
        assert abs(scout.render_y + 614 * scout.zoom - scout.y) < 0.001
        for kind in ("arrow", "magic", "cannon"):
            tower = TDTower(kind, battle.sites[3], level=2)
            assert td_point_in_radius(tower.x, tower.y, scout.x, scout.y, tower.attack_range())
            battle.enemies = [scout]
            battle.projectiles = []
            tower.update(battle, 0.01)
            assert not battle.projectiles
            battle.enemies.append(ordinary)
            tower.update(battle, 0.01)
            assert battle.projectiles[0].target_uid == ordinary.uid

        battle.enemies = [scout]
        battle.projectiles = []
        archer = TDTower("arrow", battle.sites[3], level=2)
        lights.update(12.0)
        lights.switch(battle, 1)
        archer.update(battle, 0.01)
        projectile = battle.projectiles[0]
        assert projectile.target_uid == scout.uid
        lights.update(12.0)
        lights.switch(battle, 0)
        assert lights.conceals(scout)
        hp_before = scout.hp
        projectile.update(battle, 1.0)
        assert projectile.done and scout.hp < hp_before

        barracks = TDTower("barracks", battle.sites[3], level=2)
        soldier = TDSoldier(battle.next_id(), barracks, 0)
        soldier.x, soldier.y = soldier.guard_point(battle)
        hp_before = scout.hp
        soldier.update(battle, 1.0)
        assert scout.blocker_uid == soldier.uid and scout.hp < hp_before
        hp_before = scout.hp
        battle.impact_meteor(TDMeteor(scout.x, scout.y, 20, friendly=True))
        assert scout.hp < hp_before
        battle.victory = True
        lights.update(12.0)
        lights.switch(battle, 1)
        assert lights.lit == 0

        # A battle from the original eight-site preview keeps working after the
        # layout change. Refund removed towers and keep occupied surviving sites.
        legacy = TDGame(34)
        legacy.site_geometry_revision = 8
        previous_positions = ((285, 124), (277, 495), (635, 221), (701, 625),
            (995, 468), (1106, 854), (1375, 503), (1635, 786))
        legacy.sites = [TDBuildSite(index, *pos) for index, pos in enumerate(previous_positions)]
        retired = legacy.sites[0]
        retired.tower = TDTower("arrow", retired, level=2)
        existing = legacy.sites[1]
        existing.tower = TDTower("barracks", existing)
        legacy.sync_soldiers()
        survivor = legacy.soldiers[0]
        initial_gold = legacy.gold
        legacy.market_lights.lit = 1
        renpy.store.td_game = legacy
        assert td_refresh_loaded_site_geometry() and not td_refresh_loaded_site_geometry()
        assert len(legacy.sites) == 6 and legacy.site_geometry_revision == 9
        assert legacy.sites[0].tower is existing.tower and survivor in legacy.soldiers
        assert existing.tower.site_key == "site_0" and (existing.tower.x, existing.tower.y) == (277, 495)
        assert legacy.gold == initial_gold + 75 + 150 and legacy.market_lights.lit == 1
        renpy.store.td_game = None

testcase td_night_market_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        plans = (
            (34, (5, 5, 4, 4), ("barracks", "arrow", "magic", "barracks", "cannon", "arrow"),
                (3, 4, 5, 2, 1, 0), (), False),
            (452, (4, 4, 5, 4), ("magic", "arrow", "arrow", "magic", "arrow", "cannon"),
                (4, 3, 5, 2, 1, 0), ((4, "sniper"), (3, "arcane"), (5, "lightning")), True),
        )
        for seed, workshops, towers, upgrades, branches, switch_lamps in plans:
            renpy.random.seed(seed)
            (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
                renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = workshops
            battle = TDGame(34)
            lights = battle.market_lights
            assert battle.gold == battle.level["start_gold"]
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, kind, battle.gold)
            battle.start_wave()
            lit_switches = []
            shaded_blocks = set()
            revealed_scouts = set()
            targeted_after_reveal = set()
            for tick in range(9000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                for scout in battle.enemies:
                    if lights.conceals(scout) and scout.blocker_uid is not None:
                        shaded_blocks.add(scout.uid)
                other_side = 1 - lights.lit
                if switch_lamps and lights.can_switch(battle, other_side):
                    present = [scout.uid for scout in battle.enemies if lights.conceals(scout)]
                    if present:
                        lights.switch(battle, other_side)
                        revealed_scouts.update(present)
                        lit_switches.append((battle.wave, lights.lit))
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                battle.update(0.1)
                lit_left, lit_right = lights.spans[lights.lit][:2]
                for shot in battle.projectiles:
                    if shot.target_uid in revealed_scouts:
                        candidate = battle.enemy_by_uid(shot.target_uid)
                        if candidate is not None and lit_left <= candidate.x <= lit_right:
                            targeted_after_reveal.add(shot.target_uid)
            print("Stage 34 seed %d wave %d gate %d gold %d kills %d shaded blocks %d revealed %d aimed %d switches %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills, len(shaded_blocks),
                    len(revealed_scouts), len(targeted_after_reveal), lit_switches))
            assert battle.victory and not battle.game_over and battle.wave == 8
            assert td_chapter_stars.get(34, 0) > 0
            if switch_lamps:
                assert {side for wave, side in lit_switches} == {0, 1}
                assert len(targeted_after_reveal) >= 3
            else:
                assert shaded_blocks and not lit_switches and lights.lit == 0

        undefended = TDGame(34)
        undefended.selected_site = undefended.sites[0].key
        undefended.build_tower("arrow")
        undefended.start_wave()
        undefended.sell_selected()
        for tick in range(1000):
            undefended.update(0.1)
            if undefended.game_over:
                break
        assert undefended.game_over and undefended.gate_hp == 0 and not undefended.victory, (undefended.wave, undefended.gate_hp)

testcase td_night_market_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 33
        td_chapter_stars[33] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_unlocked_chapter == 34 and td_can_enter_chapter(34)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (1218, 560)
    assert screen "td_story_scene"
    pause 0.35
    screenshot "td_night_market_briefing" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 34 and td_game.wave == 0 and len(td_game.sites) == 6
    click pos (1375, 503)
    assert eval td_game.selected_site == "site_4"
    click "弓箭塔 75 金錢"
    assert eval td_game.sites[4].tower.kind == "arrow"
    click pos (277, 495)
    assert eval td_game.selected_site == "site_0"
    click "士兵營 90 金錢"
    click pos (701, 625)
    assert eval td_game.selected_site == "site_2"
    click "魔法台 145 金錢"
    click pos (1635, 786)
    assert eval td_game.selected_site == "site_5"
    click "大砲塔 220 金錢"
    assert eval [site.tower.kind for site in td_game.sites if site.tower] == ["barracks", "magic", "arrow", "cannon"]
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites if site.tower)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    assert eval td_game.wave == 1 and td_game.market_lights.lit == 0
    python:
        td_game.clear_selection()
        road, lengths, total = td_game.path_data[0]
        for x, y, lane in ((410, 367, 1), (1250, 679, -1)):
            scout = TDEnemy(td_game.next_id(), "masked_scout", 1, 34, 0, road, lengths, total, lane)
            scout.distance = td_closest_path_distance(road, lengths, x, y)[1]
            scout.set_path_position()
            td_game.enemies.append(scout)
        renpy.restart_interaction()
    pause 0.35
    screenshot "td_night_market_north_lit" max_pixel_difference 0.001
    click pos (1375, 503)
    assert eval td_game.selected_site == "site_4"
    keysym "K_F7"
    screenshot "td_night_market_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.clear_selection()
        market_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.35
    assert eval renpy.get_physical_size() == (1100, 660)
    click "照亮南棚"
    assert screen "tower_defence_game"
    assert eval (td_game.market_lights.lit == 1 and td_game.market_lights.cooldown == 12.0)
    assert eval (td_game.market_lights.conceals(td_game.enemies[0]) and not td_game.market_lights.conceals(td_game.enemies[1]))
    screenshot "td_night_market_south_lit_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(market_window_size)
    pause 0.3
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("1-3")
        click "設定"
        click "儲存"
        click "欄位 3"
        assert eval renpy.can_load("1-3")
        python:
            saved_battle = renpy.loadsave.get_save_data("1-3")["td_game"]
            assert saved_battle.market_lights.lit == 1 and saved_battle.market_lights.cooldown == 12.0
        click "返回遊戲"
        python:
            td_game.market_lights.lit = 0
            td_game.market_lights.cooldown = 4.0
        click "設定"
        click "讀取"
        click "欄位 3"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval (td_game.wave == 1 and td_game.sites[4].tower.kind == "arrow")
        assert eval (td_game.market_lights.lit == 1 and td_game.market_lights.cooldown == 12.0)
        assert eval (td_game.market_lights.conceals(td_game.enemies[0]) and not td_game.market_lights.conceals(td_game.enemies[1]))
        assert eval abs(td_game.enemies[0].x - 410) < 0.001
    python:
        td_game.spawn_queue = []
        td_game.enemies = []
        td_game.wave = td_game.max_waves
        td_game.gate_hp -= 1
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[34]
        renpy.restart_interaction()
    pause 0.3
    click "回目錄"
    assert screen "td_story_scene"
    pause 0.35
    screenshot "td_night_market_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_old_bell_budgeted_battles:
    python:
        import time
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        plans = (
            (35, (5, 5, 4, 4), None, ("barracks", "arrow", "arrow", "barracks", "arrow", "magic"),
                (4, 5, 1, 2, 0, 3), ((4, "triple"), (2, "sniper"), (5, "arcane"))),
            (453, (5, 4, 5, 4), "crown_prince", ("arrow", "arrow", "arrow", "barracks", "magic", "cannon"),
                (0, 5, 4, 1, 2, 3), ((4, "arcane"), (5, "lightning"), (2, "sniper"))),
        )
        td_recruited_bosses["crown_prince"] = True
        td_boss_levels["crown_prince"] = 4
        for seed, workshops, field_hero, towers, upgrades, branches in plans:
            renpy.random.seed(seed)
            (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
                renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = workshops
            renpy.store.td_selected_boss = field_hero
            battle = TDGame(35)
            if field_hero:
                battle.hero.command(330, 177, battle)
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, kind, battle.gold)
            battle.start_wave()
            assert battle.spawn_queue[:3] == [("ground", 0, -1), ("sword", 1, -1), ("ground", 0, 1)]
            both_roads = set()
            seen_spawns = {}
            elapsed_ticks = []
            rally_x = battle.paths[0][-6][0]
            for tick in range(9000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                before = time.perf_counter()
                battle.update(0.1)
                elapsed_ticks.append(time.perf_counter() - before)
                inbound = set()
                for enemy in battle.enemies:
                    if enemy.uid not in seen_spawns:
                        seen_spawns[enemy.uid] = (battle.wave, enemy.path_index, enemy.kind, enemy.lane)
                    if enemy.x < rally_x and seen_spawns[enemy.uid][0] == battle.wave:
                        inbound.add(enemy.path_index)
                if inbound == {0, 1}:
                    both_roads.add(battle.wave)
            p95_ms = sorted(elapsed_ticks)[int(0.95 * len(elapsed_ticks))] * 1000
            print("Stage 35 seed %d wave %d gate %d gold %d kills %d simultaneous %s p95 %.3f ms" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills, sorted(both_roads), p95_ms))
            assert battle.victory and not battle.game_over and battle.wave == 8
            assert both_roads == set(range(1, 9)) and td_chapter_stars.get(35, 0)
            for wave_index, columns in enumerate(battle.level["route_waves"], 1):
                for column_index, column in enumerate(columns):
                    actual = [spawn for spawn in seen_spawns.values()
                        if spawn[:2] == (wave_index, column_index)]
                    assert len(actual) == len(column), (wave_index, column_index, actual)
                    for position, spawn in enumerate(actual):
                        assert spawn[2:] == (column[position], 1 if position % 2 else -1)

        renpy.store.td_selected_boss = None
        undefended = TDGame(35)
        undefended.build_tower("arrow")
        undefended.start_wave()
        undefended.sell_selected()
        for tick in range(1000):
            undefended.update(0.1)
            if undefended.game_over:
                break
        assert undefended.game_over and undefended.gate_hp == 0 and not undefended.victory

testcase td_old_bell_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 34
        td_chapter_stars[34] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_unlocked_chapter == 35 and td_can_enter_chapter(35)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (1476, 560)
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_old_bell_briefing" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 35 and td_game.wave == 0 and len(td_game.sites) == 6
    click pos (823, 515)
    assert eval td_game.selected_site is None
    click pos (350, 304)
    assert eval td_game.selected_site == "site_0"
    click "士兵營 90 金錢"
    click pos (456, 746)
    assert eval td_game.selected_site == "site_1"
    click "弓箭塔 75 金錢"
    click pos (1177, 179)
    assert eval td_game.selected_site == "site_2"
    click "魔法台 145 金錢"
    click pos (973, 935)
    assert eval td_game.selected_site == "site_3"
    click "弓箭塔 75 金錢"
    click pos (1513, 393)
    assert eval td_game.selected_site == "site_4"
    click "弓箭塔 75 金錢"
    python:
        bell_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.35
    assert eval renpy.get_physical_size() == (1100, 660)
    click pos (1541, 679)
    assert eval td_game.selected_site == "site_5"
    click "大砲塔 220 金錢"
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.clear_selection()
        for bell_tick in range(38):
            td_game.update(0.1)
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        assert td_game.spawn_queue
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_old_bell_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(bell_window_size)
    pause 0.35
    click pos (1513, 393)
    assert eval td_game.selected_site == "site_4"
    keysym "K_F7"
    screenshot "td_old_bell_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("1-4")
        click "設定"
        click "儲存"
        click "欄位 4"
        assert eval renpy.can_load("1-4")
        click "返回遊戲"
        $ td_game.spawn_queue = []
        $ td_game.enemies = []
        click "設定"
        click "讀取"
        click "欄位 4"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.wave == 1 and len(td_game.built_towers()) == 6
        python:
            saved_bell = renpy.loadsave.get_save_data("1-4")["td_game"]
            assert td_game.spawn_queue and td_game.spawn_queue == saved_bell.spawn_queue
            assert [(enemy.uid, enemy.path_index, enemy.distance) for enemy in td_game.enemies] == [
                (enemy.uid, enemy.path_index, enemy.distance) for enemy in saved_bell.enemies]
            pending_kind, pending_route, pending_lane = td_game.spawn_queue[0]
            old_uid = td_game.uid
            td_game.update(td_game.spawn_timer + 0.001)
            entering = td_game.enemy_by_uid(old_uid + 1)
            assert entering is not None and (entering.kind, entering.path_index, entering.lane) == (pending_kind, pending_route, pending_lane)
    python:
        td_game.spawn_queue = []
        td_game.enemies = []
        td_game.wave = td_game.max_waves
        td_game.gate_hp -= 1
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[35]
        renpy.restart_interaction()
    pause 0.3
    click "回目錄"
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_old_bell_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_dye_works_independent_gates:
    python:
        renpy.store.td_gate_reinforcement = 2
        for breached_route in (0, 1):
            dye_game = TDGame(36)
            assert dye_game.gate_hp == dye_game.south_gate_hp == 7
            assert dye_game.calculate_stars() == 3
            dye_game.wave = dye_game.max_waves
            for point in range(7):
                road, lengths, total = dye_game.path_data[breached_route]
                attacker = TDEnemy(dye_game.next_id(), "ground", dye_game.wave, 36,
                    breached_route, road, lengths, total, 0)
                attacker.distance = total - 0.1
                attacker.set_path_position()
                dye_game.enemies.append(attacker)
            dye_game.update(0.1)
            assert dye_game.game_over and not dye_game.victory
            if breached_route == 0:
                assert (dye_game.gate_hp, dye_game.south_gate_hp) == (0, 7)
            else:
                assert (dye_game.gate_hp, dye_game.south_gate_hp) == (7, 0)
            assert dye_game.calculate_stars() == 2

testcase td_dye_works_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        plans = (
            (36, None, ("arrow", "barracks", "arrow", "barracks", "magic"),
                (4, 0, 2, 3, 1), ((4, "arcane"), (0, "sniper"), (2, "triple"))),
            (454, "shadow_general", ("arrow", "magic", "barracks", "arrow", "magic"),
                (3, 0, 4, 2, 1), ((3, "triple"), (0, "sniper"), (1, "arcane"))),
        )
        td_recruited_bosses["shadow_general"] = True
        td_boss_levels["shadow_general"] = 3
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        for seed, field_hero, towers, upgrades, branches in plans:
            renpy.random.seed(seed)
            renpy.store.td_selected_boss = field_hero
            battle = TDGame(36)
            assert battle.gold == battle.level["start_gold"]
            if field_hero is not None:
                battle.hero.command(900, 244, battle)
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, kind, battle.gold)
            battle.start_wave()
            separate_fronts = set()
            for tick in range(9000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                battle.update(0.1)
                if {enemy.path_index for enemy in battle.enemies if enemy.x > 540} == {0, 1}:
                    separate_fronts.add(battle.wave)
            print("Stage 36 seed %d wave %d gate %d south %d gold %d kills %d separate fronts %s" %
                (seed, battle.wave, battle.gate_hp, battle.south_gate_hp, battle.gold,
                    battle.kills, sorted(separate_fronts)))
            assert battle.victory and not battle.game_over and battle.wave == 9
            assert battle.gate_hp > 0 and battle.south_gate_hp > 0
            assert len(separate_fronts) >= 5 and td_chapter_stars.get(36, 0)

testcase td_dye_works_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 35
        td_chapter_stars[35] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_unlocked_chapter == 36 and td_can_enter_chapter(36)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (443, 560)
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_dye_works_briefing" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 36 and len(td_game.sites) == 5
    click pos (735, 210)
    click "弓箭塔 75 金錢"
    click pos (1127, 417)
    click "士兵營 90 金錢"
    click pos (695, 884)
    click "弓箭塔 75 金錢"
    click pos (1253, 909)
    click "大砲塔 220 金錢"
    python:
        dye_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.35
    assert eval renpy.get_physical_size() == (1100, 660)
    click pos (636, 523)
    click "魔法台 145 金錢"
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.clear_selection()
        # Keep the real first-wave queue and represent both occupied branches
        # while a third enemy crosses the southern gate.
        for path_index, (road, lengths, total) in enumerate(td_game.path_data):
            skirmisher = TDEnemy(td_game.next_id(), "sword" if path_index else "ice_halberdier", 1, 36,
                path_index, road, lengths, total, 1)
            skirmisher.distance = total * 0.47
            skirmisher.set_path_position()
            td_game.enemies.append(skirmisher)
        road, lengths, total = td_game.path_data[1]
        runner = TDEnemy(td_game.next_id(), "desert_lancer", 1, 36, 1, road, lengths, total, 0)
        runner.distance = total - 0.1
        runner.set_path_position()
        td_game.enemies.append(runner)
        td_game.update(0.01)
        assert td_game.gate_hp == 5 and td_game.south_gate_hp == 4
        renpy.restart_interaction()
    pause 0.35
    screenshot "td_dye_works_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(dye_window_size)
    pause 0.35
    click pos (636, 505)
    keysym "K_F7"
    screenshot "td_dye_works_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("1-5")
        click "設定"
        click "儲存"
        click "欄位 5"
        assert eval renpy.can_load("1-5")
        click "返回遊戲"
        $ td_game.south_gate_hp = 1
        click "設定"
        click "讀取"
        click "欄位 5"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gate_hp == 5 and td_game.south_gate_hp == 4
        assert eval td_game.wave == 1 and len(td_game.built_towers()) == 5
    python:
        td_game.spawn_queue = []
        td_game.enemies = []
        td_game.wave = td_game.max_waves
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[36] and td_game.earned_stars <= 2
        renpy.restart_interaction()
    pause 0.3
    click "回目錄"
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_dye_works_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_foundry_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (37, ("barracks", "arrow", "arrow", "magic", "arrow", "cannon"),
                (2, 3, 5, 4, 1, 0), ((2, "sniper"), (3, "arcane"), (4, "triple"))),
            (637, ("arrow", "magic", "barracks", "arrow", "magic", "arrow"),
                (3, 5, 4, 2, 0, 1), ((3, "sniper"), (5, "triple"), (4, "arcane"))),
        )
        for seed, towers, upgrades, branches in plans:
            renpy.random.seed(seed)
            td_level4_blueprints_claimed.pop(37, None)
            td_level4_blueprint_inventory.pop(37, None)
            battle = TDGame(37)
            assert battle.gold == battle.level["start_gold"] and len(battle.sites) == 6
            assert battle.path_data[1][2] < battle.path_data[0][2] * 0.75
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, battle.gold)
            battle.start_wave()
            courier_route = None
            separate_fronts = set()
            for tick in range(9000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                battle.update(0.1)
                if {enemy.path_index for enemy in battle.enemies if 640 < enemy.x < 1432} == {0, 1}:
                    separate_fronts.add(battle.wave)
                for enemy in battle.enemies:
                    if enemy.kind == "thief":
                        courier_route = enemy.path_index
                        assert battle.wave == 8 and not enemy.blockable
                for crate in list(battle.loots):
                    assert not td_level4_blueprint_inventory.get(37)
                    battle.collect_loot(crate.uid)
            print("Stage 37 seed %d wave %d gate %d gold %d kills %d paper %s separate fronts %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills,
                    td_level4_blueprint_inventory.get(37), sorted(separate_fronts)))
            assert battle.victory and not battle.game_over and battle.wave == 8
            assert battle.gate_hp > 0 and len(separate_fronts) >= 5
            assert courier_route == 1 and battle.thief_killed and td_level4_blueprint_inventory.get(37)
            assert td_chapter_stars.get(37, 0)
            assert not td_blueprint_thief_should_spawn(37)

testcase td_foundry_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 36
        td_chapter_stars[36] = 2
        td_chapter_stars[25] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_level4_blueprints_claimed.pop(37, None)
        td_level4_blueprint_inventory.pop(37, None)
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_can_enter_chapter(37)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (702, 560)
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_foundry_briefing" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 37 and len(td_game.sites) == 6
    click pos (1015, 378)
    assert eval td_game.selected_site is None
    click pos (281, 325)
    click "士兵營 90 金錢"
    click pos (666, 215)
    click "弓箭塔 75 金錢"
    click pos (792, 642)
    click "弓箭塔 75 金錢"
    click pos (1137, 817)
    click "魔法台 145 金錢"
    click pos (1550, 325)
    click "弓箭塔 75 金錢"
    python:
        foundry_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.35
    click pos (1511, 651)
    click "大砲塔 220 金錢"
    assert eval renpy.get_physical_size() == (1100, 660)
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    python:
        td_game.clear_selection()
        td_game.game_speed = 0.0
        td_game.wave = td_game.max_waves - 1
        td_game.start_wave(automatic=True)
        assert td_game.spawn_queue.count(("thief", 1, 0)) == 1
        for step in range(160):
            if td_game.guide_key == "thief_warning_37" and td_game.guide_lines:
                break
            while td_game.guide_lines:
                td_game.advance_guide()
            td_game.update(0.05)
        assert td_game.guide_key == "thief_warning_37" and td_game.spawn_queue[0] == ("thief", 1, 0)
        renpy.restart_interaction()
    click "明白了"
    python:
        td_game.update(0.11)
        courier = next(enemy for enemy in td_game.enemies if enemy.kind == "thief")
        assert courier.path_index == 1
        courier.distance = sum(td_game.path_data[1][1][:11])
        courier.set_path_position()
        renpy.restart_interaction()
    pause 0.35
    screenshot "td_foundry_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(foundry_window_size)
    pause 0.35
    click pos (1137, 805)
    keysym "K_F7"
    screenshot "td_foundry_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.clear_selection()
        courier.hp = 0
        td_game.update(0.01)
        assert len(td_game.loots) == 1 and not td_level4_blueprint_inventory.get(37)
        renpy.restart_interaction()
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("1-6")
        click "設定"
        click "儲存"
        click "欄位 6"
        assert eval renpy.can_load("1-6")
        click "返回遊戲"
        $ td_game.loots.clear()
        click "設定"
        click "讀取"
        click "欄位 6"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.wave == 8 and len(td_game.loots) == 1 and len(td_game.built_towers()) == 6
    click pos (1109, 675)
    assert screen "td_item_acquired_popup"
    assert eval td_level4_blueprint_inventory[37] and not td_game.loots
    click "確認"
    click "明白了"
    python:
        td_game.spawn_queue = []
        td_game.enemies = []
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[37]
        renpy.restart_interaction()
    pause 0.3
    click "回目錄"
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_foundry_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    python:
        td_level4_tower_unlocks.clear()
        td_level4_tower_unlocks.update({"barracks": 23, "arrow": 27})
        renpy.store.td_meta_cannon = 8
        assert not td_use_level4_blueprint(37, "cannon")
        td_level4_tower_unlocks["magic"] = 32
        renpy.store.td_meta_cannon = 7
        assert not td_use_level4_blueprint(37, "cannon")
        renpy.store.td_meta_cannon = 8
        assert not td_use_level4_blueprint(37, "arrow")
        renpy.store.td_item_detail_key = td_level4_blueprint_item_key(37)
        renpy.store.td_item_box_tab = "items"
    click "道具箱"
    click "使用"
    screenshot "td_foundry_research" max_pixel_difference 0.001
    click "大砲塔　Lv.8"
    assert eval td_level4_tower_unlocks["cannon"] == 37 and not td_level4_blueprint_inventory[37]
    python:
        assert not td_use_level4_blueprint(37, "cannon")
        foundry = TDGame(37)
        assert foundry.tower_level_cap("cannon") == 4
        site = foundry.sites[5]
        site.tower = TDTower("cannon", site, level=3)
        foundry.selected_site = site.key
        foundry.gold = site.tower.upgrade_cost()
        foundry.upgrade_selected()
        assert site.tower.level == 4 and foundry.gold == 0
    run MainMenu(confirm=False)

testcase td_east_store_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (38, True, ("arrow", "barracks", "arrow", "magic", "arrow"),
                (2, 4, 3, 1, 0), ((2, "piercing"), (4, "triple"), (3, "arcane"), (0, "sniper"))),
            (38, False, ("arrow", "magic", "magic", "arrow", "arrow"),
                (2, 4, 3, 1, 0), ((4, "triple"), (2, "arcane"), (3, "sniper"), (1, "arcane"), (0, "piercing"))),
        )
        for seed, use_barriers, towers, upgrades, branches in plans:
            renpy.random.seed(seed)
            battle = TDGame(38)
            barriers = battle.freight_barriers
            assert battle.gold == battle.level["start_gold"] and len(battle.sites) == 5
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, battle.gold)
            assert not barriers.can_lower(battle)
            battle.start_wave()
            separate_fronts = set()
            slowed = set()
            for tick in range(11000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if use_barriers and barriers.can_lower(battle):
                    approaching = [enemy for enemy in battle.enemies if not enemy.is_flying and
                        25 <= barriers.distances[enemy.path_index] - enemy.distance <= 80]
                    if approaching:
                        target = max(approaching, key=lambda e: e.speed)
                        barriers.lower(battle, target.path_index)
                for enemy in battle.enemies:
                    if not enemy.is_flying and barriers.slows(enemy):
                        slowed.add(enemy.uid)
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                battle.update(0.1)
                if {enemy.path_index for enemy in battle.enemies if enemy.y > 150 and enemy.x < 1309} == {0, 1}:
                    separate_fronts.add(battle.wave)
            print("Stage 38 seed %d wave %d gate %d gold %d kills %d slowed %d simultaneous %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills, len(slowed), sorted(separate_fronts)))
            assert battle.victory and not battle.game_over and battle.wave == 9
            assert battle.gate_hp > 0 and len(separate_fronts) >= 5
            assert len(slowed) >= 8 if use_barriers else not slowed

testcase td_east_store_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 37
        td_chapter_stars[37] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_can_enter_chapter(38)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (960, 560)
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_east_store_briefing" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 38 and len(td_game.sites) == 5
    click pos (1020, 700)
    assert eval td_game.selected_site is None
    click pos (316, 302)
    click "弓箭塔 75 金錢"
    click pos (593, 696)
    click "士兵營 90 金錢"
    click pos (1152, 494)
    click "魔法台 145 金錢"
    click pos (1703, 443)
    click "弓箭塔 75 金錢"
    python:
        east_store_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.35
    click pos (1487, 901)
    click "大砲塔 220 金錢"
    assert eval renpy.get_physical_size() == (1100, 660)
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    assert eval not td_game.freight_barriers.can_lower(td_game)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.clear_selection()
        barriers = td_game.freight_barriers
        # The entry screen must allow use after the last wave member has
        # deployed, while the troops are still walking to the road control.
        td_game.spawn_queue = []
        td_game.begin_next_wave_countdown_if_deployed()
        for route, kind in ((0, "ground"), (1, "ice_halberdier"), (1, "flying")):
            points, lengths, total = td_game.path_data[route]
            unit = TDEnemy(td_game.next_id(), kind, 1, 38, route, points, lengths, total, 0)
            unit.distance = barriers.distances[route] - barriers.HALF_LENGTH
            unit.set_path_position()
            td_game.enemies.append(unit)
        assert not td_game.wave_active and barriers.can_lower(td_game)
        renpy.restart_interaction()
    click "落北路貨欄"
    python:
        barriers = td_game.freight_barriers
        assert barriers.route == 1 and barriers.remaining == 5.0 and barriers.cooldown == 22.0
        assert [td_game.enemy_speed_multiplier(unit) for unit in td_game.enemies] == [1.0, 0.30, 1.0]
        infantry = td_game.enemies[1]
        infantry.distance -= 0.01
        assert td_game.enemy_speed_multiplier(infantry) == 1.0
        infantry.distance += 0.01
        barriers.lower(td_game, 0)
        assert barriers.route == 1
        td_game.update(1.0)
        assert barriers.remaining == 4.0 and barriers.cooldown == 21.0
        renpy.restart_interaction()
    pause 0.35
    screenshot "td_east_store_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(east_store_window_size)
    pause 0.35
    keysym "K_F7"
    screenshot "td_east_store_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("2-1")
        click "設定"
        click "儲存"
        click "2"
        click "欄位 1"
        assert eval renpy.can_load("2-1")
        click "返回遊戲"
        $ td_game.freight_barriers.update(22.0)
        click "設定"
        click "讀取"
        click "2"
        click "欄位 1"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.wave == 1 and len(td_game.built_towers()) == 5
        assert eval td_game.freight_barriers.route == 1 and td_game.freight_barriers.cooldown == 21.0
        run FilePage("1")
    python:
        barriers = td_game.freight_barriers
        barriers.update(4.0)
        assert barriers.route is None and not barriers.can_lower(td_game)
        barriers.update(17.0)
        assert barriers.can_lower(td_game)
        renpy.restart_interaction()
    click "落西路貨欄"
    assert eval td_game.freight_barriers.route == 0 and td_game.freight_barriers.remaining == 5.0
    python:
        td_game.spawn_queue = []
        td_game.enemies = []
        td_game.wave = td_game.max_waves
        td_game.gate_hp = 3
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[38]
        renpy.restart_interaction()
    pause 0.3
    click "回目錄"
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_east_store_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_council_porticoes_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (39, ("arrow", "magic", "arrow", "arrow", "magic"),
                (1, 2, 4, 3, 0), ((2, "piercing"), (4, "chain"), (1, "arcane"), (3, "triple"), (0, "sniper"))),
            (639, ("arrow", "arrow", "magic", "magic", "arrow"),
                (1, 4, 2, 3, 0), ((4, "triple"), (1, "piercing"), (2, "arcane"), (3, "arcane"), (0, "sniper"))),
        )
        for seed, towers, upgrades, branches in plans:
            renpy.random.seed(seed)
            battle = TDGame(39)
            assert battle.gold == battle.level["start_gold"] and len(battle.sites) == 5
            assert tuple(sum(bool(column) for column in wave) for wave in battle.level["route_waves"]) == (2, 2, 2, 2, 3, 3, 3, 3, 3)
            assert battle.paths[0][-6:] == battle.paths[1][-6:] == battle.paths[2][-6:]
            road_totals = [total for path, lengths, total in battle.path_data]
            assert road_totals[2] < min(road_totals[:2])
            merge_distances = [sum(lengths[:-5]) for path, lengths, total in battle.path_data]
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, battle.gold)
            battle.start_wave()
            three_fronts = set()
            seen_lanes = set()
            for tick in range(11000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                battle.update(0.1)
                fronts = set()
                for enemy in battle.enemies:
                    if 45.0 < enemy.distance < merge_distances[enemy.path_index]:
                        fronts.add(enemy.path_index)
                if len(fronts) == 3:
                    three_fronts.add(battle.wave)
                seen_lanes.update((enemy.path_index, enemy.lane_offset) for enemy in battle.enemies)
            print("Stage 39 seed %d wave %d gate %d gold %d kills %d three fronts %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills, sorted(three_fronts)))
            assert battle.victory and not battle.game_over and battle.wave == 9
            assert battle.gate_hp > 0 and three_fronts.issuperset(range(5, 10))
            assert seen_lanes == {(route, offset) for route in range(3) for offset in (-20, 20)}

testcase td_council_porticoes_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 38
        td_chapter_stars[38] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_can_enter_chapter(39)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (1218, 560)
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_council_porticoes_briefing" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 39 and len(td_game.sites) == 5
    click pos (1130, 568)
    assert eval td_game.selected_site is None
    click pos (369, 259)
    click "弓箭塔 75 金錢"
    click pos (843, 379)
    click "魔法台 145 金錢"
    click pos (822, 700)
    click "士兵營 90 金錢"
    click pos (1379, 244)
    click "弓箭塔 75 金錢"
    python:
        porticoes_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.35
    click pos (1502, 710)
    click "大砲塔 220 金錢"
    assert eval renpy.get_physical_size() == (1100, 660)
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    screenshot "td_council_porticoes_opening" max_pixel_difference 0.001
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        assert {entry[1] for entry in td_game.spawn_queue} == {0, 1}
        td_game.clear_selection()
        td_game.spawn_queue.clear()
        td_game.wave_active = False
        td_game.wave = 4
        td_game.start_wave(automatic=True)
        for step in range(65):
            while td_game.guide_lines:
                td_game.advance_guide()
            td_game.update(0.05)
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1, 2}
        assert {entry[1] for entry in td_game.spawn_queue} == {0, 1, 2}
        renpy.restart_interaction()
    pause 0.35
    screenshot "td_council_porticoes_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(porticoes_window_size)
    pause 0.35
    keysym "K_F7"
    screenshot "td_council_porticoes_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("2-2")
        click "設定"
        click "儲存"
        click "2"
        click "欄位 2"
        assert eval renpy.can_load("2-2")
        click "返回遊戲"
        python:
            td_game.spawn_queue.clear()
            td_game.enemies.clear()
        click "設定"
        click "讀取"
        click "2"
        click "欄位 2"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        python:
            battle_on_disk = renpy.loadsave.get_save_data("2-2")["td_game"]
            assert td_game.wave == 5 and len(td_game.built_towers()) == 5
            assert td_game.spawn_queue == battle_on_disk.spawn_queue
            assert len(td_game.enemies) == len(battle_on_disk.enemies)
            for live, saved in zip(td_game.enemies, battle_on_disk.enemies):
                assert (live.path_index, live.distance, live.lane_offset) == (saved.path_index, saved.distance, saved.lane_offset)
        run FilePage("1")
    python:
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.wave = td_game.max_waves
        td_game.gate_hp = 3
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[39]
        renpy.restart_interaction()
    pause 0.3
    click "回目錄"
    assert screen "td_story_scene"
    pause 0.3
    screenshot "td_council_porticoes_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_council_hearing_escort_rules:
    python:
        battle = TDGame(40)
        escort = battle.council_escort
        assert not escort.can_send(battle, 0)
        battle.wave = 2
        assert escort.can_send(battle, 0)
        assert not escort.can_send(battle, 1) and not escort.can_send(battle, 2)
        assert not escort.can_send(battle, -1) and not escort.can_send(battle, 3)
        escort.send(battle, 0)
        cart = escort.couriers[0]
        assert cart.path == battle.paths[0][8:]
        escort.send(battle, 0)
        assert escort.couriers == {0: cart}
        road, lengths, total = battle.path_data[0]
        pursuer = TDEnemy(battle.next_id(), "night_seizer", 2, 40, 0, road, lengths, total, 0)
        pursuer.x, pursuer.y = cart.x + cart.THREAT_RADIUS, cart.y
        battle.enemies = [pursuer]
        escort.update(battle, 0.5)
        assert cart.blocked and cart.distance == 0.0 and cart.hp == cart.MAX_HP - 6.0
        pursuer.x += 0.01
        escort.update(battle, 0.5)
        assert not cart.blocked and cart.distance == cart.SPEED * 0.5
        flier = TDEnemy(battle.next_id(), "flying", 2, 40, 0, road, lengths, total, 0)
        flier.x, flier.y = cart.x, cart.y
        battle.enemies = [flier]
        escort.update(battle, 0.5)
        assert not cart.blocked and cart.hp == cart.MAX_HP - 6.0
        pursuer.x, pursuer.y = cart.x, cart.y
        battle.enemies = [pursuer]
        cart.hp = 1.0
        escort.update(battle, 0.5)
        assert battle.game_over and not battle.victory and escort.failure == 0
        assert "馬料收據" in escort.failure_detail()

        battle = TDGame(40)
        battle.wave = battle.max_waves
        battle.finish_wave_if_clear()
        assert battle.game_over and not battle.victory and battle.council_escort.failure == -1

        battle = TDGame(40)
        escort = battle.council_escort
        battle.wave = 6
        for document in range(3):
            escort.send(battle, document)
            route, node, first_wave = battle.level["hearing_routes"][document]
            assert escort.couriers[document].path == battle.paths[route][node:]
        battle.wave = battle.max_waves
        battle.gate_hp = 4
        battle.gold_earned = 500
        battle.finish_wave_if_clear()
        assert not battle.game_over and not battle.victory
        escort.update(battle, 15.0)
        battle.finish_wave_if_clear()
        assert battle.victory and not battle.game_over and escort.delivered == {0, 1, 2}
        assert not escort.couriers and not escort.can_send(battle, 0)
        carry_after = td_meta_gold
        record_after = td_chapter_stars[40]
        battle.finish_wave_if_clear()
        assert td_meta_gold == carry_after and td_chapter_stars[40] == record_after

testcase td_council_hearing_budgeted_battles:
    python:
        import time
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (40, ("arrow", "magic", "arrow", "arrow", "magic"),
                (2, 4, 1, 3, 0), ((2, "triple"), (4, "arcane"), (1, "chain"), (3, "sniper"), (0, "sniper")), (2, 4, 6), 7.0),
            (640, ("arrow", "arrow", "magic", "magic", "arrow"),
                (1, 4, 2, 3, 0), ((4, "triple"), (1, "piercing"), (2, "arcane"), (3, "chain"), (0, "sniper")), (3, 5, 8), 8.0),
        )
        for seed, towers, upgrades, branches, schedule, release_age in plans:
            renpy.random.seed(seed)
            battle = TDGame(40)
            escort = battle.council_escort
            assert battle.gold == battle.level["start_gold"] and len(battle.sites) == 5
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, battle.gold)
            battle.start_wave()
            wave_number = battle.wave
            wave_age = 0.0
            sent = []
            blocked = set()
            update_times = []
            for tick in range(12000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if battle.wave != wave_number:
                    wave_number = battle.wave
                    wave_age = 0.0
                if wave_age >= release_age:
                    for document, target_wave in enumerate(schedule):
                        if battle.wave == target_wave and escort.can_send(battle, document):
                            escort.send(battle, document)
                            sent.append((battle.wave, document))
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                frame_start = time.perf_counter()
                battle.update(0.1)
                update_times.append((time.perf_counter() - frame_start) * 1000.0)
                wave_age += 0.1
                blocked.update(document for document, cart in escort.couriers.items() if cart.blocked)
            percentile = sorted(update_times)[int(len(update_times) * 0.95)]
            print("Stage 40 seed %d wave %d gate %d gold %d kills %d deliveries %r blocked %r sent %r failure %r p95 %.3f ms" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills,
                    sorted(escort.delivered), sorted(blocked), sent, escort.failure, percentile))
            assert battle.victory and not battle.game_over and battle.wave == 10
            assert battle.gate_hp > 0 and escort.delivered == {0, 1, 2}
            assert [wave for wave, document in sent] == list(schedule)

testcase td_council_hearing_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 39
        td_chapter_stars[39] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_can_enter_chapter(40)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (1476, 560)
    assert screen "td_story_scene"
    pause 0.25
    screenshot "td_council_hearing_briefing" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 40 and len(td_game.sites) == 5
    click pos (1349, 519)
    assert eval td_game.selected_site is None
    click pos (256, 487)
    click "弓箭塔 75 金錢"
    click pos (599, 375)
    click "魔法台 145 金錢"
    click pos (598, 752)
    click "士兵營 90 金錢"
    click pos (1205, 265)
    click "弓箭塔 75 金錢"
    python:
        hearing_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (1261, 803)
    click "大砲塔 220 金錢"
    assert eval renpy.get_physical_size() == (1100, 660)
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.clear_selection()
        td_game.spawn_queue.clear()
        td_game.wave_active = False
        td_game.wave = 5
        td_game.start_wave(automatic=True)
        while td_game.guide_lines:
            td_game.advance_guide()
        renpy.restart_interaction()
    click "送出馬料收據"
    click "送出秤重原聯"
    python:
        for step in range(21):
            td_game.update(0.1)
        assert set(td_game.council_escort.couriers) == {0, 1}
        assert td_game.council_escort.couriers[0].distance > 0
        assert td_game.council_escort.couriers[1].distance > 0
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_council_hearing_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(hearing_window_size)
    pause 0.3
    keysym "K_F7"
    screenshot "td_council_hearing_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("2-3")
        click "設定"
        click "儲存"
        click "2"
        click "欄位 3"
        assert eval renpy.can_load("2-3")
        click "返回遊戲"
        $ td_game.council_escort.couriers.clear()
        click "設定"
        click "讀取"
        click "2"
        click "欄位 3"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        python:
            hearing_on_disk = renpy.loadsave.get_save_data("2-3")["td_game"]
            assert td_game.wave == 6 and td_game.spawn_queue == hearing_on_disk.spawn_queue
            assert len(td_game.built_towers()) == 5 and set(td_game.council_escort.couriers) == {0, 1}
            for document, current in td_game.council_escort.couriers.items():
                saved = hearing_on_disk.council_escort.couriers[document]
                assert (current.path, current.distance, current.hp) == (saved.path, saved.distance, saved.hp)
        run FilePage("1")
    click "送出議門名冊"
    python:
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.wave = td_game.max_waves
        td_game.gate_hp = 4
        td_game.finish_wave_if_clear()
        assert not td_game.victory and not td_game.game_over
        for step in range(90):
            td_game.update(0.1)
        assert td_game.victory and td_chapter_stars[40]
        assert td_game.council_escort.delivered == {0, 1, 2}
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_council_hearing_complete" max_pixel_difference 0.001
    click "回目錄"
    assert screen "td_story_scene"
    click pos (1280, 713) until screen "td_story_choice" timeout 8.0
    pause 0.25
    screenshot "td_council_hearing_choices" max_pixel_difference 0.001
    click "先請證人說"
    assert screen "td_story_scene"
    assert eval td_story_choice_value("council_hearing") == "witness"
    assert eval "我站著說就好" in renpy.get_screen("td_story_scene").scope["dialogue"]
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_council_hearing_english_verdict:
    pause 0.8
    python:
        renpy.store.td_game = TDGame(40)
        renpy.store.td_story_skipping = False
        renpy.change_language("english")
        assert all(not td_test_contains_cjk(td_l10n(doc)) for doc in TD_HEARING_DOCUMENTS)
        assert all(not td_test_contains_cjk(td_l10n(choice["title"])) for choice in TD_COUNCIL_HEARING_CHOICES)
    run Jump("td_council_hearing_aftermath")
    pause 0.25
    assert screen "td_story_scene"
    click "Skip Story"
    click "Skip Now"
    assert screen "td_story_choice"
    click "Send out the copies first"
    assert screen "td_story_scene"
    assert eval td_story_choice_value("council_hearing") == "copies"
    assert eval "Use as much paper" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    pause 0.25
    screenshot "td_council_hearing_english" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    pause 0.25
    run Jump("td_council_hearing_aftermath")
    pause 0.25
    assert screen "td_story_scene"
    click "Skip Story"
    click "Skip Now"
    assert screen "td_story_choice"
    click "Compare the originals first"
    assert screen "td_story_scene"
    assert eval td_story_choice_value("council_hearing") == "compare"
    assert eval "Move the table" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    $ renpy.change_language(None)
    run MainMenu(confirm=False)

testcase td_ferry_arrival_timing:
    python:
        battle = TDGame(41)
        battle.selected_site = battle.sites[0].key
        battle.build_tower("arrow")
        battle.start_wave()
        assert battle.route_wave_age == 0.0
        assert battle.route_arrival_remaining(1) == 6.0
        for step in range(55):
            battle.update(0.1)
        assert 0.4 < battle.route_arrival_remaining(1) < 0.6
        assert all(enemy.path_index == 0 for enemy in battle.enemies)
        assert battle.spawn_queue[0] == ("sword", 1, -1)
        for step in range(7):
            battle.update(0.1)
        assert battle.route_arrival_remaining(1) == 0.0
        assert any(enemy.path_index == 1 and enemy.lane_offset == -20 for enemy in battle.enemies)
        battle.spawn_queue.clear()
        battle.enemies.clear()
        battle.wave_active = False
        battle.start_wave(automatic=True)
        assert battle.route_wave_age == 0.0 and battle.route_arrival_remaining(2) == 7.0
        while battle.guide_lines:
            battle.advance_guide()
        for step in range(71):
            battle.update(0.1)
        assert any(enemy.path_index == 2 and enemy.lane_offset == -20 for enemy in battle.enemies)
        assert all(enemy.path_index != 1 for enemy in battle.enemies)

testcase td_ferry_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (41, ("arrow", "magic", "arrow", "magic", "arrow"),
                (2, 3, 4, 1, 0), ((2, "sniper"), (4, "triple"), (3, "chain"), (1, "arcane"), (0, "sniper"))),
            (641, ("arrow", "arrow", "barracks", "magic", "arrow"),
                (3, 4, 2, 1, 0), ((3, "arcane"), (4, "triple"), (1, "piercing"), (0, "sniper"))),
        )
        for seed, towers, upgrades, branches in plans:
            renpy.random.seed(seed)
            battle = TDGame(41)
            assert battle.gold == battle.level["start_gold"] and len(battle.sites) == 5
            assert battle.paths[0][-7:] == battle.paths[1][-7:] == battle.paths[2][-7:]
            assert battle.paths[1][-14:] == battle.paths[2][-14:]
            assert battle.path_data[2][2] < battle.path_data[1][2] < battle.path_data[0][2]
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, battle.gold)
            battle.start_wave()
            three_fronts = set()
            seen_arrivals = set()
            for tick in range(12000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                previous_spawn = battle.spawn_index
                battle.update(0.1)
                if battle.spawn_index != previous_spawn:
                    route = battle.enemies[-1].path_index
                    assert battle.route_arrival_remaining(route) == 0.0
                    seen_arrivals.add((battle.wave, route))
                active_routes = {enemy.path_index for enemy in battle.enemies if enemy.x < 1486}
                if len(active_routes) == 3:
                    three_fronts.add(battle.wave)
            print("Stage 41 seed %d wave %d gate %d gold %d kills %d arrivals %d three fronts %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills, len(seen_arrivals), sorted(three_fronts)))
            assert battle.victory and not battle.game_over and battle.wave == 9
            assert battle.gate_hp > 0 and three_fronts.issuperset(range(4, 10))
            assert len(seen_arrivals) == 24

testcase td_ferry_campaign_entry:
    $ _test.timeout = 25.0
    pause 0.8
    python:
        renpy.store.td_game = None
        renpy.store.td_unlocked_chapter = 40
        td_chapter_stars.pop(40, None)
        td_chapter_stars.pop(41, None)
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_story_choices["council_hearing"] = "copies"
        assert not td_can_enter_chapter(41)
        council = TDGame(40)
        council.wave = council.max_waves
        council.gate_hp -= 1
        council.council_escort.delivered = {0, 1, 2}
        # Reproduce the preceding build's level cap while writing the result.
        campaign_end = TD_LAST_CHAPTER
        try:
            renpy.store.TD_LAST_CHAPTER = 40
            council.finish_wave_if_clear()
        finally:
            renpy.store.TD_LAST_CHAPTER = campaign_end
        assert council.victory and td_chapter_stars[40] == 2 and td_unlocked_chapter == 40
        assert not td_can_enter_chapter(41)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("2-4")
        click "設定"
        click "儲存"
        click "2"
        click "欄位 4"
        assert eval renpy.can_load("2-4")
        click "返回遊戲"
        $ td_chapter_stars.pop(40, None)
        click "設定"
        click "讀取"
        click "2"
        click "欄位 4"
        assert screen "confirm"
        click "確認"
        assert screen "td_title_menu"
        python:
            old_result = renpy.loadsave.get_save_data("2-4")
            assert old_result["td_unlocked_chapter"] == 40
            assert old_result["td_chapter_stars"][40] == 2
    else:
        $ td_migrate_save()
    assert eval td_unlocked_chapter == 41 and td_can_enter_chapter(41)
    assert eval td_chapter_stars[40] == 2 and td_story_choice_value("council_hearing") == "copies"
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    assert eval td_chapter_menu_page == 9
    pause 0.25
    screenshot "td_ferry_unlock" max_pixel_difference 0.001
    click "本章序章"
    assert screen "td_story_scene"
    assert eval "這塊牌我見過" in renpy.get_screen("td_story_scene").scope["dialogue"]
    click "跳過劇情"
    click "確認跳過"
    pause 0.35
    assert screen "td_chapter_menu"
    assert eval td_game is None and not td_story_skipping
    $ renpy.hide_screen("td_story_scene")
    $ renpy.restart_interaction()
    click pos (444, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "東庫那邊留了副本" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 10.0
    pause 0.25
    screenshot "td_ferry_council_callback" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 41 and len(td_game.sites) == 5
    click pos (1518, 366)
    assert eval td_game.selected_site is None
    click pos (302, 444)
    click "弓箭塔 75 金錢"
    click pos (689, 368)
    click "弓箭塔 75 金錢"
    click pos (892, 736)
    click "士兵營 90 金錢"
    click pos (1122, 466)
    click "魔法台 145 金錢"
    python:
        ferry_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (1495, 589)
    click "大砲塔 220 金錢"
    assert eval renpy.get_physical_size() == (1100, 660)
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.clear_selection()
        td_game.spawn_queue.clear()
        td_game.wave_active = False
        td_game.wave = 3
        td_game.start_wave(automatic=True)
        while td_game.guide_lines:
            td_game.advance_guide()
        for step in range(62):
            td_game.update(0.1)
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        assert 1.7 < td_game.route_arrival_remaining(2) < 1.9
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_ferry_landing_countdown" max_pixel_difference 0.001
    $ renpy.set_physical_size(ferry_window_size)
    pause 0.25
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("2-5")
        click "設定"
        click "儲存"
        click "2"
        click "欄位 5"
        assert eval renpy.can_load("2-5")
        click "返回遊戲"
        $ td_game.route_wave_age = 0.0
        $ td_game.spawn_queue.clear()
        click "設定"
        click "讀取"
        click "2"
        click "欄位 5"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        python:
            saved_ferry = renpy.loadsave.get_save_data("2-5")["td_game"]
            assert td_game.wave == 4 and len(td_game.built_towers()) == 5
            assert td_game.route_wave_age == saved_ferry.route_wave_age
            assert td_game.spawn_queue == saved_ferry.spawn_queue
            assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        run FilePage("1")
    python:
        for step in range(16):
            td_game.update(0.1)
        assert all(enemy.path_index != 2 for enemy in td_game.enemies)
        for step in range(12):
            td_game.update(0.1)
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1, 2}
        renpy.restart_interaction()
    pause 0.3
    keysym "K_F7"
    screenshot "td_ferry_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.wave = td_game.max_waves
        td_game.gate_hp = 3
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[41]
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    pause 0.25
    screenshot "td_ferry_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_ferry_landing_defense_rules:
    python:
        renpy.store.td_gate_reinforcement = 1
        for breached_route in (0, 1):
            battle = TDGame(42)
            assert battle.gate_hp == battle.south_gate_hp == 6
            assert battle.calculate_stars() == 3
            assert battle.dual_gate_name(0) == "配糧棚" and battle.dual_gate_name(1) == "下客處"
            center_tower = TDTower("magic", battle.sites[2])
            for road, lengths, total in battle.path_data:
                nearest, distance = td_closest_path_distance(road, lengths, center_tower.x, center_tower.y)
                assert nearest < center_tower.attack_range()
            road, lengths, total = battle.path_data[breached_route]
            walker = TDEnemy(battle.next_id(), "masked_scout", 1, 42, breached_route, road, lengths, total, 0)
            assert walker.sprite_xzoom == (-1.0 if breached_route else 1.0)
            foot_offset = walker.GROUND_FOOT_X_OFFSETS[walker.render_image] * walker.zoom
            assert math.isclose(walker.render_x + walker.sprite_xzoom * foot_offset, walker.x)
            before = walker.x
            walker.advance_on_path(battle, 0.4)
            assert (walker.x < before) if breached_route else (walker.x > before)
            battle.wave = battle.max_waves
            for point in range(6):
                attacker = TDEnemy(battle.next_id(), "ground", battle.wave, 42, breached_route, road, lengths, total, 0)
                attacker.distance = total - 0.1
                attacker.set_path_position()
                battle.enemies.append(attacker)
            battle.update(0.1)
            assert battle.game_over and not battle.victory
            assert (battle.gate_hp, battle.south_gate_hp) == ((6, 0) if breached_route else (0, 6))
            assert battle.calculate_stars() == 2
            assert battle.dual_gate_name(breached_route) in battle.message

testcase td_ferry_landing_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (42, ("arrow", "magic", "magic", "arrow", "arrow"),
                (2, 4, 1, 3, 0), ((2, "chain"), (4, "triple"), (3, "sniper"), (1, "arcane"), (0, "sniper"))),
            (642, ("magic", "arrow", "arrow", "magic", "barracks"),
                (2, 4, 3, 1, 0), ((2, "piercing"), (3, "arcane"), (1, "sniper"), (0, "chain"))),
        )
        for seed, towers, upgrades, branches in plans:
            renpy.random.seed(seed)
            battle = TDGame(42)
            assert battle.gold == battle.level["start_gold"] and len(battle.sites) == 5
            assert battle.paths[0][0][0] < battle.paths[0][-1][0]
            assert battle.paths[1][0][0] > battle.paths[1][-1][0]
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, battle.gold)
            battle.start_wave()
            simultaneous = set()
            for tick in range(12000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 35 == 0:
                    for site_number in upgrades:
                        site = battle.sites[site_number]
                        if site.tower.level == 1 and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            battle.upgrade_selected()
                            break
                    else:
                        for site_number, specialization in branches:
                            site = battle.sites[site_number]
                            if site.tower.level == 2 and battle.gold >= site.tower.upgrade_cost():
                                battle.selected_site = site.key
                                battle.choose_specialization(specialization)
                                break
                battle.update(0.1)
                if {enemy.path_index for enemy in battle.enemies if enemy.distance > 36.0} == {0, 1}:
                    simultaneous.add(battle.wave)
            print("Stage 42 seed %d wave %d shed %d shelter %d gold %d kills %d simultaneous %s" %
                (seed, battle.wave, battle.gate_hp, battle.south_gate_hp, battle.gold, battle.kills, sorted(simultaneous)))
            assert battle.victory and not battle.game_over and battle.wave == 9
            assert battle.gate_hp > 0 and battle.south_gate_hp > 0
            assert simultaneous == set(range(1, 10))

testcase td_ferry_landing_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 41
        td_chapter_stars[41] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_can_enter_chapter(42)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (702, 560)
    assert screen "td_story_scene"
    pause 0.25
    screenshot "td_ferry_landing_briefing" max_pixel_difference 0.001
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 42 and len(td_game.sites) == 5
    click pos (1520, 270)
    assert eval td_game.selected_site is None
    click pos (380, 465)
    click "弓箭塔 75 金錢"
    click pos (844, 219)
    click "弓箭塔 75 金錢"
    click pos (978, 530)
    click "魔法台 145 金錢"
    click pos (1535, 488)
    click "大砲塔 220 金錢"
    python:
        landing_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (624, 872)
    click "士兵營 90 金錢"
    assert eval renpy.get_physical_size() == (1100, 660)
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.clear_selection()
        for step in range(108):
            td_game.update(0.05)
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        for route, count in ((0, 1), (1, 2)):
            path, lengths, total = td_game.path_data[route]
            for entry in range(count):
                enemy = TDEnemy(td_game.next_id(), "ground", 1, 42, route, path, lengths, total, 0)
                enemy.distance = total - 0.1
                enemy.set_path_position()
                td_game.enemies.append(enemy)
        td_game.update(0.05)
        assert (td_game.gate_hp, td_game.south_gate_hp) == (4, 3)
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_ferry_landing_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(landing_window_size)
    pause 0.25
    keysym "K_F7"
    screenshot "td_ferry_landing_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    $ renpy.change_language("english")
    pause 0.25
    assert eval td_game.dual_gate_name(0) == "Ration Shed" and td_game.dual_gate_name(1) == "Landing Shelter"
    screenshot "td_ferry_landing_english" max_pixel_difference 0.001
    $ renpy.change_language(None)
    pause 0.25
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("2-6")
        click "設定"
        click "儲存"
        click "2"
        click "欄位 6"
        assert eval renpy.can_load("2-6")
        click "返回遊戲"
        python:
            td_game.gate_hp = 1
            td_game.south_gate_hp = 1
            td_game.enemies.clear()
        click "設定"
        click "讀取"
        click "2"
        click "欄位 6"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        python:
            disk_landing = renpy.loadsave.get_save_data("2-6")["td_game"]
            assert td_game.wave == 1 and len(td_game.built_towers()) == 5
            assert (td_game.gate_hp, td_game.south_gate_hp) == (4, 3)
            assert len(td_game.enemies) == len(disk_landing.enemies)
            for current, saved in zip(td_game.enemies, disk_landing.enemies):
                assert (current.path_index, current.distance, current.sprite_xzoom) == (
                    saved.path_index, saved.distance, saved.sprite_xzoom)
        run FilePage("1")
    python:
        td_game.enemies.clear()
        td_game.spawn_queue.clear()
        td_game.wave = td_game.max_waves
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[42] == 1
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "印是我早上按的" in renpy.get_screen("td_story_scene").scope["dialogue"]
    pause 0.25
    screenshot "td_ferry_landing_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_salt_weighhouse_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        rush = TDGame(43)
        rush.wave = 2
        rush.start_wave()
        for tick in range(180):
            while rush.guide_lines:
                rush.advance_guide()
            rush.update(0.1)
        armored_lead = rush.enemies[0]
        assert armored_lead.kind == "ice_halberdier"
        assert max(enemy.distance for enemy in rush.enemies if enemy.kind == "steppe_archer") > armored_lead.distance

        plans = (
            (43, ("arrow", "magic", "cannon", "arrow"),
                ((3, "triple"), (1, "arcane"), (2, "lightning"), (0, "piercing")), True),
            (643, ("arrow", "magic", "barracks", "arrow"),
                ((1, "chain"), (3, "sniper"), (0, "piercing"), (2, None)), True),
            (943, ("barracks", "cannon", "magic", "arrow"),
                ((3, "triple"), (1, "tar"), (2, "arcane"), (0, None)), False),
        )
        for seed, towers, priority, expected_victory in plans:
            renpy.random.seed(seed)
            battle = TDGame(43)
            assert battle.gold == battle.level["start_gold"] and len(battle.sites) == 4
            for site, kind in zip(battle.sites, towers):
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, battle.gold)
            upgrades = [(site_number, choice)
                for site_number, branch in priority for choice in (None, branch)]
            for tick in range(12000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 15 == 0 and upgrades:
                    site_number, specialization = upgrades[0]
                    site = battle.sites[site_number]
                    if battle.gold >= site.tower.upgrade_cost():
                        battle.selected_site = site.key
                        if specialization:
                            battle.choose_specialization(specialization)
                        else:
                            battle.upgrade_selected()
                        upgrades.pop(0)
                if tick == 4:
                    battle.start_wave()
                battle.update(0.1)
            print("Stage 43 seed %d wave %d gate %d gold %d kills %d" %
                (seed, battle.wave, battle.gate_hp, battle.gold, battle.kills))
            assert battle.gold >= 0
            if expected_victory:
                assert battle.victory and not battle.game_over and battle.wave == 9, seed
                assert battle.gate_hp > 0
                assert battle.carry_gold == battle.gold_earned // 5
            else:
                assert battle.game_over and not battle.victory and battle.gate_hp == 0, seed

testcase td_salt_weighhouse_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 42
        assert not td_can_enter_chapter(43)
        td_chapter_stars[42] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True})
        td_migrate_save()
        assert td_can_enter_chapter(43)
        for dual_stage in (36, 42):
            assert td_map_route_summary(dual_stage)[0] == "兩路各自通往不同的守備目標"
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (960, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "可建陣地共 4 處" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval "一條主路" in renpy.get_screen("td_story_scene").scope["dialogue"]
    pause 1.8
    screenshot "td_salt_weighhouse_survey" max_pixel_difference 0.001
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "三十二斤" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval "三十二斤" in renpy.get_screen("td_story_scene").scope["dialogue"]
    assert eval renpy.get_screen("td_story_scene").scope["left_image"] is None
    $ renpy.change_language("english")
    pause 2.8
    assert eval "Thirty-two jin" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    screenshot "td_salt_weighhouse_english" max_pixel_difference 0.001
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval td_game.chapter == 43 and len(td_game.sites) == 4
    python:
        salt_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (887, 702)
    assert eval td_game.selected_site is None and not td_game.built_towers()
    click pos (319, 460)
    click "弓箭塔 75 金錢"
    click pos (780, 459)
    click "魔法台 145 金錢"
    click pos (1278, 764)
    click "大砲塔 220 金錢"
    click pos (1513, 580)
    click "士兵營 90 金錢"
    assert eval renpy.get_physical_size() == (1100, 660)
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.clear_selection()
        for step in range(292):
            td_game.update(0.05)
        assert td_game.wave == 1 and td_game.enemies
        assert any(enemy.distance > 375 for enemy in td_game.enemies)
        road, lengths, total = td_game.path_data[0]
        enemy = TDEnemy(td_game.next_id(), "ground", 1, 43, 0, road, lengths, total, 0)
        enemy.distance = total - 0.1
        enemy.set_path_position()
        td_game.enemies.append(enemy)
        td_game.update(0.05)
        assert td_game.gate_hp == 4
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_salt_weighhouse_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size(salt_window_size)
    pause 0.25
    keysym "K_F7"
    screenshot "td_salt_weighhouse_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("3-1")
        click "設定"
        click "儲存"
        click "3"
        click "欄位 1"
        assert eval renpy.can_load("3-1")
        click "返回遊戲"
        python:
            td_game.gate_hp = 1
            td_game.wave = 3
            td_game.enemies.clear()
            td_game.sites[1].tower = None
        click "設定"
        click "讀取"
        click "3"
        click "欄位 1"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        python:
            salt_disk_state = renpy.loadsave.get_save_data("3-1")["td_game"]
            assert td_game.wave == 1 and td_game.gate_hp == 4
            assert [site.tower.kind for site in td_game.sites] == ["arrow", "magic", "cannon", "barracks"]
            assert td_game.wave_countdown == salt_disk_state.wave_countdown
            assert [(enemy.uid, enemy.distance, enemy.x, enemy.y) for enemy in td_game.enemies] == [
                (enemy.uid, enemy.distance, enemy.x, enemy.y) for enemy in salt_disk_state.enemies]
        run FilePage("1")
    python:
        td_game.enemies.clear()
        td_game.spawn_queue.clear()
        td_game.wave = td_game.max_waves
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[43] == td_game.earned_stars
        assert 1 <= td_game.earned_stars <= 2
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "北堤驗票棚" in renpy.get_screen("td_story_scene").scope["dialogue"]
    assert eval renpy.get_screen("td_story_scene").scope["left_image"] is None
    pause 1.2
    screenshot "td_salt_weighhouse_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_north_dike_scheduled_attacks:
    python:
        map_data = TD_NORTH_DIKE_LEGACY_LEVEL
        assert len(map_data["route_waves"]) == len(map_data["route_arrivals"]) == 9
        assert map_data["paths"][0][-len(TD_NORTH_DIKE_JOINED_PATH):] == TD_NORTH_DIKE_JOINED_PATH
        assert map_data["paths"][1][-len(TD_NORTH_DIKE_JOINED_PATH):] == TD_NORTH_DIKE_JOINED_PATH
        assert "south_gate_hp" not in map_data
        for wave in (1, 2):
            trial = td_test_legacy_north_dike()
            assert trial.map_image == "td_map_north_dike_checkpoint" and trial.gold == 1010
            assert trial.level is not TD_LEVELS[44]
            assert trial.path_data[0][2] < trial.path_data[1][2]
            trial.intermission_duration = 100.0
            trial.wave = wave - 1
            trial.selected_site = trial.sites[0].key
            trial.build_tower("arrow")
            trial.start_wave()
            trial.sites[0].tower = None
            first_entry = {}
            first_join = {}
            joined_total = td_path_lengths(TD_NORTH_DIKE_JOINED_PATH)[1]
            for tick in range(380):
                while trial.guide_lines:
                    trial.advance_guide()
                trial.update(0.1)
                for enemy in trial.enemies:
                    first_entry.setdefault(enemy.path_index, (tick + 1) * 0.1)
                    if enemy.distance >= enemy.total - joined_total:
                        first_join.setdefault(enemy.path_index, (tick + 1) * 0.1)
            assert set(first_entry) == set(first_join) == {0, 1}, (wave, first_entry, first_join)
            for route in (0, 1):
                delay = map_data["route_arrivals"][wave - 1][route]
                assert delay <= first_entry[route] <= delay + 0.2, (wave, route, first_entry)
            assert first_join[1] < first_join[0], (wave, first_join)
            print("Stage 44 seed 0 wave %d entry dike %.1fs shore %.1fs junction dike %.1fs shore %.1fs" %
                (wave, first_entry[0], first_entry[1], first_join[0], first_join[1]))

        spiral = TDGame(44)
        road, lengths, total = spiral.path_data[0]
        heavy = TDEnemy(spiral.next_id(), "orc_colossus", 6, 44, 0, road, lengths, total, -1)
        rider = TDEnemy(spiral.next_id(), "desert_lancer", 6, 44, 0, road, lengths, total, 1)
        heavy.distance, rider.distance = 900, 840
        for enemy in (heavy, rider):
            enemy.set_path_position()
        assert heavy.distance > rider.distance
        for step in range(50):
            heavy.update(spiral, 0.1)
            rider.update(spiral, 0.1)
        assert heavy.distance < rider.distance < total and not rider.reached_gate

testcase td_north_dike_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (44, ((0, "arrow"), (1, "magic"), (3, "barracks")),
                ((0, "upgrade"), (4, "arrow"), (0, "piercing"), (1, "upgrade"),
                 (2, "arrow"), (1, "chain"), (4, "upgrade"), (4, "sniper"),
                 (3, "upgrade"), (3, "upgrade"), (2, "upgrade"), (2, "triple")), True),
            (744, ((0, "magic"), (1, "arrow"), (4, "arrow")),
                ((0, "upgrade"), (0, "chain"), (2, "arrow"), (1, "upgrade"), (3, "arrow"),
                 (1, "sniper"), (4, "upgrade"), (4, "piercing"), (2, "upgrade"), (2, "triple")), True),
            (644, ((0, "magic"), (2, "arrow"), (4, "arrow")),
                ((4, "upgrade"), (4, "triple"), (0, "upgrade"), (3, "arrow"),
                 (0, "chain"), (1, "arrow"), (2, "upgrade"), (2, "sniper"),
                 (3, "upgrade"), (3, "piercing"), (1, "upgrade"), (1, "triple")), False),
        )
        for seed, opening, orders, expected_victory in plans:
            renpy.random.seed(seed)
            battle = TDGame(44)
            assert battle.gold == 345 and len(battle.sites) == 5
            assert len(battle.paths) == 1 and battle.world_scale == 0.76
            assert battle.path_data[0][2] / battle.world_scale > 6000
            for index, kind in opening:
                battle.selected_site = battle.sites[index].key
                battle.build_tower(kind)
                assert battle.sites[index].tower is not None
            orders = list(orders)
            battle.start_wave()
            first_maxed = None
            wave_stats = {}
            widest_spread = 0.0
            for tick in range(15500):
                if battle.victory or battle.game_over:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if orders and tick % 6 == 0:
                    td_test_spend_next(battle, orders)
                battle.update(0.1)
                distances = [enemy.distance for enemy in battle.enemies]
                if distances:
                    widest_spread = max(widest_spread, max(distances) - min(distances))
                maxed = sum(tower.level == 3 for tower in battle.built_towers())
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                wave_stats[battle.wave] = (battle.gold_earned, battle.gold, maxed, battle.gate_hp)
            print("Stage 44 seed %d won %s wave %d gate %d gold %d kills %d carry %d first maxed %s spread %.1f wave stats %s" %
                (seed, battle.victory, battle.wave, battle.gate_hp, battle.gold, battle.kills,
                    battle.carry_gold, first_maxed, widest_spread, sorted(wave_stats.items())))
            assert battle.victory == expected_victory and battle.wave == 9
            if expected_victory:
                assert battle.gate_hp > 0 and first_maxed >= 3 and wave_stats[8][2] <= 3
                assert battle.carry_gold == battle.gold_earned // 3
            else:
                assert battle.game_over and battle.gate_hp == 0

testcase td_north_dike_campaign_entry:
    $ _test.timeout = 32.0
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 43
        td_chapter_stars.pop(43, None)
        assert not td_can_enter_chapter(44)
        td_chapter_stars[43] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(44)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (1218, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "七號有兩張" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 44 and td_game.map_image == "td_map_north_dike_spiral"
    $ renpy.change_language("english")
    pause 0.25
    assert eval "two slips for wagon seven" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (864, 198)
    assert eval td_game.selected_site is None and not td_game.built_towers()
    click pos (669, 303)
    click "弓箭塔 75 金錢"
    click pos (1495, 404)
    click "魔法台 145 金錢"
    click pos (539, 698)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 35 and len(td_game.built_towers()) == 3
    assert eval renpy.get_physical_size() == (1100, 660)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for step in range(30):
            td_game.update(0.1)
        assert td_game.wave == 1 and {enemy.path_index for enemy in td_game.enemies} == {0}
        td_game.clear_selection()
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_north_dike_spiral_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("3-2")
        click "設定"
        click "儲存"
        click "3"
        click "欄位 2"
        assert eval renpy.can_load("3-2")
        click "返回遊戲"
        python:
            renpy.store.td_game = td_test_legacy_north_dike()
            td_game.game_speed = 0.0
            td_game.selected_site = td_game.sites[0].key
            td_game.build_tower("arrow")
            td_game.start_wave()
            for step in range(27):
                td_game.update(0.1)
            assert {enemy.path_index for enemy in td_game.enemies} == {1}
            renpy.restart_interaction()
        $ td_assert_isolated_save_slot("4-1")
        click "設定"
        click "儲存"
        click "4"
        click "欄位 1"
        assert eval renpy.can_load("4-1")
        click "返回遊戲"
        $ td_game.enemies.clear()
        click "設定"
        click "讀取"
        click "4"
        click "欄位 1"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        python:
            assert td_game.map_image == "td_map_north_dike_checkpoint"
            assert td_game.gold == 935 and len(td_game.sites) == 4 and td_game.world_scale == 1.0
            assert {enemy.path_index for enemy in td_game.enemies} == {1}
            for step in range(37):
                td_game.update(0.1)
            assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        click "設定"
        click "讀取"
        click "3"
        click "欄位 2"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.map_image == "td_map_north_dike_spiral" and td_game.gold == 35
        assert eval td_game.world_scale == 0.76 and len(td_game.built_towers()) == 3
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    keysym "K_F7"
    screenshot "td_north_dike_spiral_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.enemies.clear()
        td_game.spawn_queue.clear()
        td_game.wave = td_game.max_waves
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[44] == td_game.earned_stars
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "卸貨只收船牌" in renpy.get_screen("td_story_scene").scope["dialogue"]
    pause 1.4
    screenshot "td_north_dike_spiral_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)



testcase td_mine_crossing_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (52, ((0, "arrow"), (2, "magic"), (4, "arrow")),
                ((3, "arrow"), (5, "arrow"), (2, "upgrade"), (4, "upgrade"), (3, "upgrade"),
                 (2, "chain"), (3, "piercing"), (4, "triple"), (1, "arrow"), (5, "upgrade"),
                 (0, "upgrade"), (5, "sniper"), (0, "triple"), (1, "upgrade"))),
            (52010, ((3, "arrow"), (4, "arrow"), (5, "arrow")),
                ((0, "arrow"), (2, "magic"), (1, "arrow"), (2, "upgrade"), (4, "upgrade"),
                 (4, "piercing"), (5, "upgrade"), (3, "upgrade"), (2, "chain"), (1, "upgrade"),
                 (0, "upgrade"), (3, "sniper"), (0, "piercing"), (5, "piercing"), (1, "triple"))),
        )
        results = []
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(52)
            assert battle.gold == 360 and len(battle.sites) == 6
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            assert set(battle.paths[0]).intersection(battle.paths[1]) == {TD_MINE_CROSSING}
            for index, kind in opening:
                battle.selected_site = battle.sites[index].key
                battle.build_tower(kind)
                assert battle.sites[index].tower is not None
            orders = list(orders)
            first_maxed, wave_stats, near_junction = None, {}, set()
            battle.start_wave()
            for tick in range(14000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if orders and tick % 6 == 0:
                    td_test_spend_next(battle, orders)
                battle.update(0.1)
                local_routes = {enemy.path_index for enemy in battle.enemies
                    if td_point_in_radius(TD_MINE_CROSSING[0], TD_MINE_CROSSING[1], enemy.x, enemy.y, 230)}
                if len(local_routes) == 2:
                    near_junction.add(battle.wave)
                maxed = sum(tower.level == 3 for tower in battle.built_towers())
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                wave_stats[battle.wave] = (battle.gold_earned, battle.gold, maxed, tuple(battle.defense_states()))
            print("Stage 52 seed %d won %s wave %d junction pressure %s carry %d first maxed %s wave stats %s" %
                (seed, battle.victory, battle.wave, sorted(near_junction), battle.carry_gold, first_maxed, sorted(wave_stats.items())))
            results.append(battle.victory and battle.wave == 9 and near_junction == set(range(1,10)) and
                first_maxed is not None and first_maxed >= 6 and wave_stats[8][2] <= 3 and battle.carry_gold == battle.gold_earned // 4)
        assert all(results), results

        crossing_test = TDGame(52)
        tracked = []
        for route, (road, lengths, total) in enumerate(crossing_test.path_data):
            crossing = sum(lengths[:road.index(TD_MINE_CROSSING)])
            raider = TDEnemy(crossing_test.next_id(), "ground", 1, 52, route, road, lengths, total, 0)
            raider.distance = crossing - 1.0
            raider.x, raider.y = td_point_on_path(road, lengths, raider.distance)
            tracked.append(raider)
        for tick in range(16):
            for raider in tracked:
                raider.update(crossing_test, 0.1)
        assert tracked[0].path_index == 0 and tracked[0].x > TD_MINE_CROSSING[0] + 40
        assert tracked[1].path_index == 1 and tracked[1].x < TD_MINE_CROSSING[0] - 40
        assert tracked[0].path[-1] != tracked[1].path[-1]
        for route, raider in enumerate(tracked):
            isolated = TDGame(52)
            isolated.wave = 4
            if route == 0:
                isolated.gate_hp = 1
            else:
                isolated.south_gate_hp = 1
            raider.distance = raider.total - 1.0
            isolated.enemies = [raider]
            isolated.update(0.1)
            assert isolated.game_over and isolated.breached_gate_route() == route
            assert isolated.defense_states() == ([(0, 5), (5, 5)] if route == 0 else [(5, 5), (0, 5)])

testcase td_mine_crossing_campaign_entry:
    $ _test.timeout = 30.0
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 51
        td_chapter_stars.pop(51, None)
        td_chapter_stars.pop(52, None)
        assert not td_can_enter_chapter(52)
        td_chapter_stars[51] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(52)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 11
    click pos (702, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "我是來問運單的" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 52
    $ renpy.change_language("english")
    pause 0.25
    assert eval "left my sword at the crossing" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (297, 425)
    click "弓箭塔 75 金錢"
    click pos (957, 398)
    click "魔法台 145 金錢"
    click pos (568, 779)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 50 and len(td_game.built_towers()) == 3
    $ td_game.clear_selection()
    pause 0.10
    click pos (998, 536)
    assert eval td_game.selected_site is None
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for step in range(18):
            td_game.update(0.1)
        td_game.south_gate_hp = 3
        _test.mine_east_arrival = td_game.route_arrival_remaining(1)
        assert 3 < _test.mine_east_arrival < 4
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_mine_crossing_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("5-2")
        click "設定"
        click "儲存"
        click "5"
        click "欄位 2"
        assert eval renpy.can_load("5-2")
        click "返回遊戲"
        $ td_game.south_gate_hp = 1
        $ td_game.spawn_queue.clear()
        click "設定"
        click "讀取"
        click "5"
        click "欄位 2"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.defense_states() == [(5, 5), (3, 5)]
        assert eval td_game.wave == 1 and td_game.spawn_queue and td_game.route_arrival_remaining(1) == _test.mine_east_arrival
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    keysym "K_F7"
    screenshot "td_mine_crossing_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[52] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "最後一趟只負責綁篷" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_mine_crossing_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_wax_foundry_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (53, ((0, "arrow"), (2, "magic"), (3, "arrow")),
                ((5, "arrow"), (4, "arrow"), (3, "upgrade"), (2, "upgrade"), (5, "upgrade"),
                 (3, "piercing"), (0, "upgrade"), (2, "chain"), (4, "upgrade"), (1, "arrow"),
                 (5, "piercing"), (0, "triple"), (4, "sniper"), (1, "upgrade"), (1, "triple"))),
            (5302, ((0, "arrow"), (4, "arrow"), (5, "magic")),
                ((3, "arrow"), (2, "arrow"), (5, "upgrade"), (3, "upgrade"), (4, "upgrade"),
                 (3, "piercing"), (5, "arcane"), (4, "sniper"), (0, "upgrade"), (1, "arrow"),
                 (2, "upgrade"), (0, "triple"), (2, "piercing"), (1, "upgrade"), (1, "triple"))),
        )
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(53)
            assert battle.gold == 365 and len(battle.sites) == 6 and battle.world_scale == 0.72
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            assert tuple(battle.paths[0][:len(TD_WAX_APPROACH)]) == tuple(TD_WAX_APPROACH)
            assert battle.paths[1][:18] == battle.paths[2][:18] == TD_WAX_APPROACH + TD_WAX_SOUTH_TRUNK
            assert battle.paths[1][-7:] == battle.paths[2][-7:] == TD_WAX_SOUTH_TAIL
            assert battle.paths[0][-1] != battle.paths[1][-1]
            pending = list(opening)
            for opening_build in opening:
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            wave_stats = {}
            for tick in range(15000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                wave_stats[battle.wave] = (sum(tower.level == 3 for tower in battle.built_towers()), tuple(battle.defense_states()))
            print("Stage 53 seed %d won %s wave %d carry %d earned %d stats %s" %
                (seed, battle.victory, battle.wave, battle.carry_gold, battle.gold_earned, wave_stats))
            assert battle.victory and battle.wave == 9 and wave_stats[6][0] == 0, (seed, wave_stats)
            assert wave_stats[8][0] <= 2 and battle.carry_gold == battle.gold_earned // 4

        breach = TDGame(53)
        for route, expected in ((0, (4, 5)), (1, (4, 4)), (2, (4, 3))):
            path, lengths, total = breach.path_data[route]
            enemy = TDEnemy(breach.next_id(), "ground", 1, 53, route, path, lengths, total, 0)
            enemy.distance = total - 0.05
            enemy.set_path_position()
            breach.enemies.append(enemy)
            breach.update(0.1)
            assert (breach.gate_hp, breach.south_gate_hp) == expected


testcase td_wax_foundry_campaign_entry:
    $ _test.timeout = 32.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 52
        td_chapter_stars.pop(52, None)
        td_chapter_stars.pop(53, None)
        assert not td_can_enter_chapter(53)
        td_chapter_stars[52] = 2
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(53)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 11
    click pos (960, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "他拿了筆" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 53 and td_game.gold == 365
    $ renpy.change_language("english")
    pause 0.25
    assert eval "signed my name" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (258, 228)
    click "弓箭塔 75 金錢"
    click pos (566, 444)
    click "魔法台 145 金錢"
    click pos (1184, 717)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 55 and len(td_game.built_towers()) == 3
    $ td_game.clear_selection()
    pause 0.10
    click pos (803, 621)
    assert eval td_game.selected_site is None
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for step in range(25):
            td_game.update(0.1)
        assert {enemy.path_index for enemy in td_game.enemies} == {0}
        td_game.south_gate_hp = 3
        _test.wax_foundry_arrival = td_game.route_arrival_remaining(1)
        assert 1 < _test.wax_foundry_arrival < 2
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_wax_foundry_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("5-3")
        click "設定"
        click "儲存"
        click "5"
        click "欄位 3"
        assert eval renpy.can_load("5-3")
        click "返回遊戲"
        $ td_game.south_gate_hp = 1
        $ td_game.spawn_queue.clear()
        click "設定"
        click "讀取"
        click "5"
        click "欄位 3"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.defense_states() == [(5, 5), (3, 5)] and td_game.gold == 55
        assert eval td_game.wave == 1 and td_game.spawn_queue and td_game.route_arrival_remaining(1) == _test.wax_foundry_arrival
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    keysym "K_F7"
    screenshot "td_wax_foundry_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[53] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "翻過來" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_wax_foundry_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)


testcase td_seal_archive_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (54, True, ((0, "arrow"), (2, "magic"), (4, "arrow")),
                ((1, "arrow"), (2, "upgrade"), (0, "upgrade"), (4, "upgrade"), (2, "chain"),
                 (3, "arrow"), (4, "piercing"), (0, "triple"), (1, "upgrade"), (3, "upgrade"),
                 (5, "arrow"), (1, "sniper"), (3, "triple"), (5, "upgrade"), (5, "sniper"))),
            (5402, True, ((0, "arrow"), (3, "magic"), (5, "arrow")),
                ((1, "arrow"), (4, "arrow"), (3, "upgrade"), (5, "upgrade"), (0, "upgrade"),
                 (3, "arcane"), (5, "sniper"), (2, "arrow"), (1, "upgrade"), (4, "upgrade"),
                 (0, "triple"), (4, "piercing"), (2, "upgrade"), (1, "sniper"), (2, "triple"))),
            (5410, False, ((3, "magic"), (4, "arrow"), (5, "barracks")),
                ((3, "upgrade"), (4, "upgrade"), (5, "upgrade"), (3, "arcane"), (4, "piercing"),
                 (5, "upgrade"), (1, "arrow"), (2, "arrow"), (0, "arrow"))),
        )
        for seed, expected_victory, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(54)
            assert battle.gold == 355 and len(battle.sites) == 6 and battle.world_scale == 0.69
            assert battle.gold < len(battle.sites) * battle.build_cost("arrow")
            assert len(battle.paths) == 1 and battle.total / battle.world_scale > 6600
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            path, lengths, total = battle.path_data[0]
            assert path[27] == (1647, 323) and path[50] == (286, 564) and path[-1] == (1690, 715)

            heavy = TDEnemy(1, "ice_halberdier", 2, 54, 0, path, lengths, total, -1)
            rider = TDEnemy(2, "desert_lancer", 3, 54, 0, path, lengths, total, 1)
            heavy.advance_on_path(battle, 25.0)
            assert heavy.distance > rider.distance
            heavy.advance_on_path(battle, 66.0)
            rider.advance_on_path(battle, 66.0)
            assert rider.distance > heavy.distance > sum(lengths[:27])
            assert rider.sprite_xzoom == heavy.sprite_xzoom == -1.0

            pending = list(opening)
            for first_build in opening:
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            wave_stats = {}
            origins = {}
            largest_overlap = 0
            for tick in range(16000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                fronts = set()
                for enemy in battle.enemies:
                    fronts.add(origins.setdefault(enemy.uid, battle.wave))
                largest_overlap = max(largest_overlap, len(fronts))
                wave_stats[battle.wave] = (sum(t.level == 3 for t in battle.built_towers()), battle.gate_hp)
            print("Stage 54 seed %d won %s wave %d carry %d earned %d wave overlap %d stats %s" %
                (seed, battle.victory, battle.wave, battle.carry_gold, battle.gold_earned, largest_overlap, wave_stats))
            assert battle.victory == expected_victory and battle.wave == 9, (seed, wave_stats)
            assert wave_stats[6][0] == 0 and wave_stats[8][0] <= 2
            if expected_victory:
                assert battle.carry_gold == battle.gold_earned // 4
            else:
                assert battle.game_over and battle.gate_hp == 0
            assert largest_overlap >= 3, seed


testcase td_seal_archive_campaign_entry:
    $ _test.timeout = 32.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 53
        td_chapter_stars.pop(53, None)
        td_chapter_stars.pop(54, None)
        assert not td_can_enter_chapter(54)
        td_chapter_stars[53] = 2
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(54)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 11
    click pos (1218, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "我拿銅絲" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 54 and td_game.gold == 355
    $ renpy.change_language("english")
    pause 0.25
    assert eval "copper wire" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (466, 303)
    click "弓箭塔 75 金錢"
    click pos (1457, 312)
    click "魔法台 145 金錢"
    click pos (642, 577)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 45 and len(td_game.built_towers()) == 3
    $ td_game.clear_selection()
    pause 0.10
    click pos (1647, 323)
    assert eval td_game.selected_site is None
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for step in range(33):
            td_game.update(0.1)
        assert td_game.enemies and td_game.spawn_queue
        _test.archive_progress = td_game.enemies[0].distance
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_seal_archive_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("5-4")
        click "設定"
        click "儲存"
        click "5"
        click "欄位 4"
        assert eval renpy.can_load("5-4")
        click "返回遊戲"
        $ td_game.enemies.clear()
        $ td_game.spawn_queue.clear()
        click "設定"
        click "讀取"
        click "5"
        click "欄位 4"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 45 and td_game.wave == 1 and len(td_game.built_towers()) == 3
        assert eval td_game.enemies[0].distance == _test.archive_progress and td_game.spawn_queue
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    python:
        for step in range(650):
            td_game.update(0.1)
        assert td_game.wave >= 3 and any(enemy.is_flying for enemy in td_game.enemies)
        renpy.restart_interaction()
    keysym "K_F7"
    screenshot "td_seal_archive_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[54] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "兩個凹痕" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_seal_archive_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)


testcase td_transfer_hall_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (55, True, ((2, "magic"), (3, "arrow"), (4, "arrow")),
                ((5, "arrow"), (0, "arrow"), (2, "upgrade"), (3, "upgrade"), (5, "upgrade"),
                 (3, "piercing"), (4, "upgrade"), (2, "chain"), (1, "arrow"), (5, "sniper"),
                 (4, "piercing"), (0, "upgrade"), (1, "upgrade"), (1, "triple"), (0, "triple"))),
            (5514, True, ((0, "arrow"), (4, "barracks"), (5, "magic")),
                ((2, "arrow"), (3, "arrow"), (5, "upgrade"), (4, "upgrade"), (2, "upgrade"),
                 (5, "arcane"), (4, "upgrade"), (2, "sniper"), (1, "arrow"), (0, "upgrade"),
                 (3, "upgrade"), (3, "piercing"), (0, "triple"), (1, "upgrade"), (1, "triple"))),
            (5502, False, ((0, "arrow"), (1, "arrow"), (5, "magic")),
                ((4, "arrow"), (3, "arrow"), (5, "upgrade"), (4, "upgrade"), (0, "upgrade"),
                 (3, "upgrade"), (5, "arcane"), (4, "piercing"), (2, "arrow"), (1, "upgrade"),
                 (3, "triple"), (2, "upgrade"), (1, "sniper"), (0, "triple"), (2, "piercing"))),
        )
        for seed, expected_victory, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(55)
            assert battle.gold == 360 and battle.world_scale == 0.70 and len(battle.sites) == 6
            assert battle.gold < len(battle.sites) * battle.build_cost("arrow")
            assert len(battle.paths) == 2 and renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            assert set(battle.paths[0]).intersection(battle.paths[1]) == set(TD_TRANSFER_PASSAGE)
            assert battle.paths[0][-1] != battle.paths[1][-1]
            shared = TD_TRANSFER_PASSAGE[6]
            lanes = []
            intervals = []
            for route, (path, lengths, total) in enumerate(battle.path_data):
                assert total / battle.world_scale > 2900
                low = sum(lengths[:path.index(TD_TRANSFER_PASSAGE[0])])
                high = sum(lengths[:path.index(TD_TRANSFER_PASSAGE[-1])])
                intervals.append((min(low, high), max(low, high)))
                probe = TDEnemy(0, "ground", 1, 55, route, path, lengths, total, 1)
                probe.distance = sum(lengths[:path.index(shared)])
                probe.set_path_position()
                lanes.append((probe.y, probe.sprite_xzoom))
            assert lanes[0][0] > shared[1] > lanes[1][0] and lanes[0][1] == 1.0 and lanes[1][1] == -1.0
            pending = list(opening)
            for first_build in opening:
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            assert {entry[2] for entry in battle.spawn_queue} == {1}
            wave_stats = {}
            shared_waves = set()
            for tick in range(15000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                local = set()
                for enemy in battle.enemies:
                    lo, hi = intervals[enemy.path_index]
                    if lo <= enemy.distance <= hi:
                        local.add(enemy.path_index)
                if len(local) == 2:
                    shared_waves.add(battle.wave)
                wave_stats[battle.wave] = (sum(tower.level == 3 for tower in battle.built_towers()), tuple(battle.defense_states()))
            print("Stage 55 seed %d won %s wave %d carry %d earned %d shared waves %s stats %s" %
                (seed, battle.victory, battle.wave, battle.carry_gold, battle.gold_earned, sorted(shared_waves), wave_stats))
            assert battle.victory == expected_victory and battle.wave == 9, (seed, wave_stats)
            assert wave_stats[6][0] == 0 and wave_stats[8][0] <= 2
            assert len(shared_waves) == 9
            if expected_victory:
                assert battle.carry_gold == battle.gold_earned // 4
            else:
                assert battle.game_over and battle.south_gate_hp == 0 < battle.gate_hp

        battle = TDGame(55)
        for route, defenses in ((0, [(4, 5), (5, 5)]), (1, [(4, 5), (4, 5)])):
            path, lengths, total = battle.path_data[route]
            enemy = TDEnemy(battle.next_id(), "ground", 1, 55, route, path, lengths, total, 1)
            enemy.distance = total - 0.01
            enemy.set_path_position()
            battle.enemies.append(enemy)
            battle.update(0.1)
            assert battle.defense_states() == defenses


testcase td_transfer_hall_campaign_entry:
    $ _test.timeout = 42.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 54
        td_chapter_stars.pop(54, None)
        td_chapter_stars.pop(55, None)
        assert not td_can_enter_chapter(55)
        td_chapter_stars[54] = 2
        td_story_choices.pop("seal_transfer", None)
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(55)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 11
    click pos (1476, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "四號匣在西頭" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 55 and td_game.gold == 360
    $ renpy.change_language("english")
    pause 0.25
    assert eval "Case Four" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 22.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (729, 306)
    click "魔法台 145 金錢"
    click pos (1102, 613)
    click "弓箭塔 75 金錢"
    click pos (513, 704)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 50 and len(td_game.built_towers()) == 3
    $ td_game.clear_selection()
    pause 0.10
    click pos (981, 464)
    assert eval td_game.selected_site is None
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for step in range(26):
            td_game.update(0.1)
        assert {enemy.path_index for enemy in td_game.enemies} == {0}
        td_game.south_gate_hp = 3
        _test.transfer_arrival = td_game.route_arrival_remaining(1)
        assert 1 < _test.transfer_arrival < 2
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_transfer_hall_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("5-5")
        click "設定"
        click "儲存"
        click "5"
        click "欄位 5"
        assert eval renpy.can_load("5-5")
        click "返回遊戲"
        $ td_game.enemies.clear()
        $ td_game.spawn_queue.clear()
        $ td_game.south_gate_hp = 1
        click "設定"
        click "讀取"
        click "5"
        click "欄位 5"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 50 and td_game.wave == 1 and td_game.south_gate_hp == 3
        assert eval td_game.enemies and td_game.route_arrival_remaining(1) == _test.transfer_arrival
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    python:
        for step in range(230):
            td_game.update(0.1)
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        renpy.restart_interaction()
    keysym "K_F7"
    screenshot "td_transfer_hall_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[55] > 0
        _test.transfer_permanent_gold = td_meta_gold
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "兩個匣都空了" in renpy.get_screen("td_story_scene").scope["dialogue"]
    click pos (1280, 713) until screen "td_story_choice" timeout 14.0
    screenshot "td_transfer_hall_choice" max_pixel_difference 0.001
    click "問見證人"
    assert eval td_story_choice_value("seal_transfer") == "witness" and td_meta_gold == _test.transfer_permanent_gold
    assert screen "td_story_scene"
    assert eval "都輕得不對" in renpy.get_screen("td_story_scene").scope["dialogue"]
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "別讓他以為" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_story_choice_value("seal_transfer") == "witness" and td_meta_gold == _test.transfer_permanent_gold
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)


testcase td_storehouse_rail_rules:
    python:
        battle = TDGame(56)
        rail = battle.storehouse_rail
        near, ridge = battle.path_data
        path, lengths, total = near
        ground = TDEnemy(1, "ground", 1, 56, 0, path, lengths, total, -1)
        flyer = TDEnemy(2, "flying", 1, 56, 0, path, lengths, total, 1)
        past = TDEnemy(3, "ground", 1, 56, 0, path, lengths, total, 1)
        approaching = TDEnemy(4, "ground", 1, 56, 1, ridge[0], ridge[1], ridge[2], -1)
        fork = ground.fork_distance
        assert approaching.fork_distance == fork and near[2] < ridge[2]
        rail.lower(battle)
        assert rail.charges == 2 and rail.remaining == 0.0
        battle.enemies = [ground, flyer, past, approaching]
        rail.lower(battle)
        rail.lower(battle)
        assert rail.charges == 1 and rail.remaining == 10.0

        ground.distance = fork - 0.01
        ground.set_path_position()
        before = (ground.x, ground.y)
        ground.advance_on_path(battle, 0.001)
        assert ground.path_index == 1 and ground.path is ridge[0] and ground.uid == 1
        assert math.isclose(ground.distance, fork - 0.01 + ground.speed * 0.001)
        assert td_distance(before, (ground.x, ground.y)) < 0.1
        flyer.distance = fork - 1.0
        past.distance = fork + 1.0
        approaching.distance = fork - 1.0
        flyer.advance_on_path(battle, 0.1)
        past.advance_on_path(battle, 0.1)
        approaching.advance_on_path(battle, 0.1)
        assert flyer.distance > fork and flyer.path_index == past.path_index == 0
        assert approaching.path_index == 1

        rail.remaining = 0.025
        ground.path_index = 0
        ground.path, ground.lengths, ground.total = near
        ground.distance = fork - ground.speed * 0.05
        ground.advance_on_path(battle, 0.1)
        assert ground.distance > fork and ground.path_index == 0
        battle.update(0.1)
        assert rail.remaining == 0.0
        rail.lower(battle)
        assert rail.charges == 0 and rail.remaining == 10.0
        rail.advance_timer(10.0)
        rail.lower(battle)
        assert rail.charges == 0 and rail.remaining == 0.0

        approaching.distance = approaching.total - 0.01
        battle.update(0.1)
        assert battle.gate_hp == 4 and "東堆房" in battle.message


testcase td_east_storehouse_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (56, (), ((0, "arrow"), (2, "arrow"), (4, "magic")),
                ((3, "arrow"), (2, "upgrade"), (4, "upgrade"), (0, "upgrade"), (5, "arrow"),
                 (2, "piercing"), (4, "chain"), (3, "upgrade"), (0, "triple"), (1, "arrow"),
                 (3, "sniper"), (5, "upgrade"), (5, "triple"), (1, "upgrade"), (1, "triple"))),
            (5602, (8, 9), ((0, "arrow"), (2, "arrow"), (3, "magic")),
                ((4, "arrow"), (0, "upgrade"), (2, "upgrade"), (3, "upgrade"), (0, "sniper"),
                 (4, "upgrade"), (3, "arcane"), (5, "arrow"), (2, "triple"), (5, "upgrade"),
                 (4, "sniper"), (1, "arrow"), (1, "upgrade"), (1, "piercing"), (5, "piercing"))),
        )
        for seed, usage_waves, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(56)
            rail = battle.storehouse_rail
            assert battle.gold == 365 and battle.world_scale == 0.71 and len(battle.sites) == 6
            assert battle.path_data[1][2] / battle.world_scale > 4100
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            pending = list(opening)
            for first_build in opening:
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            marked = {}
            rerouted = set()
            deployed = []
            wave_stats = {}
            for tick in range(16000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                if battle.wave in usage_waves and battle.wave not in deployed and rail.can_lower(battle):
                    for enemy in battle.enemies:
                        if not enemy.is_flying and enemy.path_index == 0 and 0 <= enemy.fork_distance - enemy.distance <= 25:
                            rail.lower(battle)
                            deployed.append(battle.wave)
                            break
                for enemy in battle.enemies:
                    marked.setdefault(enemy.uid, enemy.path_index)
                battle.update(0.1)
                for enemy in battle.enemies:
                    if marked.get(enemy.uid) == 0 and enemy.path_index == 1:
                        rerouted.add(enemy.uid)
                wave_stats[battle.wave] = (sum(t.level == 3 for t in battle.built_towers()), battle.gate_hp)
            print("Stage 56 seed %d won %s wave %d earned %d carry %d rail waves %s diverted %d stats %s" %
                (seed, battle.victory, battle.wave, battle.gold_earned, battle.carry_gold, deployed, len(rerouted), wave_stats))
            assert battle.victory and battle.wave == 9, (seed, wave_stats)
            assert deployed == list(usage_waves) and len(rerouted) >= 2 * len(usage_waves)
            assert wave_stats[7][0] <= 3 and wave_stats[8][0] <= 4 and battle.carry_gold == battle.gold_earned // 4


testcase td_east_storehouse_campaign_entry:
    $ _test.timeout = 32.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 55
        td_chapter_stars.pop(55, None)
        td_chapter_stars.pop(56, None)
        assert not td_can_enter_chapter(56)
        td_chapter_stars[55] = 2
        td_story_choices["seal_transfer"] = "witness"
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(56)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 12
    click pos (444, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "守門人說你提過匣子" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 56
    $ renpy.change_language("english")
    pause 0.25
    assert eval "the gatekeeper said you carried the cases" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 22.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (335, 296)
    click "魔法台 145 金錢"
    click pos (668, 472)
    click "弓箭塔 75 金錢"
    click pos (1598, 656)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 55 and len(td_game.built_towers()) == 3
    $ td_game.clear_selection()
    pause 0.10
    click pos (390, 545)
    assert eval td_game.selected_site is None
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for step in range(20):
            td_game.update(0.1)
        actor = td_game.enemies[0]
        assert actor.path_index == 0
        actor.distance = actor.fork_distance - 2
        actor.set_path_position()
        _test.storehouse_enemy = actor.uid
        renpy.restart_interaction()
    click "落閂　剩 2 次"
    python:
        td_game.update(0.1)
        actor = td_game.enemy_by_uid(_test.storehouse_enemy)
        assert actor.path_index == 1
        assert td_game.storehouse_rail.charges == 1 and math.isclose(td_game.storehouse_rail.remaining, 9.9)
        _test.storehouse_distance = actor.distance
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_east_storehouse_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("6-1")
        click "設定"
        click "儲存"
        click "6"
        click "欄位 1"
        assert eval renpy.can_load("6-1")
        click "返回遊戲"
        $ td_game.enemies.clear()
        $ td_game.storehouse_rail.remaining = 0.0
        click "設定"
        click "讀取"
        click "6"
        click "欄位 1"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.wave == 1 and td_game.gold == 55 and td_game.storehouse_rail.charges == 1
        assert eval math.isclose(td_game.storehouse_rail.remaining, 9.9)
        assert eval td_game.enemy_by_uid(_test.storehouse_enemy).path_index == 1
        assert eval td_game.enemy_by_uid(_test.storehouse_enemy).distance == _test.storehouse_distance
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.2
    python:
        for step in range(39):
            td_game.update(0.1)
        assert 5 < td_game.storehouse_rail.remaining < 6.1
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        renpy.restart_interaction()
    keysym "K_F7"
    screenshot "td_east_storehouse_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[56] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "一斤二兩" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_east_storehouse_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)


testcase td_cloth_yard_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (57, ((0, "arrow"), (1, "magic"), (4, "arrow")),
                ((2, "arrow"), (5, "arrow"), (3, "arrow"), (1, "upgrade"), (5, "upgrade"),
                 (2, "upgrade"), (1, "chain"), (5, "piercing"), (2, "sniper"), (3, "upgrade"),
                 (0, "upgrade"), (3, "piercing"), (0, "triple"), (4, "upgrade"), (4, "triple"))),
            (5702, ((0, "arrow"), (2, "arrow"), (5, "magic")),
                ((1, "arrow"), (4, "arrow"), (3, "arrow"), (5, "upgrade"), (1, "upgrade"),
                 (2, "upgrade"), (5, "arcane"), (1, "sniper"), (2, "piercing"), (3, "upgrade"),
                 (4, "upgrade"), (3, "triple"), (4, "piercing"), (0, "upgrade"), (0, "triple"))),
        )
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(57)
            assert battle.gold == 375 < len(battle.sites) * battle.build_cost("arrow")
            assert battle.world_scale == 0.68 and len(battle.sites) == 6
            assert battle.path_data[0][2] / battle.world_scale > 3700
            assert battle.path_data[1][2] / battle.world_scale > 2200
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            pending = list(opening)
            for placement in opening:
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            wave_stats = {}
            simultaneous = set()
            for tick in range(18000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                if {enemy.path_index for enemy in battle.enemies} == {0, 1}:
                    simultaneous.add(battle.wave)
                wave_stats[battle.wave] = (sum(tower.level == 3 for tower in battle.built_towers()), tuple(battle.defense_states()))
            print("Stage 57 seed %d won %s wave %d earned %d carry %d concurrent %s stats %s" %
                (seed, battle.victory, battle.wave, battle.gold_earned, battle.carry_gold, sorted(simultaneous), wave_stats))
            assert battle.victory and battle.wave == 9, (seed, wave_stats)
            assert len(simultaneous) >= 7 and wave_stats[5][0] == 0 and wave_stats[8][0] <= 4
            assert battle.carry_gold == battle.gold_earned // 4

        # An opening entirely outside the inner yard cannot protect both goals.
        renpy.random.seed(5710)
        outer_only = TDGame(57)
        orders = [(0, "arrow"), (2, "magic"), (3, "arrow")]
        for placement in range(len(orders)):
            td_test_spend_next(outer_only, orders)
        outer_only.start_wave()
        for tick in range(4000):
            if outer_only.game_over:
                break
            while outer_only.guide_lines:
                outer_only.advance_guide()
            outer_only.update(0.1)
        assert outer_only.game_over and outer_only.south_gate_hp == 0 < outer_only.gate_hp

        for route, health in ((0, [(4, 5), (5, 5)]), (1, [(5, 5), (4, 5)])):
            battle = TDGame(57)
            path, lengths, total = battle.path_data[route]
            runner = TDEnemy(battle.next_id(), "ground", 1, 57, route, path, lengths, total, -1)
            runner.distance = runner.total - 0.01
            runner.set_path_position()
            battle.enemies.append(runner)
            battle.update(0.1)
            assert battle.defense_states() == health

testcase td_cloth_yard_campaign_entry:
    $ _test.timeout = 42.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 56
        td_chapter_stars.pop(56, None)
        assert not td_can_enter_chapter(57)
        td_chapter_stars[56] = 2
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(57)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 12
    click pos (702, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "阿樹圈了這兩筆" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 18.0
    assert eval td_game.chapter == 57
    $ renpy.change_language("english")
    pause 0.2
    assert eval "circled these two entries" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.2
    click pos (1280, 713) until screen "tower_defence_game" timeout 22.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.22
    click pos (1054, 266)
    click "弓箭塔 75 金錢"
    click pos (398, 725)
    click "士兵營 90 金錢"
    click pos (1662, 456)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 65 and len(td_game.built_towers()) == 3
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for tick in range(50):
            td_game.update(0.1)
        assert td_game.wave == 1 and 8 < td_game.route_arrival_remaining(1) <= 9.1
        assert {actor.path_index for actor in td_game.enemies} == {0}
        _test.cloth_arrival_remaining = td_game.route_arrival_remaining(1)
        renpy.restart_interaction()
    screenshot "td_cloth_yard_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("6-2")
        click "設定"
        click "儲存"
        click "6"
        click "欄位 2"
        assert eval renpy.can_load("6-2")
        click "返回遊戲"
        $ td_game.gate_hp = 1
        $ td_game.route_wave_age = 0.0
        click "設定"
        click "讀取"
        click "6"
        click "欄位 2"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 65 and td_game.defense_states() == [(5, 5), (5, 5)]
        assert eval td_game.route_arrival_remaining(1) == _test.cloth_arrival_remaining
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    python:
        for tick in range(100):
            td_game.update(0.1)
        assert {actor.path_index for actor in td_game.enemies} == {0, 1}
        assert td_game.route_arrival_remaining(1) == 0
        td_game.selected_site = td_game.sites[1].key
        outer, lengths, total = td_game.path_data[0]
        flyer = TDEnemy(td_game.next_id(), "flying", 3, 57, 0, outer, lengths, total, 1)
        flyer.distance = lengths[0] + 150
        flyer.set_path_position()
        before_flight = flyer.distance
        flyer.advance_on_path(td_game, 0.1)
        assert math.isclose(flyer.distance - before_flight, flyer.speed * 0.1)
        td_game.enemies.append(flyer)
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_cloth_yard_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[57] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "十六斤" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_cloth_yard_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)


testcase td_wagon_yard_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (58, ((0, "arrow"), (1, "arrow"), (2, "magic")),
                ((4, "arrow"), (5, "arrow"), (6, "arrow"), (3, "arrow"),
                 (4, "upgrade"), (4, "sniper"), (2, "upgrade"), (2, "chain"),
                 (6, "upgrade"), (6, "sniper"), (5, "upgrade"), (5, "piercing"))),
            (5804, ((4, "arrow"), (6, "arrow"), (2, "arrow"), (1, "arrow")),
                ((0, "arrow"), (4, "upgrade"), (4, "sniper"), (5, "arrow"), (3, "arrow"),
                 (2, "upgrade"), (2, "sniper"), (6, "upgrade"), (6, "sniper"), (5, "upgrade"), (5, "piercing"))),
        )
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(58)
            assert battle.gold == 385 < len(battle.sites) * battle.build_cost("arrow")
            assert battle.world_scale == 0.67 and len(battle.sites) == 7
            for path_data in battle.path_data:
                assert path_data[2] / battle.world_scale > 3000
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            pending = list(opening)
            for index in range(len(opening)):
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            wave_stats = {}
            simultaneous = set()
            for tick in range(18000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                if {enemy.path_index for enemy in battle.enemies} == {0, 1}:
                    simultaneous.add(battle.wave)
                wave_stats[battle.wave] = (sum(tower.level >= 3 for tower in battle.built_towers()), tuple(battle.defense_states()))
            print("Stage 58 seed %d won %s wave %d earned %d carry %d concurrent %s stats %s" %
                (seed, battle.victory, battle.wave, battle.gold_earned, battle.carry_gold, sorted(simultaneous), wave_stats))
            assert battle.victory and battle.wave == 9, (seed, wave_stats)
            assert len(simultaneous) == 9 and wave_stats[5][0] <= 1 and wave_stats[8][0] <= 3
            assert wave_stats[9][0] < len(battle.sites)
            assert battle.carry_gold == battle.gold_earned // 4

        # Even a full initial budget spread behind the first crossing can lose the gate.
        renpy.random.seed(5806)
        late_battle = TDGame(58)
        pending = [(4, "arrow"), (5, "arrow"), (6, "arrow"), (2, "arrow")]
        for index in range(len(pending)):
            td_test_spend_next(late_battle, pending)
        assert not pending
        pending = [(1, "arrow"), (0, "arrow"), (3, "arrow"), (4, "upgrade"), (4, "sniper")]
        late_battle.start_wave()
        for tick in range(4000):
            if late_battle.game_over:
                break
            while late_battle.guide_lines:
                late_battle.advance_guide()
            if pending and tick % 6 == 0:
                td_test_spend_next(late_battle, pending)
            late_battle.update(0.1)
        assert late_battle.game_over and late_battle.wave < 6

        routes = TDGame(58).path_data
        assert set(routes[0][0]).intersection(routes[1][0]) == set(TD_WAGON_CROSSINGS)
        for route, health in ((0, [(4, 5), (5, 5)]), (1, [(5, 5), (4, 5)])):
            battle = TDGame(58)
            path, lengths, total = battle.path_data[route]
            for crossing, west_moves_down in zip(TD_WAGON_CROSSINGS, (True, False)):
                runner = TDEnemy(battle.next_id(), "ground", 1, 58, route, path, lengths, total, 0)
                crossing_distance = sum(lengths[:path.index(crossing)])
                runner.distance = crossing_distance - 0.1
                runner.set_path_position()
                runner.advance_on_path(battle, 0.1)
                assert runner.path_index == route and runner.distance > crossing_distance
                assert (runner.y > crossing[1]) == (west_moves_down == (route == 0))
            runner.distance = runner.total - 0.01
            runner.set_path_position()
            battle.enemies.append(runner)
            battle.update(0.1)
            assert battle.defense_states() == health

testcase td_wagon_yard_campaign_entry:
    $ _test.timeout = 42.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 57
        td_chapter_stars.pop(57, None)
        assert not td_can_enter_chapter(58)
        td_chapter_stars[57] = 2
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(58)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 12
    click pos (960, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "你們找哪一車" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 18.0
    assert eval td_game.chapter == 58
    $ renpy.change_language("english")
    pause 0.2
    assert eval "Which wagon are you asking about" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.2
    click pos (1280, 713) until screen "tower_defence_game" timeout 22.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.22
    click pos (558, 277)
    click "弓箭塔 75 金錢"
    click pos (1310, 808)
    click "士兵營 90 金錢"
    click pos (1288, 312)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 75 and len(td_game.built_towers()) == 3
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for tick in range(20):
            td_game.update(0.1)
        assert td_game.wave == 1 and 1 < td_game.route_arrival_remaining(1) <= 2.1
        assert {actor.path_index for actor in td_game.enemies} == {0}
        _test.wagon_arrival_remaining = td_game.route_arrival_remaining(1)
        renpy.restart_interaction()
    screenshot "td_wagon_yard_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("6-5")
        click "設定"
        click "儲存"
        click "6"
        click "欄位 5"
        assert eval renpy.can_load("6-5")
        click "返回遊戲"
        $ td_game.gate_hp = 1
        $ td_game.route_wave_age = 0.0
        click "設定"
        click "讀取"
        click "6"
        click "欄位 5"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 75 and td_game.defense_states() == [(5, 5), (5, 5)]
        assert eval td_game.route_arrival_remaining(1) == _test.wagon_arrival_remaining
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    python:
        for tick in range(32):
            td_game.update(0.1)
        assert {actor.path_index for actor in td_game.enemies} == {0, 1}
        assert td_game.route_arrival_remaining(1) == 0
        td_game.selected_site = td_game.sites[4].key
        for route, (path, lengths, total) in enumerate(td_game.path_data):
            for crossing, kind in zip(TD_WAGON_CROSSINGS, ("ground", "flying")):
                actor = TDEnemy(td_game.next_id(), kind, 3, 58, route, path, lengths, total, route)
                actor.distance = sum(lengths[:path.index(crossing)]) - 35
                actor.set_path_position()
                td_game.enemies.append(actor)
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_wagon_yard_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[58] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "看這道細口" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_wagon_yard_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)


testcase td_west_warehouse_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (59, ((1, "arrow"), (2, "arrow"), (5, "magic"), (6, "arrow")),
                ((4, "arrow"), (3, "arrow"), (0, "arrow"), (2, "upgrade"),
                 (2, "sniper"), (5, "upgrade"), (5, "chain"), (4, "upgrade"), (4, "sniper"),
                 (6, "upgrade"), (6, "piercing"), (3, "upgrade"), (3, "sniper"))),
            (5902, ((0, "arrow"), (3, "arrow"), (4, "magic"), (5, "arrow")),
                ((2, "arrow"), (6, "arrow"), (1, "arrow"), (5, "upgrade"), (5, "sniper"),
                 (2, "upgrade"), (2, "sniper"), (4, "upgrade"), (4, "chain"),
                 (3, "upgrade"), (3, "sniper"), (6, "upgrade"), (6, "piercing"))),
        )
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(59)
            assert battle.gold == 390 < len(battle.sites) * battle.build_cost("arrow")
            assert battle.world_scale == 0.66 and len(battle.sites) == 7
            distances = [data[2] for data in battle.path_data]
            assert distances[0] < distances[2] < distances[1]
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            pending = list(opening)
            for index in range(len(opening)):
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            wave_stats = {}
            simultaneous = set()
            for tick in range(18000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                if {enemy.path_index for enemy in battle.enemies} == {0, 1, 2}:
                    simultaneous.add(battle.wave)
                wave_stats[battle.wave] = (sum(tower.level >= 3 for tower in battle.built_towers()), tuple(battle.defense_states()))
            print("Stage 59 seed %d won %s wave %d earned %d carry %d concurrent %s stats %s" %
                (seed, battle.victory, battle.wave, battle.gold_earned, battle.carry_gold, sorted(simultaneous), wave_stats))
            assert battle.victory and battle.wave == 9, (seed, wave_stats)
            assert len(simultaneous) >= 7 and wave_stats[5][0] <= 1 and wave_stats[8][0] <= 3
            assert wave_stats[9][0] < len(battle.sites)
            assert battle.carry_gold == battle.gold_earned // 4

        # The late north column reaches a door before the earlier east or south columns.
        empty = TDGame(59)
        east_site = empty.sites[3]
        empty.selected_site = east_site.key
        empty.build_tower("arrow")
        empty.start_wave()
        assert empty.wave == 1
        for tick in range(400):
            empty.update(0.1)
            if empty.gate_hp < empty.max_gate_hp:
                break
        assert empty.route_wave_age > 13 and empty.gate_hp == 8
        assert {actor.path_index for actor in empty.enemies} >= {1, 2}

        # A breach at any of the three separate doors takes the same warehouse HP.
        battle = TDGame(59)
        for route, (path, lengths, total) in enumerate(battle.path_data):
            runner = TDEnemy(battle.next_id(), "ground", 1, 59, route, path, lengths, total, 0)
            runner.distance = total - 0.01
            runner.set_path_position()
            battle.enemies.append(runner)
            battle.update(0.1)
            assert battle.defense_states() == [(8 - route, 9)]

testcase td_west_warehouse_campaign_entry:
    $ _test.timeout = 42.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 58
        td_chapter_stars.pop(58, None)
        assert not td_can_enter_chapter(59)
        td_chapter_stars[58] = 2
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(59)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 12
    click pos (1218, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "照輪子的缺口" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 18.0
    assert eval td_game.chapter == 59
    $ renpy.change_language("english")
    pause 0.2
    assert eval "The notch matches the marks" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.2
    click pos (1280, 713) until screen "tower_defence_game" timeout 22.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.22
    click pos (152, 303)
    click "弓箭塔 75 金錢"
    click pos (374, 888)
    click "士兵營 90 金錢"
    click pos (1000, 730)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 80 and len(td_game.built_towers()) == 3
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for tick in range(52):
            td_game.update(0.1)
        assert td_game.wave == 1 and 7 < td_game.route_arrival_remaining(0) <= 8.1
        assert {actor.path_index for actor in td_game.enemies} == {1, 2}
        _test.warehouse_arrival_remaining = td_game.route_arrival_remaining(0)
        renpy.restart_interaction()
    screenshot "td_west_warehouse_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("6-6")
        click "設定"
        click "儲存"
        click "6"
        click "欄位 6"
        assert eval renpy.can_load("6-6")
        click "返回遊戲"
        $ td_game.gate_hp = 1
        $ td_game.route_wave_age = 0.0
        click "設定"
        click "讀取"
        click "6"
        click "欄位 6"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 80 and td_game.defense_states() == [(9, 9)]
        assert eval td_game.route_arrival_remaining(0) == _test.warehouse_arrival_remaining
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    python:
        for tick in range(90):
            td_game.update(0.1)
        assert {actor.path_index for actor in td_game.enemies} == {0, 1, 2}
        assert td_game.route_arrival_remaining(0) == 0
        td_game.selected_site = td_game.sites[4].key
        for route, (path, lengths, total) in enumerate(td_game.path_data):
            kind = "flying" if route == 1 else "ground"
            actor = TDEnemy(td_game.next_id(), kind, 3, 59, route, path, lengths, total, route - 1)
            actor.distance = total * 0.69
            actor.set_path_position()
            td_game.enemies.append(actor)
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_west_warehouse_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[59] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "我值北門" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_west_warehouse_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)


testcase td_open_warehouses_captain:
    python:
        renpy.store.td_game = None
        renpy.store.td_gate_reinforcement = 0
        battle = TDGame(60)
        captain = battle.warehouse_captain
        assert captain.at_post() and captain.destination == 1
        assert math.isclose(captain.attack_range(), 350 * 0.65)
        for route, (path, lengths, total) in enumerate(battle.path_data):
            enemy = TDEnemy(battle.next_id(), "ground", 1, 60, route, path, lengths, total, 0)
            enemy.distance = total * (0.66 if route == 0 else 0.55)
            enemy.set_path_position()
            battle.enemies.append(enemy)
        in_range = battle.targets_in_range(captain.x, captain.y, captain.attack_range())
        assert {actor.path_index for actor in in_range} == {0, 1}
        captain.update(battle, 0.1)
        assert len(battle.projectiles) == 1 and battle.projectiles[0].damage == 35
        assert battle.projectiles[0].world_scale == battle.world_scale
        battle.projectiles.clear()
        position = captain.x, captain.y
        captain.order(battle, 0)
        assert (captain.x, captain.y) == position and 5.5 < captain.travel_time() < 6.5
        captain.update(battle, 2.0)
        assert not battle.projectiles and not captain.at_post()
        assert math.isclose(captain.distance, captain.post_distances[1] - 2.0 * 135.0 * 0.65)
        captain.order(battle, 2)
        assert captain.travel_time() > 7.0
        captain.update(battle, captain.travel_time())
        assert captain.at_post() and (captain.x, captain.y) == captain.posts[2]
        assert not battle.projectiles
        battle.enemies.clear()

        for route, (path, lengths, total) in enumerate(battle.path_data):
            enemy = TDEnemy(battle.next_id(), "ground", 1, 60, route, path, lengths, total, 0)
            enemy.distance = total - 0.01
            enemy.set_path_position()
            battle.enemies.append(enemy)
            battle.update(0.1)
            assert battle.defense_states() == [(5, 6), (6 - route, 6)]
        battle.victory = True
        captain.order(battle, 0)
        assert captain.destination == 2


testcase td_open_warehouses_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (60, ((0, "arrow"), (3, "magic"), (5, "arrow"), (7, "arrow")),
                ((4, "arrow"), (6, "arrow"), (3, "upgrade"), (0, "upgrade"), (0, "sniper"),
                 (3, "chain"), (6, "upgrade"), (6, "sniper"), (7, "upgrade"), (7, "piercing"),
                 (4, "upgrade"), (4, "sniper"), (2, "arrow"), (1, "arrow")), ()),
            (6002, ((0, "arrow"), (2, "magic"), (5, "arrow"), (6, "arrow")),
                ((3, "arrow"), (7, "arrow"), (4, "arrow"), (6, "upgrade"), (6, "sniper"),
                 (2, "upgrade"), (2, "chain"), (3, "upgrade"), (3, "sniper"),
                 (7, "upgrade"), (7, "piercing"), (0, "upgrade"), (0, "sniper"), (1, "arrow")),
                (0, 2, 0, 2, 0, 2, 1, 2, 0, 2)),
        )
        for seed, opening, orders, posts in plans:
            renpy.random.seed(seed)
            battle = TDGame(60)
            assert battle.gold == 395 < len(battle.sites) * battle.build_cost("arrow")
            assert battle.world_scale == 0.65 and len(battle.sites) == 8
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            pending = list(opening)
            for index in range(len(opening)):
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            if posts:
                battle.warehouse_captain.order(battle, posts[0])
            battle.start_wave()
            wave_stats = {}
            simultaneous = set()
            stationed = set()
            for tick in range(20000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                if posts and battle.wave_countdown is not None:
                    battle.warehouse_captain.order(battle, posts[battle.wave])
                battle.update(0.1)
                if battle.warehouse_captain.at_post():
                    stationed.add(battle.warehouse_captain.destination)
                if {enemy.path_index for enemy in battle.enemies} == {0, 1}:
                    simultaneous.add(battle.wave)
                wave_stats[battle.wave] = (sum(tower.level >= 3 for tower in battle.built_towers()), tuple(battle.defense_states()))
            print("Stage 60 seed %d won %s wave %d earned %d carry %d concurrent %s stations %s stats %s" %
                (seed, battle.victory, battle.wave, battle.gold_earned, battle.carry_gold, sorted(simultaneous), sorted(stationed), wave_stats))
            assert battle.victory and battle.wave == 10, (seed, wave_stats)
            assert len(simultaneous) >= 8 and wave_stats[5][0] <= 2 and wave_stats[10][0] < len(battle.sites)
            assert stationed == ({0, 1, 2} if posts else {1})
            assert battle.carry_gold == battle.gold_earned // 4


testcase td_open_warehouses_campaign_entry:
    $ _test.timeout = 65.0
    pause 0.50
    python:
        renpy.store.td_unlocked_chapter = 59
        td_chapter_stars.pop(59, None)
        assert not td_can_enter_chapter(60)
        td_chapter_stars[59] = 2
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(60)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.30
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 12
    click pos (1476, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "西庫的小孩" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 18.0
    assert eval td_game.chapter == 60
    $ renpy.change_language("english")
    pause 0.2
    assert eval "The children are inside the west warehouse" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.2
    click pos (1280, 713) until screen "tower_defence_game" timeout 22.0
    $ td_game.game_speed = 0.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.22
    click pos (330, 302)
    click "弓箭塔 75 金錢"
    click pos (1525, 831)
    click "士兵營 90 金錢"
    click pos (1033, 411)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 85 and len(td_game.built_towers()) == 3
    click "開始第一波"
    click pos (426, 572)
    python:
        for tick in range(28):
            td_game.update(0.1)
        captain = td_game.warehouse_captain
        assert captain.destination == 0 and not captain.at_post()
        assert captain.posts[0][0] < captain.x < captain.posts[1][0]
        assert 2 < td_game.route_arrival_remaining(1) < 2.5
        assert {actor.path_index for actor in td_game.enemies} == {0}
        _test.saved_captain_distance = captain.distance
        _test.saved_road_arrival = td_game.route_arrival_remaining(1)
        renpy.restart_interaction()
    screenshot "td_open_warehouses_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("7-1")
        click "設定"
        click "儲存"
        click "7"
        click "欄位 1"
        assert eval renpy.can_load("7-1")
        click "返回遊戲"
        $ td_game.gate_hp = 1
        $ td_game.route_wave_age = 0.0
        $ td_game.warehouse_captain.destination = 2
        click "設定"
        click "讀取"
        click "7"
        click "欄位 1"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 85 and td_game.defense_states() == [(6, 6), (6, 6)]
        assert eval td_game.route_arrival_remaining(1) == _test.saved_road_arrival
        assert eval td_game.warehouse_captain.destination == 0 and td_game.warehouse_captain.distance == _test.saved_captain_distance
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    python:
        for tick in range(40):
            td_game.update(0.1)
        captain = td_game.warehouse_captain
        assert captain.at_post() and (captain.x, captain.y) == captain.posts[0]
        assert {actor.path_index for actor in td_game.enemies} == {0, 1}
        td_game.selected_site = td_game.sites[7].key
        for route, (path, lengths, total) in enumerate(td_game.path_data):
            kind = "flying" if route == 0 else "ground"
            actor = TDEnemy(td_game.next_id(), kind, 3, 60, route, path, lengths, total, route - 1)
            actor.distance = total * 0.65
            actor.set_path_position()
            td_game.enemies.append(actor)
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_open_warehouses_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    click pos (1493, 528)
    assert eval td_game.warehouse_captain.destination == 2
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[60] > 0
        if 61 in TD_LEVELS:
            assert td_can_enter_chapter(61)
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    click pos (1280, 713) until screen "td_story_choice" timeout 20.0
    screenshot "td_open_warehouses_choice" max_pixel_difference 0.001
    click "先聽居民"
    assert eval td_story_choices["open_warehouses"] == "residents"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "這是我的字" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 20.0
    screenshot "td_open_warehouses_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "凜河糧棧" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 20.0
    click pos (1280, 713) until screen "td_title_menu" timeout 18.0
    run MainMenu(confirm=False)


testcase td_frost_pond_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (61, ((0, "arrow"), (1, "arrow"), (2, "magic"), (3, "arrow")),
                ((4, "arrow"), (6, "arrow"), (5, "arrow"), (2, "upgrade"), (2, "chain"),
                 (3, "upgrade"), (3, "sniper"), (6, "upgrade"), (6, "sniper"),
                 (1, "upgrade"), (1, "piercing"), (4, "upgrade"), (4, "sniper"),
                 (5, "upgrade"), (5, "piercing"))),
            (6102, ((3, "magic"), (4, "arrow"), (5, "arrow"), (6, "arrow")),
                ((1, "arrow"), (0, "arrow"), (2, "arrow"), (6, "upgrade"), (6, "sniper"),
                 (3, "upgrade"), (3, "chain"), (4, "upgrade"), (4, "sniper"), (2, "upgrade"),
                 (2, "sniper"), (5, "upgrade"), (5, "piercing"), (1, "upgrade"), (1, "sniper"))),
        )
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(61)
            assert battle.gold == 390 < len(battle.sites) * battle.build_cost("arrow")
            assert battle.world_scale == 0.64 and len(battle.sites) == 7
            path, lengths, total = battle.path_data[0]
            assert total / battle.world_scale > 5500
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            passes = [sum(lengths[:i]) for i, point in enumerate(path) if point == TD_FROST_POND_CROSSING]
            assert len(passes) == 2 and passes[1] - passes[0] > 1850
            pending = list(opening)
            for index in range(len(opening)):
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            wave_stats = {}
            overlap = 0
            origins = {}
            opposing_laps = False
            for tick in range(20000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                overlapping = {origins.setdefault(actor.uid, battle.wave) for actor in battle.enemies}
                overlap = max(overlap, len(overlapping))
                lap_positions = set()
                for actor in battle.enemies:
                    for lap, crossing_distance in enumerate(passes):
                        if abs(actor.distance - crossing_distance) < 130:
                            lap_positions.add(lap)
                opposing_laps = opposing_laps or lap_positions == {0, 1}
                wave_stats[battle.wave] = (sum(tower.level >= 3 for tower in battle.built_towers()), battle.gate_hp)
            print("Stage 61 seed %d won %s wave %d earned %d carry %d overlap %d simultaneous laps %s stats %s" %
                (seed, battle.victory, battle.wave, battle.gold_earned, battle.carry_gold, overlap, opposing_laps, wave_stats))
            assert battle.victory and battle.wave == 9, (seed, wave_stats)
            assert overlap >= 3 and opposing_laps and wave_stats[5][0] <= 1 and wave_stats[9][0] < len(battle.sites)
            assert battle.carry_gold == battle.gold_earned // 4

        battle = TDGame(61)
        path, lengths, total = battle.path_data[0]
        laps = [sum(lengths[:i]) for i, point in enumerate(path) if point == TD_FROST_POND_CROSSING]
        for index, crossing_distance in enumerate(laps):
            enemy = TDEnemy(battle.next_id(), "ground", 1, 61, 0, path, lengths, total, 0)
            enemy.apply_world_scale(battle.world_scale)
            enemy.distance = crossing_distance - 0.1
            enemy.set_path_position()
            enemy.advance_on_path(battle, 0.1)
            assert crossing_distance < enemy.distance < crossing_distance + 10
            assert (enemy.x > TD_FROST_POND_CROSSING[0]) == (index == 0)


testcase td_frost_pond_campaign_entry:
    $ _test.timeout = 48.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 60
        td_chapter_stars.pop(60, None)
        assert not td_can_enter_chapter(61)
        td_chapter_stars[60] = 2
        td_story_choices["open_warehouses"] = "residents"
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(61)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 13
    assert eval "凜河借糧" in td_campaign_arc_heading(13)
    click pos (444, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "就是這枚記號" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 18.0
    assert eval td_game.chapter == 61
    $ renpy.change_language("english")
    pause 0.2
    assert eval "This is the mark" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.2
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "西庫的人" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 14.0
    click pos (1280, 713) until screen "tower_defence_game" timeout 18.0
    $ td_game.game_speed = 0.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.22
    click pos (180, 223)
    click "弓箭塔 75 金錢"
    click pos (1619, 440)
    click "士兵營 90 金錢"
    click pos (723, 106)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 80 and len(td_game.built_towers()) == 3
    click "開始第一波"
    $ td_game.update(0.30)
    screenshot "td_frost_pond_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("7-2")
        click "設定"
        click "儲存"
        click "7"
        click "欄位 2"
        assert eval renpy.can_load("7-2")
        click "返回遊戲"
        $ td_game.gate_hp = 1
        $ td_game.wave = 8
        click "設定"
        click "讀取"
        click "7"
        click "欄位 2"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 80 and td_game.wave == 1 and td_game.defense_states() == [(5, 5)]
        assert eval td_game.path_data[0][0].count(TD_FROST_POND_CROSSING) == 2
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    python:
        path, lengths, total = td_game.path_data[0]
        for index, point in enumerate(path):
            if point == TD_FROST_POND_CROSSING:
                actor = TDEnemy(td_game.next_id(), "frost_wolf", 3, 61, 0, path, lengths, total, 1)
                actor.apply_world_scale(td_game.world_scale)
                actor.distance = sum(lengths[:index]) - 56
                actor.set_path_position()
                td_game.enemies.append(actor)
        td_game.selected_site = td_game.sites[4].key
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_frost_pond_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[61] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "量斗房" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_frost_pond_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 18.0
    run MainMenu(confirm=False)


testcase td_measuring_house_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (62, ((1, "arrow"), (3, "magic"), (6, "arrow"), (5, "arrow")),
                ((0, "arrow"), (4, "arrow"), (2, "arrow"), (3, "upgrade"),
                 (3, "chain"), (6, "upgrade"), (6, "sniper"), (4, "upgrade"), (4, "sniper"),
                 (5, "upgrade"), (5, "piercing"), (1, "upgrade"), (1, "sniper"))),
            (6209, ((1, "arrow"), (3, "magic"), (4, "arrow"), (5, "arrow")),
                ((0, "arrow"), (6, "arrow"), (2, "arrow"), (3, "upgrade"), (3, "arcane"),
                 (6, "upgrade"), (6, "sniper"), (4, "upgrade"), (4, "sniper"),
                 (5, "upgrade"), (5, "piercing"), (1, "upgrade"), (1, "sniper"))),
        )
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(62)
            assert battle.gold == 395 < len(battle.sites) * battle.build_cost("arrow")
            assert battle.world_scale == 0.64 and len(battle.sites) == 7
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            totals = [route[2] / battle.world_scale for route in battle.path_data]
            assert 2800 < totals[2] < totals[0] < totals[3] < totals[1] and totals[1] > 3900
            pending = list(opening)
            for index in range(len(opening)):
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            used = set()
            fronts = set()
            wave_stats = {}
            battle.start_wave()
            for tick in range(18000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                routes_on_field = {enemy.path_index for enemy in battle.enemies}
                used.update(routes_on_field)
                if routes_on_field == {0, 1, 2, 3}:
                    fronts.add(battle.wave)
                wave_stats[battle.wave] = (sum(tower.level >= 3 for tower in battle.built_towers()), battle.gate_hp)
            print("Stage 62 seed %d won %s wave %d earned %d carry %d all routes %s stats %s" %
                (seed, battle.victory, battle.wave, battle.gold_earned, battle.carry_gold, sorted(fronts), wave_stats))
            assert battle.victory and battle.wave == 9, (seed, wave_stats)
            assert used == {0, 1, 2, 3} and len(fronts) >= 6
            assert wave_stats[5][0] <= 2 and wave_stats[9][0] < len(battle.sites)
            assert battle.carry_gold == battle.gold_earned // 4

        battle = TDGame(62)
        west_split = TD_MEASURING_HOUSE_ROADS["arrival"][-1]
        east_split = TD_MEASURING_HOUSE_ROADS["connector"][-1]
        for route, (road, lengths, total) in enumerate(battle.path_data):
            enemy = TDEnemy(battle.next_id(), "ground", 1, 62, route, road, lengths, total, 0)
            enemy.apply_world_scale(battle.world_scale)
            for is_east, split in enumerate((west_split, east_split)):
                split_index = road.index(split)
                split_distance = sum(lengths[:split_index])
                enemy.distance = split_distance - 0.2
                enemy.set_path_position()
                enemy.advance_on_path(battle, 0.11)
                assert split_distance < enemy.distance and enemy.path_index == route
                # Only the east shortcut has a nearly horizontal first leg.
                if is_east:
                    assert (enemy.y > split[1] + 0.5) == (route % 2 == 1)
                else:
                    assert (enemy.y > split[1]) == (route >= 2)
            assert road[-1] == TD_MEASURING_HOUSE_ROADS["approach"][-1]


testcase td_measuring_house_campaign_entry:
    $ _test.timeout = 52.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 61
        td_chapter_stars.pop(61, None)
        assert not td_can_enter_chapter(62)
        td_chapter_stars[61] = 2
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(62)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 13
    click pos (702, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "這張是換班簿" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 18.0
    assert eval td_game.chapter == 62
    $ renpy.change_language("english")
    pause 0.2
    assert eval "This is the shift register" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.2
    click pos (1280, 713) until screen "tower_defence_game" timeout 18.0
    $ td_game.game_speed = 0.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.22
    click pos (172, 333)
    click "弓箭塔 75 金錢"
    click pos (1342, 650)
    click "士兵營 90 金錢"
    click pos (869, 562)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 85 and len(td_game.built_towers()) == 3
    click "開始第一波"
    python:
        for tick in range(29):
            td_game.update(0.1)
        assert td_game.wave == 1 and {actor.path_index for actor in td_game.enemies} == {0, 1}
        assert 4.0 < td_game.route_arrival_remaining(3) < 4.3
        _test.measuring_house_route_age = td_game.route_wave_age
        renpy.restart_interaction()
    screenshot "td_measuring_house_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("7-3")
        click "設定"
        click "儲存"
        click "7"
        click "欄位 3"
        assert eval renpy.can_load("7-3")
        click "返回遊戲"
        $ td_game.gate_hp = 1
        $ td_game.route_wave_age = 0.0
        click "設定"
        click "讀取"
        click "7"
        click "欄位 3"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 85 and td_game.wave == 1 and td_game.defense_states() == [(6, 6)]
        assert eval td_game.route_wave_age == _test.measuring_house_route_age and len(td_game.path_data) == 4
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    python:
        for tick in range(54):
            td_game.update(0.1)
        assert {actor.path_index for actor in td_game.enemies} == {0, 1, 2, 3}
        for route, (path, lengths, total) in enumerate(td_game.path_data):
            kind = "flying" if route == 0 else "ground"
            actor = TDEnemy(td_game.next_id(), kind, 3, 62, route, path, lengths, total, route % 2)
            actor.apply_world_scale(td_game.world_scale)
            actor.distance = total * (0.24 if route in (0, 2) else 0.72)
            actor.set_path_position()
            td_game.enemies.append(actor)
        td_game.selected_site = td_game.sites[3].key
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_measuring_house_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[62] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "押米人" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_measuring_house_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 18.0
    run MainMenu(confirm=False)


testcase td_depot_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (51, ((0, "arrow"), (3, "magic"), (4, "arrow")),
                ((5, "arrow"), (4, "upgrade"), (3, "upgrade"), (5, "upgrade"), (4, "triple"),
                 (3, "arcane"), (2, "arrow"), (5, "piercing"), (0, "upgrade"), (2, "upgrade"),
                 (1, "arrow"), (2, "sniper"), (0, "piercing"), (1, "upgrade"))),
            (751, ((0, "magic"), (2, "arrow"), (4, "arrow")),
                ((3, "arrow"), (5, "arrow"), (4, "upgrade"), (3, "upgrade"), (4, "piercing"),
                 (5, "upgrade"), (3, "triple"), (0, "upgrade"), (5, "triple"), (2, "upgrade"),
                 (1, "magic"), (0, "arcane"), (2, "piercing"), (1, "upgrade"))),
        )
        results = []
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(51)
            assert battle.paths[1][1:] == battle.paths[0][TD_OLD_DEPOT_PASSAGE_JOIN:]
            assert battle.path_data[0][2] > 4000 and battle.path_data[1][2] > 2000
            assert len(battle.sites) == 6 and battle.gold == 350 < 450
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            for index, kind in opening:
                battle.selected_site = battle.sites[index].key
                battle.build_tower(kind)
                assert battle.sites[index].tower is not None
            orders = list(orders)
            side_waves = set()
            first_maxed, wave_stats = None, {}
            battle.start_wave()
            for tick in range(15000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if orders and tick % 6 == 0:
                    td_test_spend_next(battle, orders)
                battle.update(0.1)
                if any(e.path_index == 1 for e in battle.enemies):
                    side_waves.add(battle.wave)
                maxed = sum(tower.level == 3 for tower in battle.built_towers())
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                wave_stats[battle.wave] = (battle.gold_earned, battle.gold, maxed, battle.gate_hp)
            print("Stage 51 seed %d won %s wave %d gate %d side openings %s carry %d first maxed %s wave stats %s" %
                (seed, battle.victory, battle.wave, battle.gate_hp, sorted(side_waves), battle.carry_gold, first_maxed, sorted(wave_stats.items())))
            results.append(battle.victory and battle.wave == 9 and side_waves == set(range(3, 10)) and
                first_maxed is not None and first_maxed >= 4 and wave_stats[8][2] <= 4 and battle.carry_gold == battle.gold_earned // 4)
        assert all(results), results

        gate = TDGame(51)
        gate.enemies.clear()
        for route, remaining in ((0, 190), (1, 170)):
            road, lengths, total = gate.path_data[route]
            pending = TDEnemy(gate.next_id(), "ground", 5, 51, route, road, lengths, total, 0)
            pending.distance = total - remaining
            pending.x, pending.y = td_point_on_path(road, lengths, pending.distance)
            gate.enemies.append(pending)
        near_target = gate.enemies[1]
        assert gate.targets_in_range(near_target.x, near_target.y, 200)[0] is near_target

        front_only = TDGame(51)
        for index, kind in ((0, "arrow"), (1, "arrow"), (2, "magic")):
            front_only.selected_site = front_only.sites[index].key
            front_only.build_tower(kind)
        front_only.wave = 2
        front_only.start_wave()
        first_leak = None
        for tick in range(2500):
            if front_only.game_over:
                break
            previous = list(front_only.enemies)
            front_only.update(0.1)
            if first_leak is None:
                for enemy in previous:
                    if enemy.reached_gate:
                        first_leak = enemy.path_index
                        break
        assert front_only.game_over and first_leak == 1

testcase td_depot_campaign_entry:
    $ _test.timeout = 30.0
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 50
        td_chapter_stars.pop(50, None)
        td_chapter_stars.pop(51, None)
        assert not td_can_enter_chapter(51) and not td_item_owned("outer_river_contract")
        td_chapter_stars[50] = 2
        td_story_choices["outer_river"] = "measure"
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(51)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 11
    click pos (444, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "量船人把水線" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 51 and td_game.gold == 350
    $ renpy.change_language("english")
    pause 0.25
    assert eval "The surveyor drew the waterline" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (241, 380)
    click "弓箭塔 75 金錢"
    click pos (1071, 737)
    click "魔法台 145 金錢"
    click pos (652, 862)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 40 and not td_game.can_request_river_supplies()
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.wave = 2
        td_game.wave_active = False
        td_game.spawn_queue.clear()
        td_game.start_wave()
        assert td_game.wave == 3 and td_game.route_arrival_remaining(1) == 9
        for step in range(86):
            td_game.update(0.1)
        assert all(enemy.path_index == 0 for enemy in td_game.enemies)
        for step in range(7):
            td_game.update(0.1)
        reinforcements = [enemy for enemy in td_game.enemies if enemy.path_index == 1]
        assert reinforcements and reinforcements[0].distance < 30
        assert td_distance((reinforcements[0].x, reinforcements[0].y), td_game.paths[1][0]) < 30
        td_game.wave = 5
        td_game.clear_selection()
        _test.depot_gold = td_game.gold
        _test.depot_earned = td_game.gold_earned
        renpy.restart_interaction()
    pause 0.20
    screenshot "td_old_depot_contract_ready" max_pixel_difference 0.001
    click "調撥外河補給"
    assert eval td_game.gold == _test.depot_gold + 75 and td_game.gold_earned == _test.depot_earned
    assert eval not td_game.can_request_river_supplies() and td_game.river_supplies_received
    screenshot "td_old_depot_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("5-1")
        click "設定"
        click "儲存"
        click "5"
        click "欄位 1"
        assert eval renpy.can_load("5-1")
        click "返回遊戲"
        $ td_game.river_supplies_received = False
        $ td_game.enemies.clear()
        click "設定"
        click "讀取"
        click "5"
        click "欄位 1"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.river_supplies_received and not td_game.can_request_river_supplies()
        assert eval {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        assert eval td_game.gold == _test.depot_gold + 75 and td_game.gold_earned == _test.depot_earned
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    keysym "K_F7"
    screenshot "td_old_depot_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[51] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "這聯剩一半" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_old_depot_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_outer_river_inspection_rules:
    python:
        renpy.store.td_game = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_selected_boss = None
        td_chapter_stars.pop(50, None)
        assert not td_item_owned("outer_river_contract")
        for route, field in enumerate(("gate_hp", "south_gate_hp", "east_gate_hp")):
            doomed = TDGame(50)
            doomed.wave = 1
            setattr(doomed, field, 1)
            road, lengths, total = doomed.path_data[route]
            enemy = TDEnemy(doomed.next_id(), "ground", 1, 50, route, road, lengths, total, 0)
            enemy.distance = total - 1
            doomed.enemies.append(enemy)
            doomed.update(0.1)
            assert doomed.game_over and not doomed.victory and doomed.breached_gate_route() == route
            assert [hp for hp, cap in doomed.defense_states()] == [0 if i == route else cap for i, cap in enumerate((5, 5, 4))]
        battle = TDGame(50)
        inspection = battle.harbor_inspection
        assert not inspection.can_assign(battle, 0)
        battle.wave = 3
        assert inspection.can_assign(battle, 0) and not inspection.can_assign(battle, 1)
        inspection.assign(battle, 0)
        road, lengths, total = battle.path_data[0]
        raider = TDEnemy(battle.next_id(), "ground", 3, 50, 0, road, lengths, total, 0)
        limit = total - inspection.END_ZONE * battle.world_scale
        raider.distance = limit - 0.001
        battle.enemies = [raider]
        inspection.update(battle, 0.5)
        assert inspection.seconds == [0.5, 0.0]
        raider.distance = limit
        inspection.update(battle, 0.5)
        assert inspection.contested(battle, 0) and not inspection.contested(battle, 1)
        assert inspection.seconds == [0.5, 0.0]
        battle.wave = 5
        inspection.assign(battle, 1)
        inspection.update(battle, 1.0)
        assert inspection.active == 1 and inspection.seconds == [0.5, 1.0]
        battle.enemies.clear()
        inspection.assign(battle, 0)
        inspection.update(battle, 7.5)
        assert inspection.completed(0) and inspection.active is None
        inspection.assign(battle, 1)
        battle.wave = battle.max_waves
        battle.finish_wave_if_clear()
        assert not battle.game_over and not battle.victory
        inspection.update(battle, 7.0)
        battle.east_gate_hp -= 1
        battle.finish_wave_if_clear()
        assert battle.victory and battle.earned_stars == 2
        assert td_item_owned("outer_river_contract")
        assert "outer_river_contract" in td_inventory_keys("items")
        assert "outer_river_contract" not in td_inventory_keys("equipment")
        pickups = sum(item["key"] == "outer_river_contract" for item in td_item_acquired_queue)
        assert pickups == 1
        replay = TDGame(50)
        replay.wave = replay.max_waves
        replay.harbor_inspection.seconds = [8.0, 8.0]
        replay.finish_wave_if_clear()
        assert replay.victory and sum(item["key"] == "outer_river_contract" for item in td_item_acquired_queue) == 1
        late = TDGame(50)
        late.wave = late.max_waves
        late.harbor_inspection.assign(late, 0)
        late.finish_wave_if_clear()
        assert late.game_over and late.harbor_inspection.failed and not late.victory
        assert not battle.can_request_river_supplies()
        future = TDGame(51) if 51 in TD_LEVELS else TDGame(50)
        future.chapter = 51
        start = future.gold
        future.wave = 4
        assert not future.can_request_river_supplies()
        future.wave = 5
        assert future.can_request_river_supplies()
        future.request_river_supplies()
        future.request_river_supplies()
        assert future.gold == start + 75 and future.gold_earned == 0 and not future.can_request_river_supplies()

testcase td_outer_river_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (50525, ((0, "arrow"), (2, "arrow"), (4, "arrow"), (5, "arrow")),
                ((3, "magic"), (4, "upgrade"), (5, "upgrade"), (1, "magic"), (2, "upgrade"),
                 (5, "piercing"), (3, "upgrade"), (3, "chain"), (1, "upgrade"), (2, "triple"),
                 (4, "triple"), (1, "chain"), (0, "upgrade"), (0, "sniper")), (0, 1)),
            (50533, ((0, "arrow"), (2, "magic"), (5, "magic")),
                ((3, "arrow"), (4, "arrow"), (3, "upgrade"), (4, "upgrade"), (0, "upgrade"),
                 (5, "upgrade"), (3, "sniper"), (5, "arcane"), (1, "arrow"), (0, "piercing"),
                 (1, "upgrade"), (2, "upgrade"), (4, "triple"), (2, "arcane"), (1, "sniper")), (1, 0)),
        )
        results = []
        for seed, opening, orders, check_order in plans:
            renpy.random.seed(seed)
            battle = TDGame(50)
            info = battle.harbor_inspection
            assert len(battle.sites) == 6 and battle.gold == 365 < 450
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            for index, kind in opening:
                battle.selected_site = battle.sites[index].key
                battle.build_tower(kind)
                assert battle.sites[index].tower is not None
            orders, check_order = list(orders), list(check_order)
            check_waves, contested, fronts = [], 0, set()
            first_maxed, wave_stats = None, {}
            battle.start_wave()
            for tick in range(14000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if orders and tick % 6 == 0:
                    td_test_spend_next(battle, orders)
                if check_order and info.active is None and info.can_assign(battle, check_order[0]):
                    route = check_order.pop(0)
                    check_waves.append((battle.wave, route))
                    info.assign(battle, route)
                if info.active is not None and info.contested(battle, info.active):
                    contested += 1
                battle.update(0.1)
                if len({enemy.path_index for enemy in battle.enemies}) == 3:
                    fronts.add(battle.wave)
                maxed = sum(tower.level == 3 for tower in battle.built_towers())
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                wave_stats[battle.wave] = (battle.gold_earned, battle.gold, maxed, tuple(hp for hp, cap in battle.defense_states()))
            print("Stage 50 seed %d won %s wave %d checks %s interrupted %.1fs triple fronts %s carry %d first maxed %s wave stats %s" %
                (seed, battle.victory, battle.wave, check_waves, contested * 0.1, sorted(fronts), battle.carry_gold, first_maxed, sorted(wave_stats.items())))
            results.append(battle.victory and battle.wave == 10 and info.completed(0) and info.completed(1)
                and fronts.issuperset(range(3, 11)) and first_maxed is not None and first_maxed >= 6 and wave_stats[9][2] <= 3
                and battle.carry_gold == battle.gold_earned // 4)
        assert all(results), results

        ignored_beacon = TDGame(50)
        for index, kind in ((0, "arrow"), (2, "magic"), (3, "arrow")):
            ignored_beacon.selected_site = ignored_beacon.sites[index].key
            ignored_beacon.build_tower(kind)
        ignored_beacon.start_wave()
        for tick in range(2500):
            if ignored_beacon.game_over:
                break
            while ignored_beacon.guide_lines:
                ignored_beacon.advance_guide()
            ignored_beacon.update(0.1)
        assert ignored_beacon.game_over and ignored_beacon.breached_gate_route() == 2

testcase td_outer_river_campaign_entry:
    $ _test.timeout = 30.0
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 49
        td_chapter_stars.pop(49, None)
        td_chapter_stars.pop(50, None)
        assert not td_can_enter_chapter(50)
        td_chapter_stars[49] = 1
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(50)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    click pos (1476, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "我拿走半把尺" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 50
    $ renpy.change_language("english")
    pause 0.25
    assert eval "I took half the rod." in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (323, 314)
    click "弓箭塔 75 金錢"
    click pos (702, 382)
    click "魔法台 145 金錢"
    click pos (1563, 711)
    click "士兵營 90 金錢"
    assert eval td_game.gold == 55 and len(td_game.built_towers()) == 3
    $ td_game.game_speed = 0.0
    click "開始第一波"
    $ td_game.wave = 5
    pause 0.20
    click "查原簿・待命 0.0/8"
    python:
        for step in range(12):
            td_game.update(0.1)
        td_game.east_gate_hp = 2
        td_game.clear_selection()
        renpy.restart_interaction()
    pause 0.20
    screenshot "td_outer_river_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("4-4")
        click "設定"
        click "儲存"
        click "4"
        click "欄位 4"
        assert eval renpy.can_load("4-4")
        click "返回遊戲"
        $ td_game.harbor_inspection.seconds[0] = 0.0
        $ td_game.east_gate_hp = 1
        click "設定"
        click "讀取"
        click "4"
        click "欄位 4"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.harbor_inspection.active == 0 and abs(td_game.harbor_inspection.seconds[0] - 1.2) < 0.001
        assert eval td_game.east_gate_hp == 2 and td_game.wave == 5 and td_game.gold == 55
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    keysym "K_F7"
    screenshot "td_outer_river_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.enemies.clear()
        td_game.harbor_inspection.update(td_game, 8.0)
        renpy.restart_interaction()
    pause 0.20
    click "驗吃水・待命 0.0/8"
    python:
        td_game.wave = td_game.max_waves
        td_game.spawn_queue.clear()
        td_game.harbor_inspection.update(td_game, 8.0)
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_item_owned("outer_river_contract")
        renpy.restart_interaction()
    pause 0.25
    assert screen "td_item_acquired_popup"
    assert eval td_item_image("outer_river_contract") == "td_item_outer_river_contract" and renpy.has_image("td_item_outer_river_contract")
    screenshot "td_outer_river_contract" max_pixel_difference 0.001
    click "確認"
    click "回目錄"
    assert screen "td_story_scene"
    click pos (1280, 713) until screen "td_story_choice" timeout 12.0
    click "請量船人指水線"
    assert eval td_story_choice_value("outer_river") == "measure"
    assert eval "漲潮會抬兩艘" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_outer_river_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    assert eval td_item_owned("outer_river_contract") and td_unlocked_chapter == min(51, TD_LAST_CHAPTER)
    $ td_item_box_tab = "items"
    $ td_item_detail_key = "overlord_seal"
    click "道具箱"
    assert screen "td_item_box"
    click "外河補給合約"
    assert eval td_item_detail_key == "outer_river_contract"
    screenshot "td_outer_river_contract_inventory" max_pixel_difference 0.001
    click "返回主選單"
    run MainMenu(confirm=False)

testcase td_skiff_rescue_rules:
    python:
        renpy.store.td_selected_boss = None
        battle = TDGame(49)
        skiff = battle.rescue_skiff
        battle.selected_site = battle.sites[0].key
        battle.build_tower("arrow")
        battle.start_wave()
        assert battle.wave == 1 and battle.spawn_queue
        assert not skiff.can_launch(battle)
        battle.wave = 2
        assert skiff.can_launch(battle)
        skiff.launch(battle)
        assert skiff.sailing
        first_leg = skiff.stops[0]
        for step in range(100):
            skiff.update(battle, 0.1)
        assert skiff.arrivals == 1 and not skiff.sailing and skiff.distance == first_leg
        assert not skiff.can_launch(battle)

        battle.wave = 5
        road, lengths, total = battle.path_data[0]
        spot = skiff.shore[1]
        raiders = [TDEnemy(battle.next_id(), kind, 5, 49, 0, road, lengths, total, 0)
            for kind in ("steppe_archer", "sand_warlock", "ground", "flying")]
        for enemy in raiders:
            enemy.x, enemy.y = spot
        battle.enemies = raiders[:]
        raiders[1].blocker_uid = 101
        assert skiff.shore_archers(battle.enemies) == [raiders[0]]

        skiff.launch(battle)
        skiff.distance = sum(skiff.lengths[:7])
        skiff.x, skiff.y = skiff.path[7]
        assert td_point_in_radius(skiff.x, skiff.y, spot[0], spot[1], skiff.SHOT_RANGE * skiff.world_scale)
        skiff.update(battle, 0.1)
        assert skiff.under_fire and abs(skiff.hp - 98.3) < 0.001
        raiders[0].x = spot[0] - skiff.SHORE_RADIUS * skiff.world_scale - 1.0
        skiff.update(battle, 0.1)
        assert not skiff.under_fire and abs(skiff.hp - 98.3) < 0.001
        battle.spawn_queue.clear()
        battle.enemies.clear()
        battle.wave = battle.max_waves
        battle.finish_wave_if_clear()
        assert not battle.victory and not battle.game_over
        for step in range(70):
            skiff.update(battle, 0.1)
        battle.finish_wave_if_clear()
        assert skiff.arrived() and battle.victory

        unfinished = TDGame(49)
        unfinished.wave = unfinished.max_waves
        unfinished.finish_wave_if_clear()
        assert unfinished.game_over and not unfinished.victory and unfinished.rescue_skiff.failure == "unfinished"

        sink = TDGame(49)
        rescue = sink.rescue_skiff
        rescue.sailing = True
        rescue.arrivals = 1
        rescue.x, rescue.y = rescue.path[7]
        rescue.hp = 1.0
        raiders[0].x, raiders[0].y = spot
        sink.enemies = [raiders[0]]
        rescue.update(sink, 0.1)
        assert sink.game_over and not sink.victory and rescue.failure == "lost"

testcase td_skiff_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (49, ((0, "arrow"), (1, "arrow"), (4, "magic")),
                ((2, "arrow"), (1, "upgrade"), (2, "upgrade"), (4, "upgrade"), (1, "piercing"),
                 (4, "arcane"), (5, "arrow"), (2, "triple"), (0, "upgrade"), (5, "upgrade"),
                 (3, "arrow"), (5, "sniper"), (0, "triple")), (2, 5)),
            (749, ((0, "magic"), (1, "barracks"), (4, "arrow")),
                ((2, "arrow"), (4, "upgrade"), (0, "upgrade"), (4, "piercing"), (2, "upgrade"),
                 (3, "magic"), (2, "triple"), (0, "arcane"), (5, "arrow"),
                 (1, "upgrade"), (3, "upgrade"), (1, "upgrade"), (5, "upgrade"), (5, "triple")), (4, 7)),
        )
        outcomes = []
        for seed, opening, orders, sail_waves in plans:
            renpy.random.seed(seed)
            battle = TDGame(49)
            skiff = battle.rescue_skiff
            assert len(battle.sites) == 6 and battle.gold == 350 < 450
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            for index, kind in opening:
                battle.selected_site = battle.sites[index].key
                battle.build_tower(kind)
                assert battle.sites[index].tower is not None
            orders = list(orders)
            sails, waves = [], {}
            first_maxed = None
            battle.start_wave()
            for tick in range(13000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if orders and tick % 6 == 0:
                    td_test_spend_next(battle, orders)
                if skiff.can_launch(battle) and battle.wave >= sail_waves[skiff.arrivals]:
                    if not skiff.shore_archers(battle.enemies):
                        sails.append(battle.wave)
                        skiff.launch(battle)
                battle.update(0.1)
                maxed = sum(tower.level == 3 for tower in battle.built_towers())
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                waves[battle.wave] = (battle.gold_earned, battle.gold, maxed, battle.gate_hp)
            print("Stage 49 seed %d won %s wave %d gate %d launches %s hull %.1f gold %d kills %d carry %d first maxed %s wave stats %s" %
                (seed, battle.victory, battle.wave, battle.gate_hp, sails, skiff.hp, battle.gold,
                    battle.kills, battle.carry_gold, first_maxed, sorted(waves.items())))
            outcomes.append(battle.victory and battle.wave == 9 and skiff.arrived()
                and tuple(sails) == sail_waves and first_maxed >= 4 and waves[8][2] <= 4 and battle.carry_gold == battle.gold_earned // 4)
        assert all(outcomes), outcomes

testcase td_skiff_campaign_entry:
    $ _test.timeout = 30.0
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 48
        td_chapter_stars.pop(48, None)
        assert not td_can_enter_chapter(49)
        td_chapter_stars[48] = 1
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(49)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    click pos (1218, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "那根樁還亮著" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 49
    $ renpy.change_language("english")
    pause 0.25
    assert eval "There's still a light on that post." in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (645, 692)
    assert eval td_game.selected_site is None
    click pos (176, 336)
    click "弓箭塔 75 金錢"
    click pos (547, 545)
    click "士兵營 90 金錢"
    click pos (1375, 523)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 40 and len(td_game.built_towers()) == 3
    $ td_game.game_speed = 0.0
    click "開始第一波"
    $ td_game.wave = 2
    pause 0.20
    click "解繩去中央繫樁"
    python:
        for step in range(16):
            td_game.update(0.1)
        assert td_game.rescue_skiff.sailing and td_game.rescue_skiff.distance > 165.0
        td_game.rescue_skiff.hp = 83.0
        td_game.clear_selection()
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_rescue_skiff_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("4-3")
        click "設定"
        click "儲存"
        click "4"
        click "欄位 3"
        assert eval renpy.can_load("4-3")
        click "返回遊戲"
        $ td_game.rescue_skiff.hp = 1.0
        $ td_game.rescue_skiff.distance = 0.0
        click "設定"
        click "讀取"
        click "4"
        click "欄位 3"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.rescue_skiff.sailing and td_game.rescue_skiff.hp == 83.0
        assert eval abs(td_game.rescue_skiff.distance - 16 * 0.1 * 142 * 0.74) < 0.001
        assert eval td_game.wave == 2 and td_game.gold == 40
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    keysym "K_F7"
    screenshot "td_rescue_skiff_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        for step in range(90):
            td_game.rescue_skiff.update(td_game, 0.1)
        assert td_game.rescue_skiff.arrivals == 1 and not td_game.rescue_skiff.sailing
        td_game.wave = 5
        renpy.restart_interaction()
    pause 0.25
    click "解繩去避風屋"
    python:
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.wave = td_game.max_waves
        for step in range(110):
            td_game.update(0.1)
        assert td_game.victory and td_game.rescue_skiff.arrived() and td_chapter_stars[49] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "我爹記得我拿了燈嗎" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_rescue_skiff_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_upper_sluice_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            # Use the first release while the south rear is guarded by arcane fire.
            (4852, ((0, "arrow"), (1, "magic"), (2, "arrow"), (3, "arrow")),
                ((5, "magic"), (1, "upgrade"), (2, "upgrade"), (1, "chain"),
                 (5, "upgrade"), (5, "arcane"), (0, "upgrade"), (3, "upgrade"),
                 (4, "arrow"), (2, "triple"), (3, "triple"), (4, "upgrade"),
                 (0, "piercing"), (4, "triple")), (6, 9)),
            # Four arrows leave room to buy magic after the first two waves.
            (4898, ((0, "arrow"), (1, "arrow"), (2, "arrow"), (4, "arrow")),
                ((5, "magic"), (2, "upgrade"), (0, "upgrade"), (0, "sniper"),
                 (2, "piercing"), (5, "upgrade"), (5, "arcane"), (4, "upgrade"),
                 (3, "arrow"), (4, "sniper"), (1, "upgrade"), (1, "triple"),
                 (3, "upgrade"), (3, "piercing")), ()),
        )
        for seed, opening, orders, pulse_waves in plans:
            renpy.random.seed(seed)
            battle = TDGame(48)
            assert len(battle.sites) == 6 and battle.gold == 370 < 450
            assert battle.path_data[1][2] > 2.3 * battle.path_data[0][2]
            assert renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            for index, kind in opening:
                battle.selected_site = battle.sites[index].key
                battle.build_tower(kind)
                assert battle.sites[index].tower is not None
            orders = list(orders)
            pulses, wetted = set(), set()
            first_maxed = None
            wave_stats = {}
            battle.start_wave()
            for tick in range(13000):
                if battle.victory or battle.game_over:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if orders and tick % 6 == 0:
                    td_test_spend_next(battle, orders)
                if battle.wave in pulse_waves and battle.wave not in pulses and battle.can_release_sluice():
                    for enemy in battle.enemies:
                        if enemy.path_index == 0 and not enemy.is_flying and 830 <= enemy.x <= 1040:
                            battle.release_sluice()
                            pulses.add(battle.wave)
                            break
                battle.update(0.1)
                for enemy in battle.enemies:
                    if battle.enemy_speed_multiplier(enemy) == 0.48:
                        wetted.add(enemy.uid)
                maxed = sum(tower.level == 3 for tower in battle.built_towers())
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                wave_stats[battle.wave] = (battle.gold_earned, battle.gold, maxed, battle.gate_hp, battle.south_gate_hp)
            print("Stage 48 seed %d won %s wave %d gate %d south %d gold %d kills %d carry %d first maxed %s releases %s targets %d wave stats %s" %
                (seed, battle.victory, battle.wave, battle.gate_hp, battle.south_gate_hp, battle.gold, battle.kills, battle.carry_gold,
                    first_maxed, sorted(pulses), len(wetted), sorted(wave_stats.items())))
            assert battle.victory and battle.wave == 9 and first_maxed >= 5
            assert wave_stats[8][2] <= 3 and battle.carry_gold == battle.gold_earned // 4
            assert pulses == set(pulse_waves)
            assert len(wetted) >= 2 if pulse_waves else not wetted
        for route in (0, 1):
            battle = TDGame(48)
            battle.start_wave()
            if route == 0:
                battle.gate_hp = 1
            else:
                battle.south_gate_hp = 1
            road, lengths, total = battle.path_data[route]
            raider = TDEnemy(battle.next_id(), "ground", 1, 48, route, road, lengths, total, 0)
            raider.distance = total - 1.0
            battle.enemies.append(raider)
            battle.update(0.1)
            assert battle.game_over and not battle.victory and battle.carry_gold == 0
            assert (battle.gate_hp, battle.south_gate_hp) == ((0, 4) if route == 0 else (4, 0))

testcase td_upper_sluice_campaign_entry:
    $ _test.timeout = 30.0
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 47
        td_chapter_stars.pop(47, None)
        assert not td_can_enter_chapter(48)
        td_chapter_stars[47] = 1
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(48)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (962, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "藍繩我昨晚才綁上" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 48 and td_game.gate_hp == 4 and td_game.south_gate_hp == 4
    $ renpy.change_language("english")
    pause 0.25
    assert eval "tied that blue rope" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    assert eval td_game.sluice_charges == 2 and not td_game.can_release_sluice()
    click pos (945, 287)
    assert eval td_game.selected_site is None
    click pos (310, 317)
    click "弓箭塔 75 金錢"
    click pos (1242, 170)
    click "魔法台 145 金錢"
    click pos (658, 829)
    click "士兵營 90 金錢"
    $ td_game.game_speed = 0.0
    click "開始第一波"
    pause 0.20
    click "北堤放水　剩 2 次"
    assert eval td_game.sluice_remaining == 10.0 and td_game.sluice_charges == 1 and not td_game.can_release_sluice()
    python:
        for step in range(14):
            td_game.update(0.1)
        for route, kind in ((0, "ground"), (0, "flying"), (1, "ground")):
            road, lengths, total = td_game.path_data[route]
            unit = TDEnemy(td_game.next_id(), kind, 1, 48, route, road, lengths, total, 0)
            for x in (829, 830, 1090, 1091):
                unit.x = float(x)
                expected = 0.48 if route == 0 and kind == "ground" and 830 <= x <= 1090 else 1.0
                assert td_game.enemy_speed_multiplier(unit) == expected
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_upper_sluice_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("4-2")
        click "設定"
        click "儲存"
        click "4"
        click "欄位 2"
        assert eval renpy.can_load("4-2")
        click "返回遊戲"
        $ td_game.south_gate_hp = 1
        $ td_game.sluice_charges = 0
        $ td_game.sluice_remaining = 0.0
        click "設定"
        click "讀取"
        click "4"
        click "欄位 2"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.sluice_charges == 1 and abs(td_game.sluice_remaining - 8.6) < 0.001
        assert eval td_game.wave == 1 and td_game.spawn_queue and td_game.gold == 60 and td_game.south_gate_hp == 4
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    $ td_game.clear_selection()
    keysym "K_F7"
    screenshot "td_upper_sluice_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.release_sluice()
        assert td_game.sluice_charges == 1
        for step in range(87):
            td_game.update(0.1)
        assert td_game.sluice_remaining == 0.0 and td_game.can_release_sluice()
        renpy.restart_interaction()
    pause 0.20
    click "北堤放水　剩 1 次"
    assert eval td_game.sluice_charges == 0 and td_game.sluice_remaining == 10.0
    python:
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.wave = td_game.max_waves
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[48] > 0
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "蓋章的是我" in renpy.get_screen("td_story_scene").scope["dialogue"]
    screenshot "td_upper_sluice_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_lower_shoal_campaign_entry:
    $ _test.timeout = 30.0
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 46
        td_chapter_stars.pop(46, None)
        assert not td_can_enter_chapter(47)
        td_chapter_stars[46] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(47)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (704, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "四號船三更到" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 47
    $ renpy.change_language("english")
    pause 0.25
    assert eval "Boat Four arrived at midnight" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.3
    click pos (945, 403)
    assert eval td_game.selected_site is None
    click pos (340, 396)
    click "弓箭塔 75 金錢"
    click pos (637, 615)
    click "士兵營 90 金錢"
    click pos (850, 540)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 80 and len(td_game.built_towers()) == 3
    assert eval renpy.get_physical_size() == (1100, 660)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for step in range(20):
            td_game.update(0.1)
        assert td_game.wave == 1 and 3.0 - 0.001 <= td_game.route_arrival_remaining(1) <= 3.0 + 0.001
        assert {enemy.path_index for enemy in td_game.enemies} == {0}
        road, lengths, total = td_game.path_data[1]
        late_raider = TDEnemy(td_game.next_id(), "ground", 1, 47, 1, road, lengths, total, 0)
        late_raider.distance = total - 1
        td_game.enemies.append(late_raider)
        td_game.update(0.1)
        assert (td_game.gate_hp, td_game.south_gate_hp) == (4, 3)
        td_game.clear_selection()
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_lower_shoal_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("3-5")
        click "設定"
        click "儲存"
        click "3"
        click "欄位 5"
        assert eval renpy.can_load("3-5")
        click "返回遊戲"
        $ td_game.south_gate_hp = 1
        $ td_game.spawn_queue.clear()
        click "設定"
        click "讀取"
        click "3"
        click "欄位 5"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval (td_game.gate_hp, td_game.south_gate_hp) == (4, 3) and td_game.gold == 80
        assert eval td_game.wave == 1 and td_game.spawn_queue and abs(td_game.route_arrival_remaining(1) - 2.9) < 0.001
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    python:
        forks_seen = set()
        fork_distance = sum(td_game.path_data[0][1][:len(TD_LOWER_SHOAL_APPROACH) - 1])
        td_game.enemies.clear()
        td_game.spawn_queue.clear()
        td_game.wave_active = False
        td_game.wave = 4
        td_game.wave_countdown = None
        td_game.start_wave(automatic=True)
        for step in range(360):
            if td_game.wave != 5 or td_game.game_over:
                break
            td_game.update(0.1)
            forks_seen.clear()
            for enemy in td_game.enemies:
                if enemy.distance > fork_distance:
                    forks_seen.add(enemy.path_index)
            if len(forks_seen) == 2:
                break
        assert forks_seen == {0, 1}
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_lower_shoal_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.spawn_queue.clear()
        td_game.enemies.clear()
        td_game.wave = td_game.max_waves
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[47] > 0
        for route in (0, 1):
            defunct = TDGame(47)
            if route:
                defunct.south_gate_hp = 1
            else:
                defunct.gate_hp = 1
            road, lengths, total = defunct.path_data[route]
            attacker = TDEnemy(defunct.next_id(), "ground", 1, 47, route, road, lengths, total, 0)
            attacker.distance = total - 1
            defunct.enemies.append(attacker)
            defunct.update(0.1)
            assert defunct.game_over and not defunct.victory
            assert (defunct.gate_hp, defunct.south_gate_hp) == ((4, 0) if route else (0, 4))
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "第二張在這" in renpy.get_screen("td_story_scene").scope["dialogue"]
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_lower_shoal_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (47, ((0, "arrow"), (1, "barracks"), (2, "magic")),
                ((0, "upgrade"), (4, "arrow"), (0, "triple"), (2, "upgrade"),
                 (3, "arrow"), (2, "chain"), (5, "arrow"), (3, "upgrade"),
                 (3, "sniper"), (1, "upgrade"), (4, "upgrade"), (4, "piercing"), (1, "upgrade"))),
            (747, ((0, "magic"), (1, "arrow"), (2, "barracks")),
                ((1, "upgrade"), (3, "arrow"), (4, "arrow"), (0, "upgrade"),
                 (1, "piercing"), (0, "chain"), (5, "arrow"), (5, "upgrade"),
                 (5, "sniper"), (2, "upgrade"), (4, "upgrade"), (4, "triple"), (2, "upgrade"))),
        )
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(47)
            assert battle.gold == 390 and len(battle.sites) == 6
            assert battle.gold < len(battle.sites) * battle.build_cost("arrow")
            assert battle.paths[0][:len(TD_LOWER_SHOAL_APPROACH)] == battle.paths[1][:len(TD_LOWER_SHOAL_APPROACH)]
            assert td_distance(battle.paths[0][-1], battle.paths[1][-1]) > 400
            assert battle.level["battle_music"] in TD_MUSIC and renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            for index, kind in opening:
                battle.selected_site = battle.sites[index].key
                battle.build_tower(kind)
                assert battle.sites[index].tower is not None
            battle.start_wave()
            orders = list(orders)
            fork_distance = sum(battle.path_data[0][1][:len(TD_LOWER_SHOAL_APPROACH) - 1])
            concurrent_fronts = set()
            first_maxed = None
            wave_stats = {}
            for tick in range(13000):
                if battle.victory or battle.game_over:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if orders and tick % 6 == 0:
                    td_test_spend_next(battle, orders)
                battle.update(0.10)
                maxed = 0
                for tower in battle.built_towers():
                    maxed += tower.level >= battle.tower_level_cap(tower.kind)
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                wave_stats[battle.wave] = (battle.gold_earned, battle.gold, maxed, battle.gate_hp, battle.south_gate_hp)
                fronts = set()
                for enemy in battle.enemies:
                    if enemy.distance > fork_distance:
                        fronts.add(enemy.path_index)
                if len(fronts) == 2:
                    concurrent_fronts.add(battle.wave)
            print("Stage 47 seed %d won %s wave %d gates %d %d gold %d kills %d carry %d first maxed %s concurrent %s wave stats %s towers %s" %
                (seed, battle.victory, battle.wave, battle.gate_hp, battle.south_gate_hp, battle.gold, battle.kills,
                    battle.carry_gold, first_maxed, sorted(concurrent_fronts), sorted(wave_stats.items()),
                    [(tower.kind, tower.level) for tower in battle.built_towers()]))
            assert battle.victory and battle.wave == 9 and len(concurrent_fronts) >= 2
            assert first_maxed >= 3 and wave_stats[8][2] <= 4
            assert battle.carry_gold == battle.gold_earned // 4

testcase td_tide_gauge_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (46, ((0, "arrow"), (2, "barracks"), (1, "arrow")), ((3, "magic"), (4, "arrow")),
                ((0, None), (3, None), (0, "triple"), (2, None), (3, "chain"), (2, None),
                 (4, None), (1, None), (1, "piercing"), (4, "sniper"))),
            (746, ((0, "arrow"), (2, "barracks"), (1, "magic")), ((3, "arrow"), (4, "arrow")),
                ((0, None), (3, None), (0, "piercing"), (1, None), (1, "chain"), (2, None),
                 (3, "sniper"), (2, None), (4, None), (4, "triple"))),
        )
        for seed, opening, followup, priorities in plans:
            renpy.random.seed(seed)
            battle = TDGame(46)
            assert battle.gold == 370 and len(battle.sites) == 5
            assert battle.gold < len(battle.sites) * battle.build_cost("arrow")
            assert battle.path_data[1][2] > battle.path_data[0][2]
            assert battle.level["battle_music"] in TD_MUSIC and renpy.loadable(TD_MUSIC[battle.level["battle_music"]])
            assert battle.paths[0][-11:] == battle.paths[1][-11:]
            for site_number, kind in opening:
                battle.selected_site = battle.sites[site_number].key
                battle.build_tower(kind)
                assert battle.sites[site_number].tower is not None
            remaining_sites = list(followup)
            upgrades = list(priorities)
            battle.start_wave()
            wave_stats = {}
            simultaneous = set()
            first_maxed = None
            for tick in range(13000):
                if battle.victory or battle.game_over:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if tick % 6 == 0:
                    if len(remaining_sites) == 2 or (remaining_sites and battle.wave >= 4):
                        index, kind = remaining_sites[0]
                        if battle.gold >= battle.build_cost(kind):
                            battle.selected_site = battle.sites[index].key
                            battle.build_tower(kind)
                            remaining_sites.pop(0)
                    elif upgrades:
                        index, branch = upgrades[0]
                        site = battle.sites[index]
                        if site.tower is not None and battle.gold >= site.tower.upgrade_cost():
                            battle.selected_site = site.key
                            if branch is None:
                                battle.upgrade_selected()
                            else:
                                battle.choose_specialization(branch)
                            upgrades.pop(0)
                battle.update(0.10)
                maxed = 0
                for tower in battle.built_towers():
                    maxed += tower.level >= battle.tower_level_cap(tower.kind)
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                wave_stats[battle.wave] = (battle.gold_earned, battle.gold, maxed)
                if {enemy.path_index for enemy in battle.enemies} == {0, 1}:
                    simultaneous.add(battle.wave)
            print("Stage 46 seed %d won %s wave %d gate %d gold %d kills %d carry %d first maxed %s simultaneous %s wave stats %s towers %s" %
                (seed, battle.victory, battle.wave, battle.gate_hp, battle.gold, battle.kills, battle.carry_gold,
                    first_maxed, sorted(simultaneous), sorted(wave_stats.items()),
                    [(tower.kind, tower.level) for tower in battle.built_towers()]))
            assert battle.victory and battle.wave == 9 and len(simultaneous) >= 7
            assert first_maxed >= 3 and wave_stats[8][2] <= 3
            assert battle.carry_gold == battle.gold_earned // 4

testcase td_tide_gauge_campaign_entry:
    $ _test.timeout = 30.0
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 45
        td_chapter_stars.pop(45, None)
        assert not td_can_enter_chapter(46)
        td_chapter_stars[45] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(46)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (444, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "昨晚在外樁" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 46
    $ renpy.change_language("english")
    pause 0.25
    assert eval "outer post last night" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (751, 756)
    assert eval td_game.selected_site is None
    click pos (575, 145)
    click "弓箭塔 75 金錢"
    click pos (379, 473)
    click "魔法台 145 金錢"
    click pos (337, 871)
    click "士兵營 90 金錢"
    assert eval [tower.kind for tower in td_game.built_towers()] == ["arrow", "magic", "barracks"]
    assert eval td_game.gold == 60 and renpy.get_physical_size() == (1100, 660)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        td_game.spawn_queue.clear()
        td_game.wave_active = False
        td_game.wave = 1
        td_game.start_wave()
        for step in range(34):
            td_game.update(0.05)
        assert td_game.wave == 2 and {enemy.path_index for enemy in td_game.enemies} == {0}
        assert 3.2 < td_game.route_arrival_remaining(1) < 3.4
        road, lengths, total = td_game.path_data[1]
        boardwalker = TDEnemy(td_game.next_id(), "ground", 2, 46, 1, road, lengths, total, 0)
        for x, expected in ((589, 1.0), (590, 0.78), (963, 0.78), (964, 1.0)):
            boardwalker.x = x
            assert td_game.enemy_speed_multiplier(boardwalker) == expected
        flier = TDEnemy(td_game.next_id(), "flying", 2, 46, 1, road, lengths, total, 0)
        flier.x = 750
        assert td_game.enemy_speed_multiplier(flier) == 1.0
        td_game.clear_selection()
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_tide_gauge_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("3-4")
        click "設定"
        click "儲存"
        click "3"
        click "欄位 4"
        assert eval renpy.can_load("3-4")
        click "返回遊戲"
        $ td_game.enemies.clear()
        click "設定"
        click "讀取"
        click "3"
        click "欄位 4"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        python:
            assert td_game.wave == 2 and td_game.enemies and td_game.gold == 60
            assert 3.2 < td_game.route_arrival_remaining(1) < 3.4
            assert all(tower.world_scale == 0.82 for tower in td_game.built_towers())
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    python:
        for step in range(410):
            td_game.update(0.05)
            if any(enemy.path_index == 1 and 590 <= enemy.x <= 963 for enemy in td_game.enemies):
                break
        assert {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        assert any(enemy.path_index == 1 and 590 <= enemy.x <= 963 for enemy in td_game.enemies)
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_tide_gauge_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.enemies.clear()
        td_game.spawn_queue.clear()
        td_game.wave = td_game.max_waves
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[46] == td_game.earned_stars
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "外樁找到" in renpy.get_screen("td_story_scene").scope["dialogue"]
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_boatyard_interception_rules:
    python:
        battle = TDGame(45)
        assert [(index, route) for index, columns in enumerate(battle.level["route_waves"], 1)
            for route, column in enumerate(columns) if "boat_plate_runner" in column] == [(4, 0), (6, 1), (9, 0)]
        road, lengths, total = battle.path_data[1]
        runner = TDEnemy(battle.next_id(), "boat_plate_runner", 6, 45, 1, road, lengths, total, -1)
        assert runner.sprite_xzoom == -1.0 and runner.lane_offset == -18
        joined_length = td_path_lengths(TD_BOATYARD_JOINED_PATH)[1]
        runner.distance = total - joined_length + 15
        runner.set_path_position()
        assert runner.sprite_xzoom == 1.0
        scout = TDEnemy(battle.next_id(), "masked_scout", 6, 45, 1, road, lengths, total, 0)
        assert scout.sprite_xzoom == -1.0
        foot = TDEnemy.GROUND_FOOT_X_OFFSETS[scout.render_image] * scout.zoom
        assert abs(scout.render_x - foot - scout.x) < 0.001
        scout.distance = runner.distance
        scout.set_path_position()
        assert scout.sprite_xzoom == 1.0 and abs(scout.render_x + foot - scout.x) < 0.001
        battle.enemies.append(runner)
        runner.hp = 0
        battle.update(0.05)
        assert battle.boat_plates_recovered == 1 and battle.kills == 1
        battle.wave = battle.max_waves
        battle.finish_wave_if_clear()
        assert battle.victory and not battle.boat_plate_objective_failed

        missed = TDGame(45)
        road, lengths, total = missed.path_data[0]
        escaped = TDEnemy(missed.next_id(), "boat_plate_runner", 9, 45, 0, road, lengths, total, 1)
        escaped.distance = total - 0.1
        escaped.set_path_position()
        missed.enemies.append(escaped)
        missed.wave = missed.max_waves
        missed.update(0.05)
        assert missed.gate_hp == missed.max_gate_hp - 1 and missed.boat_plates_recovered == 0
        assert missed.game_over and missed.boat_plate_objective_failed and not missed.victory

        # A battle saved before the budget patch retains its earned money,
        # queued waves, payout divisor, and the bounties of future spawns.
        existing = TDGame(45)
        existing.level = dict(existing.level, start_gold=1090)
        for key in ("bounty_factor", "early_bonus_factor", "carry_divisor", "opening_health_scale", "enemy_health_scale"):
            existing.level.pop(key)
        existing.gold, existing.gold_earned, existing.carry_divisor = 713, 214, 5
        existing.sites[0].tower = TDTower("arrow", existing.sites[0])
        existing.start_wave()
        existing.update(0.2)
        assert existing.gold == 713 and existing.gold_earned == 214
        assert existing.enemies[0].reward == TDEnemy.DATA["ground"]["reward"] + 1
        existing.enemies.clear()
        existing.spawn_queue.clear()
        existing.boat_plates_recovered = 1
        existing.wave = existing.max_waves
        existing.finish_wave_if_clear()
        assert existing.victory and existing.carry_gold == 214 // 5

testcase td_boatyard_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (5, 5, 4, 4)
        plans = (
            (645, ((0, "arrow"), (2, "arrow")),
                ((3, "magic"), (0, "upgrade"), (1, "arrow"), (0, "piercing"),
                 (3, "upgrade"), (2, "upgrade"), (2, "triple"), (3, "chain"),
                 (1, "upgrade"), (1, "triple")), True),
            (645, ((0, "arrow"), (2, "magic")),
                ((3, "arrow"), (0, "upgrade"), (1, "barracks"), (0, "triple"),
                 (2, "upgrade"), (3, "upgrade"), (2, "chain"), (3, "piercing"),
                 (1, "upgrade"), (1, "upgrade")), True),
            (945, ((0, "arrow"), (1, "magic")),
                ((0, "upgrade"), (0, "triple"), (1, "upgrade"), (1, "chain")), False),
        )
        for seed, opening, orders, expected_victory in plans:
            renpy.random.seed(seed)
            battle = TDGame(45)
            assert battle.gold == 285 and len(battle.sites) == 4
            assert battle.gold < len(battle.sites) * battle.build_cost("arrow")
            for index, kind in opening:
                site = battle.sites[index]
                battle.selected_site = site.key
                battle.build_tower(kind)
                assert site.tower is not None, (seed, site.key, battle.gold)
            orders = list(orders)
            battle.start_wave()
            simultaneous = set()
            timings = []
            first_maxed = None
            wave_stats = {}
            for tick in range(12000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if orders and tick % 6 == 0:
                    td_test_spend_next(battle, orders)
                started = time.perf_counter()
                battle.update(0.1)
                timings.append(time.perf_counter() - started)
                maxed = sum(tower.level == 3 for tower in battle.built_towers())
                if maxed and first_maxed is None:
                    first_maxed = battle.wave
                wave_stats[battle.wave] = (battle.gold_earned, battle.gold, maxed)
                if {enemy.path_index for enemy in battle.enemies} == {0, 1}:
                    simultaneous.add(battle.wave)
            p95_ms = sorted(timings)[int(len(timings) * 0.95)] * 1000.0
            print("Stage 45 seed %d opening %s wave %d gate %d gold %d kills %d plates %d carry %d first maxed %s simultaneous %s wave stats %s p95 %.3f ms" %
                (seed, opening, battle.wave, battle.gate_hp, battle.gold, battle.kills, battle.boat_plates_recovered,
                    battle.carry_gold, first_maxed, sorted(simultaneous), sorted(wave_stats.items()), p95_ms))
            if expected_victory:
                assert battle.victory and not battle.game_over and battle.wave == 9, seed
                assert battle.gate_hp > 0 and battle.boat_plates_recovered >= 1 and len(simultaneous) >= 7
                assert first_maxed >= 4 and wave_stats[8][2] < len(battle.sites)
                assert battle.carry_gold == battle.gold_earned // 3
            else:
                assert battle.game_over and not battle.victory and battle.gate_hp == 0, seed

testcase td_boatyard_campaign_entry:
    pause 0.8
    python:
        renpy.store.td_unlocked_chapter = 44
        assert not td_can_enter_chapter(45)
        td_chapter_stars[44] = 2
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        td_seen_guides.update({"magic_intro": True, "cannon_intro": True, "flying_warning": True})
        td_migrate_save()
        assert td_can_enter_chapter(45)
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.3
    click "繼續主線戰役"
    assert screen "td_chapter_menu"
    click pos (1476, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "車夫把牌丟進桶裡" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 12.0
    assert eval td_game.chapter == 45
    $ renpy.change_language("english")
    pause 0.25
    assert eval "dropped his plate into a bucket" in td_l10n(renpy.get_screen("td_story_scene").scope["dialogue"])
    $ renpy.change_language(None)
    pause 0.25
    click pos (1280, 713) until screen "tower_defence_game" timeout 24.0
    assert eval len(td_game.sites) == 4 and td_game.boat_plates_recovered == 0
    $ renpy.set_physical_size((1100, 660))
    pause 0.25
    click pos (1011, 671)
    assert eval td_game.selected_site is None and not td_game.built_towers()
    click pos (320, 479)
    click "弓箭塔 75 金錢"
    click pos (811, 444)
    assert eval td_game.selected_site == td_game.sites[1].key
    click pos (1516, 419)
    click "弓箭塔 75 金錢"
    click pos (1435, 626)
    assert eval td_game.selected_site == td_game.sites[3].key
    screenshot "td_boatyard_build_menu" max_pixel_difference 0.001
    click "士兵營 90 金錢"
    click pos (1516, 393)
    assert eval td_game.selected_site == td_game.sites[2].key
    assert eval renpy.get_physical_size() == (1100, 660)
    assert eval td_game.gold == 45 and td_game.sites[1].tower is None
    assert eval all((site.x, site.y, site.key) == (site.tower.x, site.tower.y, site.tower.site_key) for site in td_game.sites if site.tower)
    $ td_game.game_speed = 0.0
    click "開始第一波"
    assert eval td_game.wave == 1
    python:
        td_game.clear_selection()
        td_game.spawn_queue.clear()
        td_game.wave_active = False
        td_game.wave = 3
        td_game.start_wave()
        for step in range(91):
            td_game.update(0.05)
        assert td_game.wave == 4 and {enemy.path_index for enemy in td_game.enemies} == {0, 1}
        assert any(enemy.kind == "boat_plate_runner" for enemy in td_game.enemies)
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_boatyard_flagged_courier" max_pixel_difference 0.001
    python:
        for target in td_game.enemies:
            if target.kind == "boat_plate_runner":
                target.hp = 0
                break
        td_game.update(0.05)
        assert td_game.boat_plates_recovered == 1 and not td_game.victory
        renpy.restart_interaction()
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("3-3")
        click "設定"
        click "儲存"
        click "3"
        click "欄位 3"
        assert eval renpy.can_load("3-3")
        click "返回遊戲"
        python:
            td_game.boat_plates_recovered = 0
            td_game.enemies.clear()
            td_game.spawn_queue.clear()
        click "設定"
        click "讀取"
        click "3"
        click "欄位 3"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        python:
            boatyard_disk = renpy.loadsave.get_save_data("3-3")["td_game"]
            assert td_game.wave == 4 and td_game.boat_plates_recovered == 1
            assert [site.tower.kind if site.tower is not None else None for site in td_game.sites] == ["arrow", None, "arrow", "barracks"]
            assert td_game.spawn_queue == boatyard_disk.spawn_queue
            assert [(unit.uid, unit.distance, unit.sprite_xzoom) for unit in td_game.enemies] == [
                (unit.uid, unit.distance, unit.sprite_xzoom) for unit in boatyard_disk.enemies]
        run FilePage("1")
    pause 0.25
    screenshot "td_boatyard_small_window" max_pixel_difference 0.001
    $ renpy.set_physical_size((1600, 900))
    pause 0.25
    keysym "K_F7"
    screenshot "td_boatyard_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    python:
        td_game.enemies.clear()
        td_game.spawn_queue.clear()
        td_game.wave = td_game.max_waves
        td_game.finish_wave_if_clear()
        assert td_game.victory and td_chapter_stars[45] == td_game.earned_stars
        renpy.restart_interaction()
    pause 0.25
    click "回目錄"
    assert screen "td_story_scene"
    assert eval "正面刻著個四" in renpy.get_screen("td_story_scene").scope["dialogue"]
    pause 1.4
    screenshot "td_boatyard_aftermath" max_pixel_difference 0.001
    click pos (1280, 713) until screen "td_title_menu" timeout 16.0
    run MainMenu(confirm=False)

testcase td_battle_loadout_and_healing_feedback:
    python:
        renpy.store.td_elite_guard_unlocked = True
        renpy.store.td_inferno_unlocked = True
        renpy.store.td_elf_princess_recruited = True
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        assert td_battle_equipped_item_keys() == []
        assert TDGame(26).support is None
        td_equipped_rewards.update({"elite_guard": True, "inferno": True, "yanwang_pen": True})
        assert td_battle_equipped_item_keys() == ["elite_guard", "inferno", "yanwang_pen"]
        recovery = TDGame(26)
        recovery.sites[0].tower = TDTower("barracks", recovery.sites[0], level=3)
        recovery.sync_soldiers()
        recovery.hero = TDHero(recovery.next_id(), "warlord", 960, 500)
        for guard in recovery.soldiers:
            guard.hp = guard.max_hp * 0.5
            guard.attack_anim = 0.0
            guard.target_uid = None
        recovering_guard = recovery.soldiers[0]
        busy_guard = recovery.soldiers[1]
        busy_guard.target_uid = 99999
        dead_guard = recovery.soldiers[2]
        dead_guard.hp = 0.0
        nearby_guard = recovery.soldiers[3]
        recovering_guard.x, recovering_guard.y = 1050, 565
        nearby_guard.x, nearby_guard.y = 1080, 570
        recovery.hero.hp = recovery.hero.max_hp * 0.5
        before_guard = recovering_guard.hp
        before_busy = busy_guard.hp
        before_hero = recovery.hero.hp
        recovery.effects = []
        # Simulate loading a support controller saved before numeric feedback.
        del recovery.support.heal_feedback
        recovery.support.update(recovery, 1.0)
        assert abs(recovering_guard.hp - before_guard - recovering_guard.max_hp * 0.035) < 0.0001
        assert abs(recovery.hero.hp - before_hero - recovery.hero.max_hp * 0.025) < 0.0001
        assert busy_guard.hp == before_busy and dead_guard.hp == 0.0
        assert recovery.support.healing
        assert len(recovery.effects) == 2
        assert len([effect for effect in recovery.effects if effect.x in (1050, 1080)]) == 1
        first_marker_x = next(effect.x for effect in recovery.effects if effect.x in (1050, 1080))
        assert recovery.support.heal_feedback[nearby_guard.uid if first_marker_x == 1050 else recovering_guard.uid] >= 1.0
        targets_by_x = {unit.x: unit for unit in (recovering_guard, nearby_guard, recovery.hero)}
        for heal_effect in recovery.effects:
            assert heal_effect.image is None
            assert heal_effect.glyph.startswith("+") and heal_effect.glyph[1:].isdigit()
            assert int(heal_effect.glyph[1:]) > 0
            assert heal_effect.glyph.isascii()
            target = targets_by_x[heal_effect.x]
            assert heal_effect.y == target.bar_y - 28
            assert heal_effect.render_zoom == 1.0 and heal_effect.size == 36
        feedback_count = len(recovery.effects)
        recovery.support.update(recovery, 0.1)
        assert len(recovery.effects) == feedback_count
        recovery.support.update(recovery, 0.91)
        new_number_positions = [effect.x for effect in recovery.effects[feedback_count:]]
        assert (1080 if first_marker_x == 1050 else 1050) in new_number_positions
        feedback_count = len(recovery.effects)
        for guard in recovery.soldiers:
            guard.hp = guard.max_hp
        recovery.hero.hp = recovery.hero.max_hp
        recovery.support.update(recovery, 5.0)
        assert not recovery.support.healing and not recovery.support.heal_feedback
        assert len(recovery.effects) == feedback_count
        recovery.inferno_cooldown = 12.5
        assert "12.5" in td_battle_item_status(recovery, "inferno")
        recovery.inferno_cooldown = 0.0
        recovery.inferno_targeting = True
        assert td_battle_item_status(recovery, "inferno") == "選擇落點中・再點取消"

testcase td_battle_equipment_panel_visual:
    pause 0.8
    python:
        renpy.store.td_elite_guard_unlocked = True
        renpy.store.td_inferno_unlocked = True
        renpy.store.td_elf_princess_recruited = True
        renpy.store.td_selected_boss = None
        td_equipped_rewards.update({"elite_guard": True, "inferno": True, "yanwang_pen": True})
        loadout_view = TDGame(26)
        loadout_view.sites[4].tower = TDTower("barracks", loadout_view.sites[4], level=3)
        loadout_view.sites[0].tower = TDTower("magic", loadout_view.sites[0], level=2)
        loadout_view.sites[2].tower = TDTower("arrow", loadout_view.sites[2], level=2)
        loadout_view.sync_soldiers()
        for guard_index, guard in enumerate(loadout_view.soldiers):
            guard.x, guard.y = 1005 + guard_index * 48, 565 + guard_index * 15
            guard.hp = guard.max_hp * 0.6
        loadout_view.effects = []
        loadout_view.support.update(loadout_view, 1.0)
        loadout_view.wave = 2
        loadout_view.clear_selection()
        loadout_view.game_speed = 0.0
        renpy.store.td_game = loadout_view
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    assert eval renpy.get_widget("tower_defence_game", "td_battle_equipped_items") is not None
    screenshot "td_battle_equipment_and_numeric_healing" max_pixel_difference 0.001
    click pos (1766, 338)
    assert eval td_game.inferno_targeting
    click pos (1766, 410)
    assert eval (td_game.inferno_targeting and not td_game.meteors)
    click pos (1766, 338)
    assert eval not td_game.inferno_targeting
    python:
        renpy.change_language("english")
        renpy.restart_interaction()
        equipment_window_size = renpy.get_physical_size()
        renpy.set_physical_size((1100, 660))
    pause 0.35
    assert eval renpy.get_physical_size() == (1100, 660)
    click pos (1766, 338)
    assert eval td_game.inferno_targeting
    screenshot "td_battle_equipment_aiming_english" max_pixel_difference 0.001
    click pos (850, 490)
    assert eval (not td_game.inferno_targeting and len(td_game.meteors) == 1)
    assert eval (abs(td_game.meteors[0].target_x - 850) < 2 and abs(td_game.meteors[0].target_y - 490) < 2)
    click pos (1766, 338)
    assert eval (not td_game.inferno_targeting and td_game.inferno_cooldown > 0.0)
    $ renpy.set_physical_size(equipment_window_size)
    pause 0.3
    screenshot "td_battle_equipment_cooldown_english" max_pixel_difference 0.001
    python:
        td_equipped_rewards["elite_guard"] = False
        td_equipped_rewards["inferno"] = False
        renpy.restart_interaction()
    pause 0.2
    assert eval renpy.get_widget("tower_defence_game", "td_battle_equipped_elite_guard") is None
    assert eval renpy.get_widget("tower_defence_game", "td_battle_equipped_inferno") is None
    assert eval renpy.get_widget("tower_defence_game", "td_battle_equipped_yanwang_pen") is not None
    python:
        td_equipped_rewards["yanwang_pen"] = False
        renpy.restart_interaction()
    pause 0.2
    assert eval renpy.get_widget("tower_defence_game", "td_battle_equipped_items") is None
    run MainMenu(confirm=False)

testcase td_fixed_blueprints_and_fourth_guard:
    pause 0.2
    python:
        renpy.store.td_game = None
        # Rebind legacy free-choice unlocks without spending an unconsumed paper.
        td_level4_tower_unlocks.clear()
        td_level4_tower_unlocks.update({"cannon": 23, "magic": 27})
        td_level4_blueprint_inventory[32] = True
        renpy.store.td_orc_engineering_rules_version = 0
        td_migrate_orc_engineering()
        assert td_level4_tower_unlocks == {"barracks": 23, "arrow": 27}
        assert td_level4_blueprint_inventory[32]
        td_migrate_orc_engineering()
        assert td_level4_tower_unlocks == {"barracks": 23, "arrow": 27}
        td_chapter_stars.pop(25, None)
        td_level4_tower_unlocks.clear()
        td_level4_blueprint_inventory.update({23: True, 27: True, 32: True, 37: True})
        renpy.store.td_meta_barracks = 8
        renpy.store.td_meta_arrow = 8
        renpy.store.td_meta_magic = 8
        renpy.store.td_meta_cannon = 8
        assert not td_use_level4_blueprint(23, "barracks")
        assert td_level4_blueprint_inventory[23]
        td_chapter_stars[25] = 3
        renpy.store.td_meta_barracks = 7
        assert not td_use_level4_blueprint(23, "barracks")
        assert td_level4_blueprint_inventory[23]
        renpy.store.td_meta_barracks = 8
        assert not td_use_level4_blueprint(27, "arrow")
        for paper, kind in ((23, "barracks"), (27, "arrow"), (32, "magic"), (37, "cannon")):
            wrong = "cannon" if kind != "cannon" else "barracks"
            assert not td_use_level4_blueprint(paper, wrong)
            assert td_level4_blueprint_inventory[paper]
            assert td_use_level4_blueprint(paper, kind)
            assert not td_level4_blueprint_inventory[paper]
            assert td_level4_tower_unlocked(kind)
        renpy.store.td_boss_barracks_unlocked = True
        renpy.store.td_selected_boss = None
        td_recruited_bosses.update({key: True for key in ("warlord", "desert_princess", "shadow_general")})
        renpy.store.td_barracks_boss_slots = ["warlord", "desert_princess", "shadow_general", None, None]
        squad = TDGame(26)
        squad.gold = 99999
        # Changes to the preparation menu do not alter an existing battle.
        renpy.store.td_barracks_boss_slots = [None] * 5
        for site in squad.sites[:4]:
            squad.selected_site = site.key
            squad.build_tower("barracks")
            site.tower.level = 3
        squad.sync_soldiers()
        squad.sync_garrison_heroes()
        assert len(squad.soldiers) == 16 and not squad.garrison_heroes
        for site in squad.sites[:4]:
            site.tower.level = 4
        squad.sync_soldiers()
        squad.sync_garrison_heroes()
        assert len(squad.garrison_heroes) == 3
        assert len(squad.soldiers) == 13
        for site in squad.sites[:3]:
            assert [s.index for s in squad.soldiers if s.tower is site.tower] == [0, 1, 2]
        assert [s.index for s in squad.soldiers if s.tower is squad.sites[3].tower] == [0, 1, 2, 3]
        squad.clear_selection()
        squad.update(2.5)
        renpy.store.td_game = squad
        renpy.show_screen("tower_defence_game")
        squad.game_speed = 0.0
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_fourth_guard_commanders" max_pixel_difference 0.001


testcase td_orc_colossus_roster_and_third_reinforcement:
    pause 0.2
    python:
        assert TDEnemy.DATA["orc_colossus"]["zoom"] > TDEnemy.DATA["orc_raider"]["zoom"] * 1.6
        assert TDEnemy.DATA["orc_colossus"]["hp"] > TDEnemy.DATA["orc_boar_rider"]["hp"] * 2
        for chapter in (23, 24):
            elite_game = TDGame(chapter)
            count = 0
            for wave in range(1, elite_game.max_waves + 1):
                elite_game.wave_active = False
                elite_game.spawn_queue = []
                elite_game.wave = wave - 1
                elite_game.start_wave()
                count += elite_game.spawn_queue.count("orc_colossus")
            assert count == 2, (chapter, count)
        reinforcements = TDGame(25)
        reinforcements.spawn_chapter25_orc_wave()
        reinforcements.spawn_chapter25_orc_wave()
        assert not any(ally.kind == "orc_colossus" for ally in reinforcements.orc_allies)
        reinforcements.spawn_chapter25_orc_wave()
        giants = [ally for ally in reinforcements.orc_allies if ally.kind == "orc_colossus"]
        assert len(giants) == 1 and giants[0].batch_number == 3
        assert len(reinforcements.orc_allies) == 16
        for ally in reinforcements.orc_allies:
            ally.x = 850 + (ally.index % 5) * 150
            ally.y = 540 + (ally.index // 5 - 1) * 55
        reinforcements.clear_selection()
        for chapter, expected in ((26, 6), (27, 6), (28, 6), (29, 6), (30, 7)):
            assert len(TD_LEVELS[chapter]["sites"]) == expected
        renpy.store.td_game = reinforcements
        reinforcements.game_speed = 0.0
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_third_reinforcement_colossus" max_pixel_difference 0.001


testcase td_engineering_tutorial_and_order_menu:
    pause 0.2
    python:
        td_chapter_stars[25] = 3
        renpy.store.td_boss_barracks_unlocked = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        td_item_acquired_queue[:] = []
        renpy.store.td_orc_engineering_tutorial_seen = False
        td_recruited_bosses.update({key: True for key in TD_BOSS_SLOTS})
        renpy.store.td_barracks_boss_slots = ["warlord", "desert_princess", "shadow_general", None, None]
        renpy.show_screen("td_upgrade_menu")
        renpy.restart_interaction()
    pause 0.3
    assert screen "td_orc_engineering_tutorial"
    screenshot "td_orc_engineering_tutorial" max_pixel_difference 0.001
    click "下一句"
    click "下一句"
    click "下一句"
    click "了解，開始整備"
    assert eval td_orc_engineering_tutorial_seen
    screenshot "td_workshop_post25" max_pixel_difference 0.001
    click "兵營四階・武將出場順序"
    assert screen "td_barracks_garrison_menu"
    click pos (840, 300)
    assert eval td_barracks_boss_slots[:2] == ["desert_princess", "warlord"]
    click pos (750, 410)
    assert eval td_barracks_boss_slots[:2] == ["warlord", "desert_princess"]
    screenshot "td_commander_order_menu" max_pixel_difference 0.001
    $ renpy.change_language("english")
    $ renpy.restart_interaction()
    pause 0.2
    screenshot "td_commander_order_menu_english" max_pixel_difference 0.001
    run MainMenu(confirm=False)


testcase td_campaign_smoke:
    pause 0.8
    assert screen "td_title_menu"
    $ td_prologue_seen = True
    $ td_tutorial_completed = True
    $ renpy.restart_interaction()
    click "主線戰役"
    pause 0.3
    assert screen "td_chapter_menu"
    move pos (1840, 1020)
    pause 0.1
    screenshot "td_chapter_menu" max_pixel_difference 0.001
    click "第一關：草原直道"
    pause 0.4
    assert screen "td_story_scene"
    screenshot "td_chapter_briefing" max_pixel_difference 0.001
    click pos (960, 520) until screen "tower_defence_game" timeout 12.0
    pause 0.8
    assert screen "tower_defence_game"
    python:
        assert td_game is not None
    screenshot "td_battle_context" max_pixel_difference 0.001
    click "2×"
    python:
        assert td_game.game_speed == 2.0
    click "0×"
    python:
        assert td_game.game_speed == 0.0
        paused_wave_countdown = td_game.wave_countdown
        td_update_game(1.0)
        assert td_game.wave_countdown == paused_wave_countdown
    click "4×"
    python:
        assert td_game.game_speed == 4.0
    click "1×"
    python:
        assert td_game.game_speed == 1.0
    $ td_game.gold = 5000
    $ td_build_tower("arrow")
    $ td_upgrade_selected()
    $ td_choose_specialization("triple")
    $ td_start_wave()
    pause 2.0
    python:
        assert len(td_game.enemies) > 0
    # Enemies are moving while this visibility regression is captured.
    screenshot "td_enemy_visibility" max_pixel_difference 0.01
    python:
        arrow_target = td_game.enemies[0]
        aimed_arrow = TDProjectile(520, 275, arrow_target.uid, "td_projectile_arrow_real", 1, speed=0)
        aimed_arrow.update(td_game, 0.0)
        assert abs(aimed_arrow.angle) > 5.0
        td_game.projectiles = [aimed_arrow]
        renpy.restart_interaction()
    pause 0.2
    screenshot "td_arrow_aiming" max_pixel_difference 0.02

testcase td_random_batch_routes:
    python:
        route_game = TDGame(5)
        routes = [route_game.next_batch_route() for _ in range(9)]
        for route_index in range(1, len(routes)):
            assert routes[route_index] != routes[route_index - 1]
        assert set(routes) == {0, 1, 2}

testcase td_desert_build_sites_clear_roads:
    python:
        for chapter in (8, 10, 13, 15):
            site_game = TDGame(chapter)
            minimum_clearance = site_game.level["site_path_clearance"]
            assert len(site_game.sites) == len(TD_LEVELS[chapter]["sites"])
            for site in site_game.sites:
                nearest_path = 999999.0
                for path, lengths, total in site_game.path_data:
                    path_clearance = td_closest_path_distance(
                        path, lengths, site.x, site.y)[0]
                    nearest_path = min(nearest_path, path_clearance)
                assert nearest_path >= minimum_clearance

testcase td_forest_build_sites_clear_visible_roads:
    python:
        # Chapter 17's painted lower trail differs slightly from its movement
        # spline. Guard the visible road as well, so a '+' cannot sit on it.
        visual_lower_road = [
            (0, 760), (250, 760), (430, 850), (650, 875),
            (850, 810), (1050, 720), (1220, 620), (1370, 500), (1810, 475),
        ]
        visual_lengths, visual_total = td_path_lengths(visual_lower_road)
        forest_site_game = TDGame(17)
        for site in forest_site_game.sites:
            visual_clearance = td_closest_path_distance(
                visual_lower_road, visual_lengths, site.x, site.y)[0]
            assert visual_clearance >= 80.0

        painted_upper_road = [
            (55, 190), (250, 175), (430, 225), (520, 300), (700, 350),
            (900, 340), (1080, 390), (1240, 500), (1390, 510),
            (1550, 480), (1810, 475),
        ]
        painted_lower_road = [
            (55, 760), (250, 760), (430, 850), (650, 875), (850, 810),
            (1050, 720), (1220, 620), (1370, 500), (1810, 475),
        ]
        for actual_road, painted_road in zip(
                TD_LEVELS[17]["paths"], (painted_upper_road, painted_lower_road)):
            painted_lengths, painted_total = td_path_lengths(painted_road)
            actual_lengths, actual_total = td_path_lengths(actual_road)
            for x, y in actual_road:
                assert td_closest_path_distance(
                    painted_road, painted_lengths, x, y)[0] <= 35.0
            for x, y in painted_road:
                assert td_closest_path_distance(
                    actual_road, actual_lengths, x, y)[0] <= 35.0

testcase td_forest_build_sites_visual:
    pause 0.5
    python:
        forest_site_visual_game = TDGame(17)
        forest_site_visual_game.clear_selection()
        forest_site_visual_game.game_speed = 0.0
        renpy.store.td_game = forest_site_visual_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_forest_build_sites_off_road" max_pixel_difference 0.001

testcase td_forest_routes_visual:
    pause 0.5
    python:
        forest_route_game = TDGame(17)
        forest_route_game.clear_selection()
        forest_route_game.game_speed = 0.0
        for route_index in (0, 1):
            route_path, route_lengths, route_total = forest_route_game.path_data[route_index]
            for marker_index, route_ratio in enumerate((0.24, 0.45, 0.66, 0.84)):
                route_enemy = TDEnemy(
                    forest_route_game.next_id(), "elf_blade", 6, 17,
                    route_index, route_path, route_lengths, route_total, 0)
                route_enemy.distance = route_total * route_ratio
                route_enemy.set_path_position()
                forest_route_game.enemies.append(route_enemy)
        renpy.store.td_game = forest_route_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_forest_enemies_follow_painted_roads" max_pixel_difference 0.001

testcase td_moonlit_routes_merge_near_gate:
    python:
        moonlit_game = TDGame(19)
        upper_path = moonlit_game.paths[0]
        lower_path = moonlit_game.paths[1]
        assert upper_path[-2] == lower_path[-2] == (1210, 520)
        assert upper_path[-3] != lower_path[-3]
        assert upper_path[-4][1] < lower_path[-4][1]

        old_moonlit_paths = [
            [(55, 190), (310, 245), (520, 350), (760, 425),
                (950, 510), (1230, 520), (1810, 520)],
            [(55, 790), (320, 745), (540, 655), (760, 575),
                (950, 520), (1230, 520), (1810, 520)],
        ]
        legacy_moonlit = TDGame(19)
        legacy_moonlit.paths = old_moonlit_paths
        legacy_moonlit.path_data = []
        for old_path in old_moonlit_paths:
            old_lengths, old_total = td_path_lengths(old_path)
            legacy_moonlit.path_data.append((old_path, old_lengths, old_total))
        old_path, old_lengths, old_total = legacy_moonlit.path_data[1]
        old_enemy = TDEnemy(
            legacy_moonlit.next_id(), "elf_blade", 6, 19,
            1, old_path, old_lengths, old_total, 0)
        old_enemy.distance = old_total * 0.58
        old_enemy.set_path_position()
        legacy_moonlit.enemies = [old_enemy]
        legacy_moonlit.route_geometry_revision = 1
        renpy.store.td_game = legacy_moonlit
        assert td_refresh_loaded_route_geometry()
        assert abs(old_enemy.progress() - 0.58) < 0.001
        assert old_enemy.path == TD_LEVELS[19]["paths"][1]

testcase td_moonlit_routes_visual:
    pause 0.5
    python:
        moonlit_visual_game = TDGame(19)
        moonlit_visual_game.clear_selection()
        moonlit_visual_game.game_speed = 0.0
        for route_index in (0, 1):
            route_path, route_lengths, route_total = moonlit_visual_game.path_data[route_index]
            for route_ratio in (0.16, 0.34, 0.52, 0.66):
                route_enemy = TDEnemy(
                    moonlit_visual_game.next_id(), "elf_blade", 6, 19,
                    route_index, route_path, route_lengths, route_total, 0)
                route_enemy.distance = route_total * route_ratio
                route_enemy.set_path_position()
                moonlit_visual_game.enemies.append(route_enemy)
        renpy.store.td_game = moonlit_visual_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_moonlit_enemies_merge_near_gate" max_pixel_difference 0.001

testcase td_forest_old_save_route_migration:
    python:
        migrated_game = TDGame(17)
        old_routes = [
            [(55, 190), (310, 170), (520, 245), (760, 315),
                (1030, 305), (1260, 435), (1810, 475)],
            [(55, 815), (300, 805), (520, 720), (780, 650),
                (1040, 690), (1260, 520), (1810, 475)],
        ]
        migrated_game.paths = old_routes
        migrated_game.path_data = []
        for old_route in old_routes:
            old_lengths, old_total = td_path_lengths(old_route)
            migrated_game.path_data.append((old_route, old_lengths, old_total))
        migrated_game.path = old_routes[0]
        migrated_game.lengths = migrated_game.path_data[0][1]
        migrated_game.total = migrated_game.path_data[0][2]

        old_path, old_lengths, old_total = migrated_game.path_data[1]
        old_enemy = TDEnemy(
            migrated_game.next_id(), "elf_blade", 6, 17,
            1, old_path, old_lengths, old_total, 0)
        old_enemy.distance = old_total * 0.52
        old_enemy.set_path_position()
        migrated_game.enemies = [old_enemy]
        migrated_game.route_geometry_revision = 0
        renpy.store.td_game = migrated_game

        assert td_refresh_loaded_route_geometry()
        assert migrated_game.route_geometry_revision == TD_ROUTE_GEOMETRY_REVISION
        assert abs(migrated_game.enemies[0].progress() - 0.52) < 0.001
        new_path, new_lengths, new_total = migrated_game.path_data[1]
        assert migrated_game.enemies[0].path == new_path
        assert td_closest_path_distance(
            new_path, new_lengths,
            migrated_game.enemies[0].x,
            migrated_game.enemies[0].y)[0] < 1.0

testcase td_elven_ruins_water_sites:
    python:
        ruins_game = TDGame(18)
        expected_positions = [
            (300, 430), (550, 430), (930, 410), (1235, 220), (1430, 260),
            (260, 675), (445, 650), (595, 965), (1010, 740), (1640, 815),
        ]
        actual_positions = [(site.x, site.y) for site in ruins_game.sites]
        assert actual_positions == expected_positions, actual_positions
        assert len(ruins_game.sites) == 10, len(ruins_game.sites)
testcase td_elven_ruins_old_save_site_migration:
    python:
        legacy_ruins_game = TDGame(18)
        legacy_ruins_game.site_geometry_revision = 0
        legacy_ruins_game.sites[0].x = 250
        legacy_ruins_game.sites[0].y = 310
        legacy_ruins_game.sites[0].tower = TDTower(
            "magic", legacy_ruins_game.sites[0])
        renpy.store.td_game = legacy_ruins_game

        assert td_refresh_loaded_site_geometry()
        migrated_site = legacy_ruins_game.sites[0]
        assert (migrated_site.x, migrated_site.y) == (300, 430)
        assert (migrated_site.tower.x, migrated_site.tower.y) == (300, 430)
        assert migrated_site.tower.kind == "magic"

testcase td_elven_ruins_sites_visual:
    pause 0.5
    python:
        ruins_visual_game = TDGame(18)
        ruins_visual_game.clear_selection()
        ruins_visual_game.game_speed = 0.0
        renpy.store.td_game = ruins_visual_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_elven_ruins_marked_sites" max_pixel_difference 0.001

testcase td_world_tree_build_sites_off_road:
    python:
        world_tree_game = TDGame(20)
        expected_positions = [
            (250, 340), (490, 420), (710, 205), (960, 300), (1370, 315),
            (250, 700), (805, 350), (720, 900), (1030, 790), (1490, 735),
        ]
        assert [(site.x, site.y) for site in world_tree_game.sites] == expected_positions
        assert (500, 625) not in expected_positions

        # An in-progress save must receive the fix too, including an already
        # constructed tower on the obsolete middle-road site.
        legacy_world_tree_game = TDGame(20)
        legacy_world_tree_game.site_geometry_revision = 1
        legacy_site = legacy_world_tree_game.sites[6]
        legacy_site.x, legacy_site.y = (500, 625)
        legacy_site.tower = TDTower("arrow", legacy_site)
        renpy.store.td_game = legacy_world_tree_game
        td_refresh_loaded_site_geometry.__globals__["td_game"] = legacy_world_tree_game
        assert td_refresh_loaded_site_geometry(), legacy_world_tree_game.site_geometry_revision
        assert (legacy_site.x, legacy_site.y) == (805, 350), (legacy_site.x, legacy_site.y)
        assert (legacy_site.tower.x, legacy_site.tower.y) == (805, 350), (
            legacy_site.tower.x, legacy_site.tower.y)

testcase td_world_tree_build_sites_visual:
    pause 0.5
    python:
        world_tree_visual_game = TDGame(20)
        world_tree_visual_game.clear_selection()
        world_tree_visual_game.game_speed = 0.0
        renpy.store.td_game = world_tree_visual_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_world_tree_build_sites_off_road" max_pixel_difference 0.001

testcase td_polar_night_sites_visual:
    pause 0.5
    python:
        polar_game = TDGame(13)
        polar_game.clear_selection()
        polar_game.game_speed = 0.0
        renpy.store.td_game = polar_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_polar_night_sites" max_pixel_difference 0.001

testcase td_ice_city_sites_visual:
    pause 0.5
    python:
        ice_city_game = TDGame(15)
        ice_city_game.clear_selection()
        ice_city_game.game_speed = 0.0
        renpy.store.td_game = ice_city_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_ice_city_sites" max_pixel_difference 0.001

testcase td_night_rain_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (3, 3, 3, 3)
        plans = (
            (26, False, ((2, "arrow"), (3, "barracks"), (4, "magic")),
                ((2, "upgrade"), (4, "upgrade"), (0, "arrow"), (5, "arrow"), (3, "upgrade"),
                 (4, "chain"), (5, "upgrade"), (2, "piercing"), (1, "arrow"), (5, "sniper"))),
            (2602, True, ((0, "magic"), (3, "arrow"), (5, "arrow")),
                ((3, "upgrade"), (5, "upgrade"), (4, "barracks"), (5, "sniper"), (0, "upgrade"),
                 (3, "triple"), (1, "arrow"), (2, "arrow"), (0, "arcane"), (4, "upgrade"),
                 (1, "upgrade"), (2, "upgrade"), (4, "upgrade"), (1, "piercing"), (2, "triple"))),
            (2608, True, ((2, "barracks"), (3, "arrow"), (5, "magic")),
                ((3, "upgrade"), (5, "upgrade"), (4, "arrow"), (0, "arrow"), (3, "triple"),
                 (5, "arcane"), (2, "upgrade"), (4, "upgrade"), (1, "arrow"), (4, "piercing"),
                 (2, "upgrade"), (0, "upgrade"), (1, "upgrade"), (0, "triple"), (1, "sniper"))),
        )
        for seed, expected_victory, opening, orders in plans:
            renpy.random.seed(seed)
            battle = TDGame(26)
            assert battle.gold == 345 and len(battle.sites) == 6
            assert battle.gold < len(battle.sites) * battle.build_cost("arrow")
            assert battle.world_scale == 0.82 and battle.total / battle.world_scale > 2250
            pending = list(opening)
            for opening_build in opening:
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            wave_stats = {}
            for tick in range(14000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                maxed = sum(tower.level == 3 for tower in battle.built_towers())
                wave_stats[battle.wave] = (maxed, battle.gate_hp)
            print("Stage 26 seed %d wave %d gate %d earned %d carry %d won %s wave totals %s" %
                (seed, battle.wave, battle.gate_hp, battle.gold_earned, battle.carry_gold, battle.victory, wave_stats))
            assert battle.victory == expected_victory, (seed, wave_stats)
            if battle.victory:
                assert battle.wave == 10 and wave_stats[4][0] == 0 and wave_stats[9][0] <= 4
                assert battle.carry_gold == battle.gold_earned // 8 and battle.carry_gold >= 275
            else:
                assert battle.game_over and 4 <= battle.wave < 10

testcase td_roastery_spiral_budgeted_battles:
    python:
        renpy.store.td_game = None
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        td_level4_tower_unlocks.clear()
        td_equipped_rewards.update({"elite_guard": False, "inferno": False, "yanwang_pen": False})
        (renpy.store.td_meta_arrow, renpy.store.td_meta_barracks,
            renpy.store.td_meta_magic, renpy.store.td_meta_cannon) = (3, 3, 3, 3)
        plans = (
            (27, ((0, "arrow"), (1, "magic"), (2, "arrow")),
                ((4, "arrow"), (0, "upgrade"), (1, "upgrade"), (2, "upgrade"), (5, "arrow"),
                 (1, "arcane"), (2, "piercing"), (4, "upgrade"), (4, "sniper"), (3, "arrow"),
                 (0, "triple"), (5, "upgrade"), (3, "upgrade"), (3, "piercing"), (5, "sniper"))),
            (2702, ((1, "arrow"), (4, "magic"), (5, "arrow")),
                ((0, "arrow"), (4, "upgrade"), (1, "upgrade"), (5, "upgrade"), (2, "arrow"),
                 (4, "chain"), (1, "piercing"), (5, "sniper"), (3, "arrow"), (2, "upgrade"),
                 (0, "upgrade"), (0, "triple"), (2, "piercing"), (3, "upgrade"), (3, "triple"))),
        )
        for seed, opening, orders in plans:
            renpy.random.seed(seed)
            td_level4_blueprints_claimed.pop(27, None)
            td_level4_blueprint_inventory.pop(27, None)
            battle = TDGame(27)
            assert battle.gold == 365 < len(battle.sites) * battle.build_cost("arrow")
            assert len(battle.paths) == 1 and battle.world_scale == 0.72 and battle.total / battle.world_scale > 6500
            pending = list(opening)
            for placement in opening:
                td_test_spend_next(battle, pending)
            assert not pending
            pending = list(orders)
            battle.start_wave()
            stats = {}
            origins = {}
            max_overlap = 0
            for tick in range(22000):
                if battle.game_over or battle.victory:
                    break
                while battle.guide_lines:
                    battle.advance_guide()
                if pending and tick % 6 == 0:
                    td_test_spend_next(battle, pending)
                battle.update(0.1)
                for loot in list(battle.loots):
                    battle.collect_loot(loot.uid)
                overlapping = {origins.setdefault(enemy.uid, battle.wave) for enemy in battle.enemies}
                max_overlap = max(max_overlap, len(overlapping))
                stats[battle.wave] = (sum(tower.level == 3 for tower in battle.built_towers()), battle.gate_hp)
            paper = td_level4_blueprints_claimed.get(27, False)
            print("Stage 27 seed %d won %s wave %d gate %d earned %d carry %d paper %s overlap %d stats %s" %
                (seed, battle.victory, battle.wave, battle.gate_hp, battle.gold_earned, battle.carry_gold, paper, max_overlap, stats))
            assert battle.victory and battle.wave == 10 and paper, (seed, stats)
            assert max_overlap >= 3 and stats[4][0] == 0 and stats[9][0] <= 4
            assert battle.carry_gold == battle.gold_earned // 8

testcase td_roastery_spiral_campaign_entry:
    $ _test.timeout = 48.0
    pause 0.5
    python:
        renpy.store.td_unlocked_chapter = 27
        td_chapter_stars.pop(27, None)
        td_level4_blueprints_claimed.pop(27, None)
        renpy.store.td_game = None
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_selected_boss = None
        renpy.store.td_gate_reinforcement = 0
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        td_seen_guides.update({"magic_intro": True, "flying_warning": True})
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.25
    click "繼續主線戰役"
    assert eval td_chapter_menu_page == 6
    click pos (702, 560)
    assert screen "td_story_scene"
    click pos (1280, 713) until eval (renpy.get_screen("td_story_scene") and "石路繞工坊一圈" in renpy.get_screen("td_story_scene").scope["dialogue"]) timeout 20.0
    assert eval td_game.chapter == 27 and td_game.map_image == "td_map_roastery_spiral"
    click pos (1280, 713) until screen "tower_defence_game" timeout 25.0
    $ renpy.set_physical_size((1100, 660))
    pause 0.22
    click pos (215, 179)
    click "弓箭塔 75 金錢"
    click pos (557, 630)
    click "士兵營 90 金錢"
    click pos (1607, 427)
    click "魔法台 145 金錢"
    assert eval td_game.gold == 55 and len(td_game.built_towers()) == 3
    $ td_game.game_speed = 0.0
    click "開始第一波"
    python:
        for tick in range(36):
            td_game.update(0.1)
        assert td_game.wave == 1
        assert len(td_game.enemies) >= 3
        _test.roastery_spawned = len(td_game.enemies)
        renpy.restart_interaction()
    screenshot "td_roastery_small_window" max_pixel_difference 0.001
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("6-3")
        click "設定"
        click "儲存"
        click "6"
        click "欄位 3"
        assert eval renpy.can_load("6-3")
        click "返回遊戲"
        $ td_game.enemies.clear()
        click "設定"
        click "讀取"
        click "6"
        click "欄位 3"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 55 and td_game.wave == 1 and len(td_game.enemies) == _test.roastery_spawned
        assert eval td_game.map_image == "td_map_roastery_spiral" and td_game.total > 4700
        run FilePage("1")
    $ renpy.set_physical_size((1600, 900))
    python:
        path, lengths, total = td_game.path_data[0]
        for fraction, kind, lane in ((0.34, "coffee_golem", 1), (0.48, "vampire_guard", -1),
                (0.63, "blood_bats", -1), (0.81, "vampire_guard", 1), (0.96, "thief", 0)):
            actor = TDEnemy(td_game.next_id(), kind, 2, 27, 0, path, lengths, total, lane)
            actor.distance = total * fraction
            actor.set_path_position()
            td_game.enemies.append(actor)
        td_game.selected_site = td_game.sites[4].key
        renpy.restart_interaction()
    pause 0.25
    keysym "K_F7"
    screenshot "td_roastery_spiral_geometry" max_pixel_difference 0.001
    keysym "K_F7"
    click pos (1450, 728)
    assert eval td_game.selected_site == td_game.sites[3].key
    python:
        revised = TD_LEVELS[27]
        try:
            TD_LEVELS[27] = TD_ROASTERY_LEGACY_LEVEL
            legacy = TDGame(27)
        finally:
            TD_LEVELS[27] = revised
        legacy.selected_site = legacy.sites[0].key
        legacy.build_tower("arrow")
        legacy.game_speed = 0.0
        legacy.route_geometry_revision = 0
        legacy.site_geometry_revision = 0
        renpy.store.td_game = legacy
        renpy.restart_interaction()
    if eval td_test_disk_save_enabled():
        $ td_assert_isolated_save_slot("6-4")
        click "設定"
        click "儲存"
        click "6"
        click "欄位 4"
        assert eval renpy.can_load("6-4")
        click "返回遊戲"
        $ td_game.gold = 1
        click "設定"
        click "讀取"
        click "6"
        click "欄位 4"
        assert screen "confirm"
        click "確認"
        assert screen "tower_defence_game"
        assert eval td_game.gold == 750 and td_game.map_image == "td_map_vampire_27"
        assert eval len(td_game.paths) == 2 and td_game.sites[0].tower.kind == "arrow"
        run FilePage("1")
    screenshot "td_roastery_legacy_battle" max_pixel_difference 0.001
    run MainMenu(confirm=False)


testcase td_chapter26_night_rain_map_visual:
    pause 0.3
    python:
        assert renpy.loadable("images/tower_defence/vampire_campaign/level_26_khafi_six_sites_v3.png")
        night_rain_game = TDGame(26)
        night_rain_game.clear_selection()
        night_rain_game.game_speed = 0.0
        assert len(night_rain_game.paths) == 1
        assert night_rain_game.world_scale == 0.82
        assert len(night_rain_game.sites) == 6
        assert [(site.x, site.y) for site in night_rain_game.sites] == TD_LEVELS[26]["sites"]
        path, lengths, total = night_rain_game.path_data[0]
        for sample_index, fraction in enumerate((0.06, 0.19, 0.31, 0.43, 0.56, 0.70, 0.85, 0.95)):
            enemy = TDEnemy(night_rain_game.next_id(), "vampire_guard", 1, 26, 0, path, lengths, total, -1 if sample_index % 2 else 1)
            enemy.distance = total * fraction
            enemy.set_path_position()
            night_rain_game.enemies.append(enemy)
        renpy.store.td_game = night_rain_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.5
    screenshot "td_chapter26_night_rain_map" max_pixel_difference 0.001
    click pos (335, 466)
    assert eval td_game.selected_site == "site_2"
    click "士兵營 90 金錢"
    assert eval (td_game.sites[2].tower.x, td_game.sites[2].tower.y) == (335, 466)
    keysym "K_F7"
    screenshot "td_chapter26_aligned_west_site" max_pixel_difference 0.001
    keysym "K_F7"


testcase td_vampire_campaign:
    python:
        assert TD_LAST_CHAPTER >= 30
        assert set(("lilith", "carmilla", "elizabeth")).issubset(set(TD_BOSS_STORIES.keys()))
        assert td_boss_allowed_in_chapter("elizabeth", 30) is False
        assert td_boss_allowed_in_chapter("elizabeth", 29) is True
        vampire_26_text = "".join(
            line["text"] for line in TD_VAMPIRE_BRIEFINGS[26]["lines"])
        assert "三年後" in vampire_26_text
        assert "軍事中樞" in vampire_26_text
        assert "豬血與牛血" in vampire_26_text
        assert "霸星的身體終於安葬" not in vampire_26_text

        for chapter in range(26, 31):
            vampire_game = TDGame(chapter)
            minimum_clearance = vampire_game.level["site_path_clearance"]
            assert len(vampire_game.sites) == len(TD_LEVELS[chapter]["sites"]), (
                chapter, len(vampire_game.sites), len(TD_LEVELS[chapter]["sites"]))
            for site in vampire_game.sites:
                nearest_path = 999999.0
                for path, lengths, total in vampire_game.path_data:
                    path_clearance = td_closest_path_distance(
                        path, lengths, site.x, site.y)[0]
                    nearest_path = min(nearest_path, path_clearance)
                assert nearest_path >= minimum_clearance

        for chapter, boss_kind in ((28, "boss_lilith"), (29, "boss_carmilla"), (30, "boss_elizabeth")):
            boss_game = TDGame(chapter)
            boss_game.sites[0].tower = TDTower("arrow", boss_game.sites[0])
            boss_game.wave = boss_game.max_waves - 1
            boss_game.start_wave()
            assert boss_kind in boss_game.spawn_queue
            assert "vampire_guard" in boss_game.spawn_queue

        private_elizabeth_images = set((
            "td_vampire_elizabeth_shocked",
            "td_vampire_elizabeth_tearful",
            "td_vampire_elizabeth_coffee"))
        for story_key, story_lines in TD_BOSS_STORIES.items():
            for story_line in story_lines:
                if story_line.get("image") in private_elizabeth_images:
                    assert story_key == "elizabeth"
                    assert story_line.get("speaker") == "伊莉莎白"
    pause 0.3
    python:
        vampire_visual = TDGame(30)
        vampire_visual.clear_selection()
        vampire_visual.game_speed = 0.0
        renpy.store.td_game = vampire_visual
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_vampire_cellar_sites" max_pixel_difference 0.001

testcase td_story_dialogue:
    run MainMenu(confirm=False)
    pause 0.8
    $ td_prologue_seen = False
    $ renpy.restart_interaction()
    click "開始主線・序章"
    pause 0.15
    assert screen "td_story_scene"
    screenshot "td_story_narration_typing" max_pixel_difference 0.001
    click pos (960, 520)
    pause 0.1
    assert screen "td_story_scene"
    screenshot "td_story_narration_revealed" max_pixel_difference 0.001
    click pos (960, 520)
    pause 0.4
    assert screen "td_story_scene"
    screenshot "td_story_two_characters" max_pixel_difference 0.001
    python:
        renpy.show_screen(
            "td_story_scene", "td_story_throne_hall", "旁白",
            "三個月前，他還能一拳震裂御前石階。兩個月前，他開始在退朝後咳血。一個月前，各國使節送來的問候忽然多了——不是關心，是想親眼確認這頭壓了天下二十年的猛獸，還剩幾口氣。",
            "td_story_hero_sorrow", "td_story_emperor_cold", "narrator",
            "序章：霸星隕落", cue="sorrow")
        renpy.restart_interaction()
    pause 0.1
    python:
        renpy.set_screen_variable("line_revealed", True, screen="td_story_scene")
        renpy.restart_interaction()
    pause 0.1
    screenshot "td_story_active_speaker" max_pixel_difference 0.001
    run MainMenu(confirm=False)

testcase td_foreign_prologue_data:
    pause 0.2
    python:
        assert sorted(TD_ARC_FOREIGN_PROLOGUES.keys()) == [1, 6, 11, 16, 21, 26]
        assert TD_ARC_FOREIGN_PROLOGUES[1]["title"] == "第一章序幕・正義的謊言"
        assert TD_ARC_FOREIGN_PROLOGUES[6]["title"] == "第二章序幕・皇兄的局"
        assert TD_ARC_FOREIGN_PROLOGUES[26]["title"] == "第六章序幕・三年後的死期"
        vampire_prologue_text = "".join(
            line["text"] for line in TD_ARC_FOREIGN_PROLOGUES[26]["lines"])
        assert "三年之內" in vampire_prologue_text
        assert "軍事中樞" in vampire_prologue_text
        assert "駁回印" in vampire_prologue_text
        assert renpy.loadable("images/tower_defence/story/rift_chancellor.png")
        assert renpy.loadable("images/tower_defence/story/sand_crown_prince.png")
        protagonist_speakers = {"九霄臨淵", "長春真人", "鴉"}
        protagonist_images = {
            "td_story_hero_determined", "td_story_sage_gentle",
            "td_story_sage_serious", "td_story_sage_cough", "td_story_crow",
        }
        for first_stage, prologue in TD_ARC_FOREIGN_PROLOGUES.items():
            assert len(prologue["lines"]) >= 5
            assert prologue["scene"]
            assert prologue["lines"][0]["speaker"] == "系統"
            assert prologue["lines"][1]["speaker"] == "系統"
            assert "地點" in prologue["lines"][0]["text"]
            for line in prologue["lines"]:
                assert line.get("speaker") not in protagonist_speakers
                assert line.get("image") not in protagonist_images

testcase td_world_map_screen:
    pause 0.8
    python:
        renpy.show_screen("td_world_map_scene",
            dialogue="八國盟約已毀，所有兵鋒都指向中央的盛中正朝。",
            focus="all")
        renpy.restart_interaction()
    pause 0.5
    assert screen "td_world_map_scene"
    screenshot "td_world_map" max_pixel_difference 0.001

testcase td_story_location_scenes:
    pause 0.8
    python:
        assert renpy.loadable("images/td/reactions/reaction_sheet.png")
        assert td_reaction_displayable("shock") == "td_reaction_shock"
        assert td_reaction_displayable("missing") is None
        assert td_story_active_side("長春真人", "right",
            "td_story_hero_determined", "td_story_sage_serious") == "right"
        assert td_story_active_side("旁白", "narrator",
            "td_story_hero_determined", "td_story_sage_serious") is None
        assert td_story_active_side("聯軍將領", "narrator",
            None, "td_story_enemy_calm") == "right"
        assert td_story_portrait_displayable(
            "td_story_elf_spear_captain_uneasy") != "td_story_elf_spear_captain_uneasy"
        renpy.store.td_story_portrait_memory = {"scene": None, "left": None, "right": None}
        first_story_state = td_story_portrait_state(
            "td_story_elf_council_grove", "精靈王庭・勸搖",
            "旁白", "narrator",
            "td_story_elf_spear_captain_uneasy", "td_story_elf_elder_unstable")
        assert first_story_state["left"] is None and first_story_state["right"] is None
        left_story_state = td_story_portrait_state(
            "td_story_elf_council_grove", "精靈王庭・勸搖",
            "伊蘭迪雅", "left",
            "td_story_elf_spear_captain_uneasy", "td_story_elf_elder_unstable")
        assert left_story_state["left"] == "td_story_elf_spear_captain_uneasy"
        assert left_story_state["right"] == "td_story_elf_elder_unstable"
        assert td_story_portrait_alpha(
            left_story_state["right"], "right", left_story_state["active"]) < 1.0
        right_story_state = td_story_portrait_state(
            "td_story_elf_council_grove", "精靈王庭・勸搖",
            "大長老・奧德里昂", "right",
            "td_story_elf_spear_captain_uneasy", "td_story_elf_elder_unstable")
        assert right_story_state["left"] == "td_story_elf_spear_captain_uneasy"
        assert right_story_state["right"] == "td_story_elf_elder_unstable"
        renpy.show_screen("td_story_scene",
            background="td_story_coalition_camp",
            speaker="裂谷墨國先鋒・魘刃",
            dialogue="八國聯軍已完成集結。",
            right_image="td_story_enemy_calm",
            speaker_side="right",
            scene_title="八國聯軍夜營")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_story_coalition_camp" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_story_scene")
        renpy.show_screen("td_story_scene",
            background="td_story_sacred_pass",
            speaker="長春真人",
            dialogue="血色黎明已至，請殿下親自指揮。",
            left_image="td_story_hero_determined",
            right_image="td_story_sage_serious",
            speaker_side="right",
            scene_title="聖京雄關城頭",
            reaction="shock")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_story_sacred_pass" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_story_scene")
        renpy.show_screen("td_story_scene",
            background="td_map_frost_15",
            speaker="魘刃",
            dialogue="讓我看看，你究竟能把這條防線守到哪裡。",
            left_image="td_story_hero_determined",
            right_image="td_story_enemy_rage",
            speaker_side="right",
            scene_title="絕地冰城・決戰")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_story_enemy_rage_safe_area" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_story_scene")
        renpy.show_screen("td_story_scene",
            background="td_story_elf_council_grove",
            speaker="伊蘭迪雅",
            dialogue="退回來的人說，人類替他們包紮，還把箭還了。",
            left_image="td_story_elf_spear_captain_uneasy",
            right_image="td_story_elf_elder_unstable",
            speaker_side="left",
            scene_title="精靈王庭・勸搖")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_story_elf_enters_first" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_story_scene")
        renpy.show_screen("td_story_scene",
            background="td_story_elf_council_grove",
            speaker="大長老・奧德里昂",
            dialogue="下一次再有人退，家名從古樹上刮掉。",
            left_image="td_story_elf_spear_captain_uneasy",
            right_image="td_story_elf_elder_unstable",
            speaker_side="right",
            scene_title="精靈王庭・勸搖")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_story_elder_speaks_elf_fades" max_pixel_difference 0.001

testcase td_story_elf_sisters_equal_scale:
    pause 0.5
    python:
        angry_crop = TD_STORY_PORTRAIT_CROPS["td_story_elf_sword_captain_angry"]
        worried_crop = TD_STORY_PORTRAIT_CROPS["td_story_elf_princess_worried"]
        portrait_box_ratio = 700.0 / 1010.0
        assert float(angry_crop[2]) / angry_crop[3] <= portrait_box_ratio
        assert float(worried_crop[2]) / worried_crop[3] <= portrait_box_ratio
        assert td_story_portrait_scale("td_story_elf_princess_worried") == 1.05
        renpy.store.td_story_portrait_memory = {
            "scene": None, "left": None, "right": None,
        }
        renpy.show_screen(
            "td_story_scene",
            background="td_story_elf_council_grove",
            speaker="奧蕾莉絲",
            dialogue="公主若選了人類，我會先罵她。罵完之後，我替她守門。",
            left_image="td_story_elf_sword_captain_angry",
            right_image="td_story_elf_princess_worried",
            speaker_side="left",
            scene_title="精靈王庭・姊妹")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_story_elf_sisters_equal_scale" max_pixel_difference 0.001

testcase td_story_choice_screen:
    pause 0.8
    python:
        assert len(TD_STORY_CHOICES) == 9
        assert set(TD_STORY_CHOICE_HINTS) == {
            "warlord_approach", "princess_approach", "shadow_approach",
            "forest_final", "emperor_final", "emperor_final_25", "vampire_final",
        }
        assert all(len(hint) >= 30 for hint in TD_STORY_CHOICE_HINTS.values())
        assert all(len(choice_group) == 3 for choice_group in TD_STORY_CHOICES.values())
        assert all(len(choice["title"]) <= 16 and len(choice.get("detail", "")) <= 20
            for choice_group in TD_STORY_CHOICES.values() for choice in choice_group)
        renpy.show_screen(
            "td_story_choice",
            background="td_story_coalition_camp",
            prompt="黑鋼統帥和軍報寫得不一樣。這一仗要怎麼打？",
            choices=TD_STORY_CHOICES["warlord_approach"],
            scene_title="黑鋼統帥・戰前決斷",
            hint=TD_STORY_CHOICE_HINTS["warlord_approach"])
        renpy.restart_interaction()
    pause 0.5
    assert screen "td_story_choice"
    screenshot "td_story_choice_three_meaningful_options" max_pixel_difference 0.001
    python:
        old_story_choices = dict(td_story_choices)
        td_story_choices["warlord_approach"] = "crush"
        choice_warlord = TDGame(5)
        choice_warlord.boss_story_key = "warlord"
        choice_warlord.boss_story_index = next(
            index for index, line in enumerate(TD_BOSS_STORIES["warlord"])
            if line.get("choice_key") == "warlord_approach")
        assert "封住退路" in choice_warlord.current_boss_story_line()["text"]

        td_story_choices["princess_approach"] = "bait"
        choice_princess = TDGame(10)
        choice_princess.boss_story_key = "desert_princess"
        choice_princess.boss_story_index = next(
            index for index, line in enumerate(TD_BOSS_STORIES["desert_princess"])
            if line.get("choice_key") == "princess_approach")
        assert "南坡" in choice_princess.current_boss_story_line()["text"]

        td_story_choices["shadow_approach"] = "answer"
        choice_shadow = TDGame(15)
        choice_shadow.boss_story_key = "shadow_general"
        choice_shadow.boss_story_index = next(
            index for index, line in enumerate(TD_BOSS_STORIES["shadow_general"])
            if line.get("choice_key") == "shadow_approach")
        assert "留給你的答案" in choice_shadow.current_boss_story_line()["text"]

        td_story_choices.clear()
        td_story_choices.update(old_story_choices)

testcase td_tutorial_overlay:
    pause 0.8
    python:
        renpy.store.td_game = TDGame(1, tutorial=True)
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.5
    assert screen "tower_defence_game"
    screenshot "td_tutorial_overlay" max_pixel_difference 0.001
    python:
        td_game.tutorial_continue()
        td_game.tutorial_continue()
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_tutorial_build_spotlight" max_pixel_difference 0.001

testcase td_english_combat_and_supporting_dialogue:
    pause 0.3
    python:
        renpy.change_language("english")
        english_game = TDGame(1, tutorial=True)
        english_game.tutorial_speaker = "神臂教頭・凌弦"
        english_game.tutorial_dialogue = "殿下，我是凌弦。弩陣會自己找人射；打倒敵人也會拿到金錢。先放一個過來，您看一次就懂。"
        english_game.tutorial_image = "td_story_instructor_archer"
        english_game.tutorial_reaction = "sinister"
        english_game.tutorial_intro_stage = 0
        renpy.store.td_game = english_game

        sample_tower = TDTower("arrow", english_game.sites[0], level=2)
        assert not td_test_contains_cjk(td_l10n(english_game.tutorial_speaker))
        assert not td_test_contains_cjk(td_l10n(english_game.tutorial_dialogue))
        assert not td_test_contains_cjk(td_l10n(TD_GUIDE_DIALOGUES["arrow_intro"][0]["speaker"]))
        assert not td_test_contains_cjk(td_l10n(TD_GUIDE_DIALOGUES["arrow_intro"][0]["text"]))
        assert not td_test_contains_cjk(td_l10n(TD_BOSS_STORIES["warlord"][0]["speaker"]))
        assert not td_test_contains_cjk(td_l10n(TD_BOSS_STORIES["warlord"][0]["text"]))
        for guide_lines in TD_GUIDE_DIALOGUES.values():
            for guide_line in guide_lines:
                assert not td_test_contains_cjk(td_l10n(guide_line["speaker"]))
                assert not td_test_contains_cjk(td_l10n(guide_line["text"]))
        for boss_lines in TD_BOSS_STORIES.values():
            for boss_line in boss_lines:
                assert not td_test_contains_cjk(td_l10n(boss_line["speaker"]))
                assert not td_test_contains_cjk(td_l10n(boss_line["text"]))
        for localized_data in (
                TD_STORY_CHOICES, TD_STORY_CHOICE_HINTS,
                TD_CHAPTER_BRIEFINGS, TD_ARC_FOREIGN_PROLOGUES,
                TD_ARC_PRELUDES, TD_VAMPIRE_BRIEFINGS,
                TD_SPECIAL_REWARDS, TD_LEVEL4_BLUEPRINTS,
                TD_BOSS_ROSTER, TD_SPECIALIZATIONS):
            td_assert_cjk_tree_translates(localized_data)
        assert not td_test_contains_cjk(td_l10n("長春真人"))
        assert not td_test_contains_cjk(td_l10n("最後一件事。正式開戰後，上一批敵人就算還沒死完，下一波也會照樣倒數。剩最後十秒時，右上角的『下一波』會亮起。"))
        for chapter in range(1, TD_LAST_CHAPTER + 1):
            for report_line in td_map_report_lines(chapter):
                assert not td_test_contains_cjk(report_line)
        assert not td_test_contains_cjk(td_tower_label("arrow"))
        assert not td_test_contains_cjk(td_tower_label("barracks"))
        assert not td_test_contains_cjk(sample_tower.stat_text())
        assert not td_test_contains_cjk(english_game.wave_button_label())
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.5
    screenshot "td_english_supporting_character_dialogue" max_pixel_difference 0.001
    python:
        td_game.tutorial_dialogue = None
        td_game.tutorial_mode = False
        td_game.sites[0].tower = TDTower("arrow", td_game.sites[0], level=2)
        td_game.selected_site = td_game.sites[0].key
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_english_combat_tower_details" max_pixel_difference 0.001

testcase td_system_tutorial_spotlights:
    pause 0.4
    python:
        old_inferno = td_inferno_unlocked
        old_equipped_rewards = dict(td_equipped_rewards)
        renpy.store.td_inferno_unlocked = True
        td_equipped_rewards["elite_guard"] = False
        td_equipped_rewards["inferno"] = True
        spotlight_game = TDGame(11)
        spotlight_game.guide_lines = []
        spotlight_game.guide_key = None
        spotlight_game.clear_selection()
        spotlight_path, spotlight_lengths, spotlight_total = spotlight_game.path_data[0]
        spotlight_enemy = TDEnemy(spotlight_game.next_id(), "ground", 1, 11, 0,
            spotlight_path, spotlight_lengths, spotlight_total, 0)
        spotlight_enemy.x, spotlight_enemy.y = 1040, 520
        spotlight_game.enemies = [spotlight_enemy]
        spotlight_game.inferno_tutorial_stage = 1
        spotlight_game.game_speed = 0.0
        renpy.store.td_game = spotlight_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.5
    assert eval td_game.interactive_tutorial_spotlight()[:4] == (1642, 234, 248, 64)
    screenshot "td_inferno_item_spotlight" max_pixel_difference 0.002
    click pos (1766, 266)
    assert eval (td_game.inferno_targeting and td_game.inferno_tutorial_stage == 2)
    screenshot "td_inferno_enemy_spotlight" max_pixel_difference 0.002
    click pos (1040, 520)
    assert eval (td_game.inferno_tutorial_stage == 0 and td_game.inferno_cooldown > 0.0)
    python:
        renpy.store.td_inferno_unlocked = old_inferno
        renpy.store.td_equipped_rewards.clear()
        renpy.store.td_equipped_rewards.update(old_equipped_rewards)

testcase td_equipment_tutorial_spotlights:
    pause 0.4
    python:
        old_elite_guard = td_elite_guard_unlocked
        old_equipment_tutorial = (td_equipment_tutorial_stage, td_equipment_tutorial_item, td_equipment_tutorial_seen)
        old_detail_key = td_item_detail_key
        old_equipped_rewards = dict(td_equipped_rewards)
        renpy.store.td_elite_guard_unlocked = True
        renpy.store.td_equipment_tutorial_stage = 1
        renpy.store.td_equipment_tutorial_item = "elite_guard"
        renpy.store.td_equipment_tutorial_seen = False
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_equipment_tutorial_open_box" max_pixel_difference 0.02
    python:
        td_open_item_box()
        renpy.hide_screen("td_title_menu")
        renpy.show_screen("td_item_box")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_equipment_tutorial_pick_item" max_pixel_difference 0.001
    python:
        td_show_item_detail("elite_guard")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_equipment_tutorial_equip_item" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_item_box")
        renpy.store.td_elite_guard_unlocked = old_elite_guard
        renpy.store.td_equipment_tutorial_stage = old_equipment_tutorial[0]
        renpy.store.td_equipment_tutorial_item = old_equipment_tutorial[1]
        renpy.store.td_equipment_tutorial_seen = old_equipment_tutorial[2]
        renpy.store.td_item_detail_key = old_detail_key
        renpy.store.td_equipped_rewards.clear()
        renpy.store.td_equipped_rewards.update(old_equipped_rewards)

testcase td_chapter25_tutorials_are_queued:
    python:
        old_hero_tutorial = (td_hero_menu_tutorial_stage, td_hero_menu_tutorial_seen)
        old_equipment_tutorial = (td_equipment_tutorial_stage, td_equipment_tutorial_item, td_equipment_tutorial_seen)
        old_faith = td_faith_heir_unlocked
        try:
            renpy.store.td_faith_heir_unlocked = True
            renpy.store.td_hero_menu_tutorial_stage = 1
            renpy.store.td_hero_menu_tutorial_seen = False
            renpy.store.td_equipment_tutorial_stage = 0
            renpy.store.td_equipment_tutorial_item = None
            renpy.store.td_equipment_tutorial_seen = False

            td_begin_equipment_tutorial("faith")
            assert td_equipment_tutorial_item == "faith"
            assert td_equipment_tutorial_stage == 0

            # A save made while the old bug was active may contain both stage 1s.
            renpy.store.td_equipment_tutorial_stage = 1
            td_repair_tutorial_overlap()
            assert td_hero_menu_tutorial_stage == 1
            assert td_equipment_tutorial_stage == 0

            td_finish_hero_menu_tutorial()
            assert td_hero_menu_tutorial_seen
            assert td_hero_menu_tutorial_stage == 0
            assert td_equipment_tutorial_stage == 1
        finally:
            renpy.store.td_hero_menu_tutorial_stage = old_hero_tutorial[0]
            renpy.store.td_hero_menu_tutorial_seen = old_hero_tutorial[1]
            renpy.store.td_equipment_tutorial_stage = old_equipment_tutorial[0]
            renpy.store.td_equipment_tutorial_item = old_equipment_tutorial[1]
            renpy.store.td_equipment_tutorial_seen = old_equipment_tutorial[2]
            renpy.store.td_faith_heir_unlocked = old_faith

testcase td_instructor_guides_visual:
    pause 0.8
    python:
        instructor_game = TDGame(1, tutorial=True)
        instructor_game.sites[0].tower = TDTower("arrow", instructor_game.sites[0])
        instructor_game.sites[1].tower = TDTower("barracks", instructor_game.sites[1])
        instructor_game.sync_soldiers()
        instructor_game.tutorial_step = 5
        instructor_game.tutorial_substage = 1
        instructor_game.set_tutorial_dialogue(
            "位置選得好。士兵會在營前牽制敵人，正好讓上方的神臂弩陣持續射擊。往後要自己學會分配陣地，讓牽制與火力範圍互相配合。",
            speaker="禁軍教頭・武峰", image="td_story_instructor_warrior", reaction="rage")
        renpy.store.td_game = instructor_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.5
    screenshot "td_warrior_instructor_barracks_below_arrow" max_pixel_difference 0.01
    python:
        guide_visual = TDGame(3)
        guide_visual.open_guide("magic_unlock", force=True)
        guide_visual.guide_text_revealed = True
        renpy.store.td_game = guide_visual
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_mage_blueprint_guide" max_pixel_difference 0.001
    python:
        td_game.guide_lines = []
        td_game.thief_spawned = True
        td_game.thief_killed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_thief_chest_status" max_pixel_difference 0.001

testcase td_economy_summary_screen:
    pause 0.8
    python:
        summary_game = TDGame(1)
        summary_game.victory = True
        summary_game.earned_stars = 3
        summary_game.gold_earned = 875
        summary_game.carry_gold = 8
        summary_game.training_reward = 8
        summary_game.new_heart = True
        renpy.store.td_game = summary_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.5
    screenshot "td_economy_summary" max_pixel_difference 0.001

testcase td_tutorial_flow:
    python:
        renpy.store.td_tutorial_completed = False
        tutorial = TDGame(1, tutorial=True)
        assert tutorial.gold == 260 and tutorial.tower_level_cap() == 2
        assert tutorial.tutorial_step == 1 and tutorial.tutorial_dialogue is not None
        assert tutorial.sites[1].x == tutorial.sites[0].x
        assert tutorial.sites[1].y > tutorial.sites[0].y
        tutorial.tutorial_continue()
        tutorial.tutorial_continue()
        tutorial.select_site(tutorial.sites[0].key)
        tutorial.build_tower("arrow")
        assert tutorial.tutorial_step == 2 and tutorial.sites[0].tower.kind == "arrow"
        assert tutorial.tutorial_speaker == "神臂教頭・凌弦"
        tutorial.tutorial_continue()
        assert tutorial.tutorial_step == 3 and tutorial.wave_active
        assert tutorial.spawn_queue == ["ground"]
        tutorial.spawn_queue = []
        tutorial.enemies = []
        tutorial.finish_wave_if_clear()
        assert tutorial.tutorial_step == 4
        assert tutorial.tutorial_speaker == "禁軍教頭・武峰"
        tutorial.tutorial_continue()
        tutorial.select_site(tutorial.sites[1].key)
        tutorial.build_tower("barracks")
        assert tutorial.tutorial_step == 5 and tutorial.sites[1].tower.kind == "barracks"
        tutorial.tutorial_continue()
        assert tutorial.tutorial_speaker == "長春真人"
        tutorial.tutorial_continue()
        tutorial.select_site(tutorial.sites[0].key)
        tutorial.upgrade_selected()
        assert tutorial.tutorial_step == 6 and tutorial.sites[0].tower.level == 2
        assert tutorial.tutorial_speaker == "長春真人"
        tutorial.tutorial_continue()
        assert tutorial.tutorial_mode and tutorial.tutorial_substage == 2
        assert "下一波" in tutorial.tutorial_dialogue
        tutorial.tutorial_continue()
        assert tutorial.tutorial_mode and tutorial.tutorial_substage == 3
        assert "額外金錢" in tutorial.tutorial_dialogue
        funds_before = tutorial.gold
        tutorial.tutorial_continue()
        assert not tutorial.tutorial_mode and td_tutorial_completed
        assert tutorial.gold == funds_before and tutorial.selected_site is None
        assert tutorial.tutorial_dialogue is None and tutorial.tutorial_target_site() is None
        tutorial.start_wave()
        assert tutorial.wave == 2 and tutorial.wave_active

testcase td_economy_and_respawn_rules:
    python:
        old_meta_gold = td_meta_gold
        old_meta_arrow = td_meta_arrow
        old_hearts = td_blacksmith_hearts
        old_reinforcement = td_gate_reinforcement
        old_claimed = dict(td_heart_claimed)
        old_stars = dict(td_chapter_stars)
        old_unlocked = td_unlocked_chapter
        old_seen_guides = dict(td_seen_guides)
        renpy.store.td_seen_guides = {}

        renpy.store.td_meta_arrow = 0
        cost_0 = td_meta_cost("arrow")
        renpy.store.td_meta_arrow = 1
        cost_1 = td_meta_cost("arrow")
        renpy.store.td_meta_arrow = 2
        cost_2 = td_meta_cost("arrow")
        assert cost_0 == 5 and cost_1 > cost_0 and cost_2 > cost_1

        economy = TDGame(1)
        starting_gold = economy.gold
        economy.earn_gold(250)
        economy.gold -= 200
        assert economy.gold == starting_gold + 50 and economy.gold_earned == 250
        economy.wave = economy.max_waves
        economy.wave_active = True
        economy.finish_wave_if_clear()
        assert economy.carry_gold == 2 and economy.training_reward == 2

        barracks_game = TDGame(1)
        barracks_game.sites[0].tower = TDTower("barracks", barracks_game.sites[0], level=1)
        barracks_game.sync_soldiers()
        fallen = list(barracks_game.soldiers)
        barracks_game.soldiers = []
        for soldier in fallen:
            barracks_game.queue_soldier_respawn(soldier)
        waits = sorted(barracks_game.soldier_respawns.values())
        assert waits == [3.0, 6.0, 9.0]
        barracks_game.sync_soldiers(3.01)
        barracks_game.sync_soldiers(0.01)
        assert len(barracks_game.soldiers) == 1

        upgrade_game = TDGame(2)
        upgrade_game.gold = 9999
        upgrade_barracks = TDTower("barracks", upgrade_game.sites[0], level=1)
        upgrade_game.sites[0].tower = upgrade_barracks
        upgrade_game.sync_soldiers()
        upgrade_game.soldiers[0].hp = 1
        upgrade_game.upgrade_selected()
        assert upgrade_barracks.level == 2 and upgrade_barracks.respawn_time() == 2.0
        assert not upgrade_game.guide_lines
        assert all(soldier.hp == soldier.max_hp for soldier in upgrade_game.soldiers)
        upgrade_game.soldiers[1].hp = 1
        upgrade_game.upgrade_selected()
        assert upgrade_barracks.level == 3 and upgrade_barracks.respawn_time() == 2.0
        assert len(upgrade_game.soldiers) == 4
        assert all(soldier.hp == soldier.max_hp for soldier in upgrade_game.soldiers)
        assert upgrade_game.current_guide_line()["speaker"] == "禁軍教頭・武峰"

        cap_game = TDGame(1)
        cap_game.gold = 9999
        cap_game.sites[0].tower = TDTower("barracks", cap_game.sites[0], level=2)
        cap_game.upgrade_selected()
        assert cap_game.sites[0].tower.level == 2
        cap_game.select_site(cap_game.sites[0].key)
        assert cap_game.selected_site is None
        cap_game.select_site(cap_game.sites[0].key)
        assert cap_game.selected_site == cap_game.sites[0].key

        rally_game = TDGame(17)
        rally_game.gold = 9999
        rally_site = rally_game.sites[0]
        rally_site.tower = TDTower("barracks", rally_site, level=3)
        rally_game.selected_site = rally_site.key
        rally_game.select_barracks_rally()
        assert rally_game.barracks_rally_targeting
        rally_game.command_barracks_rally(rally_site.x + 900, rally_site.y + 900)
        assert rally_site.tower.rally_x is not None and rally_site.tower.rally_y is not None
        assert td_distance((rally_site.tower.x, rally_site.tower.y),
            (rally_site.tower.rally_x, rally_site.tower.rally_y)) <= rally_site.tower.attack_range() + 0.001
        rally_game.sync_soldiers()
        gx, gy = rally_game.barracks_guard_point(rally_site.tower, 0)
        assert abs(gx - (rally_site.tower.rally_x - 42)) < 0.001
        assert abs(gy - (rally_site.tower.rally_y - 18)) < 0.001
        for rally_index in range(4):
            gx, gy = rally_game.barracks_guard_point(rally_site.tower, rally_index)
            assert td_point_in_radius(rally_site.x, rally_site.y, gx, gy, rally_site.tower.attack_range())
        rally_game.clear_barracks_rally()
        assert rally_site.tower.rally_x is None and rally_site.tower.rally_y is None

        triple = TDTower("arrow", economy.sites[0], level=3)
        triple.specialization = "triple"
        assert math.isclose(triple.damage(), 16 * td_meta_power(td_meta_arrow) * 0.8)

        cannon_target_game = TDGame(5)
        cannon_target_game.sites[0].tower = TDTower("cannon", cannon_target_game.sites[0], level=1)
        cannon_target_game.sites[0].tower.cooldown = 0.0
        cannon_path, cannon_lengths, cannon_total = cannon_target_game.path_data[0]
        for cannon_index in range(2):
            cannon_enemy = TDEnemy(cannon_target_game.next_id(), "ground", 1, 5, 0,
                cannon_path, cannon_lengths, cannon_total, cannon_index)
            cannon_enemy.x = cannon_target_game.sites[0].x + 20 + cannon_index * 5
            cannon_enemy.y = cannon_target_game.sites[0].y
            cannon_target_game.enemies.append(cannon_enemy)
        cannon_target_game.sites[0].tower.update(cannon_target_game, 0.01)
        assert len(cannon_target_game.projectiles) == 1
        assert cannon_target_game.projectiles[0].splash == 0

        renpy.store.td_blacksmith_hearts = 3
        renpy.store.td_gate_reinforcement = 0
        assert td_use_blacksmith_hearts()
        assert td_blacksmith_hearts == 0 and td_gate_reinforcement == 1
        assert not td_use_blacksmith_hearts()
        assert td_blacksmith_hearts == 0 and td_gate_reinforcement == 1

        renpy.store.td_meta_gold = old_meta_gold
        renpy.store.td_meta_arrow = old_meta_arrow
        renpy.store.td_blacksmith_hearts = old_hearts
        renpy.store.td_gate_reinforcement = old_reinforcement
        renpy.store.td_heart_claimed = old_claimed
        renpy.store.td_chapter_stars = old_stars
        renpy.store.td_unlocked_chapter = old_unlocked
        renpy.store.td_seen_guides = old_seen_guides

testcase td_automatic_wave_rules:
    python:
        old_seen_guides = dict(td_seen_guides)
        td_seen_guides.pop("early_wave", None)
        wave_game = TDGame(1)
        wave_game.gold = 9999
        wave_game.build_tower("arrow")
        wave_game.start_wave()
        assert wave_game.wave == 1 and wave_game.wave_active
        wave_game.spawn_queue = []
        path, lengths, total = wave_game.path_data[0]
        old_enemy = TDEnemy(wave_game.next_id(), "ground", 1, 1, 0, path, lengths, total, 0)
        wave_game.enemies = [old_enemy]
        wave_game.update(0.01)
        assert wave_game.wave_countdown == 20.0
        assert not wave_game.wave_active and old_enemy in wave_game.enemies
        assert not wave_game.can_start_wave()

        wave_game.wave_countdown = 10.01
        wave_game.update(0.02)
        assert wave_game.guide_key == "early_wave"
        assert wave_game.guide_lines and wave_game.can_start_wave()
        assert wave_game.early_wave_practice_required
        wave_game.guide_lines = []
        wave_game.guide_key = None
        held_countdown = wave_game.wave_countdown
        wave_game.update(1.0)
        assert wave_game.wave_countdown == held_countdown

        earned_before = wave_game.gold_earned
        wave_game.wave_countdown = 10.0
        expected_reward = wave_game.early_wave_reward()
        assert expected_reward > 0 and wave_game.can_start_wave()
        wave_game.start_wave()
        assert wave_game.wave == 2 and wave_game.wave_active
        assert not wave_game.early_wave_practice_required
        assert old_enemy in wave_game.enemies
        assert wave_game.gold_earned == earned_before + expected_reward

        auto_game = TDGame(1)
        auto_game.wave = 1
        auto_game.wave_countdown = 0.01
        auto_earned = auto_game.gold_earned
        auto_game.update(0.02)
        assert auto_game.wave == 2 and auto_game.wave_active
        assert auto_game.gold_earned == auto_earned
        renpy.store.td_seen_guides.clear()
        renpy.store.td_seen_guides.update(old_seen_guides)

testcase td_chapter_limit_rules:
    python:
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        for chapter in (1, 7, 16, 18, 23, 32):
            open_game = TDGame(chapter)
            # Every authored foundation supports every tower available in the chapter.
            for site in open_game.sites:
                for kind in open_game.allowed:
                    open_game.selected_site = site.key
                    open_game.gold = open_game.build_cost(kind)
                    open_game.build_tower(kind)
                    assert site.tower is not None and site.tower.kind == kind, (chapter, site.key, kind)
                    assert open_game.gold == 0
                    site.tower = None

        frost_game = TDGame(12)
        frost_site = frost_game.sites[0]
        frost_site.tower = TDTower("barracks", frost_site, level=1)
        frost_game.sync_soldiers()
        frost_game.hero = TDHero(frost_game.next_id(), "warlord", 960, 540)
        soldier_hp = frost_game.soldiers[0].hp
        hero_hp = frost_game.hero.hp
        frost_game.update(1.0)
        assert frost_game.soldiers[0].hp == soldier_hp
        assert frost_game.hero.hp == hero_hp

        for old_substage in (4, 5):
            legacy_tutorial = TDGame(1, tutorial=True)
            legacy_tutorial.tutorial_step = 6
            legacy_tutorial.tutorial_substage = old_substage
            old_site = legacy_tutorial.sites[3]
            old_site.locked = True
            legacy_tutorial.selected_site = old_site.key
            legacy_tutorial.gold = 125
            renpy.store.td_game = legacy_tutorial
            td_restore_unrestricted_sites()
            assert legacy_tutorial.gold == 125 and not legacy_tutorial.tutorial_mode
            legacy_tutorial.select_site(old_site.key)
            legacy_tutorial.build_tower("arrow")
            assert old_site.tower is not None and legacy_tutorial.gold == 50

testcase td_stage_one_former_lock_build_visual:
    pause 0.5
    python:
        renpy.store.td_game = TDGame(1)
        td_game.clear_selection()
        td_game.game_speed = 0.0
        old_site = td_game.sites[3]
        old_site.locked = True
        td_game.gold = 75
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    assert screen "tower_defence_game"
    click pos (td_game.sites[3].x, td_game.sites[3].y)
    assert eval td_game.selected() is td_game.sites[3]
    screenshot "td_stage_one_former_lock_build" max_pixel_difference 0.001
    click "弓箭塔 75 金錢"
    assert eval td_game.sites[3].tower.kind == "arrow" and td_game.gold == 0

testcase td_level_cap_and_wave_overlap_visual:
    pause 0.8
    python:
        overlap_game = TDGame(1)
        overlap_game.sites[0].tower = TDTower("barracks", overlap_game.sites[0], level=2)
        overlap_game.sync_soldiers()
        overlap_path, overlap_lengths, overlap_total = overlap_game.path_data[0]
        overlap_enemy = TDEnemy(overlap_game.next_id(), "ground", 1, 1, 0,
            overlap_path, overlap_lengths, overlap_total, 0)
        overlap_enemy.distance = overlap_total * 0.42
        overlap_enemy.set_path_position()
        overlap_game.enemies.append(overlap_enemy)
        overlap_game.wave = 1
        overlap_game.wave_active = False
        overlap_game.wave_countdown = 9.8
        renpy.store.td_game = overlap_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_level2_cap_and_overlap_countdown" max_pixel_difference 0.02
    click pos (1700, 900)
    pause 0.15
    python:
        assert td_game.selected_site is None

testcase td_progression_rules:
    python:
        def final_queue(chapter):
            game = TDGame(chapter)
            game.gold = 99999
            game.build_tower("arrow")
            game.wave = game.max_waves - 1
            game.start_wave()
            return [kind for kind in game.spawn_queue if kind is not None]

        chapter_1 = final_queue(1)
        assert set(chapter_1) == {"ground"}
        chapter_3 = final_queue(3)
        assert "thief" in chapter_3 and "flying" in chapter_3
        chapter_4 = final_queue(4)
        assert "thief" in chapter_4 and "wolf" in chapter_4
        chapter_5 = final_queue(5)
        assert "boss_warlord" in chapter_5 and "wolf" in chapter_5
        assert "thief" not in chapter_5 and "lion" not in chapter_5
        chapter_6 = final_queue(6)
        assert "lion" in chapter_6 and "desert_scorpion" in chapter_6
        assert "wolf" not in chapter_6 and "polar_bear" not in chapter_6
        chapter_10 = final_queue(10)
        assert "boss_princess" in chapter_10 and "lion" in chapter_10
        assert "desert_scorpion" in chapter_10 and "desert_lancer" in chapter_10 and "sand_warlock" in chapter_10
        chapter_11 = final_queue(11)
        assert "polar_bear" in chapter_11 and "lion" not in chapter_11
        chapter_15 = final_queue(15)
        assert "polar_bear" in chapter_15 and "boss_shadow" in chapter_15
        chapter_16 = final_queue(16)
        assert "elf_blade" in chapter_16 and "elf_archer" in chapter_16
        assert "ground" not in chapter_16 and "flying" not in chapter_16
        assert TDEnemy.DATA["elf_blade"]["zoom"] >= 0.16
        assert TDEnemy.DATA["elf_archer"]["zoom"] >= 0.16
        assert TDEnemy.DATA["ancient_guardian"]["zoom"] >= 0.20
        assert TD_BOSS_ROSTER["shadow_general"]["zoom"] < 0.15
        chapter_20_wave_13_game = TDGame(20)
        chapter_20_wave_13_game.gold = 99999
        chapter_20_wave_13_game.build_tower("arrow")
        chapter_20_wave_13_game.wave = 12
        chapter_20_wave_13_game.start_wave()
        chapter_20_wave_13 = [kind for kind in chapter_20_wave_13_game.spawn_queue if kind is not None]
        assert chapter_20_wave_13.count("elf_sword_captain") == 1
        assert "elf_spear_captain" not in chapter_20_wave_13
        chapter_20 = final_queue(20)
        assert chapter_20[-1] == "elf_spear_captain"
        assert "elf_sword_captain" not in chapter_20
        assert chapter_20.count("elf_spear_captain") == 1
        assert "ancient_guardian" in chapter_20 and "thorn_drake" in chapter_20

        assert [TD_LEVELS[chapter]["max_waves"] for chapter in range(21, 25)] == [10, 10, 11, 12]
        orc_opening = TDGame(21)
        assert len(orc_opening.sites) == 6
        for site in orc_opening.sites:
            nearest_path = 999999.0
            for path, lengths, total in orc_opening.path_data:
                nearest_path = min(
                    nearest_path,
                    td_closest_path_distance(path, lengths, site.x, site.y)[0])
            assert nearest_path >= orc_opening.level["site_path_clearance"], (
                site.index, site.x, site.y, nearest_path)
        orc_opening.gold = 99999
        orc_opening.build_tower("arrow")
        orc_opening.start_wave()
        first_orc_wave = [kind for kind in orc_opening.spawn_queue if kind is not None]
        assert set(first_orc_wave) == {"orc_raider"}

        rare_air_waves = []
        for target_wave in range(1, 11):
            orc_wave = TDGame(21)
            orc_wave.gold = 99999
            orc_wave.build_tower("arrow")
            orc_wave.wave = target_wave - 1
            orc_wave.start_wave()
            kinds = [kind for kind in orc_wave.spawn_queue if kind is not None]
            if "flying" in kinds:
                rare_air_waves.append(target_wave)
        assert rare_air_waves == [5, 9]

        elf_pose_game = TDGame(20)
        elf_pose_path, elf_pose_lengths, elf_pose_total = elf_pose_game.path_data[0]
        sword_captain = TDEnemy(elf_pose_game.next_id(), "elf_sword_captain", 8, 20, 0,
            elf_pose_path, elf_pose_lengths, elf_pose_total, 0)
        spear_captain = TDEnemy(elf_pose_game.next_id(), "elf_spear_captain", 8, 20, 0,
            elf_pose_path, elf_pose_lengths, elf_pose_total, 0)
        sword_captain.attack_anim = 0.30
        spear_captain.attack_anim = 0.30
        assert sword_captain.render_image == "td_elf_sword_captain_attack_1"
        assert spear_captain.render_image == "td_elf_spear_captain_attack_1"
        sword_captain.attack_anim = 0.10
        spear_captain.attack_anim = 0.10
        assert sword_captain.render_image == "td_elf_sword_captain_attack_2"
        assert spear_captain.render_image == "td_elf_spear_captain_attack_2"
        sword_captain.attack_anim = 0.0
        spear_captain.attack_anim = 0.0
        assert sword_captain.render_image == "td_story_elf_sword_captain"
        assert spear_captain.render_image == "td_story_elf_spear_captain"

        late_maps = [TD_LEVELS[chapter]["map"] for chapter in range(6, 21)]
        assert len(late_maps) == len(set(late_maps))
        assert len(TD_LEVELS[8]["paths"]) == 2 and len(TD_LEVELS[9]["paths"]) == 3
        assert len(TD_LEVELS[12]["paths"]) == 2 and len(TD_LEVELS[15]["paths"]) == 3
        assert [len(TD_LEVELS[chapter]["paths"]) for chapter in range(16, 21)] == [1, 2, 3, 2, 3]

        escorted_boss_game = TDGame(10)
        escorted_boss_game.gold = 99999
        escorted_boss_game.build_tower("arrow")
        escorted_boss_game.wave = escorted_boss_game.max_waves - 1
        escorted_boss_game.start_wave()
        last_break = max(index for index, kind in enumerate(escorted_boss_game.spawn_queue) if kind is None)
        boss_index = escorted_boss_game.spawn_queue.index("boss_princess")
        assert boss_index > last_break
        assert len([kind for kind in escorted_boss_game.spawn_queue[last_break + 1:] if kind is not None]) >= 2

        wolf_game = TDGame(5)
        wolf_game.gold = 99999
        wolf_game.build_tower("arrow")
        wolf_game.wave = 4
        wolf_game.start_wave()
        assert wolf_game.spawn_queue.count("wolf") == 8

        speeds = [data["speed"] for data in TDEnemy.DATA.values()]
        duplicate_speeds = []
        for checked_speed in speeds:
            if speeds.count(checked_speed) > 1 and checked_speed not in duplicate_speeds:
                duplicate_speeds.append(checked_speed)
        duplicate_speeds.sort()
        assert len(speeds) == len(set(speeds)), (
            "Every enemy type needs its own base speed: %r" % duplicate_speeds)
        assert TDEnemy.DATA["ground"]["speed"] < TDEnemy.DATA["sword"]["speed"]
        assert TDEnemy.DATA["flying"]["name"] == "赤翼飛龍"
        assert TDEnemy.DATA["thorn_drake"]["flying"]

        warning_game = TDGame(3)
        warning_game.wave_active = True
        warning_game.spawn_queue = ["thief"]
        warning_game.spawn_timer = 0.0
        warning_game.update(0.01)
        assert warning_game.current_guide_line()["speaker"] == "圖紙竊賊"
        assert not warning_game.enemies and warning_game.spawn_queue == ["thief"]
        warning_game.guide_lines = []
        warning_game.update(0.11)
        assert warning_game.enemies[0].kind == "thief"

        sweep_game = TDGame(5)
        sweep_tower = TDTower("barracks", sweep_game.sites[0], level=3)
        sweep_game.sites[0].tower = sweep_tower
        sweep_game.sync_soldiers()
        sweep_path, sweep_lengths, sweep_total = sweep_game.path_data[0]
        sweep_boss = TDEnemy(sweep_game.next_id(), "boss_warlord", 5, 5, 0,
            sweep_path, sweep_lengths, sweep_total, 0)
        sweep_boss.x = sweep_game.soldiers[0].x
        sweep_boss.y = sweep_game.soldiers[0].y
        for sweep_soldier in sweep_game.soldiers:
            sweep_soldier.x = sweep_boss.x + sweep_soldier.index * 8
            sweep_soldier.y = sweep_boss.y
            sweep_soldier.target_uid = sweep_boss.uid
        sweep_boss.blocker_uid = sweep_game.soldiers[0].uid
        sweep_boss.attack_cd = 0.0
        sweep_boss.update(sweep_game, 0.01)
        assert all(soldier.hp < soldier.max_hp for soldier in sweep_game.soldiers)
        assert sweep_boss.damage * 3 >= sweep_game.soldiers[0].max_hp
        sweep_distance = sweep_boss.distance
        sweep_boss.update(sweep_game, 0.5)
        assert sweep_boss.distance > sweep_distance
        assert sweep_boss.blocker_uid is None

testcase td_orc_campaign_rules:
    python:
        assert TD_LAST_CHAPTER >= 30
        assert len(TD_LEVELS[25]["sites"]) == 1
        assert TD_LEVELS[25]["max_waves"] == 1
        assert TD_LEVELS[25]["start_gold"] == 200
        assert [len(TD_LEVELS[chapter]["paths"]) for chapter in range(21, 26)] == [1, 2, 3, 2, 1]
        assert len(set(TD_LEVELS[chapter]["map"] for chapter in range(21, 26))) == 5
        site_counts = {
            chapter: (len(TDGame(chapter).sites), len(TD_LEVELS[chapter]["sites"]))
            for chapter in range(21, 26)
        }
        assert all(actual == configured for actual, configured in site_counts.values()), (
            "No generated build site may overlap an enemy road: %r" % site_counts)

        report_a, report_b = td_map_report_lines(25)
        assert "冷藍黎明" in report_a
        assert "一條主路" in report_b and "1 處" in report_b

        td_recruited_bosses["warlord"] = True
        renpy.store.td_selected_boss = "warlord"
        finale = TDGame(25)
        assert finale.gold == 200
        assert finale.max_waves == 1
        assert len(finale.paths) == 1
        assert finale.paths[0][0][1] == finale.paths[0][-1][1]
        assert len(finale.sites) == 1
        assert (finale.sites[0].x, finale.sites[0].y) == (960, 238)
        assert finale.hero is not None and finale.hero.boss_key == "shadow_general"
        assert finale.hero_autonomous
        waiting_position = (finale.hero.x, finale.hero.y)
        gate_x, gate_y = finale.paths[0][-1]
        assert waiting_position == (gate_x - 70, gate_y + 100)
        finale.hero.command(300, 300, finale)
        assert (finale.hero.dest_x, finale.hero.dest_y) == waiting_position
        assert finale.orc_allies == []
        finale.build_tower("barracks")
        assert finale.soldiers
        fallen_soldier = finale.soldiers.pop(0)
        fallen_wait = finale.queue_soldier_respawn(fallen_soldier)
        assert 0.0 < fallen_wait < 30.0
        finale.sync_soldiers(fallen_wait + 0.1)
        finale.sync_soldiers(0.01)
        respawned_indexes = [soldier.index for soldier in finale.soldiers]
        assert fallen_soldier.index in respawned_indexes
        injured_game = TDGame(25)
        injured_game.hero.hp = 0.0
        injured_game.hero.update(injured_game, 0.01)
        assert not injured_game.hero.alive and injured_game.hero.respawn_timer == 0.0
        injured_game.hero.update(injured_game, 300.0)
        assert not injured_game.hero.alive and injured_game.hero.hp == 0.0
        finale.start_wave()
        assert [kind for kind in finale.spawn_queue if kind is not None] == ["boss_possessed_emperor"]
        finale.guide_lines = []
        finale.update(0.2)
        assert finale.finale_phase == "orc"
        assert finale.finale_orc_wave == 1
        assert len(finale.orc_allies) == 5
        assert all(abs(ally.strike_ratio - (0.01 / 5.0)) < 0.00001
            for ally in finale.orc_allies)
        for finale_tick in range(5000):
            phase_before_tick = finale.finale_phase
            finale.update(0.025)
            if phase_before_tick in ("waiting", "orc"):
                assert (finale.hero.x, finale.hero.y) == waiting_position
            if finale.boss_story_pending:
                break
        assert finale.boss_story_pending, (
            finale.wave, finale.wave_active, finale.game_over, finale.gate_hp,
            [(enemy.kind, enemy.progress(), enemy.hp) for enemy in finale.enemies],
            len(finale.spawn_queue), finale.message)
        assert finale.boss_story_key == "possessed_emperor"
        assert finale.finale_phase == "pre_duel_story"
        assert finale.boss_story_index == 0
        assert finale.finale_orc_wave == 3 and finale.finale_orc_spawned == 16
        assert sorted(set(ally.max_hp for ally in finale.orc_allies)) == [370.0, 430.0, 555.0, 925.0]
        assert finale.finale_protagonist is None
        assert not finale.hero.alive
        assert (finale.hero.x, finale.hero.y) != waiting_position
        wounded_position = (finale.hero.x, finale.hero.y)
        finale.hero.update(finale, 300.0)
        assert not finale.hero.alive
        assert (finale.hero.x, finale.hero.y) == wounded_position
        assert finale.boss_story_text_revealed

        batch_game = TDGame(25)
        batch_game.finale_phase = "orc"
        batch_game.spawn_chapter25_orc_wave()
        first_pair = list(batch_game.orc_allies)
        batch_game.chapter25_emperor_attacked(first_pair)
        assert batch_game.finale_orc_wave == 1
        batch_game.chapter25_emperor_attacked(first_pair)
        assert batch_game.finale_orc_wave == 2 and len(batch_game.orc_allies) == 11
        assert all(abs(ally.strike_ratio - (0.02 / 6.0)) < 0.00001
            for ally in batch_game.orc_allies[5:])
        batch_game.chapter25_emperor_attacked(first_pair)
        batch_game.chapter25_emperor_attacked(first_pair)
        assert batch_game.finale_orc_wave == 3 and len(batch_game.orc_allies) == 16
        assert all(abs(ally.strike_ratio - (0.03 / 5.0)) < 0.00001
            for ally in batch_game.orc_allies[11:])

        damage_budget_game = TDGame(25)
        budget_path, budget_lengths, budget_total = damage_budget_game.path_data[0]
        budget_emperor = TDEnemy(damage_budget_game.next_id(), "boss_possessed_emperor",
            1, 25, 0, budget_path, budget_lengths, budget_total, 0)
        for batch_number, batch_size in ((1, 5), (2, 6), (3, 5)):
            before_batch = budget_emperor.hp
            share = (batch_number * 0.01) / float(batch_size)
            for strike in range(batch_size):
                damage_budget_game.apply_chapter25_orc_batch_damage(
                    budget_emperor, batch_number, share)
            assert abs((before_batch - budget_emperor.hp) -
                budget_emperor.max_hp * batch_number * 0.01) < 0.001
            assert damage_budget_game.apply_chapter25_orc_batch_damage(
                budget_emperor, batch_number, share) == 0.0

        stop_game = TDGame(25)
        stop_path, stop_lengths, stop_total = stop_game.path_data[0]
        stop_boss = TDEnemy(stop_game.next_id(), "boss_possessed_emperor", 1, 25, 0,
            stop_path, stop_lengths, stop_total, 0)
        stop_ally = TDOrcAlly(stop_game.next_id(), 0, stop_boss.x + 52, stop_boss.y)
        stop_ally.x, stop_ally.y = stop_boss.x + 52, stop_boss.y
        stop_game.enemies.append(stop_boss)
        stop_game.orc_allies.append(stop_ally)
        stop_boss.blocker_uid = stop_ally.uid
        stop_ally.target_uid = stop_boss.uid
        stop_boss.attack_cd = 1.0
        stopped_at = stop_boss.distance
        stop_boss.update(stop_game, 0.25)
        assert abs(stop_boss.distance - stopped_at) < 0.001

        assert not td_boss_allowed_in_chapter("warlord", 5)
        assert not td_boss_allowed_in_chapter("desert_princess", 10)
        assert not td_boss_allowed_in_chapter("shadow_general", 15)
        assert not td_boss_allowed_in_chapter("crown_prince", 25)
        assert td_boss_allowed_in_chapter("crown_prince", 30)
        assert td_boss_allowed_in_chapter("warlord", 25)

        old_recruited = dict(td_recruited_bosses)
        old_selected = td_selected_boss
        old_unlocked = td_boss_barracks_unlocked
        old_slots = list(td_barracks_boss_slots)
        try:
            renpy.store.td_recruited_bosses["warlord"] = True
            renpy.store.td_recruited_bosses["desert_princess"] = True
            renpy.store.td_selected_boss = "desert_princess"
            renpy.store.td_boss_barracks_unlocked = True
            renpy.store.td_barracks_boss_slots = ["warlord", None, None]
            td_chapter_stars[25] = 3
            renpy.store.td_meta_barracks = 8
            td_level4_tower_unlocks["barracks"] = 23

            garrison_game = TDGame(21)
            garrison_game.gold = 9999
            garrison_game.build_tower("barracks")
            assert garrison_game.sites[0].tower.garrison_key == "warlord"
            assert not garrison_game.garrison_heroes
            assert len(garrison_game.soldiers) == 3
            garrison_game.sites[0].tower.level = 4
            garrison_game.sync_soldiers()
            garrison_game.sync_garrison_heroes()
            assert len(garrison_game.garrison_heroes) == 1
            assert len(garrison_game.soldiers) == 3

            td_assign_barracks_boss(1, "desert_princess")
            assert td_barracks_boss_slots[1] == "desert_princess"
            assert td_selected_boss != "desert_princess"
            assert len([key for key in td_barracks_boss_slots if key == "desert_princess"]) == 1

            duel_game = TDGame(25)
            path, lengths, total = duel_game.path_data[0]
            emperor = TDEnemy(duel_game.next_id(), "boss_possessed_emperor", 1, 25, 0,
                path, lengths, total, 0)
            duel_game.enemies.append(emperor)
            before_hit = emperor.hp
            dealt = emperor.apply_damage(emperor.max_hp)
            assert abs(dealt - emperor.max_hp * 0.01) < 0.001
            assert abs(emperor.hp - (before_hit - emperor.max_hp * 0.01)) < 0.001
            old_shadow_level = td_boss_levels.get("shadow_general", 1)
            td_boss_levels["shadow_general"] = 1
            level_one_shadow = TDHero(duel_game.next_id(), "shadow_general", 900, 540)
            level_one_before = emperor.hp
            level_one_damage = emperor.apply_chapter25_hero_damage(
                level_one_shadow.chapter25_strike_ratio())
            assert abs(level_one_damage - emperor.max_hp * 0.04) < 0.001
            td_boss_levels["shadow_general"] = 100
            assert abs(level_one_shadow.chapter25_strike_ratio() - 0.10) < 0.00001
            td_boss_levels["shadow_general"] = old_shadow_level
            emperor.distance = emperor.total * 0.82
            emperor.set_path_position()
            duel_game.finale_phase = "approach"
            duel_game.trigger_final_duel(emperor)
            assert duel_game.boss_story_pending
            assert duel_game.finale_phase == "pre_duel_story"
            assert duel_game.boss_story_index == 0
            assert duel_game.finale_protagonist is None
            for pre_duel_line in range(11):
                duel_game.advance_boss_story()
            assert duel_game.boss_story_pending
            assert duel_game.boss_story_index == 11
            assert duel_game.finale_protagonist is None
            duel_game.advance_boss_story()
            assert not duel_game.boss_story_pending
            assert duel_game.boss_story_index == 12
            assert duel_game.finale_protagonist is not None
            assert duel_game.finale_phase == "hero_entry"
            for duel_tick in range(1200):
                emperor.update(duel_game, 0.025)
                duel_game.update_chapter25_finale(0.025)
                if duel_game.boss_story_pending:
                    break
            assert duel_game.boss_story_pending
            assert duel_game.boss_story_key == "possessed_emperor"
            assert duel_game.boss_story_index == 12
            assert duel_game.finale_phase == "complete"
            assert 0.20 <= duel_game.finale_protagonist.hp / duel_game.finale_protagonist.max_hp <= 0.40
            assert duel_game.finale_protagonist.duel_strikes == 24
            assert "父皇，可以放心了" in " ".join(
                line["text"] for line in TD_BOSS_STORIES["possessed_emperor"])
        finally:
            renpy.store.td_recruited_bosses.clear()
            renpy.store.td_recruited_bosses.update(old_recruited)
            renpy.store.td_selected_boss = old_selected
            renpy.store.td_boss_barracks_unlocked = old_unlocked
            renpy.store.td_barracks_boss_slots = old_slots
        assert td_story_display_title("第五章落幕・被謊言蒙蔽的刀") == "落幕・被謊言蒙蔽的刀"

        star_game = TDGame(1)
        star_game.gold = star_game.level["star_gold"]
        assert star_game.calculate_stars() == 3
        star_game.gate_hp -= 1
        assert star_game.calculate_stars() == 2

        old_seal = td_overlord_seal_unlocked
        old_prologue_seen = td_prologue_seen
        old_replay_stars = dict(td_chapter_stars)
        old_replay_unlocked = td_unlocked_chapter
        renpy.store.td_overlord_seal_unlocked = False
        renpy.store.td_prologue_seen = False
        renpy.store.td_chapter_stars = {1: 2}
        renpy.store.td_unlocked_chapter = 2
        assert not td_can_enter_chapter(1)
        renpy.store.td_overlord_seal_unlocked = True
        assert td_can_enter_chapter(1)
        renpy.store.td_overlord_seal_unlocked = old_seal
        renpy.store.td_prologue_seen = old_prologue_seen
        renpy.store.td_chapter_stars = old_replay_stars
        renpy.store.td_unlocked_chapter = old_replay_unlocked

        thief_game = TDGame(3)
        assert TDEnemy.DATA["thief"]["hp"] == 216
        assert TDEnemy.DATA["thief"]["speed"] == 186
        thief_path, thief_lengths, thief_total = thief_game.path_data[0]
        chapter_3_thief = TDEnemy(1, "thief", 7, 3, 0,
            thief_path, thief_lengths, thief_total, 0)
        chapter_4_thief = TDEnemy(2, "thief", 8, 4, 0,
            thief_path, thief_lengths, thief_total, 0)
        chapter_23_thief = TDEnemy(3, "thief", 12, 23, 0,
            thief_path, thief_lengths, thief_total, 0)
        expected_thief_speed = ((186 + 7 * 0.75) * 0.8) * 0.83
        assert abs(chapter_3_thief.speed - expected_thief_speed) < 0.00001
        assert abs(chapter_4_thief.speed - expected_thief_speed * TD_LEVELS[4]["world_scale"]) < 0.00001
        assert abs(chapter_23_thief.speed - expected_thief_speed) < 0.00001
        arrow_level_2 = TDTower("arrow", thief_game.sites[0], level=2)
        arrow_level_3 = TDTower("arrow", thief_game.sites[1], level=3)
        arrow_level_3.specialization = "triple"
        assert abs(arrow_level_2.cooldown_time() - arrow_level_3.cooldown_time()) < 0.00001
        assert thief_game.thief_chest_status()[0].endswith("尚未獲得")
        thief_game.thief_killed = True
        assert "已掉落" in thief_game.thief_chest_status()[0]
        thief_game.thief_loot_collected = True
        assert thief_game.thief_chest_status()[0].endswith("已獲得")

        guide_game = TDGame(4)
        assert guide_game.open_guide("magic_unlock", force=True)
        assert guide_game.current_guide_line()["speaker"] == "司天法師・青璃"
        guide_game.guide_text_revealed = False
        renpy.store.td_game = guide_game
        td_guide_dialogue_click()
        assert guide_game.guide_index == 1

        magic_game = TDGame(5)
        magic_game.sites[0].tower = TDTower("magic", magic_game.sites[0], level=3)
        magic_game.sites[1].tower = TDTower("magic", magic_game.sites[1], level=1)
        assert abs(magic_game.hero_magic_multiplier() - 1.4) < 0.00001

        loot_3 = TDLoot(1, 0, 0, 3)
        loot_4 = TDLoot(2, 0, 0, 4)
        assert loot_3.blueprint == "magic" and loot_4.blueprint == "cannon"

        td_recruited_bosses["warlord"] = True
        renpy.store.td_selected_boss = "warlord"
        hero_game = TDGame(6)
        assert hero_game.hero is not None
        hero_game.sites[0].tower = TDTower("magic", hero_game.sites[0], level=2)
        hero_game.hero.update(hero_game, 0.01)
        assert abs(hero_game.hero.defense_multiplier - 1.2) < 0.00001
        hero_game.hero.hp = 0
        hero_game.hero.update(hero_game, 0.01)
        assert not hero_game.hero.alive and hero_game.hero.respawn_timer > 29.9
        hero_game.hero.update(hero_game, 15.0)
        assert not hero_game.hero.alive
        hero_game.hero.update(hero_game, 15.1)
        assert hero_game.hero.alive and hero_game.hero.hp == hero_game.hero.max_hp

        old_elf_support = td_elf_princess_recruited
        old_pen_equipped = td_equipped_rewards.get("yanwang_pen", False)
        renpy.store.td_elf_princess_recruited = True
        td_equipped_rewards["yanwang_pen"] = False
        unequipped_support_game = TDGame(20)
        assert unequipped_support_game.support is None
        td_equipped_rewards["yanwang_pen"] = True
        support_game = TDGame(20)
        assert support_game.support is not None
        support_game.sites[0].tower = TDTower("barracks", support_game.sites[0], level=2)
        support_game.sync_soldiers()
        support_soldier = support_game.soldiers[0]
        support_soldier.hp -= 30
        support_hp = support_soldier.hp
        support_game.support.update(support_game, 1.0)
        assert support_soldier.hp > support_hp
        support_soldier.target_uid = 99999
        busy_hp = support_soldier.hp
        support_game.support.update(support_game, 1.0)
        assert support_soldier.hp == busy_hp

        aura_game = TDGame(20)
        aura_game.hero = TDHero(aura_game.next_id(), "shadow_general", 700, 520)
        aura_path, aura_lengths, aura_total = aura_game.path_data[0]
        aura_ground = TDEnemy(aura_game.next_id(), "elf_blade", 1, 20, 0,
            aura_path, aura_lengths, aura_total, 0)
        aura_air = TDEnemy(aura_game.next_id(), "thorn_drake", 1, 20, 0,
            aura_path, aura_lengths, aura_total, 0)
        aura_ground.x, aura_ground.y = 850, 520
        aura_air.x, aura_air.y = 900, 520
        aura_game.enemies = [aura_ground, aura_air]
        ground_hp, air_hp = aura_ground.hp, aura_air.hp
        aura_damage = aura_game.hero.damage(aura_game)
        aura_targets = aura_game.hero.unleash_shadow_sword_aura(aura_game, aura_ground, aura_damage)
        assert aura_ground in aura_targets and aura_ground.hp < ground_hp
        assert aura_air not in aura_targets and aura_air.hp == air_hp
        # Even if a future flying unit becomes blockable, Yàn-Rèn must never
        # acquire it as a melee target.
        aura_air.blockable = True
        aura_game.enemies = [aura_air]
        aura_game.hero.release_target(aura_game)
        assert aura_game.hero.acquire_targets(aura_game) == (None, None)
        assert abs(TD_BOSS_ROSTER["shadow_general"]["damage_factor"] /
            TD_BOSS_ROSTER["desert_princess"]["damage_factor"] - 2.5) < 0.00001
        td_equipped_rewards["yanwang_pen"] = old_pen_equipped
        renpy.store.td_elf_princess_recruited = old_elf_support

        old_migration_stars = dict(td_chapter_stars)
        old_migration_unlock = td_unlocked_chapter
        renpy.store.td_chapter_stars = {15: 3}
        renpy.store.td_unlocked_chapter = 15
        td_migrate_save()
        assert td_unlocked_chapter == 16
        renpy.store.td_chapter_stars = old_migration_stars
        renpy.store.td_unlocked_chapter = old_migration_unlock

        story_game = TDGame(5)
        path, lengths, total = story_game.path_data[0]
        boss_enemy = TDEnemy(story_game.next_id(), "boss_warlord", story_game.max_waves,
            5, 0, path, lengths, total, 0)
        boss_enemy.hp = 0
        story_game.enemies.append(boss_enemy)
        story_game.update(0.01)
        assert story_game.boss_story_pending and story_game.boss_story_key == "warlord"
        assert story_game.boss_story_index == 0
        assert story_game.current_boss_story_line()["image"] == "td_story_warlord_stern"
        story_game.boss_story_index = 5
        assert story_game.current_boss_story_line()["image"] == "td_story_warlord_remorse"
        story_game.boss_story_index = len(story_game.boss_story_lines()) - 1
        assert story_game.current_boss_story_line()["speaker"] == "？？？"

        shadow_game = TDGame(15)
        shadow_path, shadow_lengths, shadow_total = shadow_game.path_data[0]
        shadow_enemy = TDEnemy(shadow_game.next_id(), "boss_shadow", shadow_game.max_waves,
            15, 0, shadow_path, shadow_lengths, shadow_total, 0)
        shadow_enemy.hp = 0
        shadow_game.enemies.append(shadow_enemy)
        shadow_game.update(0.01)
        assert shadow_game.boss_story_pending and shadow_game.boss_story_key == "shadow_general"
        assert len(shadow_game.boss_story_lines()) == 15
        assert shadow_game.boss_story_lines()[-1]["image"] == "td_story_enemy_calm"

        breach_game = TDGame(15)
        breach_path, breach_lengths, breach_total = breach_game.path_data[0]
        breach_boss = TDEnemy(breach_game.next_id(), "boss_shadow", breach_game.max_waves,
            15, 0, breach_path, breach_lengths, breach_total, 0)
        breach_boss.distance = breach_total - 0.1
        breach_boss.set_path_position()
        breach_game.enemies.append(breach_boss)
        breach_game.wave = breach_game.max_waves
        breach_game.wave_active = True
        breach_game.update(0.1)
        assert breach_game.game_over and breach_game.gate_hp == 0
        assert breach_game.boss_breached_gate

testcase td_finale_straight_road_visual:
    pause 0.8
    python:
        old_recruited = dict(td_recruited_bosses)
        old_selected = td_selected_boss
        td_recruited_bosses["warlord"] = True
        renpy.store.td_selected_boss = "warlord"
        finale_visual = TDGame(25)
        finale_visual.build_tower("arrow")
        finale_visual.guide_lines = []
        finale_visual.start_wave()
        finale_visual.guide_lines = []
        finale_visual.update(0.2)
        finale_visual.game_speed = 0.0
        renpy.store.td_game = finale_visual
        renpy.hide_screen("td_title_menu")
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.5
    assert screen "tower_defence_game"
    screenshot "td_finale_straight_road" max_pixel_difference 0.02
    python:
        finale_visual.clear_selection()
        for injury_tick in range(5000):
            finale_visual.update(0.025)
            if not finale_visual.hero.alive:
                break
        assert not finale_visual.hero.alive
        assert finale_visual.hero.respawn_timer == 0.0
        finale_visual.effects = []
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_finale_shadow_wounded_chinese" max_pixel_difference 0.001
    python:
        renpy.change_language("english")
    pause 0.2
    python:
        renpy.store.td_game = finale_visual
        renpy.hide_screen("td_title_menu")
        renpy.show_screen("tower_defence_game")
        assert td_l10n("重傷") == "Wounded"
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_finale_shadow_wounded_english" max_pixel_difference 0.001
    python:
        td_recruited_bosses.clear()
        td_recruited_bosses.update(old_recruited)
        renpy.store.td_selected_boss = old_selected

testcase td_engineering_old_battle_state_migration:
    python:
        td_chapter_stars[25] = 3
        renpy.store.td_meta_barracks = 8
        td_level4_tower_unlocks["barracks"] = 23
        td_recruited_bosses["warlord"] = True
        renpy.store.td_selected_boss = None
        legacy_engineering = TDGame(26)
        kept_x, kept_y = (840, 309)
        retired_x, retired_y = TD_RETIRED_BUILD_SITES[26][0]
        legacy_kept = TDBuildSite(1, kept_x, kept_y)
        legacy_retired = TDBuildSite(0, retired_x, retired_y)
        legacy_kept.tower = TDTower("barracks", legacy_kept, level=4)
        legacy_kept.tower.garrison_key = "warlord"
        legacy_kept.tower.garrison_slot = 0
        legacy_kept.tower.rally_x = kept_x - legacy_kept.tower.attack_range()
        legacy_kept.tower.rally_y = kept_y
        legacy_retired.tower = TDTower("barracks", legacy_retired, level=4)
        legacy_engineering.sites = [legacy_kept, legacy_retired]
        legacy_engineering.sync_soldiers()
        legacy_engineering.sync_garrison_heroes()
        for saved_guard in legacy_engineering.soldiers:
            if saved_guard.tower is legacy_kept.tower and saved_guard.index == 1:
                kept_guard = saved_guard
        kept_guard.hp = kept_guard.max_hp * 0.4
        kept_guard_hp = kept_guard.hp
        kept_commander = legacy_engineering.garrison_heroes[0]
        kept_commander.hp = kept_commander.max_hp * 0.4
        kept_commander_hp = kept_commander.hp
        legacy_live_guards = []
        for saved_guard in legacy_engineering.soldiers:
            if not (saved_guard.tower is legacy_kept.tower and saved_guard.index == 0):
                legacy_live_guards.append(saved_guard)
        legacy_engineering.soldiers = legacy_live_guards
        legacy_engineering.soldier_respawns = {(legacy_kept.key, 0): 1.75}
        legacy_engineering.site_geometry_revision = 8
        legacy_engineering.gold = 1000
        expected_refund = legacy_retired.tower.build_cost()
        refund_probe = TDTower("barracks", legacy_retired)
        for upgrade_level in range(1, 4):
            refund_probe.level = upgrade_level
            expected_refund += refund_probe.upgrade_cost()
        renpy.store.td_game = legacy_engineering
        assert td_refresh_loaded_site_geometry()
        assert (legacy_kept.tower.x, legacy_kept.tower.y) == (846, 306)
        assert math.hypot(legacy_kept.tower.rally_x - 846, legacy_kept.tower.rally_y - 306) <= legacy_kept.tower.attack_range() + 0.001
        assert td_game.site_geometry_revision == 10
        assert td_game.soldier_respawns == {("site_0", 0): 1.75}
        assert len(td_game.soldiers) == 2
        assert kept_guard in td_game.soldiers and kept_guard.hp == kept_guard_hp
        assert td_game.garrison_heroes[0] is kept_commander
        assert kept_commander.garrison_site_key == "site_0"
        assert kept_commander.hp == kept_commander_hp
        assert td_game.gold == 1000 + expected_refund
        assert not td_refresh_loaded_site_geometry()
        assert td_game.gold == 1000 + expected_refund

testcase td_corrected_chapter_25_30_save_migration:
    python:
        old_game = td_game
        try:
            migrated_25 = TDGame(25)
            migrated_25.hero_autonomous = False
            migrated_25.hero_selected = True
            migrated_25.ensure_chapter25_finale_state()
            assert migrated_25.hero_autonomous and not migrated_25.hero_selected
            migrated_25.site_geometry_revision = 0
            migrated_25.route_geometry_revision = 0
            migrated_25.sites = [TDBuildSite(index, x, y)
                for index, (x, y) in enumerate(((603, 310), (1435, 252), (907, 803)))]
            preserved_25_tower = TDTower("arrow", migrated_25.sites[0])
            migrated_25.sites[0].tower = preserved_25_tower
            renpy.store.td_game = migrated_25
            assert td_refresh_loaded_route_geometry()
            assert td_refresh_loaded_site_geometry()
            assert len(td_game.sites) == 1
            assert td_game.sites[0].tower is preserved_25_tower
            assert (td_game.sites[0].x, td_game.sites[0].y) == (960, 238)
            assert (preserved_25_tower.x, preserved_25_tower.y) == (960, 238)

            migrated_26 = TDGame(26)
            old_path = [(35, 565), (330, 565), (560, 510), (690, 405),
                (875, 430), (1035, 585), (1190, 660), (1450, 630),
                (1640, 560), (1810, 530)]
            old_lengths, old_total = td_path_lengths(old_path)
            advancing = TDEnemy(migrated_26.next_id(), "vampire_guard", 1, 26,
                0, old_path, old_lengths, old_total, -1)
            advancing.distance = old_total * 0.6
            advancing.lane_offset = -34
            advancing.set_path_position()
            migrated_26.enemies = [advancing]
            migrated_26.route_geometry_revision = 6
            renpy.store.td_game = migrated_26
            assert td_refresh_loaded_route_geometry() and not td_refresh_loaded_route_geometry()
            assert abs(advancing.progress() - 0.6) < 0.0001 and advancing.lane_offset == -18
            assert advancing.path == TD_LEVELS[26]["paths"][0] and advancing.path[-1] == (1719, 598)

            migrated_30 = TDGame(30)
            migrated_30.site_geometry_revision = 0
            migrated_30.route_geometry_revision = 0
            migrated_30.sites = [TDBuildSite(0, 1018, 216)]
            preserved_30_tower = TDTower("magic", migrated_30.sites[0])
            migrated_30.sites[0].tower = preserved_30_tower
            renpy.store.td_game = migrated_30
            assert td_refresh_loaded_route_geometry()
            assert td_refresh_loaded_site_geometry()
            assert len(td_game.paths) == 3
            assert len(td_game.sites) == 7
            assert td_game.gold > migrated_30.level["start_gold"]
            assert preserved_30_tower not in [site.tower for site in td_game.sites]
        finally:
            renpy.store.td_game = old_game

testcase td_chapter_menu_navigation_limits:
    python:
        old_unlocked_chapter = td_unlocked_chapter
        old_menu_page = td_chapter_menu_page
        renpy.store.td_unlocked_chapter = 11
        renpy.store.td_chapter_menu_page = 3
        assert td_campaign_available_arc_count() == 3
        renpy.show_screen("td_chapter_menu")
        renpy.restart_interaction()
    pause 0.5
    screenshot "td_chapter_menu_navigation_limits" max_pixel_difference 0.001
    click pos (1645, 560)
    pause 0.1
    python:
        assert td_chapter_menu_page == 3
        renpy.store.td_chapter_menu_page = 1
        renpy.restart_interaction()
    pause 0.1
    screenshot "td_chapter_menu_first_page_limit" max_pixel_difference 0.001
    click pos (274, 560)
    pause 0.1
    python:
        assert td_chapter_menu_page == 1
    python:
        renpy.hide_screen("td_chapter_menu")
        renpy.store.td_unlocked_chapter = old_unlocked_chapter
        renpy.store.td_chapter_menu_page = old_menu_page

testcase td_chapter_prologue_returns_to_chapter_menu:
    run MainMenu(confirm=False)
    python:
        renpy.hide_screen("tower_defence_game")
        renpy.hide_screen("td_story_scene")
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_chapter_menu_page = 1
        renpy.store.td_unlocked_chapter = max(td_unlocked_chapter, 1)
        renpy.store.td_game = None
        renpy.store.td_arc_prologues_seen[1] = False
        renpy.show_screen("td_chapter_menu")
        renpy.restart_interaction()
    pause 0.3
    click pos (960, 130)
    pause 0.2
    assert screen "td_story_scene"
    # Nine lines, with one click to reveal and one to advance each line.
    click pos (960, 520) repeat 18 timeout 12.0
    pause 0.5
    assert screen "td_chapter_menu"
    assert eval "td_game is None"
    python:
        # call_in_new_context can retain the just-returned screen for one test
        # frame during a long suite; clear that renderer-only residue.
        renpy.hide_screen("td_story_scene")
        renpy.restart_interaction()
    pause 0.1
    assert not screen "td_story_scene"

testcase td_first_chapter_menu_tutorial_visual:
    python:
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = False
        renpy.store.td_first_chapter_menu_tutorial_stage = 1
        renpy.store.td_chapter_menu_page = 1
        renpy.show_screen("td_chapter_menu")
        renpy.restart_interaction()
    pause 0.4
    assert screen "td_chapter_menu"
    screenshot "td_first_chapter_prologue_spotlight" max_pixel_difference 0.001
    $ td_finish_first_chapter_prologue_tutorial()
    pause 0.3
    screenshot "td_first_chapter_stage_spotlight" max_pixel_difference 0.001
    python:
        assert td_first_chapter_menu_tutorial_stage == 2
        td_finish_first_chapter_stage_tutorial()
        assert td_first_chapter_menu_tutorial_stage == 0
        renpy.hide_screen("td_chapter_menu")

testcase td_orc_border_six_sites_visual:
    pause 0.5
    python:
        orc_site_game = TDGame(21)
        orc_site_game.clear_selection()
        orc_site_game.game_speed = 0.0
        renpy.store.td_game = orc_site_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_orc_border_six_sites" max_pixel_difference 0.001

testcase td_endless_frontier_unique_map_visual:
    pause 0.5
    python:
        endless_visual_game = TDGame(15, endless=True)
        endless_visual_game.clear_selection()
        endless_visual_game.game_speed = 0.0
        assert endless_visual_game.map_image == "td_map_endless_frontier"
        assert len(endless_visual_game.paths) == 3
        assert len(endless_visual_game.sites) == 12
        renpy.store.td_game = endless_visual_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_endless_frontier_unique_map" max_pixel_difference 0.001

testcase td_controllable_hero_start_highlight_visual:
    pause 0.5
    python:
        renpy.store.td_recruited_bosses = {"warlord": True}
        renpy.store.td_selected_boss = "warlord"
        hero_highlight_game = TDGame(6)
        hero_highlight_game.clear_selection()
        hero_highlight_game.game_speed = 0.0
        assert hero_highlight_game.hero is not None
        assert hero_highlight_game.hero_intro_highlight > 0.0
        renpy.store.td_game = hero_highlight_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_controllable_hero_start_highlight" max_pixel_difference 0.001

testcase td_basalt_rift_routes_visual:
    pause 0.5
    python:
        basalt_game = TDGame(23)
        basalt_game.clear_selection()
        basalt_game.game_speed = 0.0
        for route_index, route_data in enumerate(basalt_game.path_data):
            route_path, route_lengths, route_total = route_data
            for sample_index, route_fraction in enumerate((0.12, 0.30, 0.48, 0.66, 0.84)):
                route_enemy = TDEnemy(
                    basalt_game.next_id(), "orc_raider", 2, 23, route_index,
                    route_path, route_lengths, route_total, sample_index % 2)
                route_enemy.distance = route_total * route_fraction
                route_enemy.set_path_position()
                basalt_game.enemies.append(route_enemy)
        renpy.store.td_game = basalt_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_basalt_rift_routes" max_pixel_difference 0.001

testcase td_basalt_rift_build_sites_visual:
    pause 0.5
    python:
        basalt_site_game = TDGame(23)
        basalt_site_game.clear_selection()
        basalt_site_game.game_speed = 0.0
        assert len(basalt_site_game.sites) == 12
        assert [(site.x, site.y) for site in basalt_site_game.sites] == TD_LEVELS[23]["sites"]
        renpy.store.td_game = basalt_site_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_basalt_rift_build_sites" max_pixel_difference 0.001

testcase td_chapter_23_restore_sites_from_legacy_draft:
    python:
        chapter_23_game = TDGame(23)
        candidates = TD_LEVELS[23]["sites"]
        drafted_indices = (11, 0, 4, 7, 8, 6, 1, 2, 5)
        chapter_23_game.sites = [
            TDBuildSite(index, *candidates[choice])
            for index, choice in enumerate(drafted_indices)
        ]
        chapter_23_game.site_geometry_revision = 0
        drafted_site = chapter_23_game.sites[0]
        drafted_site.tower = TDTower("barracks", drafted_site)
        chapter_23_game.selected_site = drafted_site.key
        chapter_23_game.sync_soldiers()
        renpy.store.td_game = chapter_23_game
        td_refresh_loaded_site_geometry()
        td_restore_unrestricted_sites()
        td_restore_unrestricted_sites()
        assert chapter_23_game.sites[0] is drafted_site and chapter_23_game.selected() is drafted_site
        assert (drafted_site.x, drafted_site.y) == candidates[11]
        assert drafted_site.tower.site_key == drafted_site.key
        assert len(chapter_23_game.sites) == len(candidates)
        assert {(site.x, site.y) for site in chapter_23_game.sites} == set(candidates)

testcase td_chapter_blueprint_status_visual:
    pause 0.5
    python:
        renpy.hide_screen("td_ch23_site_selection")
        renpy.hide_screen("tower_defence_game")
        renpy.hide_screen("td_story_scene")
        renpy.store.td_overlord_seal_unlocked = True
        renpy.store.td_unlocked_chapter = 26
        renpy.store.td_chapter_menu_page = 5
        renpy.store.td_chapter_stars = {chapter: 3 for chapter in range(1, 24)}
        renpy.store.td_level4_blueprints_claimed[23] = False
        renpy.show_screen("td_chapter_menu")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_chapter_blueprint_status" max_pixel_difference 0.001
    click pos (1645, 562)
    pause 0.2
    python:
        assert td_chapter_menu_page == 6
    screenshot "td_chapter_vampire_arc" max_pixel_difference 0.001
    click pos (1645, 562)
    pause 0.1
    python:
        assert td_chapter_menu_page == 6
    click pos (274, 562)
    pause 0.2
    python:
        assert td_chapter_menu_page == 5

testcase td_blueprint_item_two_step_use:
    pause 0.8
    python:
        renpy.hide_screen("td_title_menu")
        old_claimed = dict(td_level4_blueprints_claimed)
        old_inventory = dict(td_level4_blueprint_inventory)
        old_unlocks = dict(td_level4_tower_unlocks)
        old_levels = (td_meta_arrow, td_meta_barracks, td_meta_magic, td_meta_cannon)
        old_detail = td_item_detail_key
        old_use_chapter = td_blueprint_use_chapter
        td_level4_blueprints_claimed[23] = True
        td_level4_blueprint_inventory[23] = True
        td_level4_tower_unlocks.clear()
        renpy.store.td_meta_arrow = 8
        renpy.store.td_meta_barracks = 8
        renpy.store.td_meta_magic = 8
        renpy.store.td_meta_cannon = 8
        renpy.store.td_item_detail_key = td_level4_blueprint_item_key(23)
        renpy.store.td_blueprint_use_chapter = None
        renpy.store.td_item_box_tab = "items"
        renpy.store.td_equipment_tutorial_stage = 0
        td_chapter_stars[25] = 3
        assert "限定研發：" in td_item_effect(td_item_detail_key)
        assert "固定順序：" in td_item_effect(td_item_detail_key)
        renpy.show_screen("td_item_box")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_blueprint_item_explanation" max_pixel_difference 0.001
    click "使用"
    pause 0.3
    assert screen "td_item_box"
    python:
        assert td_blueprint_use_chapter == 23
        assert td_level4_blueprint_inventory[23]
        assert not td_level4_tower_unlocks
    screenshot "td_blueprint_item_tower_choices" max_pixel_difference 0.001
    click "士兵營　Lv.8"
    pause 0.3
    assert screen "td_item_box"
    python:
        assert not td_level4_blueprint_inventory[23]
        assert td_level4_tower_unlocks == {"barracks": 23}
        assert td_blueprint_use_chapter is None
        cannon_game = TDGame(23)
        assert cannon_game.tower_level_cap("barracks") == 4
        assert cannon_game.tower_level_cap("arrow") == 3
        cannon_tower = TDTower("barracks", cannon_game.sites[0], level=3)
        assert cannon_tower.kind == "barracks"
        cannon_game.sites[0].tower = cannon_tower
        cannon_game.selected_site = cannon_game.sites[0].key
        cannon_game.gold = 10000
        cannon_game.upgrade_selected()
        assert cannon_tower.level == 4
        # A stale/double click must neither apply twice nor end the screen.
        assert td_use_level4_blueprint_action(23, "magic") is None
        assert td_begin_level4_blueprint_use_action(23) is None
        assert td_level4_tower_unlocks == {"barracks": 23}
        renpy.change_language("english")
    pause 0.2
    python:
        renpy.hide_screen("td_title_menu")
        td_level4_blueprint_inventory[23] = True
        td_level4_tower_unlocks.clear()
        renpy.store.td_meta_arrow = 7
        renpy.store.td_item_detail_key = td_level4_blueprint_item_key(23)
        renpy.show_screen("td_item_box")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_blueprint_item_explanation_english" max_pixel_difference 0.001
    click "Use"
    pause 0.3
    assert screen "td_item_box"
    python:
        assert td_blueprint_use_chapter == 23
        assert td_level4_blueprint_inventory[23]
        assert not td_level4_blueprint_can_assign(23, "arrow")
        assert td_use_level4_blueprint_action(23, "arrow") is None
        assert td_level4_blueprint_inventory[23]
        assert not td_level4_tower_unlocks
    screenshot "td_blueprint_item_tower_choices_english" max_pixel_difference 0.001
    click "Barracks　Lv.8"
    pause 0.3
    assert screen "td_item_box"
    python:
        assert not td_level4_blueprint_inventory[23]
        assert td_level4_tower_unlocks == {"barracks": 23}
        assert TDGame(23).tower_level_cap("barracks") == 4
    click "Back to Main Menu"
    pause 0.2
    assert screen "td_title_menu"
    python:
        renpy.hide_screen("td_item_box")
        td_level4_blueprints_claimed.clear()
        td_level4_blueprints_claimed.update(old_claimed)
        td_level4_blueprint_inventory.clear()
        td_level4_blueprint_inventory.update(old_inventory)
        td_level4_tower_unlocks.clear()
        td_level4_tower_unlocks.update(old_unlocks)
        renpy.store.td_meta_arrow = old_levels[0]
        renpy.store.td_meta_barracks = old_levels[1]
        renpy.store.td_meta_magic = old_levels[2]
        renpy.store.td_meta_cannon = old_levels[3]
        renpy.store.td_item_detail_key = old_detail
        renpy.store.td_blueprint_use_chapter = old_use_chapter

testcase td_chapter_24_extra_site_visual:
    pause 0.5
    python:
        chapter_24_game = TDGame(24)
        chapter_24_game.clear_selection()
        chapter_24_game.game_speed = 0.0
        assert len(chapter_24_game.sites) == 9
        assert [(site.x, site.y) for site in chapter_24_game.sites] == TD_LEVELS[24]["sites"]
        renpy.store.td_game = chapter_24_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_chapter_24_extra_site" max_pixel_difference 0.001

testcase td_management_screens:
    python:
        renpy.hide_screen("tower_defence_game")
        renpy.hide_screen("td_ch23_site_selection")
        renpy.hide_screen("td_story_scene")
        renpy.hide_screen("td_chapter_menu")
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_recruited_bosses["warlord"] = True
        renpy.store.td_recruited_bosses["desert_princess"] = True
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.8
    screenshot "td_title_menu_redesign" max_pixel_difference 0.001
    click "升級工坊"
    pause 0.4
    assert screen "td_upgrade_menu"
    screenshot "td_upgrade_menu" max_pixel_difference 0.001
    click "返回目錄"
    pause 0.3
    click "道具箱"
    pause 0.3
    assert screen "td_item_box"
    screenshot "td_item_box" max_pixel_difference 0.001
    click "返回主選單"
    pause 0.3
    click "Boss 編隊"
    pause 0.4
    assert screen "td_boss_menu"
    screenshot "td_boss_menu" max_pixel_difference 0.001

testcase td_forge_heart_workshop_use:
    pause 0.8
    python:
        renpy.hide_screen("td_title_menu")
        renpy.hide_screen("td_upgrade_menu")
        renpy.hide_screen("td_boss_menu")
        renpy.store.td_blacksmith_hearts = 6
        renpy.store.td_gate_reinforcement = 2
        renpy.store.td_meta_gold = 17
        renpy.store.td_chapter_stars = {1: 3}
        renpy.store.td_item_detail_key = "blacksmith_heart"
        renpy.show_screen("td_item_box")
        renpy.restart_interaction()
    pause 0.4
    assert screen "td_item_box"
    screenshot "td_forge_heart_item_box_chinese" max_pixel_difference 0.001
    click pos (1360, 805)
    pause 0.3
    python:
        # The old inventory-use position must no longer spend any hearts.
        assert renpy.store.td_blacksmith_hearts == 6
        assert renpy.store.td_gate_reinforcement == 2
        renpy.hide_screen("td_item_box")
        renpy.show_screen("td_upgrade_menu")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_forge_heart_workshop_chinese" max_pixel_difference 0.001
    click "加固城門　3 顆"
    pause 0.3
    assert screen "td_upgrade_menu"
    python:
        assert renpy.store.td_blacksmith_hearts == 3
        assert renpy.store.td_gate_reinforcement == 3
        assert renpy.store.td_meta_gold == 17
        assert renpy.store.td_chapter_stars == {1: 3}
        assert TDGame(1).gate_hp == 8
    click "加固城門　3 顆"
    pause 0.3
    assert screen "td_upgrade_menu"
    python:
        assert renpy.store.td_blacksmith_hearts == 0
        assert renpy.store.td_gate_reinforcement == 4
        assert td_reinforce_gate() is None
        assert renpy.store.td_blacksmith_hearts == 0
        assert renpy.store.td_gate_reinforcement == 4
        renpy.change_language("english")
    pause 0.2
    python:
        renpy.hide_screen("td_title_menu")
        renpy.hide_screen("td_upgrade_menu")
        renpy.store.td_blacksmith_hearts = 3
        renpy.store.td_gate_reinforcement = 4
        renpy.store.td_item_detail_key = "blacksmith_heart"
        renpy.show_screen("td_item_box")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_forge_heart_item_box_english" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_item_box")
        renpy.show_screen("td_upgrade_menu")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_forge_heart_workshop_english" max_pixel_difference 0.001
    click "Reinforce Gate - 3 Hearts"
    pause 0.3
    assert screen "td_upgrade_menu"
    python:
        assert renpy.store.td_blacksmith_hearts == 0
        assert renpy.store.td_gate_reinforcement == 5
        assert TDGame(1).gate_hp == 10

testcase td_hero_tutorial_finish_target:
    pause 0.8
    python:
        renpy.hide_screen("td_title_menu")
        renpy.store.td_recruited_bosses["crown_prince"] = True
        renpy.store.td_selected_boss = "crown_prince"
        renpy.store.td_faith_heir_unlocked = True
        renpy.store.td_endless_gear = {"sword": 1, "armor": 1, "boots": 0}
        renpy.store.td_hero_menu_tutorial_stage = 3
        renpy.store.td_hero_menu_tutorial_seen = False
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_item = None
        renpy.show_screen("td_crown_prince_menu")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_hero_tutorial_finish_chinese" max_pixel_difference 0.001
    # Click the actual highlighted coordinates, not a programmatic callback.
    click pos (960, 1001)
    pause 0.3
    assert screen "td_crown_prince_menu"
    python:
        assert renpy.store.td_hero_menu_tutorial_stage == 0
        assert renpy.store.td_hero_menu_tutorial_seen
        renpy.change_language("english")
    pause 0.2
    python:
        renpy.hide_screen("td_title_menu")
        renpy.store.td_endless_gear["boots"] = 1
        renpy.store.td_hero_menu_tutorial_stage = 3
        renpy.store.td_hero_menu_tutorial_seen = False
        renpy.show_screen("td_crown_prince_menu")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_hero_tutorial_finish_english" max_pixel_difference 0.001
    click pos (960, 1001)
    pause 0.3
    assert screen "td_crown_prince_menu"
    python:
        assert renpy.store.td_hero_menu_tutorial_stage == 0
        assert renpy.store.td_hero_menu_tutorial_seen

testcase td_hero_deploy_and_upgrade_alignment:
    pause 0.8
    python:
        renpy.hide_screen("td_title_menu")
        renpy.store.td_recruited_bosses["crown_prince"] = True
        renpy.store.td_selected_boss = "crown_prince"
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_meta_gold = 200
        renpy.store.td_boss_levels["crown_prince"] = 1
        renpy.show_screen("td_crown_prince_menu")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_hero_deploy_controls_chinese" max_pixel_difference 0.001
    click pos (840, 310)
    pause 0.2
    assert screen "td_crown_prince_menu"
    python:
        assert td_selected_boss is None
    screenshot "td_hero_deploy_unchecked_chinese" max_pixel_difference 0.001
    click pos (840, 310)
    pause 0.2
    python:
        assert td_selected_boss == "crown_prince"
        upgrade_cost = td_boss_upgrade_cost("crown_prince")
    click pos (1080, 310)
    pause 0.2
    assert screen "td_crown_prince_menu"
    python:
        assert td_boss_levels["crown_prince"] == 2
        assert td_meta_gold == 200 - upgrade_cost
        renpy.change_language("english")
    pause 0.2
    python:
        renpy.hide_screen("td_title_menu")
        renpy.show_screen("td_crown_prince_menu")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_hero_deploy_controls_english" max_pixel_difference 0.001
    click pos (840, 310)
    pause 0.2
    python:
        assert td_selected_boss is None
    click pos (840, 310)
    pause 0.2
    python:
        assert td_selected_boss == "crown_prince"
        remaining_gold = td_meta_gold
        upgrade_cost = td_boss_upgrade_cost("crown_prince")
    click pos (1080, 310)
    pause 0.2
    python:
        assert td_boss_levels["crown_prince"] == 3
        assert td_meta_gold == remaining_gold - upgrade_cost
        renpy.store.td_selected_boss = None
        renpy.store.td_hero_menu_tutorial_stage = 2
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_hero_deploy_tutorial_target" max_pixel_difference 0.001
    click pos (840, 310)
    pause 0.2
    python:
        assert td_selected_boss == "crown_prince"
        assert td_hero_menu_tutorial_stage == 3

testcase td_hero_loadout_slots_and_inventory_tabs:
    pause 0.8
    python:
        renpy.hide_screen("td_title_menu")
        renpy.store.td_recruited_bosses["crown_prince"] = True
        renpy.store.td_selected_boss = "crown_prince"
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_stage = 0
        renpy.store.td_equipment_tutorial_item = None
        renpy.store.td_endless_gear = {"sword": 2, "armor": 3, "boots": 1}
        renpy.store.td_equipped_gear = {"sword": False, "armor": False, "boots": False, "faith": False}
        renpy.store.td_faith_heir_unlocked = True
        renpy.store.td_elite_guard_unlocked = True
        renpy.store.td_blacksmith_hearts = 6
        renpy.store.td_overlord_seal_unlocked = True
        renpy.show_screen("td_crown_prince_menu")
        unarmed_stats = td_boss_current_stat_text("crown_prince")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_hero_slot_layout_chinese" max_pixel_difference 0.001
    click pos (385, 500)
    pause 0.3
    assert screen "td_hero_equipment_picker"
    python:
        assert not td_item_is_equipped("sword")
    click "戰線長劍"
    pause 0.3
    python:
        assert not td_item_is_equipped("sword")
    screenshot "td_hero_slot_sword_details" max_pixel_difference 0.001
    click "裝備"
    pause 0.3
    assert screen "td_hero_equipment_picker"
    python:
        assert td_item_is_equipped("sword")
        assert td_boss_current_stat_text("crown_prince") != unarmed_stats
    click "返回整備"
    pause 0.2
    assert not screen "td_hero_equipment_picker"
    python:
        renpy.hide_screen("td_crown_prince_menu")
        td_select_inventory_tab("items")
        assert "blacksmith_heart" in td_inventory_keys()
        assert "sword" not in td_inventory_keys()
        renpy.show_screen("td_item_box")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_inventory_items_tab" max_pixel_difference 0.001
    click "裝備"
    pause 0.3
    python:
        assert renpy.store.td_item_box_tab == "equipment"
        assert "blacksmith_heart" not in td_inventory_keys()
        assert td_inventory_keys()[:4] == ("sword", "armor", "boots", "faith")
    screenshot "td_inventory_equipment_tab" max_pixel_difference 0.001
    click "依名稱排序"
    pause 0.2
    python:
        assert renpy.store.td_item_box_sort == "name"
        renpy.hide_screen("td_item_box")
        renpy.change_language("english")
    pause 0.2
    python:
        renpy.hide_screen("td_title_menu")
        renpy.show_screen("td_crown_prince_menu")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_hero_slot_layout_english" max_pixel_difference 0.001
    click pos (1535, 790)
    pause 0.3
    assert screen "td_hero_equipment_picker"
    python:
        assert not td_item_is_equipped("faith")
    screenshot "td_hero_slot_faith_picker_english" max_pixel_difference 0.001
    click "Humanity's Sole Supreme Legacy"
    pause 0.3
    python:
        assert not td_item_is_equipped("faith")
    screenshot "td_hero_slot_faith_details_english" max_pixel_difference 0.001
    click "Equip"
    pause 0.2
    python:
        assert td_item_is_equipped("faith")

testcase td_princess_and_inferno_rules:
    python:
        old_recruited = dict(td_recruited_bosses)
        old_selected = td_selected_boss
        old_inferno = td_inferno_unlocked
        old_equipped_rewards = dict(td_equipped_rewards)
        old_choices = dict(td_story_choices)
        old_seen_guides = dict(td_seen_guides)
        old_equipment_tutorial = (td_equipment_tutorial_stage, td_equipment_tutorial_item, td_equipment_tutorial_seen)

        renpy.store.td_inferno_unlocked = False
        story_game = TDGame(10)
        story_game.boss_story_pending = True
        story_game.boss_story_key = "desert_princess"
        story_game.accept_boss_story()
        assert td_recruited_bosses.get("desert_princess", False)
        assert not td_inferno_unlocked
        td_story_choices["princess_approach"] = "bait"
        assert td_grant_special_reward(10) == "皇室秘技・烈焰"
        assert td_inferno_unlocked
        td_equipped_rewards["inferno"] = True

        skill_game = TDGame(10)
        assert len(skill_game.sites) == 9
        assert [(site.x, site.y) for site in skill_game.sites] == [
            (611, 177), (1047, 212), (1496, 246), (299, 485), (687, 500),
            (1107, 522), (600, 918), (1016, 855), (1514, 819)]
        path, lengths, total = skill_game.path_data[0]
        target = TDEnemy(skill_game.next_id(), "ground", 1, 10, 0, path, lengths, total, 0)
        skill_game.enemies.append(target)
        skill_game.wave_active = True
        skill_game.select_inferno()
        assert skill_game.inferno_targeting
        skill_game.select_inferno()
        assert not skill_game.inferno_targeting
        skill_game.select_inferno()
        assert skill_game.inferno_targeting
        skill_game.cast_inferno(target.x, target.y)
        assert len(skill_game.meteors) == 1 and skill_game.inferno_cooldown == 30.0
        hp_before = target.hp
        skill_game.update(0.75)
        assert target.hp < hp_before

        td_seen_guides.pop("inferno_intro", None)
        tutorial_game = TDGame(11)
        assert tutorial_game.guide_key == "inferno_intro"
        assert tutorial_game.guide_lines
        while tutorial_game.guide_lines:
            tutorial_game.advance_guide()
        assert tutorial_game.inferno_tutorial_waiting_for_enemy
        tutorial_path, tutorial_lengths, tutorial_total = tutorial_game.path_data[0]
        tutorial_target = TDEnemy(tutorial_game.next_id(), "ground", 1, 11, 0,
            tutorial_path, tutorial_lengths, tutorial_total, 0)
        tutorial_game.enemies = [tutorial_target]
        tutorial_game.update(0.01)
        assert tutorial_game.game_speed == 0.0 and tutorial_game.inferno_tutorial_stage == 1
        tutorial_game.select_inferno()
        assert tutorial_game.inferno_tutorial_stage == 2 and tutorial_game.inferno_targeting
        tutorial_game.cast_inferno(tutorial_target.x, tutorial_target.y)
        assert tutorial_game.inferno_tutorial_stage == 0 and tutorial_game.game_speed == 1.0

        boss_stun = TDEnemy(skill_game.next_id(), "boss_princess", 1, 10, 0,
            path, lengths, total, 0)
        boss_stun.apply_stun(3.0)
        assert 0.0 < boss_stun.stun_timer <= 0.220001

        enemy_skill_game = TDGame(10)
        path, lengths, total = enemy_skill_game.path_data[0]
        princess = TDEnemy(enemy_skill_game.next_id(), "boss_princess", 1, 10, 0, path, lengths, total, 0)
        princess.special_cd = 0.0
        enemy_skill_game.enemies.append(princess)
        enemy_skill_game.update(0.01)
        assert len(enemy_skill_game.meteors) == 1

        combo_game = TDGame(10)
        combo_path, combo_lengths, combo_total = combo_game.path_data[0]
        combo_hero = TDHero(combo_game.next_id(), "desert_princess", 520, 520)
        combo_game.hero = combo_hero
        first = TDEnemy(combo_game.next_id(), "ground", 1, 10, 0,
            combo_path, combo_lengths, combo_total, 0)
        second = TDEnemy(combo_game.next_id(), "sword", 1, 10, 0,
            combo_path, combo_lengths, combo_total, 0)
        first.x, first.y = 560, 520
        second.x, second.y = 575, 540
        combo_game.enemies = [first, second]
        first_hp = first.hp
        second_hp = second.hp
        expected_base = combo_hero.warlord_base_damage(combo_game)
        idle_zoom = combo_hero.zoom
        combo_hero.update(combo_game, 0.01)
        assert first.blocker_uid == combo_hero.uid and second.blocker_uid == combo_hero.uid
        assert abs((first_hp - first.hp) - expected_base * 0.8) < 0.001
        assert second.hp == second_hp
        assert combo_hero.image == "td_boss_princess_attack_1"
        assert abs(combo_hero.zoom - idle_zoom * 1.78) < 0.0001
        combo_hero.update(combo_game, 0.19)
        assert abs((second_hp - second.hp) - expected_base * 0.6) < 0.001
        assert combo_hero.image == "td_boss_princess_attack_2"
        assert abs(combo_hero.zoom - idle_zoom * 1.10) < 0.0001

        renpy.store.td_recruited_bosses = old_recruited
        renpy.store.td_selected_boss = old_selected
        renpy.store.td_inferno_unlocked = old_inferno
        renpy.store.td_equipped_rewards.clear()
        renpy.store.td_equipped_rewards.update(old_equipped_rewards)
        renpy.store.td_story_choices.clear()
        renpy.store.td_story_choices.update(old_choices)
        renpy.store.td_seen_guides.clear()
        renpy.store.td_seen_guides.update(old_seen_guides)
        renpy.store.td_equipment_tutorial_stage = old_equipment_tutorial[0]
        renpy.store.td_equipment_tutorial_item = old_equipment_tutorial[1]
        renpy.store.td_equipment_tutorial_seen = old_equipment_tutorial[2]

testcase td_special_rewards_and_endless:
    python:
        old_choices = dict(td_story_choices)
        old_elite = td_elite_guard_unlocked
        old_inferno = td_inferno_unlocked
        old_endless = td_endless_unlocked
        old_faith = td_faith_heir_unlocked
        old_high_wave = td_endless_high_wave
        old_unread_items = list(td_unread_item_keys)
        old_equipment_tutorial = (td_equipment_tutorial_stage, td_equipment_tutorial_item, td_equipment_tutorial_seen)

        renpy.store.td_elite_guard_unlocked = False
        renpy.store.td_inferno_unlocked = False
        renpy.store.td_endless_unlocked = False
        renpy.store.td_faith_heir_unlocked = False
        renpy.store.td_endless_high_wave = 0

        td_story_choices["warlord_approach"] = "crush"
        assert td_grant_special_reward(5) is None
        assert not td_elite_guard_unlocked
        td_story_choices["warlord_approach"] = "evidence"
        assert td_grant_special_reward(5) == "黑鋼近衛軍契"
        assert td_elite_guard_unlocked

        td_story_choices["princess_approach"] = "warn"
        assert td_grant_special_reward(10) is None
        assert not td_inferno_unlocked
        td_story_choices["princess_approach"] = "bait"
        assert td_grant_special_reward(10) == "皇室秘技・烈焰"

        td_story_choices["shadow_approach"] = "defeat"
        assert td_grant_special_reward(15) is None
        assert not td_endless_unlocked
        td_story_choices["shadow_approach"] = "answer"
        assert td_grant_special_reward(15) == "無盡戰線通行令"
        assert td_endless_unlocked

        td_story_choices["emperor_final_25"] = "release"
        assert td_grant_special_reward(25) is None
        assert not td_faith_heir_unlocked
        td_story_choices["emperor_final_25"] = "eradicate"
        assert td_grant_special_reward(25) == "人類最強的唯一繼承"
        assert td_faith_heir_unlocked
        assert td_item_owned("faith")

        endless = TDGame(15, endless=True)
        assert endless.endless_mode and endless.max_waves == 999999
        endless.sites[0].tower = TDTower("arrow", endless.sites[0])
        endless.start_wave()
        assert td_endless_high_wave == 1
        endless.spawn_queue = []
        endless.enemies = []
        endless.wave_active = False
        endless.wave_countdown = None
        endless.wave = 9
        endless.start_wave()
        assert td_endless_high_wave == 10

        renpy.store.td_story_choices.clear()
        renpy.store.td_story_choices.update(old_choices)
        renpy.store.td_elite_guard_unlocked = old_elite
        renpy.store.td_inferno_unlocked = old_inferno
        renpy.store.td_endless_unlocked = old_endless
        renpy.store.td_faith_heir_unlocked = old_faith
        renpy.store.td_endless_high_wave = old_high_wave
        renpy.store.td_unread_item_keys = old_unread_items
        renpy.store.td_equipment_tutorial_stage = old_equipment_tutorial[0]
        renpy.store.td_equipment_tutorial_item = old_equipment_tutorial[1]
        renpy.store.td_equipment_tutorial_seen = old_equipment_tutorial[2]

testcase td_equipment_workshop_and_level_four:
    python:
        old_meta = (td_meta_arrow, td_meta_barracks, td_meta_cannon, td_meta_magic)
        old_elite = td_elite_guard_unlocked
        old_inferno = td_inferno_unlocked
        old_faith = td_faith_heir_unlocked
        old_rewards = dict(td_equipped_rewards)
        old_gear = dict(td_endless_gear)
        old_equipped_gear = dict(td_equipped_gear)
        old_claimed = dict(td_endless_claimed_milestones)
        old_recruited = dict(td_recruited_bosses)
        old_blueprint_claimed = dict(td_level4_blueprints_claimed)
        old_blueprint_inventory = dict(td_level4_blueprint_inventory)
        old_level4_unlocks = dict(td_level4_tower_unlocks)
        old_unread_items = list(td_unread_item_keys)

        assert math.isclose(td_meta_power(4), 1.1 ** 4)
        assert math.isclose(td_meta_power(5), 1.61051)
        assert math.isclose(td_meta_power(6), td_meta_power(5) * 1.1)
        renpy.store.td_meta_arrow = 7
        renpy.store.td_meta_barracks = 7
        renpy.store.td_meta_cannon = 7
        renpy.store.td_meta_magic = 7

        level_four_game = TDGame(2)
        assert level_four_game.tower_level_cap("arrow") == 3
        renpy.store.td_meta_arrow = 8
        renpy.store.td_meta_barracks = 8
        renpy.store.td_meta_cannon = 8
        renpy.store.td_meta_magic = 8
        assert level_four_game.tower_level_cap("arrow") == 3
        td_level4_blueprints_claimed.clear()
        td_level4_blueprints_claimed.update({23: True, 27: True, 32: False, 37: False})
        td_level4_blueprint_inventory.clear()
        td_level4_blueprint_inventory.update({23: True, 27: True, 32: False, 37: False})
        td_level4_tower_unlocks.clear()
        td_chapter_stars[25] = 3
        assert not td_use_level4_blueprint(23, "arrow")
        assert td_use_level4_blueprint(23, "barracks")
        assert not td_level4_blueprint_inventory[23]
        assert td_level4_tower_unlocks["barracks"] == 23
        assert level_four_game.tower_level_cap("barracks") == 4
        assert level_four_game.tower_level_cap("magic") == 3
        assert not td_use_level4_blueprint(27, "magic")
        assert td_level4_blueprint_inventory[27]
        assert td_use_level4_blueprint(27, "arrow")
        assert level_four_game.tower_level_cap("arrow") == 4
        assert not td_level4_blueprint_inventory[27]
        arrow = TDTower("arrow", level_four_game.sites[0], level=3)
        arrow.specialization = "sniper"
        damage_three = arrow.damage()
        ground_target = type("GroundTarget", (object,), {"is_flying": False})()
        air_target = type("AirTarget", (object,), {"is_flying": True})()
        assert abs(arrow.damage_against(ground_target) - damage_three) < 0.001
        assert abs(arrow.damage_against(air_target) - damage_three * 1.75) < 0.001
        arrow.level = 4
        assert abs(arrow.damage() - damage_three * 1.5) < 0.001
        assert arrow.image() == "td_arrow_sniper_4"
        magic = TDTower("magic", level_four_game.sites[2], level=2)
        assert abs(magic.damage_against(ground_target) - magic.damage() * 1.2) < 0.001
        assert abs(magic.damage_against(air_target) - magic.damage() * 0.8) < 0.001

        cannon_test_game = TDGame(2)
        cannon_path, cannon_lengths, cannon_total = cannon_test_game.path_data[0]
        cannon_target_a = TDEnemy(cannon_test_game.next_id(), "sword", 1, 2, 0,
            cannon_path, cannon_lengths, cannon_total, 0)
        cannon_target_b = TDEnemy(cannon_test_game.next_id(), "sword", 1, 2, 0,
            cannon_path, cannon_lengths, cannon_total, 1)
        for cannon_target in (cannon_target_a, cannon_target_b):
            cannon_target.x = cannon_test_game.sites[0].x
            cannon_target.y = cannon_test_game.sites[0].y
        cannon_test_game.enemies = [cannon_target_a, cannon_target_b]

        ice_four = TDTower("cannon", cannon_test_game.sites[0], level=4)
        ice_four.specialization = "ice"
        ice_four.update(cannon_test_game, 0.01)
        assert len(cannon_test_game.projectiles) == 2
        assert all(abs(projectile.freeze_chance - 0.15) < 0.00001 for projectile in cannon_test_game.projectiles)
        assert all(abs(projectile.freeze_duration - 0.75) < 0.00001 for projectile in cannon_test_game.projectiles)

        cannon_test_game.projectiles = []
        lightning_four = TDTower("cannon", cannon_test_game.sites[0], level=4)
        lightning_four.specialization = "lightning"
        lightning_four.update(cannon_test_game, 0.01)
        assert len(cannon_test_game.projectiles) == 1
        assert abs(cannon_test_game.projectiles[0].crit_chance - 0.15) < 0.00001
        assert abs(cannon_test_game.projectiles[0].crit_multiplier - 2.0) < 0.00001

        cannon_test_game.projectiles = []
        tar_four = TDTower("cannon", cannon_test_game.sites[0], level=4)
        tar_four.specialization = "tar"
        tar_four.update(cannon_test_game, 0.01)
        assert len(cannon_test_game.projectiles) == 1
        assert cannon_test_game.projectiles[0].create_tar
        assert cannon_test_game.projectiles[0].tar_burn_dps > 0.0
        assert cannon_test_game.projectiles[0].tar_burn_duration > 0.0

        td_level4_blueprints_claimed[23] = False
        chapter_23_game = TDGame(23)
        assert td_blueprint_thief_should_spawn(23)
        chapter_23_game.wave = chapter_23_game.max_waves - 1
        chapter_23_game.start_wave()
        assert "thief" in chapter_23_game.spawn_queue
        td_level4_blueprints_claimed[23] = True
        assert not td_blueprint_thief_should_spawn(23)
        assert "已用於" in td_level4_blueprint_status(23)

        renpy.store.td_elite_guard_unlocked = True
        td_equipped_rewards["elite_guard"] = False
        barracks = TDTower("barracks", level_four_game.sites[1], level=3)
        normal_damage = barracks.damage()
        normal_hp = barracks.soldier_hp()
        td_equipped_rewards["elite_guard"] = True
        assert math.isclose(barracks.damage(), normal_damage * 1.2)
        assert barracks.soldier_hp() == int(round(normal_hp * 1.2))

        renpy.store.td_inferno_unlocked = True
        td_equipped_rewards["inferno"] = False
        level_four_game.select_inferno()
        assert not level_four_game.inferno_targeting
        td_equipped_rewards["inferno"] = True
        level_four_game.select_inferno()
        assert level_four_game.inferno_targeting

        td_endless_gear.clear()
        td_endless_gear.update({"sword": 0, "armor": 0, "boots": 0})
        td_endless_claimed_milestones.clear()
        assert td_grant_endless_milestone(5) == "戰線長劍"
        assert td_grant_endless_milestone(10) == "戰線盔甲"
        assert td_grant_endless_milestone(15) == "戰線長靴"
        assert td_grant_endless_milestone(15) is None
        td_recruited_bosses["crown_prince"] = True
        td_equipped_gear["sword"] = True
        td_equipped_gear["armor"] = True
        td_equipped_gear["boots"] = True
        td_equipped_gear["faith"] = False
        prince = TDHero(level_four_game.next_id(), "crown_prince", 500, 500)
        level_four_game.hero = prince
        prince.refresh_stats(level_four_game, full_heal=True)
        assert prince.damage(level_four_game) > prince.warlord_base_damage(level_four_game)
        no_faith_hp = prince.max_hp
        no_faith_damage = prince.damage(level_four_game)
        renpy.store.td_faith_heir_unlocked = True
        td_equipped_gear["faith"] = True
        prince.refresh_stats(level_four_game, full_heal=True)
        assert abs(prince.max_hp - no_faith_hp * 1.10) < 0.01
        assert abs(prince.damage(level_four_game) - no_faith_damage * 1.10) <= 1.0

        renpy.store.td_meta_arrow, renpy.store.td_meta_barracks, renpy.store.td_meta_cannon, renpy.store.td_meta_magic = old_meta
        renpy.store.td_elite_guard_unlocked = old_elite
        renpy.store.td_inferno_unlocked = old_inferno
        renpy.store.td_faith_heir_unlocked = old_faith
        td_equipped_rewards.clear()
        td_equipped_rewards.update(old_rewards)
        td_endless_gear.clear()
        td_endless_gear.update(old_gear)
        td_equipped_gear.clear()
        td_equipped_gear.update(old_equipped_gear)
        td_endless_claimed_milestones.clear()
        td_endless_claimed_milestones.update(old_claimed)
        td_recruited_bosses.clear()
        td_recruited_bosses.update(old_recruited)
        td_level4_blueprints_claimed.clear()
        td_level4_blueprints_claimed.update(old_blueprint_claimed)
        td_level4_blueprint_inventory.clear()
        td_level4_blueprint_inventory.update(old_blueprint_inventory)
        td_level4_tower_unlocks.clear()
        td_level4_tower_unlocks.update(old_level4_unlocks)
        td_unread_item_keys[:] = old_unread_items

testcase td_new_item_unread_notifications:
    python:
        old_elite = td_elite_guard_unlocked
        old_unread = list(td_unread_item_keys)
        old_detail = td_item_detail_key
        old_gear = dict(td_endless_gear)
        old_claimed = dict(td_endless_claimed_milestones)

        renpy.store.td_elite_guard_unlocked = True
        td_unread_item_keys[:] = []
        td_mark_item_new("elite_guard")
        assert td_has_new_items()
        assert td_item_is_new("elite_guard")

        # Opening the box does not acknowledge anything. Only clicking the
        # exact new card clears that item's notification.
        td_open_item_box()
        assert td_item_is_new("elite_guard")
        td_show_item_detail("elite_guard")
        assert not td_item_is_new("elite_guard")
        assert not td_has_new_items()

        td_endless_gear["sword"] = 0
        td_endless_claimed_milestones.pop(5, None)
        assert td_grant_endless_milestone(5) == "戰線長劍"
        assert td_item_is_new("sword")

        renpy.store.td_elite_guard_unlocked = old_elite
        td_unread_item_keys[:] = old_unread
        renpy.store.td_item_detail_key = old_detail
        td_endless_gear.clear()
        td_endless_gear.update(old_gear)
        td_endless_claimed_milestones.clear()
        td_endless_claimed_milestones.update(old_claimed)

testcase td_new_item_unread_visual:
    pause 0.4
    python:
        old_elite = td_elite_guard_unlocked
        old_unread = list(td_unread_item_keys)
        old_detail = td_item_detail_key
        old_tutorial_stage = td_equipment_tutorial_stage
        renpy.store.td_elite_guard_unlocked = True
        renpy.store.td_equipment_tutorial_stage = 0
        td_unread_item_keys[:] = ["elite_guard"]
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.5
    screenshot "td_main_menu_new_item_notification" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_title_menu")
        renpy.show_screen("td_item_box")
        renpy.restart_interaction()
    pause 0.5
    screenshot "td_item_box_new_item_notification" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_item_box")
        renpy.store.td_elite_guard_unlocked = old_elite
        renpy.store.td_equipment_tutorial_stage = old_tutorial_stage
        td_unread_item_keys[:] = old_unread
        renpy.store.td_item_detail_key = old_detail

testcase td_item_acquired_popup_confirm_only:
    pause 0.3
    python:
        # Keep this visual test deterministic even when it is run by itself.
        renpy.hide_screen("td_title_menu")
        renpy.hide_screen("td_item_box")
        renpy.hide_screen("td_boss_menu")
        renpy.hide_screen("td_upgrade_menu")
        renpy.hide_screen("td_crown_prince_menu")
        renpy.hide_screen("tower_defence_game")
        renpy.hide_screen("td_chapter_menu")
        renpy.hide_screen("td_story_scene")
        renpy.change_language(None)
        renpy.store.td_elite_guard_unlocked = True
        renpy.store.td_faith_heir_unlocked = True
        td_equipped_rewards["elite_guard"] = False
        td_item_acquired_queue[:] = []
        assert td_announce_item_acquired("elite_guard")
        assert td_announce_item_acquired("faith")
        assert len(td_item_acquired_queue) == 2
    pause 0.5
    assert screen "td_item_acquired_popup"
    screenshot "td_item_acquired_equipment_popup" max_pixel_difference 0.001
    click "確認"
    pause 0.3
    python:
        assert len(td_item_acquired_queue) == 1
        assert not td_item_is_equipped("elite_guard")
        assert td_item_acquired_queue[0]["key"] == "faith"
    screenshot "td_item_acquired_queue_next" max_pixel_difference 0.001
    click "確認"
    pause 0.2
    assert not screen "td_item_acquired_popup"
    python:
        assert not td_item_acquired_queue

testcase td_key_item_reward_art_in_both_languages:
    pause 0.3
    python:
        renpy.hide_screen("td_item_box")
        renpy.hide_screen("td_boss_menu")
        renpy.hide_screen("td_upgrade_menu")
        renpy.hide_screen("td_crown_prince_menu")
        renpy.hide_screen("tower_defence_game")
        renpy.hide_screen("td_chapter_menu")
        renpy.hide_screen("td_story_scene")
        renpy.change_language("english")
        renpy.store.td_prologue_seen = True
        renpy.store.td_tutorial_completed = True
        renpy.store.td_overlord_seal_unlocked = True
        renpy.store.td_endless_unlocked = True
        td_item_acquired_queue[:] = []
        assert td_item_image("overlord_seal") == "td_item_overlord_seal"
        assert td_item_image("endless_permit") == "td_item_endless_permit"
        assert renpy.has_image("td_item_overlord_seal")
        assert renpy.has_image("td_item_endless_permit")
        renpy.show_screen("td_title_menu")
        assert td_announce_item_acquired("overlord_seal")
    pause 0.6
    assert screen "td_item_acquired_popup"
    screenshot "td_item_acquired_overlord_seal_english" max_pixel_difference 0.001
    click "Confirm"
    pause 0.2
    python:
        renpy.change_language(None)
        assert td_announce_item_acquired("endless_permit")
    pause 0.6
    screenshot "td_item_acquired_endless_permit_chinese" max_pixel_difference 0.001
    click "確認"
    pause 0.2
    python:
        assert not td_item_acquired_queue


testcase td_item_box_full_inventory_scrolls:
    pause 0.3
    python:
        renpy.change_language(None)
        renpy.store.td_overlord_seal_unlocked = True
        renpy.store.td_blueprint_magic = True
        renpy.store.td_blueprint_cannon = True
        renpy.store.td_blacksmith_hearts = 4
        renpy.store.td_elite_guard_unlocked = True
        renpy.store.td_inferno_unlocked = True
        renpy.store.td_endless_unlocked = True
        renpy.store.td_elf_princess_recruited = True
        renpy.store.td_faith_heir_unlocked = True
        td_endless_gear.update({"sword": 2, "armor": 1, "boots": 1})
        for blueprint_chapter in TD_LEVEL4_BLUEPRINTS:
            td_level4_blueprint_inventory[blueprint_chapter] = True
        renpy.store.td_item_detail_key = "overlord_seal"
        renpy.show_screen("td_item_box")
        renpy.restart_interaction()
    pause 0.5
    assert screen "td_item_box"
    python:
        assert len(td_available_item_keys()) == 16
    screenshot "td_item_box_full_inventory" max_pixel_difference 0.001
    $ renpy.hide_screen("td_item_box")

testcase td_crown_prince_main_menu_and_equipment:
    python:
        old_recruited = dict(td_recruited_bosses)
        old_selected = td_selected_boss
        old_levels = dict(td_boss_levels)
        old_gear = dict(td_endless_gear)
        old_equipped = dict(td_equipped_gear)
        old_tutorial = (td_hero_menu_tutorial_stage, td_hero_menu_tutorial_seen)

        td_recruited_bosses["crown_prince"] = True
        td_boss_levels["crown_prince"] = 2
        renpy.store.td_selected_boss = None
        td_endless_gear.update({"sword": 1, "armor": 1, "boots": 1})
        td_equipped_gear.update({"sword": True, "armor": False, "boots": True})
        renpy.store.td_hero_menu_tutorial_stage = 0
        renpy.store.td_hero_menu_tutorial_seen = True
        assert "生命" in td_boss_current_stat_text("crown_prince")
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.5
    screenshot "td_crown_prince_clickable_main_menu" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_title_menu")
        renpy.show_screen("td_crown_prince_menu")
        renpy.restart_interaction()
    pause 0.5
    assert screen "td_crown_prince_menu"
    screenshot "td_crown_prince_equipment_menu" max_pixel_difference 0.001
    python:
        renpy.store.td_hero_menu_tutorial_stage = 1
        renpy.store.td_hero_menu_tutorial_seen = False
        td_open_crown_prince_menu()
        assert td_hero_menu_tutorial_stage == 2
        td_toggle_crown_prince_equipped()
        assert td_selected_boss == "crown_prince"
        assert td_hero_menu_tutorial_stage == 3
        td_finish_hero_menu_tutorial()
        assert td_hero_menu_tutorial_stage == 0
        assert td_hero_menu_tutorial_seen

        td_recruited_bosses.clear()
        td_recruited_bosses.update(old_recruited)
        renpy.store.td_selected_boss = old_selected
        td_boss_levels.clear()
        td_boss_levels.update(old_levels)
        td_endless_gear.clear()
        td_endless_gear.update(old_gear)
        td_equipped_gear.clear()
        td_equipped_gear.update(old_equipped)
        renpy.store.td_hero_menu_tutorial_stage = old_tutorial[0]
        renpy.store.td_hero_menu_tutorial_seen = old_tutorial[1]

testcase td_princess_visual:
    pause 0.8
    python:
        visual_game = TDGame(10)
        path, lengths, total = visual_game.path_data[0]
        princess = TDEnemy(visual_game.next_id(), "boss_princess", visual_game.max_waves,
            10, 0, path, lengths, total, 0)
        princess.distance = total * 0.48
        princess.set_path_position()
        visual_game.enemies.append(princess)
        visual_game.wave = visual_game.max_waves
        visual_game.wave_active = True
        renpy.store.td_game = visual_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_princess_battle" max_pixel_difference 0.001
    python:
        td_game.boss_story_pending = True
        td_game.boss_story_key = "desert_princess"
        td_game.boss_story_index = 0
        td_game.boss_story_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_princess_story" max_pixel_difference 0.001
    python:
        td_game.boss_story_index = 9
        td_game.boss_story_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_princess_story_reflective" max_pixel_difference 0.001
    python:
        td_game.boss_story_index = 16
        td_game.boss_story_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_princess_story_resolved" max_pixel_difference 0.001

testcase td_shadow_boss_visual:
    pause 0.8
    python:
        shadow_visual = TDGame(15)
        shadow_path, shadow_lengths, shadow_total = shadow_visual.path_data[0]
        shadow_boss = TDEnemy(shadow_visual.next_id(), "boss_shadow", shadow_visual.max_waves,
            15, 0, shadow_path, shadow_lengths, shadow_total, 0)
        shadow_boss.distance = shadow_total * 0.52
        shadow_boss.set_path_position()
        shadow_visual.enemies.append(shadow_boss)
        shadow_visual.wave = shadow_visual.max_waves
        shadow_visual.wave_active = True
        renpy.store.td_game = shadow_visual
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_shadow_boss_battle" max_pixel_difference 0.005
    python:
        td_game.boss_story_pending = True
        td_game.boss_story_key = "shadow_general"
        td_game.boss_story_index = 0
        td_game.boss_story_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_shadow_story_rage" max_pixel_difference 0.005
    python:
        td_game.boss_story_index = 1
        td_game.boss_story_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_shadow_story_wounded" max_pixel_difference 0.005
    python:
        td_game.boss_story_index = 23
        td_game.boss_story_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_shadow_story_calm" max_pixel_difference 0.005

testcase td_hero_and_story_screens:
    pause 0.8
    $ td_prologue_seen = True
    $ td_tutorial_completed = True
    python:
        td_recruited_bosses["warlord"] = True
        renpy.store.td_selected_boss = "warlord"
        renpy.store.td_unlocked_chapter = 6
        renpy.store.td_game = TDGame(6)
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.8
    assert screen "tower_defence_game"
    screenshot "td_recruited_hero" max_pixel_difference 0.001
    $ td_select_hero()
    pause 0.3
    screenshot "td_hero_command_range" max_pixel_difference 0.001
    python:
        td_game.hero_selected = False
        td_game.boss_story_pending = True
        td_game.boss_story_key = "warlord"
        td_game.boss_story_index = 13
        td_game.boss_story_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_boss_join_story" max_pixel_difference 0.001


testcase td_enemy_roster_visuals:
    pause 0.8
    python:
        candidate_paths = [
            "images/tower_defence/enemy_wyvern.png",
            "images/tower_defence/enemy_grass_spearman.png",
            "images/tower_defence/enemy_steppe_archer.png",
            "images/tower_defence/enemy_boar_raider.png",
            "images/tower_defence/enemy_desert_scorpion.png",
            "images/tower_defence/enemy_desert_lancer.png",
            "images/tower_defence/enemy_sand_warlock.png",
            "images/tower_defence/enemy_frost_wolf.png",
            "images/tower_defence/enemy_ice_halberdier.png",
            "images/tower_defence/enemy_snow_leopard.png",
            "images/tower_defence/enemy_elf_blade.png",
            "images/tower_defence/enemy_elf_archer.png",
            "images/tower_defence/enemy_ancient_guardian.png",
            "images/tower_defence/enemy_ancient_guardian_full_alpha.png",
            "images/tower_defence/enemy_thorn_drake.png",
            "images/tower_defence/story/elf_princess_smile.png",
            "images/tower_defence/story/elf_princess_worried.png",
            "images/tower_defence/story/elf_princess_determined.png",
            "images/tower_defence/story/elf_princess_healing.png",
            "images/tower_defence/story/elf_sword_captain_conflicted.png",
            "images/tower_defence/story/elf_sword_captain_angry.png",
            "images/tower_defence/story/elf_sword_captain_smile.png",
            "images/tower_defence/story/elf_spear_captain_uneasy.png",
            "images/tower_defence/story/elf_spear_captain_angry.png",
            "images/tower_defence/story/elf_spear_captain_smile.png",
            "images/tower_defence/elf_sword_captain_attack_1.png",
            "images/tower_defence/elf_sword_captain_attack_2.png",
            "images/tower_defence/elf_spear_captain_attack_1.png",
            "images/tower_defence/elf_spear_captain_attack_2.png",
        ]
        for candidate_path in candidate_paths:
            assert renpy.loadable(candidate_path), "Missing enemy candidate: %s" % candidate_path

        wyvern_game = TDGame(4)
        wyvern_path, wyvern_lengths, wyvern_total = wyvern_game.path_data[0]
        wyvern = TDEnemy(wyvern_game.next_id(), "flying", 4, 4, 0,
            wyvern_path, wyvern_lengths, wyvern_total, -1)
        wyvern.distance = wyvern_total * 0.48
        wyvern.set_path_position()
        wyvern_game.enemies.append(wyvern)
        wyvern_game.wave = 4
        wyvern_game.wave_active = True
        renpy.store.td_game = wyvern_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_wyvern_enemy" max_pixel_difference 0.001
    python:
        td_game.open_guide("thief_warning_3", force=True)
        td_game.guide_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_thief_prebattle_warning" max_pixel_difference 0.001
    python:
        td_game.guide_lines = []
        td_game.guide_key = None
        td_game.open_guide("boss_warning_warlord", force=True)
        td_game.guide_text_revealed = True
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_boss_prebattle_warning" max_pixel_difference 0.001


testcase td_all_heroes_weakened_recovery:
    pause 0.8
    python:
        recovery_game = TDGame(6)
        recovery_game.guide_lines = []
        recovery_game.clear_selection()
        recovery_game.game_speed = 0.0
        recovery_game.garrison_heroes = []
        for index, boss_key in enumerate(TD_BOSS_SLOTS):
            recovering_hero = TDHero(recovery_game.next_id(), boss_key,
                320 + index * 310, 540)
            recovering_hero.attack_anim = 0.36
            recovering_hero.combo_timer = 0.2
            recovering_hero.fall(recovery_game)
            assert recovering_hero.respawn_timer == 30.0
            assert recovering_hero.attack_anim == 0.0
            recovering_hero.update(recovery_game, 15.0)
            assert not recovering_hero.alive and recovering_hero.respawn_timer == 15.0
            recovering_hero.update(recovery_game, 14.9)
            assert not recovering_hero.alive
            recovering_hero.update(recovery_game, 0.11)
            assert recovering_hero.alive and recovering_hero.hp == recovering_hero.max_hp
            recovering_hero.fall(recovery_game)
            if index == 0:
                recovery_game.hero = recovering_hero
            else:
                recovery_game.garrison_heroes.append(recovering_hero)
        recovery_game.effects = []
        renpy.store.td_game = recovery_game
        renpy.hide_screen("td_title_menu")
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    assert screen "tower_defence_game"
    screenshot "td_all_heroes_weakened_chinese" max_pixel_difference 0.001
    python:
        renpy.change_language("english")
    pause 0.2
    python:
        renpy.hide_screen("td_title_menu")
        renpy.store.td_game = recovery_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.3
    screenshot "td_all_heroes_weakened_english" max_pixel_difference 0.001

testcase td_boss_ally_actions_and_late_maps_visual:
    pause 0.8
    python:
        old_recruited = dict(td_recruited_bosses)
        old_selected = td_selected_boss
        td_recruited_bosses["desert_princess"] = True
        renpy.store.td_selected_boss = "desert_princess"
        action_game = TDGame(11)
        action_game.clear_selection()
        action_game.hero.x = 700
        action_game.hero.y = 520
        action_game.hero.dest_x = 700
        action_game.hero.dest_y = 520
        action_path, action_lengths, action_total = action_game.path_data[0]
        first = TDEnemy(action_game.next_id(), "desert_scorpion", 5, 10, 0,
            action_path, action_lengths, action_total, 0)
        second = TDEnemy(action_game.next_id(), "desert_lancer", 5, 10, 0,
            action_path, action_lengths, action_total, 0)
        first.x, first.y = 748, 510
        second.x, second.y = 760, 545
        action_game.enemies = [first, second]
        action_game.hero.update(action_game, 0.01)
        action_game.game_speed = 0.0
        renpy.store.td_game = action_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_princess_ally_first_slash" max_pixel_difference 0.001
    python:
        td_game.hero.update(td_game, 0.19)
        renpy.restart_interaction()
    pause 0.2
    screenshot "td_princess_ally_reverse_slash" max_pixel_difference 0.001
    python:
        td_game.hero.hp = 0
        td_game.hero.update(td_game, 0.01)
        renpy.restart_interaction()
    pause 0.2
    screenshot "td_hero_weakened" max_pixel_difference 0.001
    python:
        frost_map_game = TDGame(15)
        frost_map_game.clear_selection()
        frost_map_game.game_speed = 0.0
        renpy.store.td_game = frost_map_game
        renpy.restart_interaction()
    pause 0.25
    screenshot "td_unique_ice_city_map" max_pixel_difference 0.001
    python:
        renpy.store.td_recruited_bosses = old_recruited
        renpy.store.td_selected_boss = old_selected


testcase td_forest_campaign_visual:
    pause 0.8
    python:
        old_forest_recruited = dict(td_recruited_bosses)
        old_forest_selected = td_selected_boss
        old_forest_support = td_elf_princess_recruited
        td_recruited_bosses["shadow_general"] = True
        renpy.store.td_selected_boss = "shadow_general"
        renpy.store.td_elf_princess_recruited = True
        forest_game = TDGame(20)
        forest_game.clear_selection()
        forest_game.game_speed = 0.0
        forest_path, forest_lengths, forest_total = forest_game.path_data[0]
        forest_kinds = ["elf_blade", "elf_archer", "ancient_guardian", "thorn_drake"]
        for forest_index, forest_kind in enumerate(forest_kinds):
            forest_enemy = TDEnemy(forest_game.next_id(), forest_kind, 6, 20, 0,
                forest_path, forest_lengths, forest_total, 0)
            forest_enemy.distance = forest_total * (0.30 + forest_index * 0.09)
            forest_enemy.set_path_position()
            forest_game.enemies.append(forest_enemy)
        sword_path, sword_lengths, sword_total = forest_game.path_data[1]
        sword_visual = TDEnemy(forest_game.next_id(), "elf_sword_captain", 8, 20, 1,
            sword_path, sword_lengths, sword_total, 0)
        sword_visual.distance = sword_total * 0.58
        sword_visual.set_path_position()
        sword_visual.attack_anim = 0.30
        spear_path, spear_lengths, spear_total = forest_game.path_data[2]
        spear_visual = TDEnemy(forest_game.next_id(), "elf_spear_captain", 8, 20, 2,
            spear_path, spear_lengths, spear_total, 0)
        spear_visual.distance = spear_total * 0.68
        spear_visual.set_path_position()
        spear_visual.attack_anim = 0.10
        forest_game.enemies.extend([sword_visual, spear_visual])
        aura_visual_target = next(enemy for enemy in forest_game.enemies if not enemy.is_flying)
        forest_game.hero.x = aura_visual_target.x - 170
        forest_game.hero.y = aura_visual_target.y
        forest_game.hero.unleash_shadow_sword_aura(
            forest_game, aura_visual_target, forest_game.hero.damage(forest_game))
        renpy.store.td_game = forest_game
        renpy.show_screen("tower_defence_game")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_forest_world_tree_battle_and_sword_aura" max_pixel_difference 0.001
    python:
        renpy.hide_screen("tower_defence_game")
        renpy.show_screen("td_story_scene",
            background="td_story_elf_council_grove",
            speaker="銀露公主・希爾芙麗雅",
            dialogue="燒痕逆著風。那不是人類的火。",
            left_image="td_story_elf_princess_determined",
            right_image="td_story_elf_elder_unstable",
            speaker_side="left",
            scene_title="世界樹王庭・腐根之上",
            reaction="deadpan")
        renpy.restart_interaction()
    pause 0.4
    screenshot "td_forest_elf_council_story" max_pixel_difference 0.001
    python:
        renpy.store.td_recruited_bosses = old_forest_recruited
        renpy.store.td_selected_boss = old_forest_selected
        renpy.store.td_elf_princess_recruited = old_forest_support


testcase td_finale_victory_music_cues:
    python:
        original_play = renpy.music.play
        original_queue = renpy.music.queue
        original_stop = renpy.music.stop
        original_get_playing = renpy.music.get_playing
        original_audio_muted = renpy.store.td_audio_muted_for_tests
        audio_events = []
        playing_tracks = {}
        def record_music_play(path, events=audio_events, tracks=playing_tracks, **kwargs):
            channel = kwargs.get("channel", "music")
            events.append(("play", path, kwargs))
            tracks[channel] = path
        def record_music_queue(path, events=audio_events, **kwargs):
            events.append(("queue", path, kwargs))
        try:
            # Exercise real routing without sending sound to the user's speakers.
            renpy.music.play = record_music_play
            renpy.music.queue = record_music_queue
            renpy.music.stop = lambda **kwargs: None
            renpy.music.get_playing = lambda channel="music", tracks=playing_tracks: tracks.get(channel)
            renpy.store.td_audio_muted_for_tests = lambda: False
            music_game = TDGame(25)
            music_game.enemies = []
            music_path, music_lengths, music_total = music_game.path_data[0]
            music_emperor = TDEnemy(music_game.next_id(), "boss_possessed_emperor",
                1, 25, 0, music_path, music_lengths, music_total, 0)
            music_game.enemies.append(music_emperor)
            music_protagonist = TDFinaleProtagonist(music_game.next_id(),
                music_emperor.x + 60, music_emperor.y)
            music_protagonist.x, music_protagonist.y = music_emperor.x + 60, music_emperor.y
            music_protagonist.duel_strikes = 23
            music_game.finale_protagonist = music_protagonist
            music_protagonist.update(music_game, music_emperor, 0.01)
            assert music_game.finale_phase == "father_falling", (
                music_game.finale_phase, music_protagonist.duel_strikes)
            music_game.finish_chapter25_duel(music_emperor)
            assert music_game.boss_story_index == 12
            while music_game.boss_story_index < 27:
                music_game.advance_boss_story()
            music_events = [event for event in audio_events
                if event[2].get("channel", "music") == "music"]
            assert [(event[0], event[1]) for event in music_events] == [
                ("play", TD_SOUNDS["major_victory"]),
                ("queue", TD_MUSIC["victory"])], music_events
            assert not music_events[0][2]["loop"]
            assert music_events[1][2]["loop"]
            assert not music_events[1][2]["clear_queue"]
            playing_tracks["music"] = TD_MUSIC["victory"]
            event_count = len(audio_events)
            td_story_apply_cue("victory")
            assert len(audio_events) == event_count
            audio_events.clear()
            for audio_stage in (33, 34, 35):
                td_set_ambient(audio_stage)
            battle_tracks = [event[1] for event in audio_events
                if event[2].get("channel", "music") == "music"]
            assert battle_tracks == [TD_MUSIC[key] for key in ("frost", "market", "desert")]
            audio_events.clear()
            td_set_ambient(40)
            hearing_audio = TDGame(40)
            hearing_audio.wave = hearing_audio.max_waves
            hearing_audio.gate_hp -= 1
            hearing_audio.council_escort.delivered = {0, 1, 2}
            hearing_audio.finish_wave_if_clear()
            music_paths = [(event[0], event[1]) for event in audio_events
                if event[2].get("channel", "music") == "music"]
            assert music_paths == [("play", TD_MUSIC["boss"]), ("play", TD_SOUNDS["major_victory"]),
                ("queue", TD_MUSIC["victory"])], music_paths
        finally:
            renpy.music.play = original_play
            renpy.music.queue = original_queue
            renpy.music.stop = original_stop
            renpy.music.get_playing = original_get_playing
            renpy.store.td_audio_muted_for_tests = original_audio_muted

testcase td_music_assets:
    pause 0.8
    python:
        for music_path in TD_MUSIC.values():
            assert renpy.loadable(music_path), "Missing music asset: %s" % music_path


testcase td_sound_effect_assets:
    pause 0.8
    python:
        for sound_path in TD_SOUNDS.values():
            assert renpy.loadable(sound_path), "Missing sound asset: %s" % sound_path


testcase td_opening_cinematic_assets:
    pause 0.2
    python:
        assert TD_OPENING_EXTRA_SFX is False, "Opening must use its own soundtrack without timed attack overlays"
        td_play_opening_sfx("audio/td/sfx_cc0/sword_swish.wav", "td_cinematic_weapon", 1.0)
        assert renpy.music.get_playing(channel="td_cinematic_weapon") is None
        assert renpy.loadable(TD_OPENING_CINEMATIC), "Missing opening cinematic"
        assert renpy.loadable(TD_OPENING_SKIP_FINISHER), "Missing opening skip finisher"
        assert renpy.loadable("images/tower_defence/opening/00_game_title_card_complete.png"), "Missing opening title card"
        assert renpy.loadable("images/tower_defence/opening/00_game_notice_card_complete.png"), "Missing opening notice card"
        assert renpy.loadable("images/tower_defence/opening/09_final_screen_slash.png"), "Missing frozen slash menu background"
        assert len(TD_OPENING_SFX_CUES) >= 20
        assert any("bow_shot" in cue[1] for cue in TD_OPENING_SFX_CUES)
        assert any(73.0 < cue[0] < 75.0 and "metalLatch" in cue[1] for cue in TD_OPENING_SFX_CUES)
        for cue in TD_OPENING_SFX_CUES:
            assert renpy.loadable(cue[1]), "Missing opening SFX: %s" % cue[1]


testcase td_frontend_menu_and_input_lock:
    python:
        renpy.hide_screen("tower_defence_game")
        renpy.hide_screen("td_ch23_site_selection")
        renpy.hide_screen("td_story_scene")
        renpy.hide_screen("td_chapter_menu")
        renpy.restart_interaction()
        renpy.change_language(None)
        td_frontend_lock()
        assert td_frontend_is_locked()
        assert not config.game_menu_action.get_sensitive()
    run Show("td_frontend_menu")
    pause 0.5
    assert screen "td_frontend_menu"
    screenshot "td_frontend_menu" max_pixel_difference 0.001
    click "載入"
    pause 0.2
    screenshot "td_frontend_load" max_pixel_difference 0.001
    click "返回"
    click "設置"
    pause 0.2
    screenshot "td_frontend_settings" max_pixel_difference 0.001
    click "English"
    pause 0.2
    python:
        assert _preferences.language == "english"
        assert td_ui("孤城八面風", "Siege of the Eight Winds") == "Siege of the Eight Winds"
        assert renpy.translation.translate_string("歷史") == "History"
        assert renpy.translation.translate_string("士兵營") == "Barracks"
        assert renpy.translation.translate_string("本次序章問答無法在之後重玩。必須依照先帝留下的線索選出正確答案，才能取得『中正霸王令』。").startswith("This prologue choice")
    screenshot "td_frontend_settings_english" max_pixel_difference 0.001
    click "Traditional Chinese"
    pause 0.2
    python:
        assert _preferences.language is None
    click "返回"
    click "製作人員"
    pause 0.2
    screenshot "td_frontend_credits" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_frontend_menu")
        td_frontend_unlock()
        assert not td_frontend_is_locked()
        assert config.game_menu_action.get_sensitive()


testcase td_english_title_ascii_punctuation:
    python:
        renpy.hide_screen("td_frontend_menu")
        renpy.hide_screen("tower_defence_game")
        renpy.hide_screen("td_chapter_menu")
        renpy.store.td_prologue_seen = False
        renpy.store.td_tutorial_completed = False
        renpy.change_language("english")
        assert renpy.translation.translate_string("開始主線・序章") == "Begin Story - Prologue"
        assert "·" not in renpy.translation.translate_string("開始主線・序章")
        renpy.show_screen("td_title_menu")
        renpy.restart_interaction()
    pause 0.8
    screenshot "td_title_menu_english_ascii" max_pixel_difference 0.001
    python:
        renpy.hide_screen("td_title_menu")
        renpy.change_language(None)


testcase td_opening_title_and_notice_cards:
    pause 0.2
    $ renpy.show_screen("td_opening_card_screen", card_kind="title")
    $ renpy.restart_interaction()
    pause 3.2
    screenshot "td_opening_title_card_clear" max_pixel_difference 0.001
    $ renpy.hide_screen("td_opening_card_screen")
    $ renpy.show_screen("td_opening_card_screen", card_kind="notice")
    $ renpy.restart_interaction()
    pause 3.2
    screenshot "td_opening_notice_card_clear" max_pixel_difference 0.001
