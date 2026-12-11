init python:
    class TDStoneFoundations(renpy.Displayable):
        def __init__(self, sites, **properties):
            super(TDStoneFoundations, self).__init__(**properties)
            self.sites = sites

        def render(self, width, height, st, at):
            result = renpy.Render(1920, 1080)
            canvas = result.canvas()
            for x, y in self.sites:
                canvas.circle(Color("#1824238c"), (x + 3, y + 6), 48)
                canvas.circle(Color("#4f5652"), (x, y), 47)
                canvas.circle(Color("#8d9290"), (x, y), 44)
                canvas.circle(Color("#626e6c"), (x, y), 36)
                canvas.circle(Color("#aab2a9"), (x, y), 33, 2)
            return result

image td_map_valley = "images/tower_defence/map_valley_1920.png"
image td_map_level_1 = "images/tower_defence/level_1_extended.png"
image td_map_level_2 = "images/tower_defence/level_2_winding.png"
image td_map_level_3 = "images/tower_defence/level_3_merged_gate.png"
image td_map_level_4 = "images/tower_defence/level_4_grass_s_curve_five_sites.png"
image td_map_level_5 = "images/tower_defence/level_5_grass_confluence.png"
image td_map_desert_campaign = "images/tower_defence/level_4_red_sand.png"
image td_map_frost_campaign = "images/tower_defence/level_5_frost_confluence.png"
image td_map_desert_7 = "images/tower_defence/level_7_desert_canyon.png"
image td_map_desert_8 = "images/tower_defence/level_8_desert_ruins.png"
image td_map_desert_9 = "images/tower_defence/level_9_desert_three_routes.png"
image td_map_desert_10 = "images/tower_defence/level_10_red_gold_city.png"
image td_map_frost_12 = "images/tower_defence/level_12_frost_gorge.png"
image td_map_frost_13 = "images/tower_defence/level_13_polar_night.png"
image td_map_frost_14 = "images/tower_defence/level_14_frozen_fortress.png"
image td_map_frost_15 = "images/tower_defence/level_15_ice_city.png"
image td_map_forest_16 = "images/tower_defence/level_16_emerald_frontier.png"
image td_map_forest_17 = "images/tower_defence/level_17_deep_canopy.png"
image td_map_forest_18 = "images/tower_defence/level_18_elven_ruins.png"
image td_map_forest_19 = "images/tower_defence/level_19_moonlit_forest.png"
image td_map_forest_20 = "images/tower_defence/level_20_world_tree_citadel.png"
image td_map_orc_21 = "images/tower_defence/orc_campaign/level_21_broken_tusk.png"
image td_map_orc_22 = "images/tower_defence/orc_campaign/level_22_festival_ash.png"
image td_map_orc_23 = "images/tower_defence/orc_campaign/level_23_basalt_rift.png"
image td_map_orc_24 = "images/tower_defence/orc_campaign/level_24_moon_soul.png"
image td_map_orc_25 = "images/tower_defence/orc_campaign/level_25_white_dawn.png"
# Rainy plantation v2: same gameplay geometry; original artwork is retained.
image td_map_vampire_26 = "images/tower_defence/vampire_campaign/level_26_khafi_six_sites_v3.png"
image td_map_vampire_27 = "images/tower_defence/vampire_campaign/level_27_roastery_hamlet.png"
image td_map_vampire_28 = "images/tower_defence/vampire_campaign/level_28_black_book_garden.png"
image td_map_vampire_29 = "images/tower_defence/vampire_campaign/level_29_twin_blade_court.png"
image td_map_vampire_30 = "images/tower_defence/vampire_campaign/level_30_blood_coffee_cellar.png"
image td_map_final_25 = "images/tower_defence/level_25_final_straight_road.png"
image td_map_endless_frontier = "images/tower_defence/endless_storm_frontier.png"
image td_menu_campaign = "images/tower_defence/menu_campaign_bg.png"
image td_story_cover = "images/tower_defence/story/cover.png"
image td_story_outer_defense = "images/tower_defence/story/outer_defense.png"
image td_story_throne_hall = "images/tower_defence/story/throne_hall.png"
image td_story_world_map = "images/tower_defence/story/world_map.png"
image td_story_coalition_camp = "images/tower_defence/story/coalition_camp.png"
image td_story_sacred_pass = "images/tower_defence/story/sacred_pass.png"
image td_story_forest_war_council = "images/tower_defence/story/forest_war_council.png"
image td_story_elf_council_grove = "images/tower_defence/story/elf_council_grove.png"
image td_story_world_tree_aftermath = "images/tower_defence/story/world_tree_aftermath.png"
image td_story_hero_neutral = "images/tower_defence/story/hero_neutral.png"
image td_story_hero_blink = "images/tower_defence/story/hero_blink.png"
image td_story_hero_sorrow = "images/tower_defence/story/hero_sorrow.png"
image td_story_hero_determined = "images/tower_defence/story/hero_determined.png"
image td_story_hero_blink_aligned = Transform("td_story_hero_blink", xoffset=24)
image td_story_emperor_cold = "images/tower_defence/story/emperor_cold.png"
image td_story_emperor_cough = "images/tower_defence/story/emperor_cough.png"
image td_story_emperor_closed = "images/tower_defence/story/emperor_closed.png"
image td_story_sage_gentle = "images/tower_defence/story/sage_gentle.png"
image td_story_sage_serious = "images/tower_defence/story/sage_serious.png"
image td_story_sage_cough = "images/tower_defence/story/sage_cough.png"
image td_story_enemy_calm = "images/tower_defence/story/enemy_calm.png"
image td_story_enemy_rage = "images/tower_defence/story/enemy_rage_full.png"
image td_story_enemy_wounded = "images/tower_defence/story/enemy_wounded.png"
image td_story_warlord_stern = "images/tower_defence/story/warlord_stern.png"
image td_story_warlord_remorse = "images/tower_defence/story/warlord_remorse.png"
image td_story_warlord_resolved = "images/tower_defence/story/warlord_resolved.png"
image td_story_rift_chancellor = "images/tower_defence/story/rift_chancellor.png"
image td_story_princess_proud = "images/tower_defence/story/princess_proud.png"
image td_story_princess_reflective = "images/tower_defence/story/princess_reflective.png"
image td_story_princess_resolved = "images/tower_defence/story/princess_resolved.png"
image td_story_sand_crown_prince = "images/tower_defence/story/sand_crown_prince.png"
image td_story_instructor_warrior = "images/tower_defence/story/instructor_warrior.png"
image td_story_instructor_archer = "images/tower_defence/story/instructor_archer.png"
image td_story_instructor_cannon = "images/tower_defence/story/instructor_cannon.png"
image td_story_instructor_mage = "images/tower_defence/story/instructor_mage.png"
image td_story_crow_candidate_1 = "images/tower_defence/concepts/crow_candidate_1.png"
image td_story_crow_candidate_2 = "images/tower_defence/concepts/crow_candidate_2.png"
image td_story_crow_candidate_3 = "images/tower_defence/concepts/crow_candidate_3.png"
# 候選確認前先讓劇情可以正常播放；使用者選定後只需替換這一行。
# 使用者定稿：第三版是鴉的正式造型。
image td_story_crow = "images/tower_defence/concepts/crow_candidate_3.png"
image td_story_orc_warchief = "images/tower_defence/orc_campaign/orc_warchief.png"
image td_story_orc_warchief_grief = "images/tower_defence/orc_campaign/orc_warchief_grief.png"
image td_story_orc_warchief_smile = "images/tower_defence/orc_campaign/orc_warchief_smile.png"
image td_story_demon_mirrorweaver = "images/tower_defence/orc_campaign/demon_mirrorweaver.png"
image td_story_demon_mirrorweaver_furious = "images/tower_defence/orc_campaign/demon_mirrorweaver_furious.png"
image td_story_demon_mirrorweaver_shocked = "images/tower_defence/orc_campaign/demon_mirrorweaver_shocked.png"
image td_story_possessed_emperor = "images/tower_defence/orc_campaign/possessed_emperor.png"
image td_story_possessed_emperor_rage = "images/tower_defence/orc_campaign/possessed_emperor_rage.png"
image td_story_possessed_emperor_fading = "images/tower_defence/orc_campaign/possessed_emperor_fading.png"
image td_story_elf_sword_captain = "images/tower_defence/story/elf_sword_captain.png"
image td_story_elf_sword_captain_conflicted = "images/tower_defence/story/elf_sword_captain_conflicted.png"
image td_story_elf_sword_captain_angry = "images/tower_defence/story/elf_sword_captain_angry.png"
image td_story_elf_sword_captain_smile = "images/tower_defence/story/elf_sword_captain_smile.png"
image td_story_elf_spear_captain = "images/tower_defence/concepts/elf_princess_candidate_b.png"
image td_story_elf_spear_captain_uneasy = "images/tower_defence/story/elf_spear_captain_uneasy.png"
image td_story_elf_spear_captain_angry = "images/tower_defence/story/elf_spear_captain_angry.png"
image td_story_elf_spear_captain_smile = "images/tower_defence/story/elf_spear_captain_smile.png"
# 希爾芙麗雅恢復使用最初定稿的銀髮法師組圖；所有劇情表情與
# 隨軍治療動作都從同一套角色設計取用，避免章節間突然換臉。
image td_story_elf_princess = "images/tower_defence/story/elf_princess_determined.png"
image td_story_elf_princess_smile = "images/tower_defence/story/elf_princess_smile.png"
image td_story_elf_princess_worried = "images/tower_defence/story/elf_princess_worried.png"
image td_story_elf_princess_determined = "images/tower_defence/story/elf_princess_determined.png"
image td_story_elf_princess_healing = "images/tower_defence/story/elf_princess_healing.png"
image td_story_elf_elder_calm = "images/tower_defence/story/elf_elder_calm.png"
image td_story_elf_elder_unstable = "images/tower_defence/story/elf_elder_unstable.png"
image td_story_elf_elder_revealed = "images/tower_defence/story/elf_elder_revealed.png"

