# Story presentation shared by the prologue, chapter briefings, and boss scenes.

default td_story_portrait_memory = {"scene": None, "left": None, "right": None}

transform td_map_war_pulse:
    alpha 0.38
    linear 0.70 alpha 1.0
    linear 0.70 alpha 0.38
    repeat

transform td_map_war_static:
    alpha 1.0


init python:
    TD_STORY_NARRATOR_SPEAKERS = set((_("旁白"), _("系統"), ""))

    TD_STORY_PORTRAIT_CROPS = {
        # Several AI-generated portraits keep a lot of transparent canvas.
        # Cropping that empty space before fitting keeps the on-screen body
        # size consistent, especially in the forest council scenes.
        "td_story_hero_neutral": (83, 20, 327, 901),
        "td_story_hero_sorrow": (32, 19, 328, 902),
        "td_story_hero_determined": (6, 20, 328, 901),
        "td_story_sage_gentle": (40, 19, 403, 982),
        "td_story_sage_serious": (53, 19, 396, 983),
        "td_story_sage_cough": (59, 19, 399, 983),
        "td_story_crow": (74, 29, 875, 1478),
        "td_story_elf_sword_captain": (98, 56, 876, 1449),
        "td_story_elf_sword_captain_conflicted": (129, 63, 766, 1424),
        # The long sword made this crop much wider than the princess crop,
        # so "contain" shrank Aurelis into a visibly shorter character.
        # Keep her full body and enough of the blade while matching heights.
        "td_story_elf_sword_captain_angry": (170, 350, 790, 1142),
        "td_story_elf_sword_captain_smile": (75, 50, 886, 1466),
        "td_story_elf_spear_captain": (83, 26, 761, 1475),
        "td_story_elf_spear_captain_uneasy": (441, 322, 516, 1171),
        "td_story_elf_spear_captain_angry": (58, 523, 689, 973),
        "td_story_elf_spear_captain_smile": (239, 48, 686, 1468),
        # Original silver-haired princess set (1024x1536).  Crops are the
        # measured non-transparent bounds so every expression keeps one scale.
        "td_story_elf_princess": (129, 57, 764, 1430),
        "td_story_elf_princess_smile": (129, 52, 758, 1445),
        "td_story_elf_princess_worried": (138, 48, 745, 1450),
        "td_story_elf_princess_determined": (129, 57, 764, 1430),
        "td_story_elf_princess_healing": (63, 128, 898, 1364),
        "td_story_elf_elder_calm": (33, 0, 531, 911),
        "td_story_elf_elder_unstable": (0, 3, 564, 915),
        "td_story_elf_elder_revealed": (0, 0, 541, 919),
    }

    def td_story_display_title(title):
        """Story headings use places/events, never player-facing chapter numbers."""
        if title and title.startswith(_("第")) and _("章") in title:
            suffix = title.split(_("章"), 1)[1].lstrip("：・ ")
            if suffix:
                return suffix
        return title

    def td_story_active_side(speaker, speaker_side, left_image=None, right_image=None):
        """Return the side that is actively speaking on this line."""
        if speaker_side in ("left", "right"):
            return speaker_side
        if speaker not in TD_STORY_NARRATOR_SPEAKERS:
            if left_image is not None and right_image is None:
                return "left"
            if right_image is not None and left_image is None:
                return "right"
        return None

    def td_story_portrait_displayable(image_name):
        crop = TD_STORY_PORTRAIT_CROPS.get(image_name)
        if crop is not None:
            return Crop(crop, image_name)
        return image_name

    def td_story_portrait_scale(image_name):
        # The worried princess frame includes the tall crystal above her staff.
        # A small compensation aligns her actual body with Aurelis beside her.
        return {
            "td_story_elf_princess_worried": 1.05,
        }.get(image_name, 1.0)

    def td_story_portrait_scene_key(background, scene_title):
        return "%s||%s" % (background, td_story_display_title(scene_title))

    def td_story_portrait_state(background, scene_title, speaker, speaker_side, left_image=None, right_image=None):
        """Remember which portraits have actually entered a dialogue scene.

        Portraits enter when an actual character line begins. Both supplied
        participants are then remembered: the speaker stays fully visible and
        the listener remains faintly visible at the side. Narration still does
        not introduce characters by itself, so nobody waits on-screen before
        the conversation has actually started.
        """
        memory = getattr(renpy.store, "td_story_portrait_memory", None)
        if not isinstance(memory, dict):
            memory = {"scene": None, "left": None, "right": None}
            renpy.store.td_story_portrait_memory = memory

        scene_key = td_story_portrait_scene_key(background, scene_title)
        if memory.get("scene") != scene_key:
            memory["scene"] = scene_key
            memory["left"] = None
            memory["right"] = None

        active_side = td_story_active_side(speaker, speaker_side, left_image, right_image)
        if active_side is not None:
            if left_image is not None:
                memory["left"] = left_image
            if right_image is not None:
                memory["right"] = right_image

        return dict(active=active_side, left=memory.get("left"), right=memory.get("right"))

    def td_story_portrait_alpha(image_name, side, active_side):
        if active_side == side:
            return 1.0
        if active_side is None:
            alpha = 0.58
        else:
            alpha = 0.48
        if image_name in ("td_story_crow", "td_story_enemy_calm", "td_story_enemy_rage", "td_story_enemy_wounded"):
            alpha = max(alpha, 0.62)
        return alpha


