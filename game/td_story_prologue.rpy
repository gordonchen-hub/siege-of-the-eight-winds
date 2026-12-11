# Prologue: the fall of the emperor, the Overlord Seal, and the Nine Realms map.

default td_prologue_seen = False


label td_begin_story:
    window hide
    $ td_set_menu_music()

    call td_story_line("td_story_throne_hall", _("旁白"), _("九譽神州之中，盛中正朝居天下腹地。其都盛京雄周，城牆八重，宮闕連雲。那一夜，宮裡沒有人煎藥。不是御醫放棄了，是九霄鎮嶽嫌藥味難聞。"), scene_title=_("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("旁白"), _("黑金龍椅上，九霄鎮嶽仍穿著九龍重甲。甲很重，他瘦得已經撐不起來，背卻沒彎。"), "td_story_hero_sorrow", "td_story_emperor_cold", "narrator", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("旁白"), _("三個月前，他還能一拳震裂御前石階。兩個月前，他開始在退朝後咳血。一個月前，各國使節送來的問候忽然多了——不是關心，是想親眼確認這頭壓了天下二十年的猛獸，還剩幾口氣。"), "td_story_hero_sorrow", "td_story_emperor_cold", "narrator", _("序章：霸星隕落"), cue="sorrow")
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("把那張臉收起來。朕還沒死，不用先替朕哭。"), "td_story_hero_sorrow", "td_story_emperor_cold", "right", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄臨淵"), _("御醫在外面等。至少讓他再看一次。"), "td_story_hero_sorrow", "td_story_emperor_cold", "left", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("看了四十七次，結論都是叫朕躺著。朕若想聽廢話，會開朝會。說外面的事。"), "td_story_hero_sorrow", "td_story_emperor_cough", "right", _("序章：霸星隕落"), reaction="deadpan")
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("臨淵。外面那幾國，走到哪了？"), "td_story_hero_determined", "td_story_emperor_cold", "right", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("旁白"), _("大殿橫樑的陰影處，無聲無息地落下一道黑影。影衛『鴉』半跪於地，將幾卷帶血的密報遞入臨淵手中。"), "td_story_hero_determined", "td_story_crow", "narrator", _("序章：鴉落無聲"), cue="tension")
    call td_story_line("td_story_throne_hall", _("九霄臨淵"), _("鴉剛帶回來的消息。瀚海在收草料，蒼狼把馬群趕離冬牧場，裂谷封了三座鐵礦。嘴上都說沒事，兵已經在走了。"), "td_story_hero_determined", "td_story_crow", "left", _("序章：鴉落無聲"))
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("你派人去北關了？"), "td_story_hero_determined", "td_story_emperor_cold", "right", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄臨淵"), _("七天前。百姓先進關，糧和藥排第二。帶不走的草料就燒掉。"), "td_story_hero_determined", "td_story_emperor_cold", "left", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("朕還沒下令。"), "td_story_hero_determined", "td_story_emperor_cold", "right", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄臨淵"), _("來不及等。兒臣用了您的印。"), "td_story_hero_determined", "td_story_emperor_cold", "left", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("旁白"), _("九霄鎮嶽盯著他。殿外的內侍聽見這句，額頭貼著地，連氣都不敢喘。"), "td_story_hero_determined", "td_story_emperor_cold", "narrator", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("擅用帝印，按律可斬。你知道。"), "td_story_hero_determined", "td_story_emperor_cold", "right", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄臨淵"), _("知道。若再等七天，北關會多死六萬人。律要斬我，等百姓入關後再斬。"), "td_story_hero_determined", "td_story_emperor_cold", "left", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("系統"), _("本次序章問答無法在之後重玩。必須依照先帝留下的線索選出正確答案，才能取得『中正霸王令』。"), "td_story_hero_determined", "td_story_emperor_cold", "narrator", _("系統提示・關鍵抉擇"))
    call td_story_line("td_story_throne_hall", _("系統"), _("往後部分關鍵抉擇也只有一個符合線索的正確答案；選對之後，仍須贏下對應戰役，才能取得特殊獎勵。"), "td_story_hero_determined", "td_story_emperor_cold", "narrator", _("系統提示・獎勵條件"))
    call td_overlord_seal_trial
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("……幹得好。"), "td_story_hero_determined", "td_story_emperor_cough", "right", _("序章：霸星隕落"), reaction="sinister")
    call td_story_line("td_story_throne_hall", _("旁白"), _("一枚黑金令牌被塞進臨淵手中。令牌撞上護腕，發出沉重的一聲。父子掌上的血混在一處，分不出是誰的。"), "td_story_hero_sorrow", "td_story_emperor_cough", "narrator", _("序章：霸星隕落"), cue="impact")
    $ td_overlord_seal_unlocked = True
    $ td_announce_item_acquired("overlord_seal")
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("中正霸王令。以後哪一仗打得不甘心，就回去。人救不回來，至少別再犯一樣的錯。"), "td_story_hero_sorrow", "td_story_emperor_cold", "right", _("霸王令・舊戰重臨"))
    call td_story_line("td_story_throne_hall", _("系統"), _("獲得『中正霸王令』。可重戰已通關關卡，刷新最高星等。"), "td_story_hero_determined", "td_story_emperor_cold", "narrator", _("霸王令・舊戰重臨"))
    call td_story_line("td_story_throne_hall", _("系統"), _("每一關首次補滿三星，將取得一顆『鐵匠之心』。"), "td_story_hero_determined", "td_story_emperor_cold", "narrator", _("霸王令・舊戰重臨"))
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("皇帝不用學上一個皇帝。你走你的。但盛京……你給朕守住。"), "td_story_hero_sorrow", "td_story_emperor_cough", "right", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄臨淵"), _("好。"), "td_story_hero_sorrow", "td_story_emperor_cough", "left", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("別只守牆。牆塌了能重蓋，人心塌了……咳……朕也沒本事替你扶。"), "td_story_hero_sorrow", "td_story_emperor_cough", "right", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("旁白"), _("他的手仍壓在霸王令上，力道卻慢慢鬆了。臨淵沒有立刻去探鼻息，只把父親滑落的披風拉回肩上。大殿裡的人全在等他先哭，或先下令。"), "td_story_hero_sorrow", "td_story_emperor_closed", "narrator", _("序章：霸星隕落"), cue="death")
    call td_story_line("td_story_throne_hall", _("旁白"), _("喪鐘敲了九次。第一聲，盛京跪下。鐘聲未盡，八國的馬已經離營。"), "td_story_hero_sorrow", "td_story_emperor_closed", "narrator", _("序章：霸星隕落"))
    call td_story_line("td_story_throne_hall", _("九霄臨淵"), _("鴉，去傳軍令。西境焚草，北關收民，墨國使團全部留下。"), "td_story_hero_determined", "td_story_crow", "left", _("序章：麒麟定局"), cue="resolve")

    call td_world_map_line(_("陛下駕崩的消息，終究沒有壓住。盛中正朝沃野千里，也就成了八國眼前最大的一塊肉。"), "central", cue="sorrow")
    call td_world_map_line(_("西域瀚海沙皇國調動重騎。北方蒼狼蠻朝南遷馬群。兩國使者仍在盛京笑著飲酒。"), "north", cue="tension")
    call td_world_map_line(_("凜冬的寒鐵軍團步出冰城。擎天岳國封閉山道，巨石機關一座座推上關口。"), "north")
    call td_world_map_line(_("怒江封水，大澤放出死士，裂谷披上黑甲。海外的孤島海國，也把商船換成了戰船。"), "south")
    call td_world_map_line(_("八國送來八封國書。每一封都寫著節哀，每一封背後都跟著兵。"), "all")
    call td_world_map_line(_("九霄鎮嶽活著時，沒有人敢先動。如今他死了，誰都怕自己慢一步。"), "all", cue="tension")

    call td_story_line("td_story_coalition_camp", _("旁白"), _("聯軍夜營裡已經開了酒。有人在分盛京的金庫，有人在挑自己將來要住哪一座宮。"), right_image="td_story_enemy_calm", speaker_side="narrator", scene_title=_("聖京雄關外・八國聯軍夜營"))
    call td_story_line("td_story_coalition_camp", _("聯軍將領"), _("那個九霄臨淵才幾歲？二十？"), right_image="td_story_enemy_calm", speaker_side="narrator", scene_title=_("聖京雄關外・八國聯軍夜營"))
    call td_story_line("td_story_coalition_camp", _("另一名將領"), _("管他幾歲。老的死了，小的嚇都嚇死。來，喝。"), right_image="td_story_enemy_calm", speaker_side="narrator", scene_title=_("聖京雄關外・八國聯軍夜營"))
    call td_story_line("td_story_coalition_camp", _("旁白"), _("一名黑鎧男人坐在角落，沒有碰酒。他把臨淵七日前發出的軍令，又看了一遍。"), right_image="td_story_enemy_calm", speaker_side="narrator", scene_title=_("聖京雄關外・八國聯軍夜營"))
    call td_story_line("td_story_coalition_camp", "？？？", _("七天前……有意思。"), right_image="td_story_enemy_calm", speaker_side="right", scene_title=_("聖京雄關外・八國聯軍夜營"), cue="tension")

    $ td_prologue_seen = True
    $ td_first_chapter_menu_tutorial_stage = 1
    $ td_chapter_menu_page = 1
    # Return to the title first so the player gets a deliberate pause between
    # the royal prologue, the first chapter's motive scene, and battle.
    jump start


