# Combat loadout and its active skill.

init python:
    TD_BATTLE_ITEM_ORDER = ("elite_guard", "inferno", "yanwang_pen")
    TD_BATTLE_ITEMS_X = 1630
    TD_BATTLE_ITEMS_Y = 184
    TD_BATTLE_ITEMS_PADDING = 12
    TD_BATTLE_ITEMS_HEADER = 30
    TD_BATTLE_ITEM_WIDTH = 248
    TD_BATTLE_ITEM_HEIGHT = 64
    TD_BATTLE_ITEM_GAP = 8

    def td_battle_equipped_item_keys():
        return [key for key in TD_BATTLE_ITEM_ORDER if td_reward_equipped(key)]

    def td_battle_item_bounds(key):
        index = td_battle_equipped_item_keys().index(key)
        first_y = TD_BATTLE_ITEMS_Y + TD_BATTLE_ITEMS_PADDING + TD_BATTLE_ITEMS_HEADER + TD_BATTLE_ITEM_GAP
        return (TD_BATTLE_ITEMS_X + TD_BATTLE_ITEMS_PADDING,
                first_y + index * (TD_BATTLE_ITEM_HEIGHT + TD_BATTLE_ITEM_GAP),
                TD_BATTLE_ITEM_WIDTH, TD_BATTLE_ITEM_HEIGHT)

    def td_battle_item_label(key):
        return {
            "elite_guard": td_ui("黑鋼近衛", "Blacksteel Guards"),
            "inferno": td_ui("火球術・烈焰", "Inferno Fireball"),
            "yanwang_pen": td_ui("閻王筆", "Yanwang Pen"),
        }[key]

    def td_battle_item_status(game, key):
        if key == "elite_guard":
            return td_ui("兵營守軍 ×1.2", "Barracks guards x1.2")
        if key == "inferno":
            if game.victory or game.game_over:
                return td_ui("戰鬥結束", "Battle ended")
            if game.inferno_cooldown > 0.0:
                return td_ui("冷卻 %.1f 秒", "Cooldown %.1fs") % game.inferno_cooldown
            if game.inferno_targeting:
                return td_ui("選擇落點中・再點取消", "Tap again to cancel")
            return td_ui("點擊選擇落點", "Tap to aim")
        support = getattr(game, "support", None)
        if getattr(support, "healing", False):
            return td_ui("脫戰療傷中", "Healing allies")
        return td_ui("脫戰自動恢復", "Out-of-combat regen")

    class TDInfernoTargetArea(renpy.Displayable):
        def __init__(self, game):
            super(TDInfernoTargetArea, self).__init__()
            self.game = game
            self.tint = Solid("#ff7b2415", xysize=(1920, 1080))

        def render(self, width, height, st, at):
            return renpy.render(self.tint, width, height, st, at)

        def event(self, event, x, y, st):
            # Event coordinates are already converted from the click or touch
            # into the map's virtual coordinate system.
            if (self.game.inferno_targeting and 0 <= x < 1920 and 0 <= y < 1080 and
                    renpy.map_event(event, "mouseup_1")):
                self.game.cast_inferno(x, y)
                renpy.restart_interaction()
                raise renpy.IgnoreEvent()


screen td_battle_equipment_panel():
    style_prefix "td"
    $ battle_item_keys = td_battle_equipped_item_keys()
    $ active_targeting = td_game.inferno_targeting
    if battle_item_keys:
        # Keep taps on passive items or the heading from reaching the map.
        button:
            xpos TD_BATTLE_ITEMS_X
            ypos TD_BATTLE_ITEMS_Y
            xsize (TD_BATTLE_ITEM_WIDTH + 2 * TD_BATTLE_ITEMS_PADDING)
            ysize (TD_BATTLE_ITEMS_HEADER + 2 * TD_BATTLE_ITEMS_PADDING + len(battle_item_keys) * (TD_BATTLE_ITEM_HEIGHT + TD_BATTLE_ITEM_GAP))
            background None
            keyboard_focus False
            action NullAction()
        frame:
            id "td_battle_equipped_items"
            xpos TD_BATTLE_ITEMS_X
            ypos TD_BATTLE_ITEMS_Y
            xsize (TD_BATTLE_ITEM_WIDTH + 2 * TD_BATTLE_ITEMS_PADDING)
            padding (TD_BATTLE_ITEMS_PADDING, TD_BATTLE_ITEMS_PADDING)
            background Solid("#0b192de8")
            vbox:
                spacing TD_BATTLE_ITEM_GAP
                fixed:
                    ysize TD_BATTLE_ITEMS_HEADER
                    text td_ui("本場裝備", "Battle Items") size 23 color "#f5dda6" yalign 0.5
                for battle_item_key in battle_item_keys:
                    if battle_item_key == "inferno":
                        $ ready = not (td_game.victory or td_game.game_over or td_game.inferno_cooldown > 0.0)
                        button:
                            id "td_battle_equipped_inferno"
                            xysize (TD_BATTLE_ITEM_WIDTH, TD_BATTLE_ITEM_HEIGHT)
                            padding (0, 0)
                            background Solid("#663b23" if active_targeting else "#483323")
                            hover_background Solid("#704721")
                            insensitive_background Solid("#20344d")
                            sensitive ready
                            action Function(td_select_inferno)
                            use td_battle_item_content(battle_item_key, "#ffe0a6" if ready else "#c9d5e5")
                    else:
                        fixed:
                            id ("td_battle_equipped_" + battle_item_key)
                            xysize (TD_BATTLE_ITEM_WIDTH, TD_BATTLE_ITEM_HEIGHT)
                            add Solid("#20344ddc")
                            use td_battle_item_content(battle_item_key, "#9aefb3" if battle_item_key == "yanwang_pen" else "#d1deee")

screen td_battle_item_content(item_key, status_color):
    fixed:
        xysize (TD_BATTLE_ITEM_WIDTH, TD_BATTLE_ITEM_HEIGHT)
        add td_item_image(item_key):
            xpos 6
            yalign 0.5
            xysize (52, 52)
            fit "contain"
        vbox:
            xpos 67
            yalign 0.5
            xsize 176
            spacing 3
            text td_battle_item_label(item_key) size 20 color "#f1f5fc"
            text td_battle_item_status(td_game, item_key) size 16 color status_color
