image td_map_east_store = "images/tower_defence/level_38_east_store.png"

init 2 python:
    TD_LEVELS[38] = dict(
        name="東庫的空車", map="td_map_east_store", start_gold=1100, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=580,
        paths=[
            [(24, 582), (149, 580), (209, 577), (257, 564), (300, 534),
             (348, 512), (394, 492), (451, 481), (510, 479), (566, 485),
             (626, 495), (682, 510), (727, 528), (777, 566), (831, 613),
             (881, 644), (932, 667), (992, 689), (1056, 704), (1110, 710),
             (1167, 713), (1217, 706), (1271, 698), (1309, 701), (1348, 710),
             (1404, 720), (1581, 720), (1721, 720), (1749, 720)],
            [(1225, 30), (1251, 100), (1282, 165), (1319, 212), (1367, 248),
             (1417, 286), (1462, 319), (1497, 355), (1507, 393), (1487, 428),
             (1447, 468), (1408, 507), (1371, 547), (1338, 590), (1314, 635),
             (1296, 668), (1309, 701), (1348, 710), (1404, 720), (1581, 720),
             (1721, 720), (1749, 720)],
        ],
        sites=[(316, 302), (593, 696), (1152, 494), (1703, 443), (1487, 901)],
        stone_foundations=True, site_path_clearance=135.0, lane_spacing=20,
        route_names=(("西路", "West"), ("北路", "North")),
        freight_barriers=((746, 545), (1416, 499)),
        briefing="td_east_store_briefing", aftermath="td_east_store_aftermath",
        spawn_interval=0.48, battle_music="frost",
        route_waves=(
            (("ground", "sword", "ground", "sword", "ice_halberdier"),
             ("sword", "ground", "desert_lancer", "sword")),
            (("ground", "ice_halberdier", "sword", "ground", "sand_warlock"),
             ("desert_lancer", "flying", "ground", "flying", "sword")),
            (("sword", "desert_lancer", "ground", "flying", "sword", "desert_lancer"),
             ("ice_halberdier", "ground", "orc_boar_rider", "sand_warlock", "ground")),
            (("flying", "sword", "flying", "desert_lancer", "sword", "flying"),
             ("orc_boar_rider", "ground", "ice_halberdier", "ground", "sand_warlock", "ice_halberdier")),
            (("orc_boar_rider", "ice_halberdier", "ground", "sand_warlock", "sword", "orc_boar_rider"),
             ("desert_lancer", "flying", "ground", "flying", "desert_lancer", "sword")),
            (("ground", "sword", "orc_boar_rider", "flying", "ice_halberdier", "ground", "desert_lancer"),
             ("desert_lancer", "ground", "flying", "desert_lancer", "sword", "flying", "desert_lancer")),
            (("ice_halberdier", "sword", "desert_lancer", "sand_warlock", "orc_boar_rider", "flying", "ground"),
             ("orc_colossus", "ground", "sword", "ice_halberdier", "flying", "sword", "ground")),
            (("orc_boar_rider", "ice_halberdier", "sword", "sand_warlock", "ground", "orc_boar_rider", "flying", "desert_lancer"),
             ("flying", "desert_lancer", "flying", "sword", "desert_lancer", "orc_boar_rider", "ground")),
            (("ice_halberdier", "orc_boar_rider", "sword", "flying", "ground", "sand_warlock", "orc_boar_rider", "desert_lancer"),
             ("desert_lancer", "ice_halberdier", "flying", "ground", "sword", "flying", "orc_boar_rider", "desert_lancer")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[38] = "The Empty Wagon"
    TD_MAP_SURVEYS[38] = (
        _("盛京東庫"), _("西側卸貨路與北倉彎道"),
        _("西路繞卸貨場，北路沿倉牆急彎，兩路到東門前才合流。"),
        _("可選一條路落貨欄，五秒內拖慢經過的地面敵人。飛兵可越過，兩路共用復位時間。"))

    class TDFreightBarriers(object):
        ACTIVE_TIME = 5.0
        REARM_TIME = 22.0
        HALF_LENGTH = 68.0

        def __init__(self, path_data, positions):
            self.distances = tuple(td_closest_path_distance(road, lengths, *point)[1]
                for (road, lengths, total), point in zip(path_data, positions))
            self.route = None
            self.remaining = 0.0
            self.cooldown = 0.0

        def can_lower(self, game):
            return ((game.wave_active or game.enemies) and not game.victory and not game.game_over
                and not game.guide_lines and self.cooldown <= 0.0)

        def lower(self, game, route):
            if route not in (0, 1) or not self.can_lower(game):
                return
            self.route = route
            self.remaining = self.ACTIVE_TIME
            self.cooldown = self.REARM_TIME
            td_play_sfx("ui_click", "td_ui", cooldown=0.08, volume=0.78)

        def update(self, dt):
            self.remaining = max(0.0, self.remaining - dt)
            self.cooldown = max(0.0, self.cooldown - dt)
            if self.remaining <= 0.0:
                self.route = None

        def slows(self, enemy):
            return (self.route == enemy.path_index and self.remaining > 0.0 and
                abs(enemy.distance - self.distances[self.route]) <= self.HALF_LENGTH)

    class TDFreightBarrierTerrain(renpy.Displayable):
        def __init__(self, path_data, barriers, **kwargs):
            super(TDFreightBarrierTerrain, self).__init__(**kwargs)
            self.rows = tuple(td_point_and_tangent_on_path(road, lengths, distance)
                for (road, lengths, total), distance in zip(path_data, barriers.distances))
            self.active_route = barriers.route

        def render(self, width, height, st, at):
            result = renpy.Render(1920, 1080)
            canvas = result.canvas()
            for index, (x, y, tx, ty) in enumerate(self.rows):
                left = (int(x - ty * 43), int(y + tx * 43))
                right = (int(x + ty * 43), int(y - tx * 43))
                for endpoint in (left, right):
                    canvas.circle(Color("#3b291b"), endpoint, 9)
                    canvas.circle(Color("#e4c37d"), endpoint, 6)
                if self.active_route == index:
                    canvas.line(Color("#48321e"), left, right, 13)
                    canvas.line(Color("#dca257"), left, right, 5)
            return result

screen td_east_store_controls(game, barriers):
    if not game.victory and not game.game_over:
        frame:
            xcenter 960
            yalign 0.985
            background Solid("#0d1727f2")
            padding (11, 8)
            hbox:
                spacing 9
                for route, route_name in enumerate(game.level["route_names"]):
                    $ title = td_ui(*route_name)
                    $ current = route == barriers.route
                    $ label = td_ui("%s貨欄 %.1f 秒", "%s barrier %.1fs") % (title, barriers.remaining) if current else td_ui("落%s貨欄", "Lower %s barrier") % title
                    textbutton label:
                        xysize (172, 52)
                        text_size 19
                        text_insensitive_color ("#ffe2ad" if current else "#a8b9cb")
                        background Solid("#354b65")
                        hover_background Solid("#496b8d")
                        insensitive_background Solid("#675030" if current else "#253244")
                        sensitive barriers.can_lower(game)
                        action Function(barriers.lower, game, route)
                $ status = td_ui("共用復位 %.0f 秒", "Rearming %.0fs") % math.ceil(barriers.cooldown) if barriers.cooldown else td_ui("減速地面敵軍", "Slows ground troops")
                text status size 18 color "#d5e4f8" yalign 0.5

label td_east_store_briefing:
    call td_story_line(td_game.map_image, _("庫吏"), _("車票寫的是空車。你要看實重，就得把秤底這聯撕下來。往年沒人來要。"),
        "td_story_hero_determined", None, "narrator", _("東庫的空車"))
    call td_story_line(td_game.map_image, _("鴉"), _("空車也能重一千六百斤？手先別鬆，墨還沒乾。"),
        "td_story_hero_determined", "td_story_crow", "right", _("東庫的空車"))
    call td_story_line(td_game.map_image, _("庫吏"), _("西邊、北邊的貨欄都能落。人手只夠顧一頭，落了得等他們把欄子拉回去。"),
        "td_story_hero_determined", None, "narrator", _("東庫的空車"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("你帶著秤聯從東門走。欄子留給我，飛得過去的就交給弓手。"),
        "td_story_hero_determined", "td_story_crow", "left", _("東庫的空車"))
    return

label td_east_store_aftermath:
    call td_story_line(td_game.map_image, _("庫吏"), _("原件我帶著。可每次交割，取貨的人還會拿走一張副聯。這一張他沒領。"),
        "td_story_hero_determined", None, "narrator", _("東庫的空車"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("因為領貨的人沒到。後頭有人用空車的號碼補簽，才把它送進議事廳。"),
        "td_story_hero_determined", "td_story_crow", "right", _("東庫的空車"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("別讓兩張聯一起走。你帶原件從小門過，我帶這張去問正門的人。"),
        "td_story_hero_determined", "td_story_crow", "left", _("東庫的空車"))
    jump start