screen td_story_scene(background, speaker, dialogue, left_image=None, right_image=None, speaker_side="narrator", scene_title="", cue=None, reaction=None):
    modal True
    style_prefix "td"
    default line_revealed = False

    on "show" action Function(td_story_apply_cue, cue)

    $ displayed_dialogue = td_l10n(dialogue)
    $ displayed_speaker = td_l10n(speaker)
    $ story_cps = 44
    $ typing_duration = max(0.18, float(len(displayed_dialogue)) / story_cps)
    if not line_revealed:
        timer 0.060 repeat True action Function(td_story_text_tick)
        timer typing_duration action SetScreenVariable("line_revealed", True)

    add background xysize (1920, 1080)
    add Solid("#02050d2e")

    # Full-screen story scenes keep their cinematic typewriter presentation.
    # The first click completes the current line; the next advances it.
    if line_revealed:
        button:
            xpos 0
            ypos 0
            xysize (1920, 1080)
            background None
            action Return()
        key "dismiss" action Return()
        key "K_RETURN" action Return()
        key "K_SPACE" action Return()
    else:
        button:
            xpos 0
            ypos 0
            xysize (1920, 1080)
            background None
            action SetScreenVariable("line_revealed", True)
        key "dismiss" action SetScreenVariable("line_revealed", True)
        key "K_RETURN" action SetScreenVariable("line_revealed", True)
        key "K_SPACE" action SetScreenVariable("line_revealed", True)

    $ portrait_state = td_story_portrait_state(background, scene_title, speaker, speaker_side, left_image, right_image)
    $ active_side = portrait_state["active"]
    $ visible_left_image = portrait_state["left"]
    $ visible_right_image = portrait_state["right"]
    $ left_portrait = td_story_portrait_displayable(visible_left_image) if visible_left_image is not None else None
    $ right_portrait = td_story_portrait_displayable(visible_right_image) if visible_right_image is not None else None
    $ left_portrait_scale = td_story_portrait_scale(visible_left_image)
    $ right_portrait_scale = td_story_portrait_scale(visible_right_image)

    if visible_left_image is not None:
        add left_portrait:
            xcenter 390
            yalign 1.0
            xysize (int(700 * left_portrait_scale), int(1010 * left_portrait_scale))
            fit "contain"
            alpha td_story_portrait_alpha(visible_left_image, "left", active_side)
    if visible_right_image is not None:
        add right_portrait:
            xcenter 1530
            yalign 1.0
            xysize (int(700 * right_portrait_scale), int(1010 * right_portrait_scale))
            fit "contain"
            alpha td_story_portrait_alpha(visible_right_image, "right", active_side)

    $ reaction_image = td_reaction_displayable(reaction)
    if reaction_image is not None and active_side == "left":
        add reaction_image:
            at (td_reaction_static if renpy.is_in_test() else td_reaction_pop_left)
            xcenter 650
            ycenter 245
    elif reaction_image is not None and active_side == "right":
        add reaction_image:
            at (td_reaction_static if renpy.is_in_test() else td_reaction_pop_right)
            xcenter 1270
            ycenter 245

    # 深藍金邊的戰略 RPG 對話框，角色下半身自然收進框後。
    frame:
        xalign 0.5
        ypos 790
        xsize 1740
        ysize 246
        background Solid("#c99b4a")
        padding (4, 4)
        frame:
            xfill True
            yfill True
            background Solid("#08142cf2")
            padding (44, 40)
            text displayed_dialogue:
                size 30
                color "#f7f4ea"
                line_spacing 8
                slow_cps (0 if line_revealed else story_cps)
                outlines [ (1, "#00000088", 0, 0) ]

    if speaker:
        $ name_x = 410 if active_side == "left" else (1510 if active_side == "right" else 960)
        frame:
            xcenter name_x
            ypos 748
            xsize 430
            background Solid("#b98536")
            padding (4, 4)
            frame:
                xfill True
                background Solid("#4a1f18f5")
                padding (26, 8)
                text displayed_speaker size 27 color "#fff0bd" xalign 0.5

    text (_("點擊顯示全文  ◆") if not line_revealed else _("點擊畫面／Enter 下一句  ◆")):
        xalign 0.955
        ypos 1000
        size 18
        color "#d8c690"


