image td_map_old_bell_tower = "images/tower_defence/level_35_old_bell_tower.png"

init 2 python:
    TD_LEVELS[35] = dict(
        name="舊鐘樓", map="td_map_old_bell_tower", start_gold=1020, gate_hp=5,
        max_waves=8, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=500,
        paths=[
            [(29, 255), (115, 244), (184, 223), (247, 201), (322, 174),
             (402, 157), (459, 153), (517, 165), (586, 187), (660, 217),
             (723, 236), (787, 250), (844, 257), (930, 264), (1011, 277),
             (1091, 290), (1148, 313), (1206, 347), (1263, 390), (1321, 444),
             (1367, 484), (1412, 519), (1461, 531), (1544, 531), (1665, 527),
             (1768, 525), (1796, 529)],
            [(29, 886), (115, 873), (201, 852), (264, 849), (339, 857),
             (413, 873), (488, 889), (574, 902), (632, 893), (700, 878),
             (781, 850), (861, 824), (942, 801), (1011, 797), (1079, 777),
             (1143, 748), (1194, 717), (1246, 658), (1286, 615), (1325, 572),
             (1367, 545), (1412, 519), (1461, 531), (1544, 531), (1665, 527),
             (1768, 525), (1796, 529)],
        ],
        sites=[(350, 304), (456, 746), (1177, 179), (973, 935), (1513, 393), (1541, 679)],
        stone_foundations=True, site_path_clearance=105.0, lane_spacing=22,
        briefing="td_old_bell_briefing", aftermath="td_old_bell_aftermath",
        battle_music="desert", spawn_interval=0.46, enemy_health_scale=0.63,
        # Each row gives the north and south columns in deployment order.
        route_waves=(
            (("ground", "ground", "sword", "ground", "ice_halberdier"),
             ("sword", "ground", "sword", "desert_lancer", "ground")),
            (("ice_halberdier", "ground", "ice_halberdier", "sword", "ground", "sword"),
             ("desert_lancer", "ground", "flying", "sword", "flying", "desert_lancer")),
            (("flying", "ground", "flying", "sword", "flying", "ground", "flying"),
             ("ice_halberdier", "ice_halberdier", "ground", "sand_warlock", "sword", "ice_halberdier")),
            (("orc_boar_rider", "ice_halberdier", "ground", "sword", "sand_warlock", "ice_halberdier", "ground"),
             ("desert_lancer", "sword", "desert_lancer", "flying", "sword", "desert_lancer", "ground")),
            (("sword", "desert_lancer", "ground", "desert_lancer", "sword", "flying", "desert_lancer", "ground"),
             ("ice_halberdier", "ground", "orc_boar_rider", "sand_warlock", "ice_halberdier", "ground", "sword")),
            (("ice_halberdier", "flying", "sand_warlock", "flying", "sword", "flying", "ice_halberdier", "ground"),
             ("orc_boar_rider", "ground", "desert_lancer", "ice_halberdier", "sword", "orc_boar_rider", "ground", "sword")),
            (("desert_lancer", "flying", "sword", "desert_lancer", "flying", "ground", "desert_lancer", "sword", "flying"),
             ("ice_halberdier", "ice_halberdier", "orc_boar_rider", "ground", "sand_warlock", "ice_halberdier", "sword", "ground")),
            (("orc_boar_rider", "ground", "ice_halberdier", "flying", "desert_lancer", "sand_warlock", "flying", "sword", "orc_boar_rider"),
             ("flying", "desert_lancer", "ice_halberdier", "ground", "desert_lancer", "flying", "orc_boar_rider", "ice_halberdier", "sword", "flying")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[35] = "The Old Bell Tower"
    TD_MAP_SURVEYS[35] = (
        _("老城鐘樓"), _("繞過鐘樓的南北石路"),
        _("北路與南路分開繞過鐘樓，在東門前才合流。兩邊各有兩處前線陣地，合流後另有兩處。"),
        _("每波南北兩路都有敵人。先看這波哪一路有飛兵或重甲，再決定要分兩邊守，還是把火力留到東門。"))

screen td_routed_wave_forecast(game):
    if not game.victory and not game.game_over:
        $ columns = game.level["route_waves"][min(game.wave, game.max_waves - 1)]
        $ route_names = game.level.get("route_names", (("北路", "North"), ("南路", "South")))
        $ forecast_title = td_ui("首波兩路進軍", "First wave: both roads") if game.wave == 0 else td_ui("第 %d 波兩路進軍", "Wave %d: both roads") % (game.wave + 1)
        $ final_title = td_ui("最後一波・兩路進軍", "Final wave: both roads")
        if game.level.get("shared_road_entries"):
            $ openings = td_ui("兩處出兵", "two entry points") if all(columns) else td_ui("西口出兵", "west entry")
            $ forecast_title = td_ui("第 %d 波・%s", "Wave %d: %s") % (game.wave + 1, openings)
            $ final_title = td_ui("最後一波・兩處出兵", "Final wave: two entry points")
        elif len(columns) == 1:
            $ forecast_title = td_ui("第 %d 波・岸路進軍", "Wave %d: along the bank") % (game.wave + 1)
            $ final_title = td_ui("最後一波・岸路進軍", "Final wave: along the bank")
        elif len(route_names) == 3:
            $ directions = td_ui("三路進軍", "three roads") if all(columns) else td_ui("兩路進軍", "two roads")
            $ forecast_title = td_ui("第 %d 波・%s", "Wave %d: %s") % (game.wave + 1, directions)
            $ final_title = td_ui("最後一波・%s", "Final wave: %s") % directions
        $ arrivals = game.level.get("route_arrivals")
        if arrivals and any(arrivals[min(game.wave, game.max_waves - 1)]):
            $ forecast_title = td_ui("第 %d 波・分批抵達", "Wave %d: staggered arrivals") % (game.wave + 1)
            $ final_title = td_ui("最後一波・分批抵達", "Final wave: staggered arrivals")
        frame:
            xcenter game.level.get("route_forecast_x", 960)
            ypos 16
            background Solid("#0d1727e8")
            padding (14, 8)
            vbox:
                spacing 5
                if game.wave < game.max_waves:
                    text forecast_title size 19 color "#ffe3a5" xalign 0.5
                    for route, (column, route_name) in enumerate(zip(columns, route_names)):
                        $ title = td_ui(*route_name)
                        if column:
                            $ fliers = column.count("flying")
                            $ heavy = sum(TDEnemy.DATA[kind]["armor"] >= 5 for kind in column)
                            $ details = td_ui("%s %d 人・飛兵 %d・重甲 %d", "%s %d / Air %d / Armor %d") % (title, len(column), fliers, heavy)
                            if arrivals and arrivals[game.wave][route]:
                                $ details += td_ui("・第 %d 秒起", " / from %ds") % arrivals[game.wave][route]
                            text details size 18 color "#d7e8fc"
                        else:
                            text (td_ui("%s 無進攻", "%s: clear") % title) size 18 color "#aab9ca"
                else:
                    text final_title size 19 color "#ffe3a5"

screen td_route_arrival_markers(game):
    if not game.victory and not game.game_over:
        $ countdown_text = td_ui(*game.level.get("route_entry_countdown", ("%s・%d 秒後出兵", "%s: troops in %ds")))
        for route, x, y in game.level["route_entry_markers"]:
            $ title = td_ui(*game.level["route_names"][route])
            $ seconds = game.route_arrival_remaining(route) if game.wave_active else None
            frame:
                xcenter x
                ycenter y
                padding (10, 4)
                background Solid("#142434eb")
                text (countdown_text % (title, math.ceil(seconds)) if seconds else title):
                    size 20
                    color ("#ffdfa2" if seconds else "#e3edf7")

label td_old_bell_briefing:
    call td_story_line(td_game.map_image, _("老里正"), _("先別敲。鐘架剛換，我茶還擱在上面。"),
        "td_story_hero_determined", None, "narrator", _("舊鐘樓"))
    call td_story_line(td_game.map_image, _("鴉"), _("好。這兩張單子，你幫我看一下。印是你借的？"),
        "td_story_hero_determined", "td_story_crow", "right", _("舊鐘樓"), cue="document")
    call td_story_line(td_game.map_image, _("老里正"), _("我借了，門也開了。可我只放夜班那幾個回家。鐘還沒響，我就鎖回去了。"),
        "td_story_hero_determined", None, "narrator", _("舊鐘樓"))
    call td_story_line(td_game.map_image, _("斷牙戰主・格魯罕"), _("等一下。那晚鐘架還躺在地上。南路有兵，北邊那排也不是來買茶的。"),
        "td_story_hero_determined", "td_story_orc_warchief", "right", _("舊鐘樓"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("把茶端下來，人先退到門裡。兩邊都來了，別把守軍全叫去一條路。"),
        "td_story_hero_determined", "td_story_orc_warchief", "left", _("舊鐘樓"))
    return

label td_old_bell_aftermath:
    call td_story_line(td_game.map_image, _("斷牙戰主・格魯罕"), _("我找到了。簿上寫的是北門。那晚我運木頭到北門，等到天亮，門才開給我。"),
        "td_story_hero_determined", "td_story_orc_warchief", "right", _("舊鐘樓"), cue="document")
    call td_story_line(td_game.map_image, _("老里正"), _("我開的是南側小門。回去還印的時候，門房說有人替我收了。這筆是誰補的？"),
        "td_story_hero_determined", None, "narrator", _("舊鐘樓"))
    call td_story_line(td_game.map_image, _("鴉"), _("還有半行。『西側染坊收回。』筆跡和倉簿一樣。"),
        "td_story_hero_determined", "td_story_crow", "right", _("舊鐘樓"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("把原簿留給師傅。鴉，你抄那半行，我去染坊問誰值夜。"),
        "td_story_hero_determined", "td_story_crow", "left", _("舊鐘樓"))
    jump start