image td_story_hero_idle:
    "td_story_hero_neutral"
    choice:
        pause 2.4
    choice:
        pause 4.6
    choice:
        pause 7.2
    "td_story_hero_blink_aligned"
    pause 0.10
    "td_story_hero_neutral"
    choice:
        pause 0.01
    choice:
        pause 0.13
        "td_story_hero_blink_aligned"
        pause 0.09
        "td_story_hero_neutral"
    repeat
image td_range_circle = "images/tower_defence/range_circle.png"
image td_build_site_marker = "images/tower_defence/build_site_marker.svg"
image td_build_site_marker_magic = "images/tower_defence/build_site_marker_magic.svg"
image td_build_site_marker_locked = "images/tower_defence/build_site_marker_locked.svg"
image td_hero_control_marker = "images/tower_defence/hero_control_marker.svg"
image td_projectile_arrow = "images/tower_defence/projectile_arrow_game.png"
image td_projectile_arrow_real = "images/tower_defence/projectile_arrow_real.png"
image td_projectile_magic = "images/tower_defence/projectile_magic_game.png"
image td_projectile_cannon = "images/tower_defence/projectile_cannon_game.png"
image td_effect_hit = "images/tower_defence/effect_hit_game.png"
image td_effect_slash = "images/tower_defence/effect_slash_game.png"
image td_effect_cannon = "images/tower_defence/effect_cannon_game.png"
image td_effect_magic = "images/tower_defence/effect_magic_game.png"
image td_effect_spawn = "images/tower_defence/effect_spawn_game.png"
image td_inferno_icon = "images/tower_defence/inferno_icon.png"

