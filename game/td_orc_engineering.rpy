# Post-finale engineering, fixed research order and fourth-guard commanders.
default td_orc_engineering_tutorial_seen = False
default td_orc_engineering_rules_version = 0

init 1 python:
    TD_GARRISON_SLOT_COUNT = len(TD_BOSS_SLOTS)
    TD_LATE_ACTIVE_SITE_INDICES = {
        26: (1, 3, 4, 5, 8, 9),
        27: (0, 2, 3, 4, 5, 7),
        28: (0, 1, 2, 4, 6, 9),
        29: (0, 2, 4, 5, 6, 7),
        30: (0, 2, 3, 4, 5, 6, 7),
    }
    TD_RETIRED_BUILD_SITES = {}
    for chapter, indices in TD_LATE_ACTIVE_SITE_INDICES.items():
        original_sites = list(TD_LEVELS[chapter]["sites"])
        TD_RETIRED_BUILD_SITES[chapter] = [p for i, p in enumerate(original_sites) if i not in indices]
        relocations = TD_LEVELS[chapter].get("site_relocations", {})
        TD_LEVELS[chapter]["sites"] = [relocations.get(original_sites[i], original_sites[i]) for i in indices]
        TD_LATE_LAYOUTS[chapter]["sites"] = list(TD_LEVELS[chapter]["sites"])
    TD_SITE_GEOMETRY_REVISION = 9
    # Old descriptions promised free choice and rising Lv.9/10/11 gates.
    for source, spec in TD_LEVEL4_BLUEPRINTS.items():
        for prefix in ("thief_warning_", "level4_blueprint_unlock_"):
            TD_GUIDE_DIALOGUES[prefix + str(source)] = [dict(
                # Stage 23 is still at war: the sage explains future research.
                # The defeated orcs personally teach it only after Stage 25.
                speaker=_("長春真人") if source == 23 else _("半獸人工匠"),
                image="td_story_sage_serious" if source == 23 else "td_story_orc_warchief_smile",
                text=td_ui("這張圖紙只能研發%s四階。先通關第25關，再把該工坊升到八級；用途固定，不能自選。", "This paper researches Tier IV %s only. Clear Stage 25 and reach Workshop Lv.8. Its role is fixed.") % td_tower_label(spec["kind"]))]

    def td_engineering_ready():
        return td_chapter_stars.get(25, 0) > 0

    def td_blueprint_research_ready(chapter, kind):
        spec = TD_LEVEL4_BLUEPRINTS.get(chapter)
        if not spec or kind != spec["kind"] or not td_engineering_ready():
            return False
        if td_meta_level(kind) < 8 or kind in td_level4_tower_unlocks:
            return False
        return all(other["kind"] in td_level4_tower_unlocks
            for source, other in TD_LEVEL4_BLUEPRINTS.items() if source < chapter)

    def td_blueprint_research_hint(chapter):
        spec = TD_LEVEL4_BLUEPRINTS[chapter]
        if not td_engineering_ready():
            return td_ui("通關第25關後，半獸人工匠才會協助研發。", "Clear Stage 25 to enlist the orc engineers.")
        if any(other["kind"] not in td_level4_tower_unlocks
                for source, other in TD_LEVEL4_BLUEPRINTS.items() if source < chapter):
            return td_ui("需先依序完成前一種機台的四階研發。", "Research the preceding tower family first.")
        return td_ui("限定%s；工坊需達 Lv.8。", "%s only; Workshop Lv.8 required.") % td_tower_label(spec["kind"])

    def td_engineering_garrison_order():
        slots = list(td_barracks_boss_slots or [])[:TD_GARRISON_SLOT_COUNT]
        return slots + [None] * (TD_GARRISON_SLOT_COUNT - len(slots))

    def td_move_garrison_boss(index, direction):
        global td_barracks_boss_slots
        slots = td_engineering_garrison_order()
        target = index + direction
        if 0 <= index < len(slots) and 0 <= target < len(slots):
            slots[index], slots[target] = slots[target], slots[index]
            td_barracks_boss_slots = slots
            renpy.restart_interaction()

    def td_maybe_show_orc_engineering_tutorial():
        if (td_engineering_ready() and not td_orc_engineering_tutorial_seen
                and td_hero_menu_tutorial_stage == 0 and td_equipment_tutorial_stage == 0
                and not td_item_acquired_queue):
            renpy.show_screen("td_orc_engineering_tutorial")

    def td_migrate_orc_engineering():
        global td_barracks_boss_slots, td_orc_engineering_rules_version
        td_barracks_boss_slots = td_engineering_garrison_order()
        if td_orc_engineering_rules_version < 1:
            # Preserve earned paper; rebind legacy free-choice unlocks to the
            # fixed family belonging to that paper. Never consume a new paper.
            old = dict(td_level4_tower_unlocks)
            td_level4_tower_unlocks.clear()
            for source, spec in TD_LEVEL4_BLUEPRINTS.items():
                if source in old.values():
                    td_level4_tower_unlocks[spec["kind"]] = source
            td_orc_engineering_rules_version = 1
        if td_game is not None:
            if not hasattr(td_game, "barracks_boss_order"):
                td_game.barracks_boss_order = td_engineering_garrison_order()
            if not hasattr(td_game, "next_barracks_ordinal"):
                td_game.next_barracks_ordinal = sum(t.kind == "barracks" for t in td_game.built_towers())
            td_game.sync_soldiers()
            td_game.sync_garrison_heroes()


