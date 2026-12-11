# Persistent story choices. Marked key decisions grant their reward only after
# the matching battle is won.

default td_story_choices = {}


init python:
    TD_STORY_CHOICES = {
        "succession": [
            dict(value="strategist", title=_("怕自己判斷錯。"), detail=_("一個錯誤，就會害死很多人。")),
            dict(value="protector", title=_("怕守住城，卻失去百姓。"), detail=_("天下不能只靠恐懼。")),
            dict(value="overlord", title=_("不怕。該怕的是他們。"), detail=_("我已經準備好了。")),
        ],
        "first_command": [
            dict(value="people", title=_("開軍倉，先安置百姓。"), detail=_("先穩住城內。")),
            dict(value="scheme", title=_("開軍倉，同時設假援軍。"), detail=_("用空糧車拖慢蒼狼。")),
            dict(value="defiance", title=_("軍糧照發，三天內打完。"), detail=_("敵軍只帶了兩日糧。")),
        ],
        "warlord_approach": [
            dict(value="evidence", title=_("留活口，查清軍報。"), detail=_("找出幕後的人。")),
            dict(value="civilians", title=_("先撤百姓，逼他停手。"), detail=_("利用他不殺平民的原則。")),
            dict(value="crush", title=_("封住退路，生擒主將。"), detail=_("不讓黑鋼軍繼續作戰。")),
        ],
        "princess_approach": [
            dict(value="warn", title=_("再警告她，附上證據。"), detail=_("讓她自己判斷。")),
            dict(value="protect", title=_("先保護她的傷兵。"), detail=_("讓活下來的人作證。")),
            dict(value="bait", title=_("設局，生擒皇室刺客。"), detail=_("讓她親眼看見證據。")),
        ],
        "shadow_approach": [
            dict(value="recruit", title=_("先問清楚他的目的。"), detail=_("他一路都在留下線索。")),
            dict(value="defeat", title=_("切斷指揮，逼他停戰。"), detail=_("減少雙方傷亡。")),
            dict(value="answer", title=_("正面擊潰他的主力。"), detail=_("用完整實力回答他的考驗。")),
        ],
        "forest_final": [
            dict(value="elder", title=_("先壓制長老。"), detail=_("避免他傷害人質。")),
            dict(value="roots", title=_("只打紫色裂紋。"), detail=_("救人，也保住世界樹。")),
            dict(value="burn", title=_("燒掉腐化樹根。"), detail=_("最快，但可能毀掉王庭。")),
        ],
        "emperor_final": [
            dict(value="body", title=_("摧毀父皇的肉身。"), detail=_("不讓魔王繼續使用。")),
            dict(value="seal", title=_("重新封入玄冰棺。"), detail=_("先拖住魔王再說。")),
            dict(value="soul", title=_("斬魔魂，不斬肉身。"), detail=_("把父皇完整帶回來。")),
        ],
        "emperor_final_25": [
            dict(value="seal", title=_("重新封回玄冰棺。"), detail=_("先拖住他，再尋找剝離魔魂的方法。")),
            dict(value="release", title=_("只斬魔魂，保留肉身。"), detail=_("避免再傷害父皇留下的身體。")),
            dict(value="eradicate", title=_("完全消滅冒名的魔族。"), detail=_("不把父皇的外表當成敵人的護身符。")),
        ],
        "vampire_final": [
            dict(value="force", title=_("逼她公開投降。"), detail=_("用勝負終止戰爭。")),
            dict(value="receipts", title=_("公開動物血收據。"), detail=_("拆掉人類恐懼的謊言。")),
            dict(value="hide", title=_("替莊園掩蓋真相。"), detail=_("先換取短暫停戰。")),
        ],
    }

    # Boss questions should be solvable from the story rather than by blind
    # guessing.  These hints expose the decisive clue without naming or
    # highlighting the correct button.
    TD_STORY_CHOICE_HINTS = {
        "warlord_approach": _("黑鋼真正不對勁的不是戰力，而是前後矛盾的軍報。能留下活口與原始文件，才有機會摸到幕後的人。"),
        "princess_approach": _("警告已經被她燒過；救傷兵只能證明善意。若要她相信背叛，最好讓背叛者在她眼前留下無法否認的證據。"),
        "shadow_approach": _("魘刃一路觀戰，不是來談條件。他想知道先帝之後，還有沒有人接得住他的全部力量。"),
        "forest_final": _("敵人披著長老的臉，腐化卻藏在紫色樹根裡。要救公主與世界樹，刀口必須避開無辜的一方。"),
        "emperor_final": _("眼前的肉身屬於先帝，說話和操控它的卻是魔王。被奪走的東西與真正的敵人，並不是同一個。"),
        "emperor_final_25": _("眼前的人只有父皇的外貌與肉身，做出屠殺、假報和附身的卻是魔族。若仍把他當成父皇，冒名者便永遠握有最好的盾。"),
        "vampire_final": _("這場戰爭源自人類對吸血鬼的恐懼。承諾可能被否認，能讓所有人親眼查驗的東西比較不會說謊。"),
    }

    def td_story_choice_value(key, fallback=None):
        return td_story_choices.get(key, fallback)

    def td_resolve_story_line(line):
        variants = line.get("variants")
        choice_key = line.get("choice_key")
        if not variants or not choice_key:
            return line
        resolved = dict(line)
        selected = td_story_choice_value(choice_key)
        if selected in variants:
            resolved["text"] = variants[selected]
        return resolved


screen td_story_choice(background, prompt, choices, scene_title=_("關鍵抉擇"), hero_image="td_story_hero_determined", hint=None, show_reward_hint=True):
    modal True
    style_prefix "td"

    add background xysize (1920, 1080)
    add Solid("#02050dc9")

    add hero_image:
        xcenter 1540
        yalign 1.0
        xysize (720, 1030)
        fit "contain"

    frame:
        xpos 105
        ycenter 535
        xsize 1120
        background Solid("#0a1424f5")
        padding (40, 34)
        vbox:
            xsize 1040
            spacing 18
            text _("臨淵要怎麼決定？") size 24 color "#d6b867"
            text td_l10n(prompt) size 36 color "#ffffff" line_spacing 8 xmaximum 1040
            if hint:
                frame:
                    xfill True
                    background Solid("#312815e8")
                    padding (18, 12)
                    hbox:
                        spacing 12
                        text _("戰前線索") size 20 color "#ffd56a" yalign 0.5
                        text td_l10n(hint) size 20 color "#e8dfc5" line_spacing 4 xmaximum 850
            null height 4
            for choice_index, choice in enumerate(choices):
                button:
                    xfill True
                    background Solid("#13233be8")
                    hover_background Solid("#28466df5")
                    padding (22, 16)
                    action [
                        Function(td_play_sfx, "ui_click", "td_ui", cooldown=0.05, volume=0.72),
                        Return(choice["value"]),
                    ]
                    hbox:
                        spacing 18
                        text "[choice_index + 1]" size 29 color "#ffd56a" xsize 36
                        vbox:
                            xsize 930
                            spacing 4
                            text td_l10n(choice["title"]) size 29 color "#ffffff" xmaximum 930
                            text td_l10n(choice.get("detail", "")) size 21 color "#aebdd2" line_spacing 5 xmaximum 930

            if show_reward_hint:
                null height 2
                text _("系統：部分關鍵抉擇只有符合線索的正確答案能取得獎勵；選對後仍須贏下對應關卡。") size 18 color "#8292aa" xmaximum 1040