image td_fortress = "images/tower_defence/fortress.png"
image td_arrow_tower = "images/tower_defence/arrow_tower_game.png"
image td_arrow_tower_2 = "images/tower_defence/arrow_tower_2_game.png"
image td_arrow_sniper = "images/tower_defence/arrow_sniper_game.png"
image td_arrow_triple = "images/tower_defence/arrow_triple_game.png"
image td_arrow_piercing = "images/tower_defence/arrow_piercing_game.png"
image td_barracks = "images/tower_defence/barracks_game.png"
image td_barracks_2 = "images/tower_defence/barracks_2_game.png"
image td_barracks_3 = "images/tower_defence/barracks_3_game.png"
image td_cannon_tower = "images/tower_defence/cannon_tower_game.png"
image td_cannon_tower_2 = "images/tower_defence/cannon_tower_2_game.png"
image td_cannon_lightning = "images/tower_defence/cannon_lightning_game.png"
image td_cannon_ice = "images/tower_defence/cannon_ice_game.png"
image td_cannon_tar = "images/tower_defence/cannon_tar_game.png"
image td_magic_platform = "images/tower_defence/magic_platform_game.png"
image td_magic_platform_2 = "images/tower_defence/magic_platform_2_game.png"
image td_magic_platform_3 = "images/tower_defence/magic_platform_3_game.png"
image td_magic_chain_3 = "images/tower_defence/magic_chain_3.png"
image td_magic_stasis_3 = "images/tower_defence/magic_stasis_3.png"