screen td_world_map_scene(dialogue, focus="central", cue=None):
    modal True
    style_prefix "td"
    default line_revealed = False

    on "show" action Function(td_story_apply_cue, cue)

    $ displayed_dialogue = td_l10n(dialogue)
    $ story_cps = 44
    $ typing_duration = max(0.18, float(len(displayed_dialogue)) / story_cps)
    if not line_revealed:
        timer 0.060 repeat True action Function(td_story_text_tick)
        timer typing_duration action SetScreenVariable("line_revealed", True)

    add "td_story_world_map" xysize (1920, 1080)
    add Solid("#160b0320")

    if line_revealed:
        button:
            xpos 0
            ypos 0
            xysize (1920, 1080)
            background None
            action Return()
        key "dismiss" action Return()
        key "K_RETURN" action Return()
        key "K_SPACE" action Return()
    else:
        button:
            xpos 0
            ypos 0
            xysize (1920, 1080)
            background None
            action SetScreenVariable("line_revealed", True)
        key "dismiss" action SetScreenVariable("line_revealed", True)
        key "K_RETURN" action SetScreenVariable("line_revealed", True)
        key "K_SPACE" action SetScreenVariable("line_revealed", True)

    $ map_regions = [
        (_("凜冬雪國"), _("絕地冰城"), 1000, 130, "north"),
        (_("蒼狼蠻朝"), _("萬馬王庭"), 1010, 270, "north"),
        (_("擎天岳國"), _("千仞重光城"), 365, 285, "north"),
        (_("瀚海沙皇國"), _("赤金帝城"), 245, 570, "north"),
        (_("盛中正朝"), _("盛京雄周"), 805, 525, "central"),
        (_("裂谷墨國"), _("黑岩天闕"), 1250, 515, "south"),
        (_("怒江皇朝"), _("臨江龍首城"), 1470, 650, "south"),
        (_("大澤楚國"), _("雲霧煙渚城"), 750, 710, "south"),
        (_("孤島海國"), _("驚濤鯨城"), 1645, 410, "south"),
    ]

    for region_name, city_name, region_x, region_y, region_group in map_regions:
        $ is_central = region_group == "central"
        $ is_hostile = (focus == "all" and not is_central) or focus == region_group
        $ region_color = "#ffe49a" if is_central else ("#ff9a7a" if is_hostile else "#e5dbc4")
        $ region_bg = "#443010e8" if is_central else ("#49150fe8" if is_hostile else "#211810c8")
        frame:
            xcenter region_x
            ycenter region_y
            xsize 220
            background Solid(region_bg)
            padding (12, 8)
            vbox:
                xalign 0.5
                spacing 1
                text td_l10n(region_name) size 20 color region_color xalign 0.5 outlines [ (2, "#000000", 0, 0) ]
                text td_l10n(city_name) size 15 color "#f3ead5" xalign 0.5 outlines [ (2, "#000000", 0, 0) ]
        if is_hostile:
            text "◆":
                at (td_map_war_static if renpy.is_in_test() else td_map_war_pulse)
                xcenter region_x - 118
                ycenter region_y
                size 31
                color "#ff422e"
                outlines [ (3, "#48120d", 0, 0) ]

    frame:
        xalign 0.5
        ypos 830
        xsize 1740
        ysize 210
        background Solid("#c99b4a")
        padding (4, 4)
        frame:
            xfill True
            yfill True
            background Solid("#08142cf4")
            padding (42, 35)
            text displayed_dialogue size 27 color "#f7f4ea" line_spacing 7 slow_cps (0 if line_revealed else story_cps)

    frame:
        xcenter 960
        ypos 788
        xsize 380
        background Solid("#b98536")
        padding (4, 4)
        frame:
            xfill True
            background Solid("#4a1f18f5")
            padding (24, 8)
            text _("長春真人・旁白") size 25 color "#fff0bd" xalign 0.5

    text (_("點擊顯示全文  ◆") if not line_revealed else _("點擊下一句  ◆")) xalign 0.95 ypos 1006 size 18 color "#d8c690"