label td_overlord_seal_trial:
    call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("朕若現在就死，八國一起壓過來。臨淵，你怕什麼？"), "td_story_hero_determined", "td_story_emperor_cold", "right", _("霸王令・最後一問"), cue="tension")
    call screen td_story_choice(
        "td_story_throne_hall",
        _("父皇正在等你的答案。"),
        TD_STORY_CHOICES["succession"],
        _("霸王令・最後一問"))
    $ td_story_choices["succession"] = _return
    if td_story_choice_value("succession") == "overlord":
        call td_story_line("td_story_throne_hall", _("九霄臨淵"), _("不怕。該怕的是他們。父皇一走，他們以為盛朝只剩一個年輕皇帝——那就讓他們拿命來學，我是誰。"), "td_story_hero_determined", "td_story_emperor_cold", "left", _("霸王令・最後一問"), reaction="sinister")
        return
    elif td_story_choice_value("succession") == "strategist":
        call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("會算，還不夠。天下不會照你的算盤走。再答。"), "td_story_hero_determined", "td_story_emperor_cold", "right", _("霸王令・最後一問"))
    else:
        call td_story_line("td_story_throne_hall", _("九霄鎮嶽"), _("想護住人是好事。但你若先被恐懼壓彎，誰也護不住。再答。"), "td_story_hero_sorrow", "td_story_emperor_cold", "right", _("霸王令・最後一問"))
    jump td_overlord_seal_trial