image td_enemy_ground = "images/tower_defence/enemy_ground_game.png"
image td_enemy_sword = "images/tower_defence/enemy_sword_game.png"
image td_enemy_flying = "images/tower_defence/enemy_wyvern.png"
image td_enemy_wyvern = "images/tower_defence/enemy_wyvern.png"
image td_enemy_thief = "images/tower_defence/enemy_thief_game.png"
image td_enemy_wolf = "images/tower_defence/enemy_wolf.png"
image td_enemy_lion = "images/tower_defence/enemy_lion.png"
image td_enemy_polar_bear = "images/tower_defence/enemy_polar_bear.png"
image td_enemy_grass_spearman = "images/tower_defence/enemy_grass_spearman.png"
image td_enemy_steppe_archer = "images/tower_defence/enemy_steppe_archer.png"
image td_enemy_boar_raider = "images/tower_defence/enemy_boar_raider.png"
image td_enemy_desert_scorpion = "images/tower_defence/enemy_desert_scorpion.png"
image td_enemy_desert_lancer = "images/tower_defence/enemy_desert_lancer.png"
image td_enemy_sand_warlock = "images/tower_defence/enemy_sand_warlock.png"
image td_enemy_frost_wolf = "images/tower_defence/enemy_frost_wolf.png"
image td_enemy_ice_halberdier = "images/tower_defence/enemy_ice_halberdier.png"
image td_enemy_snow_leopard = "images/tower_defence/enemy_snow_leopard.png"
image td_enemy_elf_blade = "images/tower_defence/enemy_elf_blade.png"
image td_enemy_elf_archer = "images/tower_defence/enemy_elf_archer.png"
image td_enemy_ancient_guardian = "images/tower_defence/enemy_ancient_guardian_full_alpha.png"
image td_enemy_thorn_drake = "images/tower_defence/enemy_thorn_drake.png"
image td_enemy_orc_raider = "images/tower_defence/orc_campaign/orc_raider.png"
image td_enemy_orc_shaman = "images/tower_defence/orc_campaign/orc_shaman.png"
image td_enemy_orc_boar_rider = "images/tower_defence/orc_campaign/orc_boar_rider.png"
image td_enemy_orc_colossus = "images/tower_defence/orc_campaign/orc_boar_colossus.png"
image td_enemy_boss_possessed_emperor = "images/tower_defence/orc_campaign/possessed_emperor.png"
image td_enemy_boss_warlord = "images/tower_defence/enemy_boss_warlord.png"
image td_enemy_boss_desert_princess = "images/tower_defence/enemy_boss_desert_princess.png"
image td_boss_warlord_attack_1 = "images/tower_defence/boss_warlord_attack_1.png"
image td_boss_warlord_attack_2 = "images/tower_defence/boss_warlord_attack_2.png"
image td_boss_princess_attack_1 = "images/tower_defence/boss_princess_attack_1.png"
image td_boss_princess_attack_2 = "images/tower_defence/boss_princess_attack_2.png"
image td_boss_shadow_attack_1 = "images/tower_defence/boss_shadow_attack_1.png"
image td_boss_shadow_attack_2 = "images/tower_defence/boss_shadow_attack_2.png"
image td_elf_sword_captain_attack_1 = "images/tower_defence/elf_sword_captain_attack_1.png"
image td_elf_sword_captain_attack_2 = "images/tower_defence/elf_sword_captain_attack_2.png"
image td_elf_spear_captain_attack_1 = "images/tower_defence/elf_spear_captain_attack_1.png"
image td_elf_spear_captain_attack_2 = "images/tower_defence/elf_spear_captain_attack_2.png"
image td_hero_coffin = "images/tower_defence/hero_coffin.png"
image td_elf_princess_candidate_a = "images/tower_defence/concepts/elf_princess_candidate_a.png"
image td_elf_princess_candidate_b = "images/tower_defence/concepts/elf_princess_candidate_b.png"
image td_elf_princess_candidate_c = "images/tower_defence/concepts/elf_princess_candidate_c.png"
image td_elf_princess_sylvleia_modest_v2 = "images/tower_defence/concepts/elf_princess_sylvleia_modest_v2.png"
image td_elf_princess_sylvleia_midriff_v3 = "images/tower_defence/concepts/elf_princess_sylvleia_midriff_v3.png"

