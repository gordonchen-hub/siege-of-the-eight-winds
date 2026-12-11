image td_map_east_storehouse = "images/tower_defence/level_56_east_storehouse.png"

init 2 python:
    TD_STOREHOUSE_APPROACH = [
        (16, 632), (94, 621), (173, 609), (253, 600), (303, 589), (349, 568),
        (390, 545),
    ]
    TD_STOREHOUSE_TAIL = [
        (1441, 502), (1497, 514), (1558, 533), (1626, 552), (1694, 564), (1750, 576),
        (1807, 592), (1860, 607),
    ]
    TD_LEVELS[56] = dict(
        name="東堆房的橫閂", map="td_map_east_storehouse", start_gold=365, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=245,
        paths=[
            TD_STOREHOUSE_APPROACH + [
                (439, 545), (496, 552), (551, 565), (611, 577), (663, 583), (725, 581),
                (797, 565), (861, 544), (942, 522), (1016, 504), (1091, 494), (1168, 487),
                (1254, 485), (1325, 489), (1396, 492),
            ] + TD_STOREHOUSE_TAIL,
            TD_STOREHOUSE_APPROACH + [
                (387, 507), (381, 477), (369, 450), (346, 424), (312, 403), (269, 393),
                (226, 380), (184, 356), (155, 327), (141, 297), (142, 264), (156, 232),
                (176, 205), (208, 179), (247, 161), (292, 150), (354, 146), (425, 149),
                (498, 157), (575, 165), (659, 174), (744, 176), (831, 176), (912, 177),
                (993, 186), (1078, 196), (1161, 189), (1242, 187), (1323, 187), (1389, 191),
                (1451, 202), (1502, 223), (1532, 256), (1548, 292), (1550, 325), (1543, 359),
                (1520, 393), (1495, 426), (1470, 459), (1456, 488),
            ] + TD_STOREHOUSE_TAIL,
        ],
        sites=[(335, 296), (856, 306), (668, 472), (1200, 352), (1598, 656), (993, 650)],
        world_scale=0.71, lane_spacing=10, follow_path_facing=True,
        stone_foundations=True, site_path_clearance=104, tower_menu_position=(1290, 874),
        route_forecast_x=939,
        route_names=(("低地近道", "Lower Road"), ("高坡遠路", "Upper Ridge")),
        gate_names=(("東堆房", "East Storehouse"),),
        storehouse_rail=dict(fork=TD_STOREHOUSE_APPROACH[-1], marker=(447, 547), duration=10.0, charges=2),
        route_arrivals=((0, 4), (3, 0), (0, 3), (0, 5), (2, 0), (0, 3), (3, 0), (0, 4), (2, 0)),
        spawn_interval=0.66, battle_music="sorrow", bounty_factor=0.66,
        early_bonus_factor=0.60, carry_divisor=4, opening_health_scale=0.38, enemy_health_scale=0.55,
        briefing="td_east_storehouse_briefing", aftermath="td_east_storehouse_aftermath",
        route_waves=(
            (("ground", "sword", "ground", "ground"),
             ("ground", "sword")),
            (("sword", "grass_spearman", "ground", "sword"),
             ("ground", "sword", "ground")),
            (("ice_halberdier", "sword", "ground", "flying"),
             ("sword", "desert_lancer", "ground", "ground")),
            (("sand_warlock", "ground", "ice_halberdier", "sword", "flying"),
             ("ground", "ice_halberdier", "sword", "desert_lancer")),
            (("ice_halberdier", "sword", "orc_boar_rider", "ground", "flying"),
             ("sword", "flying", "ground", "desert_lancer", "sword")),
            (("orc_colossus", "ground", "ice_halberdier", "sword", "flying", "ground"),
             ("sword", "sand_warlock", "ground", "desert_lancer", "flying")),
            (("ice_halberdier", "sword", "flying", "orc_boar_rider", "ground", "sword"),
             ("ground", "ice_halberdier", "sand_warlock", "flying", "sword", "desert_lancer")),
            (("orc_boar_rider", "ice_halberdier", "sword", "flying", "ground", "sand_warlock", "sword"),
             ("ice_halberdier", "sword", "flying", "ground", "desert_lancer", "ground", "flying")),
            (("orc_colossus", "sword", "ice_halberdier", "ground", "desert_lancer", "flying", "sword", "flying"),
             ("orc_boar_rider", "sand_warlock", "ice_halberdier", "sword", "ground", "flying", "desert_lancer")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[56] = "The East Storehouse Rail"
    TD_CAMPAIGN_ARC_NAMES[12] = ("空匣追查", "The Empty Cases")
    TD_CAMPAIGN_ARC_ATTACKERS[12] = ("舊運輸署的押貨隊", "The Freight Office Escorts")
    TD_MAP_SURVEYS[56] = (
        _("沿崖的東堆房"),
        _("能暫時封閉近道的岔口"),
        _("西口敵軍在岔口分走低地和高坡，兩邊在堆房前合流。遠路比近路長。"),
        _("橫閂有兩次。落閂期間，剛到岔口的近道地面兵會改走高坡。別等他們走過。"))

    class TDStorehouseRail(object):
        def __init__(self, configuration):
            self.marker = configuration["marker"]
            self.duration = configuration["duration"]
            self.charges = configuration["charges"]
            self.remaining = 0.0

        def can_lower(self, game):
            return (self.charges > 0 and self.remaining <= 0.0 and not game.victory
                and not game.game_over and not game.guide_lines and (game.wave_active or bool(game.enemies)))

        def lower(self, game):
            if self.can_lower(game):
                self.charges -= 1
                self.remaining = self.duration
                td_play_sfx("wave_start", "td_event", cooldown=0.4, volume=0.65)

        def divert_at_fork(self, enemy, ridge, destination, dt):
            if self.remaining <= 0.0 or enemy.is_flying or enemy.path_index != 0:
                return
            fork = enemy.fork_distance
            if enemy.distance <= fork < destination:
                time_to_fork = dt * (fork - enemy.distance) / (destination - enemy.distance)
                if time_to_fork < self.remaining:
                    # Both roads have the same prefix. Keep travelled distance
                    # and this frame's overflow when switching to the ridge.
                    enemy.path_index = 1
                    enemy.path, enemy.lengths, enemy.total = ridge

        def advance_timer(self, dt):
            self.remaining = max(0.0, self.remaining - dt)

screen td_storehouse_rail_terrain(rail):
    $ x, y = rail.marker
    $ lowered = rail.remaining > 0.0
    add Solid("#31353c"):
        xcenter x
        ycenter y
        xysize (14, 62)
    add Solid("#ecb268" if lowered else "#949da6"):
        xcenter x
        ycenter y
        xysize ((8, 57) if lowered else (5, 57))

screen td_storehouse_rail_controls(game, rail):
    if not game.victory and not game.game_over:
        frame:
            xcenter 486
            ypos 871
            background Solid("#101e2beb")
            padding (12, 9)
            vbox:
                spacing 5
                textbutton (td_ui("落閂　剩 %d 次", "Lower the rail  ·  %d left") % rail.charges):
                    id "td_storehouse_lower_rail"
                    style "td_button"
                    text_size 24
                    sensitive rail.can_lower(game)
                    action Function(rail.lower, game)
                if rail.remaining > 0.0:
                    text (td_ui("近道已關　%.1f 秒", "Lower road closed  ·  %.1fs") % rail.remaining) size 20 color "#ffd08a"
                else:
                    text td_ui("只改道尚未過岔口的近道地面兵。", "Diverts ground troops before the fork.") size 18 color "#d7e8fc"

label td_east_storehouse_briefing:
    if td_story_choice_value("seal_transfer") == "receipts":
        call td_story_line(td_game.map_image, _("黑鋼統帥"), _("那兩筆簽收是後補的。阿樹，你交匣時，是誰站在簿子旁邊？"),
            "td_story_hero_determined", "td_story_warlord_resolved", "right", _("東堆房的橫閂"))
    elif td_story_choice_value("seal_transfer") == "witness":
        call td_story_line(td_game.map_image, _("黑鋼統帥"), _("阿樹，守門人說你提過匣子。你照你記得的講，我們聽。"),
            "td_story_hero_determined", "td_story_warlord_resolved", "right", _("東堆房的橫閂"))
    elif td_story_choice_value("seal_transfer") == "clasp":
        call td_story_line(td_game.map_image, _("黑鋼統帥"), _("我把匣裡的碎鐵帶來了。阿樹，交到你手上時，匣扣就這樣了嗎？"),
            "td_story_hero_determined", "td_story_warlord_resolved", "right", _("東堆房的橫閂"))
    else:
        call td_story_line(td_game.map_image, _("黑鋼統帥"), _("阿樹嗎？我們來對昨晚那兩個匣。你從哪裡接手的？"),
            "td_story_hero_determined", "td_story_warlord_resolved", "right", _("東堆房的橫閂"))
    call td_story_line(td_game.map_image, _("阿樹"), _("我在坡腳接的。匣子很輕，扣子卻扣著。你問那個收匣的，他還把過秤的紙塞進我手裡。"),
        None, None, "narrator", _("東堆房的橫閂"))
    call td_story_line(td_game.map_image, _("堆房看守"), _("紙在裡頭。岔口的橫閂還能落兩次。等人快走到再放，他們就得繞高坡。"),
        None, None, "narrator", _("東堆房的橫閂"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("過了岔口的照舊。先看低地哪一批跟得緊，再決定什麼時候落閂。"),
        "td_story_hero_determined", None, "left", _("東堆房的橫閂"))
    return

label td_east_storehouse_aftermath:
    call td_story_line(td_game.map_image, _("阿樹"), _("這張就是。匣重寫一斤二兩。下面那欄還有兩筆重的。"),
        None, None, "narrator", _("東堆房的橫閂"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("兩個重的都寫『濕布』。我摸過那批布，包裡硬得能碰出聲。"),
        "td_story_hero_determined", "td_story_crow", "right", _("東堆房的橫閂"))
    call td_story_line(td_game.map_image, _("黑鋼統帥"), _("阿樹，你幫我在抄本上圈出你親手秤的那一格。剩下兩筆，我們去布場問。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right", _("東堆房的橫閂"))
    jump start
