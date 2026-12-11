image td_map_floodgate = "images/tower_defence/level_32_floodgate.png"

init 2 python:
    TD_LEVELS[32] = dict(
        name="水門貨單", map="td_map_floodgate", start_gold=1120, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=440,
        paths=[
            [(26, 338), (1204, 338), (1243, 341), (1280, 351), (1317, 376),
             (1353, 415), (1387, 452), (1418, 484), (1450, 509), (1481, 529), (1506, 532), (1871, 532)],
            [(26, 722), (1193, 722), (1234, 721), (1275, 716), (1309, 700),
             (1345, 671), (1384, 638), (1416, 604), (1450, 574), (1477, 548), (1506, 532), (1871, 532)],
        ],
        sites=[(378, 205), (469, 532), (356, 852), (848, 534),
               (1209, 531), (1340, 190), (1461, 728)],
        stone_foundations=True, site_path_clearance=105.0, lane_spacing=29,
        flood_span=(651, 1070), flood_speed=0.70,
        briefing="td_floodgate_briefing", aftermath="td_floodgate_aftermath",
        spawn_interval=0.45,
        opening_routes=(0, 1, 1, 1, 1, 0, 0, 0, 1),
        waves=(
            ("ground", "ground", "sword", "sword", "ground", "sword", "ground"),
            ("ground", "ice_halberdier", "ground", "sword", "sword", "sword", "ground", "ground"),
            ("sword", "flying", "sword", "ice_halberdier", "ground", "sword", "ice_halberdier", "ground", "ground", "sword"),
            ("ice_halberdier", "ground", "desert_lancer", "ground", "sword", "flying", "ground", "ground", "desert_lancer", "sword", "sword"),
            ("desert_lancer", "ground", "sword", "ice_halberdier", "ground", "ice_halberdier", "sword", "flying", "ground", "desert_lancer", "sword", "ground", "flying"),
            ("flying", "sword", "desert_lancer", "ice_halberdier", "ground", "sand_warlock", "ground", "sword", "flying", "sword", "desert_lancer", "ground", "ground", "sword"),
            ("ice_halberdier", "sand_warlock", "ground", "desert_lancer", "sword", "desert_lancer", "flying", "sword", "ground", "flying", "sword", "ice_halberdier", "ground", "flying", "ground"),
            ("desert_lancer", "flying", "sword", "ice_halberdier", "ground", "sand_warlock", "sword", "sword", "desert_lancer", "flying", "ground", "ice_halberdier", "flying", "sword", "desert_lancer", "ground"),
            ("desert_lancer", "sword", "flying", "ice_halberdier", "sand_warlock", "ground", "sword", "desert_lancer", "flying", "ground", "desert_lancer", "ice_halberdier", "sword", "flying", "ice_halberdier", "flying", "ground"),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[32] = "The Floodgate Manifest"
    TD_MAP_SURVEYS[32] = (
        _("盛京水關"), _("濕石灰與水色青"),
        _("兩條堤道在水關前才會合。河心的島離道路較遠，遠程火力更容易支援兩岸。"),
        _("每波換一條堤道放水。藍色淺水使踏入的地面敵軍速度降到七成，飛兵照常通過。最後一波留意南堤的圖紙竊賊。"))

    def td_flood_route(wave):
        return (wave - 1) % 2

    def td_flood_speed_multiplier(game, enemy):
        span = game.level.get("flood_span")
        if (span and game.wave > 0 and enemy.path_index == td_flood_route(game.wave)
                and span[0] <= enemy.x <= span[1]):
            return game.level["flood_speed"]
        return 1.0

    class TDFloodedDeck(renpy.Displayable):
        def __init__(self, start, end, middle, depth=78, **kwargs):
            super(TDFloodedDeck, self).__init__(**kwargs)
            self.start, self.end, self.middle = start, end, middle
            self.depth = depth

        def render(self, width, height, st, at):
            result = renpy.Render(1920, 1080)
            canvas = result.canvas()
            x0, x1, y = self.start, self.end, self.middle
            deck = (x0, y - self.depth // 2, x1 - x0, self.depth)
            canvas.rect(Color("#197c9d7a"), deck)
            canvas.rect(Color("#95e0ecc0"), deck, 2)
            row_offset = self.depth * 23 // 78
            for row, shift in ((-row_offset, 0), (0, 18), (row_offset, 6)):
                for x in range(x0 + 12 + shift, x1 - 20, 52):
                    canvas.line(Color("#c8f6f196"), (x, y + row), (x + 17, y + row + 2), 2)
            return result

    def td_flood_route_name(route):
        return td_ui("北堤", "North causeway") if route == 0 else td_ui("南堤", "South causeway")


screen td_floodgate_terrain(game):
    if game.wave > 0:
        $ active_route = td_flood_route(game.wave)
        $ flood_start, flood_end = game.level["flood_span"]
        add TDFloodedDeck(flood_start, flood_end, game.paths[active_route][0][1])


screen td_floodgate_status(game):
    if not game.victory and not game.game_over:
        frame:
            xpos 16
            ypos 78
            background Solid("#12242eea")
            padding (13, 9)
            vbox:
                spacing 3
                if game.wave > 0:
                    $ watered_deck = td_flood_route_name(td_flood_route(game.wave))
                    $ speed_pct = int(game.level["flood_speed"] * 100)
                    text (td_ui("%s淹水　地面敵軍速度 %d%%", "%s flooded  ·  Ground speed %d%%") % (watered_deck, speed_pct)) size 22 color "#a9eeff"
                if game.wave < game.max_waves:
                    $ coming_deck = td_flood_route_name(td_flood_route(game.wave + 1))
                    text (td_ui("第 %d 波放水：%s", "Wave %d flood: %s") % (game.wave + 1, coming_deck)) size 18 color "#ffe4a6"


label td_floodgate_briefing:
    call td_story_line(td_game.map_image, _("鴉"), _("北驛那筆運銀的錢，水關也有登記。同一艘船，這張寫銀錠，另一張寫修水門的木料。"),
        "td_story_hero_determined", "td_story_crow", "right", _("水門貨單"), cue="document")
    call td_story_line(td_game.map_image, _("斷牙戰主・格魯罕"), _("船還綁著。你先看看閘底那兩個人，水都淹到胸口了。"),
        "td_story_hero_determined", "td_story_orc_warchief", "right", _("水門貨單"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("你拉人，我守堤。鴉，把船槳收了。"),
        "td_story_hero_determined", "td_story_orc_warchief", "left", _("水門貨單"))
    call td_story_line(td_game.map_image, _("鴉"), _("有個人抱著木匣從船尾下去了。匣子沒沾水，繩卻是水門工坊的紅繩。"),
        "td_story_hero_determined", "td_story_crow", "right", _("水門貨單"))
    return


label td_floodgate_aftermath:
    call td_story_line(td_game.map_image, _("斷牙戰主・格魯罕"), _("兩個都上來了。年輕那個腳還在抖，先問我他師父的鞋有沒有撿到。"),
        "td_story_hero_determined", "td_story_orc_warchief_smile", "right", _("水門貨單"))
    if td_game.thief_loot_collected:
        call td_story_line(td_game.map_image, _("斷牙戰主・格魯罕"), _("你們搶回的圖是魔法台的。紙角打兩個孔，原本要送去工坊，誰把它拴到銀船上？"),
            "td_story_hero_determined", "td_story_orc_warchief", "right", _("水門貨單"))
    call td_story_line(td_game.map_image, _("鴉"), _("我把兩張貨單對過了。錢出自軍營，簽收卻是救濟倉。末尾這個人今天還活著，我去找。"),
        "td_story_hero_determined", "td_story_crow", "right", _("水門貨單"), cue="document")
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("騎北驛那匹去。換件舊衣，軍牌留在這裡。"),
        "td_story_hero_determined", "td_story_crow", "left", _("水門貨單"))
    jump start
