image td_map_council_hearing = "images/tower_defence/level_40_council_hearing.png"

init 2 python:
    TD_LEVELS[40] = dict(
        name="日出前的名冊", map="td_map_council_hearing", start_gold=1240, gate_hp=6,
        max_waves=10, allowed=["arrow", "barracks", "magic", "cannon"], star_gold=650,
        paths=[
            [(24, 326), (137, 325), (220, 324), (264, 319), (312, 305),
             (358, 288), (404, 269), (456, 247), (510, 228), (564, 217),
             (618, 213), (669, 217), (725, 228), (782, 243), (841, 269),
             (899, 306), (952, 344), (1005, 388), (1062, 433), (1115, 475),
             (1160, 505), (1191, 518), (1349, 519), (1466, 519), (1562, 518),
             (1647, 516)],
            [(24, 770), (138, 769), (226, 769), (278, 775), (330, 792),
             (381, 816), (444, 845), (496, 860), (548, 870), (632, 870),
             (702, 861), (761, 846), (820, 824), (881, 797), (934, 760),
             (981, 721), (1027, 674), (1073, 624), (1110, 576), (1151, 543),
             (1191, 518), (1349, 519), (1466, 519), (1562, 518), (1647, 516)],
        ],
        sites=[(256, 487), (599, 375), (598, 752), (1205, 265), (1261, 803)],
        stone_foundations=True, site_path_clearance=105.0, lane_spacing=22,
        briefing="td_council_hearing_briefing", aftermath="td_council_hearing_aftermath",
        spawn_interval=0.49, battle_music="boss",
        # Source road, starting node and first allowed wave for each document.
        hearing_routes=((0, 8, 2), (1, 10, 4), (0, 16, 6)),
        route_waves=(
            (("ground", "sword", "ground", "ice_halberdier", "ground"),
             ("sword", "ground", "sword", "desert_lancer", "ground")),
            (("sword", "night_seizer", "ground", "flying", "ice_halberdier", "sword"),
             ("ground", "desert_lancer", "sword", "ground", "ground")),
            (("flying", "ground", "ice_halberdier", "sand_warlock", "ground", "flying"),
             ("sword", "ground", "orc_boar_rider", "ground", "ice_halberdier", "sword")),
            (("orc_boar_rider", "ground", "ice_halberdier", "ground", "sword", "flying"),
             ("night_seizer", "sword", "desert_lancer", "ground", "flying", "sword", "ground")),
            (("flying", "ice_halberdier", "ground", "flying", "orc_boar_rider", "ground", "sword"),
             ("ice_halberdier", "ground", "sword", "sand_warlock", "ground", "sword", "desert_lancer")),
            (("orc_colossus", "night_seizer", "sword", "ground", "flying", "ice_halberdier", "sword"),
             ("desert_lancer", "flying", "ground", "flying", "sword", "ground", "desert_lancer")),
            (("sword", "ice_halberdier", "orc_boar_rider", "sand_warlock", "ground", "flying", "sword"),
             ("flying", "ground", "desert_lancer", "night_seizer", "ground", "orc_boar_rider", "sword", "ground")),
            (("flying", "ice_halberdier", "ground", "orc_boar_rider", "ground", "sand_warlock", "flying", "sword"),
             ("orc_colossus", "sword", "ground", "ice_halberdier", "sword", "flying", "ground", "desert_lancer")),
            (("orc_boar_rider", "sword", "ice_halberdier", "ground", "flying", "ground", "desert_lancer", "sword"),
             ("flying", "desert_lancer", "ground", "sword", "sand_warlock", "flying", "orc_boar_rider", "ground")),
            (("night_seizer", "flying", "orc_colossus", "ice_halberdier", "ground", "sand_warlock", "flying", "sword", "ground"),
             ("orc_boar_rider", "night_seizer", "desert_lancer", "sword", "flying", "ground", "ice_halberdier", "desert_lancer", "ground")),
        ))
    TD_LAST_CHAPTER = max(TD_LEVELS)
    TD_LEVEL_NAMES_EN[40] = "The Register Before Sunrise"
    TD_MAP_SURVEYS[40] = (
        _("盛京公開議庭"), _("北南兩路與東側庭階"),
        _("兩條石路繞過證物庭，會合後通向開議的庭階。"),
        _("第 2、4、6 波起可分別送出三份證物。地面敵人會攔車，三份都送達並守住庭階才能開議。"))

    TD_HEARING_DOCUMENTS = (_("馬料收據"), _("秤重原聯"), _("議門名冊"))
    TD_COUNCIL_HEARING_CHOICES = (
        dict(value="witness", title=_("先請證人說"), detail=_("請親眼看見的人先把話說完。")),
        dict(value="compare", title=_("先比對原件"), detail=_("讓眾人先看同一班車的三份記錄。")),
        dict(value="copies", title=_("先送出抄本"), detail=_("先讓三方手上各有一份。")),
    )
    TD_COUNCIL_HEARING_RESPONSES = {
        "witness": (
            _("換馬吏"), _("我沒來過這兒。等一下，我站著說就好。"), None, "narrator",
            _("鴉"), _("把他說的那三匹馬一匹一匹記下來。"), "td_story_crow", "right"),
        "compare": (
            _("鴉"), _("桌往窗邊挪一點。對，就這裡，大家都看得見。"), "td_story_crow", "right",
            _("門房"), _("我拿紙壓著原冊，你們看最下面那一行。"), None, "narrator"),
        "copies": (
            _("伊莉莎白"), _("我的那份先給你們的人抄。別省紙，我不會跟你們算。"), "td_vampire_elizabeth_smirk", "right",
            _("庫吏"), _("那我也留一份在東庫。以後有人問，我就拿給他看。"), None, "narrator"),
    }

    class TDHearingCart(TDGrainWagon):
        MAX_HP = 140.0
        SPEED = 144.0

        def add_to_layer(self, layer):
            super(TDHearingCart, self).add_to_layer(layer)
            layer.add(Transform(Text(td_l10n(TD_HEARING_DOCUMENTS[self.document]),
                size=20, color="#fff0bd", outlines=[(3, "#352313", 0, 0)]),
                xcenter=int(self.x), ycenter=int(self.y - 62)))

    class TDCouncilEscort(object):
        def __init__(self):
            self.couriers = {}
            self.delivered = set()
            self.failure = None

        def can_send(self, game, document):
            routes = game.level["hearing_routes"]
            return (0 <= document < len(routes) and self.failure is None
                and not game.victory and not game.game_over and not game.guide_lines
                and document not in self.couriers and document not in self.delivered
                and game.wave >= routes[document][2]
                and (game.wave < game.max_waves or bool(game.enemies) or bool(game.spawn_queue)))

        def send(self, game, document):
            if not self.can_send(game, document):
                return
            route, node, wave = game.level["hearing_routes"][document]
            cart = TDHearingCart(route, game.paths[route][node:])
            cart.document = document
            self.couriers[document] = cart
            td_play_sfx("ui_click", "td_ui", cooldown=0.08, volume=0.75)

        def fail(self, game, document=None):
            self.failure = -1 if document is None else document
            game.game_over = True
            game.message = self.failure_detail()
            td_play_sfx("defeat", "td_event", cooldown=1.0, volume=0.96)

        def failure_detail(self):
            if self.failure == -1:
                return td_ui("最後一波已結束，仍有證物未送出。", "The final wave ended with documents still waiting to depart.")
            return td_ui("「%s」的文書車遭截毀。", "The cart carrying %s was lost.") % td_l10n(TD_HEARING_DOCUMENTS[self.failure])

        def update(self, game, dt):
            for document, cart in list(self.couriers.items()):
                cart.update(game.enemies, dt)
                if cart.hp <= 0.0:
                    del self.couriers[document]
                    self.fail(game, document)
                    return
                if cart.distance >= cart.total:
                    del self.couriers[document]
                    self.delivered.add(document)
                    game.add_effect(cart.x, cart.y - 52, td_ui("送達", "Delivered"),
                        "#d2f6b2", 24, life=1.0, pop_in=False)
                    td_play_sfx("loot_drop", "td_event", cooldown=0.12, volume=0.82)

        def ready_to_finish(self, game):
            total = len(game.level["hearing_routes"])
            if len(self.delivered) == total:
                return True
            if len(self.delivered) + len(self.couriers) < total:
                self.fail(game)
            return False