screen td_orc_engineering_tutorial():
    modal True
    zorder 310
    style_prefix "td"
    default step = 0
    add Solid("#02060dcc")
    frame:
        xcenter 960
        ycenter 540
        xysize (1510, 740)
        padding (40, 35)
        background Solid("#101e32fb")
        hbox:
            spacing 40
            add "td_story_orc_warchief_smile" xysize (390, 640) fit "contain"
            vbox:
                xsize 960
                spacing 26
                text td_ui("半獸人工匠・四階整備", "Orc Engineers - Tier IV Preparation") size 38 color "#ffe0a1"
                $ lessons = [
                    td_ui("戰爭結束，咱們不只會揮斧頭，也會蓋東西。殿下先前的裝備都整備好了，現在輪到我們幫你改機台。", "We wield axes, but we also build. Now that your equipment is ready, our engineers can improve your defenses."),
                    td_ui("四階圖紙有固定用途：第一張兵營，第二張弓箭塔，再來魔法台，最後大砲塔。不能自選；各自工坊都得先升到八級，才能研發戰鬥中的第四級。", "Blueprints have fixed roles: Barracks, Archer, Magic, then Cannon. No free choice. Each workshop must reach Lv.8 before its tower can reach Tier IV in battle."),
                    td_ui("開戰前，在這裡排好武將的順序。第一座兵營對應第一欄，第二座對應第二欄；只有升到四級，武將才會換掉第四名士兵，前三名照常出戰。", "Set the commander order here before battle. The first barracks uses slot 1, the second slot 2. Only at Tier IV does its commander replace guard 4; guards 1-3 remain."),
                    td_ui("同一位武將不能重複，也不能一邊當主將、一邊駐營。名單用完就派普通第四兵；只有三名武將卻蓋四座兵營，第四座仍是四名普通士兵。戰鬥開始後不能臨時換人。", "No duplicates or field-leader overlap. When your list runs out, guard 4 stays ordinary. Three commanders and four barracks means the fourth has four regular guards. The order is locked for the battle."),
                ]
                text lessons[step] size 29 color "#e4edfb" line_spacing 12
                text td_ui("%d / 4", "%d / 4") % (step + 1) size 24 color "#c4a468"
                if step < 3:
                    textbutton td_ui("下一句", "Next"):
                        xysize (680, 85)
                        background Solid("#294a65")
                        action SetScreenVariable("step", step + 1)
                else:
                    textbutton td_ui("了解，開始整備", "Understood - Prepare Defenses"):
                        xysize (680, 85)
                        background Solid("#76552b")
                        action [SetVariable("td_orc_engineering_tutorial_seen", True), Hide("td_orc_engineering_tutorial")]