# Vampire visual rule: any exposed vampire fang must be visibly pointed.
# Lilith's combat strike is a black-magic ring that hits every target in range.
# Elizabeth keeps her vulnerable side hidden from everyone except the protagonist.
define td_elizabeth_public_expressions = ("smirk", "warning", "angry")
define td_elizabeth_linyuan_only_expressions = ("shocked", "tearful", "coffee")

image td_vampire_elizabeth = "images/tower_defence/concepts/vampire_elizabeth.png"
image td_vampire_elizabeth_smirk = "images/tower_defence/story/vampire_elizabeth_smirk.png"
image td_vampire_elizabeth_warning = "images/tower_defence/story/vampire_elizabeth_warning.png"
image td_vampire_elizabeth_angry = "images/tower_defence/story/vampire_elizabeth_angry.png"
# These three expressions may only appear while Elizabeth is speaking with Lin-Yuan.
image td_vampire_elizabeth_shocked = "images/tower_defence/story/vampire_elizabeth_shocked.png"
image td_vampire_elizabeth_tearful = "images/tower_defence/story/vampire_elizabeth_tearful.png"
image td_vampire_elizabeth_coffee = "images/tower_defence/story/vampire_elizabeth_coffee.png"
image td_vampire_elizabeth_attack_1 = "images/tower_defence/story/vampire_elizabeth_attack_1.png"
image td_vampire_elizabeth_attack_2 = "images/tower_defence/story/vampire_elizabeth_attack_2.png"
image td_vampire_carmilla = "images/tower_defence/concepts/vampire_carmilla.png"
image td_vampire_carmilla_angry = "images/tower_defence/story/vampire_carmilla_angry.png"
image td_vampire_carmilla_wounded = "images/tower_defence/story/vampire_carmilla_wounded.png"
image td_vampire_carmilla_smile = "images/tower_defence/story/vampire_carmilla_smile.png"
image td_vampire_carmilla_attack_1 = "images/tower_defence/story/vampire_carmilla_attack_1.png"
image td_vampire_carmilla_attack_2 = "images/tower_defence/story/vampire_carmilla_attack_2.png"
image td_vampire_lilith = "images/tower_defence/concepts/vampire_lilith.png"
image td_vampire_lilith_attack = "images/tower_defence/concepts/vampire_lilith_attack.png"
image td_vampire_lilith_smirk = "images/tower_defence/story/vampire_lilith_smirk.png"
image td_vampire_lilith_shocked = "images/tower_defence/story/vampire_lilith_shocked.png"
image td_vampire_lilith_smile = "images/tower_defence/story/vampire_lilith_smile.png"
image td_enemy_vampire_guard = "images/tower_defence/vampire_campaign/enemy_vampire_guard.png"
image td_enemy_blood_bats = "images/tower_defence/vampire_campaign/enemy_blood_bats.png"
image td_enemy_coffee_golem = "images/tower_defence/vampire_campaign/enemy_coffee_golem.png"
image td_friendly_guard = "images/tower_defence/friendly_guard_game.png"
image td_elite_guard = Transform("images/tower_defence/items/elite_guard_blacksteel.png", zoom=0.135)
image td_item_overlord_seal = "images/tower_defence/items/overlord_seal_token.png"
image td_item_endless_permit = "images/tower_defence/items/endless_front_permit.png"
image td_item_outer_river_contract = "images/tower_defence/items/outer_river_contract.png"
image td_item_sword = "images/tower_defence/items/item_sword.png"
image td_item_armor = "images/tower_defence/items/item_armor.png"
image td_item_boots = "images/tower_defence/items/item_boots.png"
image td_item_yanwang_pen = "images/tower_defence/items/yanwang_pen.png"
image td_item_faith_heir = "images/tower_defence/items/item_faith_heir.png"