screen td_council_escort_status(game, escort):
    if not game.victory and not game.game_over:
        for document, (route, node, wave) in enumerate(game.level["hearing_routes"]):
            if document not in escort.couriers and document not in escort.delivered:
                $ x, y = game.paths[route][node]
                text td_l10n(TD_HEARING_DOCUMENTS[document]):
                    xcenter x
                    ycenter y - 43
                    size 20
                    color ("#ffdfa4" if escort.can_send(game, document) else "#e5e8ee")
                    outlines [(3, "#21283a", 0, 0)]
        frame:
            xcenter 960
            yalign 0.985
            background Solid("#0d1727f4")
            padding (14, 9)
            vbox:
                spacing 5
                text (td_ui("證物送達 %d／3・清完末波前派出", "Evidence %d/3. Dispatch before the last wave ends.") % len(escort.delivered)) size 19 color "#ffe2ac" xalign 0.5
                hbox:
                    spacing 10
                    for document, (route, node, wave) in enumerate(game.level["hearing_routes"]):
                        $ name = td_l10n(TD_HEARING_DOCUMENTS[document])
                        if document in escort.delivered:
                            $ label = td_ui("%s・送達", "%s: delivered") % name
                        elif document in escort.couriers:
                            $ label = td_ui("%s・運送中", "%s: in transit") % name
                        elif game.wave < wave:
                            $ label = td_ui("%s・第 %d 波", "%s: wave %d") % (name, wave)
                        else:
                            $ label = td_ui("送出%s", "Send %s") % name
                        textbutton label:
                            xysize (293, 54)
                            text_size 19
                            text_insensitive_color ("#d2efe1" if document in escort.delivered else "#bdd0e4")
                            background Solid("#335174")
                            hover_background Solid("#4b7396")
                            insensitive_background Solid("#1f463c" if document in escort.delivered else "#273951")
                            sensitive escort.can_send(game, document)
                            action Function(escort.send, game, document)

