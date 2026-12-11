# Lightweight reusable reaction stickers for dialogue scenes.
# The source is one transparent 3x3 sprite sheet; each reaction is cropped at runtime.

image td_reaction_shock = Crop((0, 0, 418, 418), "images/td/reactions/reaction_sheet.png")
image td_reaction_rage = Crop((418, 0, 418, 418), "images/td/reactions/reaction_sheet.png")
image td_reaction_cry = Crop((836, 0, 418, 418), "images/td/reactions/reaction_sheet.png")
image td_reaction_sinister = Crop((0, 418, 418, 418), "images/td/reactions/reaction_sheet.png")
image td_reaction_lecherous = Crop((418, 418, 418, 418), "images/td/reactions/reaction_sheet.png")
image td_reaction_deadpan = Crop((836, 418, 418, 418), "images/td/reactions/reaction_sheet.png")
image td_reaction_awkward = Crop((0, 836, 418, 418), "images/td/reactions/reaction_sheet.png")
image td_reaction_laugh = Crop((418, 836, 418, 418), "images/td/reactions/reaction_sheet.png")
image td_reaction_collapse = Crop((836, 836, 418, 418), "images/td/reactions/reaction_sheet.png")


transform td_reaction_pop_left:
    anchor (0.5, 0.5)
    alpha 0.0
    zoom 0.22
    yoffset 42
    rotate -14
    parallel:
        easeout 0.14 alpha 1.0
    parallel:
        easeout 0.14 zoom 0.62 yoffset -10 rotate 7
    easein 0.10 zoom 0.52 yoffset 0 rotate -2
    ease 0.12 rotate 0


transform td_reaction_pop_right:
    anchor (0.5, 0.5)
    alpha 0.0
    zoom 0.22
    yoffset 42
    rotate 14
    parallel:
        easeout 0.14 alpha 1.0
    parallel:
        easeout 0.14 zoom 0.62 yoffset -10 rotate -7
    easein 0.10 zoom 0.52 yoffset 0 rotate 2
    ease 0.12 rotate 0


transform td_reaction_static:
    anchor (0.5, 0.5)
    alpha 1.0
    zoom 0.52
    yoffset 0
    rotate 0


init python:
    TD_REACTION_KEYS = (
        "shock", "rage", "cry", "sinister", "lecherous",
        "deadpan", "awkward", "laugh", "collapse",
    )

    def td_reaction_displayable(reaction):
        if reaction not in TD_REACTION_KEYS:
            return None
        return "td_reaction_%s" % reaction
