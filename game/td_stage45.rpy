image td_map_abandoned_boatyard = "images/tower_defence/level_45_abandoned_boatyard.png"

init 2 python:
    TD_BOATYARD_JOINED_PATH = [
        (1011, 671), (1048, 702), (1092, 729), (1139, 747), (1189, 762),
        (1241, 775), (1298, 783), (1357, 787), (1414, 787), (1471, 787),
        (1528, 783), (1586, 778), (1639, 777), (1691, 782), (1732, 780),
        (1757, 770), (1775, 751),
    ]
    TD_LEVELS[45] = dict(
        name="廢船埠的空船牌", map="td_map_abandoned_boatyard", start_gold=285, gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=130,
        paths=[
            [
                (28, 366), (95, 348), (158, 333), (220, 320), (258, 313),
                (294, 313), (335, 318), (379, 328), (418, 337), (459, 351),
                (495, 370), (519, 393), (540, 427), (557, 467), (573, 498),
                (601, 519), (637, 537), (674, 553), (712, 568), (751, 582),
                (790, 595), (829, 605), (875, 616), (911, 626), (946, 638),
                (976, 652),
            ] + TD_BOATYARD_JOINED_PATH,
            [
                (1890, 249), (1784, 253), (1682, 253), (1602, 260), (1540, 268),
                (1481, 278), (1430, 294), (1385, 320), (1349, 346), (1319, 376),
                (1290, 414), (1265, 458), (1245, 496), (1218, 527), (1190, 550),
                (1149, 574), (1110, 598), (1076, 621), (1042, 645),
            ] + TD_BOATYARD_JOINED_PATH,
        ],
        sites=[(320, 479), (811, 444), (1516, 419), (1435, 626)],
        tower_menu_position=(960, 940),
        stone_foundations=True, site_path_clearance=140.0, lane_spacing=18,
        route_names=(("西路", "West Road"), ("東路", "East Road")),
        follow_path_facing=True, boat_plates_required=1,
        briefing="td_boatyard_briefing", aftermath="td_boatyard_aftermath",
        spawn_interval=0.52, battle_music="frost",
        bounty_factor=0.49, early_bonus_factor=0.60, carry_divisor=3,
        opening_health_scale=0.33, enemy_health_scale=0.56,
        route_waves=(
            (("ground", "sword", "grass_spearman", "ground", "steppe_archer"),
             ("ground", "desert_lancer", "sword", "ice_halberdier", "ground")),
            (("desert_lancer", "flying", "sword", "sand_warlock", "ground", "steppe_archer"),
             ("ice_halberdier", "ground", "sword", "sand_warlock", "grass_spearman")),
            (("ice_halberdier", "boar_raider", "sword", "sand_warlock", "ground", "desert_lancer"),
             ("flying", "steppe_archer", "flying", "sword", "ground", "flying")),
            (("sword", "ice_halberdier", "boat_plate_runner", "flying", "ground", "steppe_archer"),
             ("orc_boar_rider", "grass_spearman", "flying", "sand_warlock", "sword", "desert_lancer", "ground")),
            (("flying", "flying", "steppe_archer", "ground", "flying", "desert_lancer", "steppe_archer"),
             ("ice_halberdier", "sand_warlock", "orc_boar_rider", "desert_scorpion", "sword", "ground", "ice_halberdier")),
            (("orc_boar_rider", "ice_halberdier", "sword", "sand_warlock", "ground", "desert_lancer", "sword"),
             ("steppe_archer", "sword", "boat_plate_runner", "flying", "steppe_archer", "grass_spearman", "flying")),
            (("orc_colossus", "ground", "ice_halberdier", "sword", "steppe_archer", "desert_lancer", "sand_warlock"),
             ("flying", "desert_lancer", "flying", "sword", "orc_boar_rider", "ground", "flying")),
            (("flying", "orc_boar_rider", "steppe_archer", "flying", "sand_warlock", "ground", "ice_halberdier"),
             ("orc_boar_rider", "flying", "sword", "ice_halberdier", "desert_lancer", "flying", "sword", "steppe_archer")),
            (("ice_halberdier", "orc_boar_rider", "sword", "boat_plate_runner", "steppe_archer", "flying", "sand_warlock", "flying"),
             ("orc_colossus", "flying", "desert_lancer", "ice_halberdier", "flying", "steppe_archer", "ground", "sword")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[45] = "The Boatyard's Unclaimed Plate"
    TD_MAP_SURVEYS[45] = (
        _("廢船埠"), _("擱置的舊船和卸貨棚"),
        _("東西兩路從相反方向進場，在卸貨棚前合流。"),
        _("守住卸貨棚，並從第 4、6、9 波帶金色標記的信差手上截獲至少一塊船牌。"))
    TDEnemy.DATA["boat_plate_runner"] = dict(name=_("船牌信差"), image="td_enemy_thief",
        hp=260, speed=102, reward=37, armor=0.7, zoom=0.64, damage=17,
        attack_time=0.79, blockable=True, bar_offset=74)

screen td_boatyard_objective(game):
    frame:
        xpos 16
        ypos 78
        background Solid("#121e2be8")
        padding (14, 8)
        text (td_ui("已截獲船牌 %d 塊", "Boat plates recovered: %d") % game.boat_plates_recovered
              if game.boat_plates_recovered else
              td_ui("攔下船牌信差　波次 4、6、9", "Intercept a courier in wave 4, 6 or 9")):
            size 21
            color ("#b6e8c2" if game.boat_plates_recovered else "#ffe6a5")

label td_boatyard_briefing:
    call td_story_line(td_game.map_image, _("船匠"), _("車夫把牌丟進桶裡，空手就走了。桶這會兒也沒了。"),
        None, None, "narrator", _("廢船埠的空船牌"))
    call td_story_line(td_game.map_image, _("鴉"), _("剛才有三個跑腿從棚口出去，每人都往腰帶裡塞了一塊牌。"),
        "td_story_hero_determined", "td_story_crow", "right", _("廢船埠的空船牌"))
    call td_story_line(td_game.map_image, _("船匠"), _("他們繞一圈還會回卸貨棚。旁邊有船等著，東西一過手就順水走了。"),
        None, None, "narrator", _("廢船埠的空船牌"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("把棚口守住。帶牌的有一個攔下來就夠。"),
        "td_story_hero_determined", "td_story_crow", "left", _("廢船埠的空船牌"))
    return

label td_boatyard_aftermath:
    call td_story_line(td_game.map_image, _("鴉"), _("正面刻著個四，孔卻打了兩次。你看，背面還開了槽。"),
        "td_story_hero_determined", "td_story_crow", "right", _("廢船埠的空船牌"), cue="document")
    call td_story_line(td_game.map_image, _("船匠"), _("那是插車架用的。繩子一拆，掛船尾的牌就能拿去當車牌。"),
        None, None, "narrator", _("廢船埠的空船牌"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("牌子能換，裝滿的船還是會沉下去一截。有人記水線嗎？"),
        "td_story_hero_determined", "td_story_crow", "left", _("廢船埠的空船牌"))
    call td_story_line(td_game.map_image, _("船匠"), _("潮尺站有簿子。我知道哪個人值昨晚的班，等我去拿外衣。"),
        None, None, "narrator", _("廢船埠的空船牌"))
    jump start
