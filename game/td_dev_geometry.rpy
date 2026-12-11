# Development overlay. The release build excludes this file and its bytecode.
init python:
    config.overlay_screens.append("td_dev_geometry_tools")

    class TDGeometryDrawing(renpy.Displayable):
        def __init__(self, lines, circles, **properties):
            super(TDGeometryDrawing, self).__init__(**properties)
            self.lines = lines
            self.circles = circles

        def render(self, width, height, st, at):
            rendered = renpy.Render(1920, 1080)
            canvas = rendered.canvas()
            for start, end, color in self.lines:
                canvas.line(Color(color), tuple(map(round, start)), tuple(map(round, end)), 2)
            for x, y, radius, color in self.circles:
                canvas.circle(Color(color), (round(x), round(y)), round(radius), 2)
            return rendered

    def td_dev_geometry_layer(st, at):
        layer = Fixed()
        if td_game is None:
            return layer, None
        lines, circles = [], []
        for x in range(120, 1920, 120):
            lines.append(((x, 0), (x, 1080), "#daeaff33"))
        for y in range(120, 1080, 120):
            lines.append(((0, y), (1920, y), "#daeaff33"))
        for road, lengths, total in td_game.path_data:
            for x, y in road:
                layer.add(Transform(Solid("#f0fbff", xysize=(8, 8)), xcenter=x, ycenter=y))
            spacing = td_game.level.get("lane_spacing", TD_LANE_OFFSET)
            for lane_offset, color in ((0, "#65e5fd"), (-spacing, "#83e1ad"), (spacing, "#83e1ad")):
                samples = list(range(0, int(total), 12)) + [total]
                trail = [td_point_on_lane(road, lengths, distance, lane_offset) for distance in samples]
                for start, end in zip(trail, trail[1:]):
                    lines.append((start, end, color))
        for cart_path in td_game.level.get("cart_paths", ()):
            for start, end in zip(cart_path, cart_path[1:]):
                lines.append((start, end, "#f5a480"))
        escort = getattr(td_game, "relief_escort", None)
        if escort is not None and escort.wagon is not None:
            wagon = escort.wagon
            circles.append((wagon.x, wagon.y, wagon.THREAT_RADIUS, "#f5a480"))
        skiff = getattr(td_game, "rescue_skiff", None)
        if skiff is not None:
            for start, end in zip(skiff.path, skiff.path[1:]):
                lines.append((start, end, "#ecabfd"))
            for x, y in skiff.shore:
                circles.append((x, y, skiff.SHORE_RADIUS * skiff.world_scale, "#ecabfd"))
            if skiff.sailing:
                circles.append((skiff.x, skiff.y, skiff.SHOT_RANGE * skiff.world_scale, "#ffc46b"))
        inspection = getattr(td_game, "harbor_inspection", None)
        if inspection is not None:
            for route in range(len(inspection.seconds)):
                road, lengths, total = td_game.path_data[route]
                start = total - inspection.END_ZONE * td_game.world_scale
                samples = list(range(int(start), int(total), 8)) + [total]
                approach = [td_point_on_lane(road, lengths, distance, 24) for distance in samples]
                for a, b in zip(approach, approach[1:]):
                    lines.append((a, b, "#f9ae7b"))
        captain = getattr(td_game, "warehouse_captain", None)
        if captain is not None:
            for start, end in zip(captain.posts, captain.posts[1:]):
                lines.append((start, end, "#acbcfb"))
            for x, y in captain.posts:
                circles.append((x, y, 25, "#acbcfb"))
            if captain.at_post():
                circles.append((captain.x, captain.y, captain.attack_range(), "#c7aaff"))
        for site in td_game.sites:
            # Empty foundations are 96x96 button targets on the battle screen.
            for dx, dy, w, h in ((0, -48, 96, 2), (0, 48, 96, 2), (-48, 0, 2, 96), (48, 0, 2, 96)):
                layer.add(Transform(Solid("#ffda86", xysize=(w, h)), xcenter=site.x + dx, ycenter=site.y + dy))
            layer.add(Transform(Text(site.key, size=16, color="#fff0b2", outlines=[(2, "#111925", 0, 0)]),
                xcenter=site.x, ycenter=site.y - 56))
        selected = td_game.selected()
        if selected is not None and selected.tower is not None:
            tower = selected.tower
            circles.append((tower.x, tower.y, tower.attack_range(), "#83baff"))
            if tower.kind == "barracks":
                circles.append((tower.x, tower.y, tower.barracks_leash(), "#ffd981"))
                gx, gy = td_game.barracks_guard_point(tower, 0)
                scale = getattr(tower, "world_scale", 1.0)
                circles.append((gx, gy, TDSoldier.DETECT_RADIUS * scale, "#8bffbd"))
                circles.append((gx, gy, TDSoldier.CHASE_RADIUS * scale, "#e6aaee"))
        for enemy in td_game.enemies:
            layer.add(Transform(Solid("#ff9b75", xysize=(8, 8)), xcenter=int(enemy.x), ycenter=int(enemy.y)))
        layer.add(TDGeometryDrawing(lines, circles))
        return layer, 0.15


screen td_dev_geometry_tools():
    zorder 260
    default enabled = False
    if config.developer and renpy.get_screen("tower_defence_game"):
        key "K_F7" action ToggleScreenVariable("enabled")
        if enabled:
            add DynamicDisplayable(td_dev_geometry_layer)
            text "F7  |  cyan: centre  green: lanes  gold: sites / leash  blue: range  mint: detect  violet: chase  coral: enemy anchor":
                xpos 18
                ypos 1029
                size 19
                color "#eff7ff"
                outlines [(3, "#101b2b", 0, 0)]
            if td_game.level.get("cart_paths"):
                text "Peach: grain routes / threat radius":
                    xpos 18
                    ypos 1002
                    size 19
                    color "#ffe1ce"
                    outlines [(3, "#101b2b", 0, 0)]
            if td_game.level.get("skiff_path"):
                text "Purple: skiff path / shore firing zones  |  Amber: range from skiff":
                    xpos 18
                    ypos 1002
                    size 19
                    color "#f9d0ff"
                    outlines [(3, "#101b2b", 0, 0)]

            if td_game.level.get("harbor_inspection"):
                text "Orange: approaches that can interrupt a harbor inspection":
                    xpos 18
                    ypos 1002
                    size 19
                    color "#ffd7b9"
                    outlines [(3, "#101b2b", 0, 0)]