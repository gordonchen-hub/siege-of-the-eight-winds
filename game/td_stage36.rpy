image td_map_dye_works = "images/tower_defence/level_36_dye_works.png"

init 2 python:
    TD_LEVELS[36] = dict(
        name="染坊的後門", map="td_map_dye_works", start_gold=1060, gate_hp=5, south_gate_hp=5,
        max_waves=9, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=520,
        paths=[
            [(23, 516), (115, 514), (207, 516), (304, 521), (370, 521),
             (417, 516), (455, 494), (491, 465), (539, 440), (591, 417),
             (642, 396), (688, 373), (731, 343), (776, 311), (821, 280),
             (868, 258), (920, 242), (983, 232), (1050, 233), (1112, 241),
             (1183, 252), (1277, 263), (1369, 270), (1463, 272), (1562, 278),
             (1664, 283), (1751, 286), (1809, 292)],
            [(23, 516), (115, 514), (207, 516), (304, 521), (370, 521),
             (417, 516), (451, 546), (483, 582), (525, 619), (568, 665),
             (625, 692), (689, 720), (753, 739), (826, 756), (890, 769),
             (965, 772), (1050, 772), (1141, 769), (1240, 766), (1341, 777),
             (1442, 779), (1538, 786), (1634, 788), (1714, 795), (1759, 800)],
        ],
        sites=[(735, 210), (1127, 417), (695, 884), (1253, 909), (636, 523)],
        stone_foundations=True, site_path_clearance=105.0, lane_spacing=22,
        briefing="td_dye_works_briefing", aftermath="td_dye_works_aftermath",
        spawn_interval=0.55, battle_music="grass",
        route_waves=(
            (("ground", "sword", "ground", "ice_halberdier"),
             ("sword", "ground", "desert_lancer", "sword")),
            (("ice_halberdier", "ground", "sword", "sand_warlock", "ground"),
             ("desert_lancer", "sword", "ground", "desert_lancer", "sword")),
            (("flying", "sword", "flying", "ground", "flying"),
             ("ground", "ice_halberdier", "sword", "sand_warlock", "ice_halberdier")),
            (("ground", "orc_boar_rider", "sword", "ice_halberdier", "ground", "sword"),
             ("desert_lancer", "flying", "sword", "flying", "desert_lancer")),
            (("desert_lancer", "sword", "flying", "ground", "sword", "desert_lancer"),
             ("orc_boar_rider", "ground", "ice_halberdier", "ground", "sand_warlock", "sword")),
            (("flying", "sword", "desert_lancer", "flying", "sword", "ground"),
             ("ice_halberdier", "orc_boar_rider", "ground", "sand_warlock", "sword", "ice_halberdier")),
            (("ice_halberdier", "ground", "orc_boar_rider", "ground", "sand_warlock", "sword", "flying"),
             ("flying", "desert_lancer", "flying", "ground", "desert_lancer", "flying")),
            (("desert_lancer", "flying", "ground", "desert_lancer", "sword", "flying", "sword"),
             ("ice_halberdier", "orc_boar_rider", "ground", "sword", "sand_warlock", "flying", "ground")),
            (("orc_boar_rider", "ice_halberdier", "sword", "flying", "desert_lancer", "sand_warlock", "ground"),
             ("flying", "desert_lancer", "sword", "orc_boar_rider", "ice_halberdier", "sword", "flying")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[36] = "Back Doors of the Dye Works"
    TD_CAMPAIGN_ARC_NAMES[8] = ("夜印追查", "The Borrowed Seal")
    TD_CAMPAIGN_ARC_ATTACKERS[8] = ("淨夜軍餘部", "Nightwatch Army Remnants")
    TD_MAP_SURVEYS[36] = (
        _("西側染坊"), _("兩扇各自通行的院門"),
        _("敵軍從西口入場，在染場前分成兩隊。北路通帳房，南路通染工撤出的院子。"),
        _("北門和南院各有耐久，任何一扇被攻破就會敗北。分岔前可用同一組火力，分岔後要各自留守。"))

screen td_dual_gate_markers(game):
    $ route_gates = game.level.get("route_gate_indices")
    for defense, (hp, maximum) in enumerate(game.defense_states()):
        $ route = route_gates.index(defense) if route_gates else defense
        $ end_x, end_y = game.paths[route][-1]
        $ marker_x, marker_y = game.level.get("gate_marker_position", (end_x - 45 if end_x >= 960 else end_x + 45, end_y + 63))
        frame:
            xcenter marker_x
            ycenter marker_y
            padding (12, 4)
            background Solid("#0b192de5")
            text ("%s  %d/%d" % (game.dual_gate_name(defense), hp, maximum)) size 19 color ("#ffd09e" if hp <= 2 else "#e5f1ff")

label td_dye_works_briefing:
    call td_story_line(td_game.map_image, _("染工"), _("有，那晚我值夜。『退印』這一張本來是要走北門的。有人塞了三個銅板，叫我送木盒去南院。"),
        "td_story_hero_determined", None, "narrator", _("染坊的後門"), cue="document")
    call td_story_line(td_game.map_image, _("鴉"), _("你打開看了嗎？"),
        "td_story_hero_determined", "td_story_crow", "right", _("染坊的後門"))
    call td_story_line(td_game.map_image, _("染工"), _("有股酒味。他們說是洗印的。我家也洗印，沒人拿酒洗。"),
        "td_story_hero_determined", None, "narrator", _("染坊的後門"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("那盒我跟你去找。工人先從南院退，北門留一隊看帳房。兩邊都要守。"),
        "td_story_hero_determined", "td_story_crow", "left", _("染坊的後門"))
    return

label td_dye_works_aftermath:
    call td_story_line(td_game.map_image, _("染工"), _("盒還在。拆得開嗎？別把布扯破，那是我女兒縫的。"),
        "td_story_hero_determined", None, "narrator", _("染坊的後門"))
    call td_story_line(td_game.map_image, _("鴉"), _("這是新刻的，連缺的角都照著做。看盒底，誰家會拿砲管的驗收單墊木盒？"),
        "td_story_hero_determined", "td_story_crow", "right", _("染坊的後門"), cue="document")
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("把單子翻過來。送去哪一間鑄場，上頭有押車人的名字。"),
        "td_story_hero_determined", "td_story_crow", "left", _("染坊的後門"))
    jump start