label td_council_hearing_briefing:
    call td_story_line(td_game.map_image, _("門房"), _("我把名冊放在北廊那頭，往前幾步就是議庭。你說先別送，我就沒讓人動。"),
        "td_story_hero_determined", None, "narrator", _("日出前的名冊"))
    call td_story_line(td_game.map_image, _("鴉"), _("收據跟秤重聯也到了，分放在兩頭。路上有空再叫車，別一口氣全推過來。"),
        "td_story_hero_determined", "td_story_crow", "right", _("日出前的名冊"), cue="document")
    call td_story_line(td_game.map_image, _("伊莉莎白"), _("裡面我留了三張乾桌。等你們把紙送到，我才讓他們坐。"),
        "td_story_hero_determined", "td_vampire_elizabeth_warning", "right", _("日出前的名冊"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("好。先把庭階守住，別讓人連紙帶車扣走。"),
        "td_story_hero_determined", "td_story_crow", "left", _("日出前的名冊"))
    return

label td_council_hearing_aftermath:
    call td_story_line(td_game.map_image, _("伊莉莎白"), _("三件都到了。外面坐滿了人，你想先讓他們看什麼？"),
        "td_story_hero_determined", "td_vampire_elizabeth_warning", "right", _("日出前的名冊"))
    call screen td_story_choice(td_game.map_image, _("開議前，先做哪一件事？"),
        TD_COUNCIL_HEARING_CHOICES, _("日出前的名冊"), show_reward_hint=False)
    $ td_story_choices["council_hearing"] = _return
    $ hearing_script = TD_COUNCIL_HEARING_RESPONSES[_return]
    call td_story_line(td_game.map_image, hearing_script[0], hearing_script[1],
        "td_story_hero_determined", hearing_script[2], hearing_script[3], _("日出前的名冊"))
    call td_story_line(td_game.map_image, _("換馬吏"), _("那三匹馬不是病死的。我半夜把牠們換給一輛重車。那天領馬料的人簽在這裡。"),
        "td_story_hero_determined", None, "narrator", _("日出前的名冊"), cue="document")
    call td_story_line(td_game.map_image, _("庫吏"), _("車票寫空車，秤上是一千六百斤。我記得推它的人下坡一直叫我塞木楔。"),
        "td_story_hero_determined", None, "narrator", _("日出前的名冊"))
    call td_story_line(td_game.map_image, _("門房"), _("車從我這道門進來。杜慎拿票給我，最後那一捺又劃過了線。"),
        "td_story_hero_determined", None, "narrator", _("日出前的名冊"))
    call td_story_line(td_game.map_image, hearing_script[4], hearing_script[5],
        "td_story_hero_determined", hearing_script[6], hearing_script[7], _("日出前的名冊"))
    call td_story_line(td_game.map_image, _("鴉"), _("同一輛車，三個地方都留了字。那晚送進去的是鑄場那批砲管。杜慎，你讓誰來領？"),
        "td_story_hero_determined", "td_story_crow", "right", _("日出前的名冊"))
    call td_story_line(td_game.map_image, _("杜慎"), _("叫我照票放行的人在渡口。名字我不知道，他拿的那塊牌，我敢畫給你看。"),
        "td_story_hero_determined", None, "narrator", _("日出前的名冊"))
    call td_story_line(td_game.map_image, _("九霄臨淵"), _("畫。砲管先留封。抄本給議庭、東庫和卡菲，一處一份。鴉，等他畫完，跟我去渡口。"),
        "td_story_hero_determined", "td_story_crow", "left", _("日出前的名冊"))
    jump start