# Workshop Lv.8 keeps the selected branch and replaces it with a distinct,
# reinforced model. Gameplay applies a shared 1.5 damage multiplier.
image td_arrow_triple_4 = Transform("images/tower_defence/level4/arrow_triple_4.png", zoom=0.23)
image td_arrow_sniper_4 = Transform("images/tower_defence/level4/arrow_sniper_4.png", zoom=0.23)
image td_arrow_piercing_4 = Transform("images/tower_defence/level4/arrow_piercing_4.png", zoom=0.23)
image td_barracks_4 = Transform("images/tower_defence/level4/barracks_4.png", zoom=0.23)
image td_cannon_ice_4 = Transform("images/tower_defence/level4/cannon_ice_4.png", zoom=0.23)
image td_cannon_lightning_4 = Transform("images/tower_defence/level4/cannon_lightning_4.png", zoom=0.23)
image td_cannon_tar_4 = Transform("images/tower_defence/level4/cannon_tar_4.png", zoom=0.23)
image td_magic_arcane_4 = Transform("images/tower_defence/level4/magic_arcane_4.png", zoom=0.23)
image td_magic_chain_4 = Transform("images/tower_defence/level4/magic_chain_4.png", zoom=0.23)
image td_magic_stasis_4 = Transform("images/tower_defence/level4/magic_stasis_4.png", zoom=0.23)
image td_thief_drop = "images/tower_defence/thief_drop_game.png"
# Four visibly distinct one-use Lv.4 blueprints.  They share the established
# blueprint silhouette, while color communicates the workshop requirement.
image td_level4_blueprint_8 = Transform("images/tower_defence/thief_drop_game.png", matrixcolor=TintMatrix("#58baff"))
image td_level4_blueprint_9 = Transform("images/tower_defence/thief_drop_game.png", matrixcolor=TintMatrix("#b06cff"))
image td_level4_blueprint_10 = Transform("images/tower_defence/thief_drop_game.png", matrixcolor=TintMatrix("#ee5656"))
image td_level4_blueprint_11 = Transform("images/tower_defence/thief_drop_game.png", matrixcolor=TintMatrix("#f2be45"))

transform td_place(x, y, z=1.0):
    xcenter x
    ycenter y
    zoom z

transform td_unit_place(x, y, z=1.0, a=1.0):
    xcenter x
    ycenter y
    zoom z
    alpha a

transform td_effect_place(x, y, z=1.0, a=1.0):
    xcenter x
    ycenter y
    zoom z
    alpha a

transform td_tower_place(x, y, z, base):
    xpos x
    ypos y
    xanchor 0.5
    yanchor base
    zoom z

transform td_cover_hero:
    xcenter 1680
    yalign 1.0
    zoom 1.03
    subpixel True
    yoffset 8
    linear 2.4 yoffset 0
    linear 2.4 yoffset 8
    repeat

transform td_cover_hero_static:
    xcenter 1680
    yalign 1.0
    zoom 1.03
    subpixel False
    yoffset 4
