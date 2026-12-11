# The eastern forest campaign and the silver-haired princess's recruitment scene.

label td_forest_chapter_briefing:
    if td_game.chapter == 16:
        call td_story_line(
            "td_story_forest_war_council", _("旁白"),
            _("東境古森林的邊緣沒有烽火。只有一排排長弓對準人類營地，箭尖沾著晨露，亮得像剛醒的眼睛。"),
            "td_story_hero_determined", "td_story_sage_serious", "narrator",
            _("東境林外・不該發生的戰爭"), cue="tension")
        call td_story_line(
            "td_story_forest_war_council", _("旁白"),
            _("盛朝與精靈已互不侵犯六十三年。商旅進林前卸下斧頭，精靈過境時收起長弓；規矩不親切，卻一直有用。直到三日前，東境送來十二具中了銀葉箭的屍體。"),
            "td_story_hero_determined", "td_story_sage_serious", "narrator",
            _("東境林外・斷掉的舊約"))
        call td_story_line(
            "td_story_forest_war_council", _("鴉"),
            _("屍體是真的，箭也是精靈造的。但箭傷全在死後補上，血沒有滲進箭羽。有人先殺人，再把戰爭的理由插進傷口。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("東境林外・斷掉的舊約"), cue="document")
        call td_story_line(
            "td_story_forest_war_council", _("長春真人"),
            _("殿下，這片森林不是普通戰場。路像活的，有些地方走進去就繞不出來，地圖上標黑的區域不能派兵。"),
            "td_story_hero_determined", "td_story_sage_serious", "right",
            _("東境林外・關卡限定"))
        call td_story_line(
            "td_story_forest_war_council", _("鴉"),
            _("精靈列陣了。三千長弓、四百樹甲，還有飛獸。這不像驅逐入侵者，倒像有人要他們表演一場全面戰爭。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("東境林外・鴉的偵查"))
        call td_story_line(
            "td_story_forest_war_council", _("九霄臨淵"),
            _("箭落在營外三步，一個人都沒傷。下令的人想打；拉弓的人不想。先避開禁區，把防線立在空地。不要把這場仗打成他們期待的樣子。"),
            "td_story_hero_determined", "td_story_crow", "left",
            _("東境林外・軍令"))
        call td_story_line(
            "td_story_elf_council_grove", _("大長老・奧德里昂"),
            _("盛朝軍已入林。退一步，古樹就會記住你們的怯懦。"),
            "td_story_elf_sword_captain_angry", "td_story_elf_elder_unstable", "right",
            _("精靈王庭・長老之令"), reaction="rage")
        call td_story_line(
            "td_story_elf_council_grove", _("奧蕾莉絲"),
            _("長老，邊哨說人類先越過界碑，王庭的戰報卻說他們先燒村。兩份命令差了整整一夜。到底哪一份是真的？"),
            "td_story_elf_sword_captain_conflicted", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・長老之令"))
        call td_story_line(
            "td_story_elf_council_grove", _("希爾芙麗雅"),
            _("長老，人類營地沒有伐木，也沒有縱火。他們甚至把斥候放回來了。"),
            "td_story_elf_princess_determined", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・第一個疑問"))
        call td_story_line(
            "td_story_elf_council_grove", _("大長老・奧德里昂"),
            _("仁慈是人類套在刀外面的布。等布拿開，第一個死的就是相信他們的人。"),
            "td_story_elf_princess_worried", "td_story_elf_elder_unstable", "right",
            _("精靈王庭・第一個疑問"), cue="tension")
        call td_story_line(
            "td_story_elf_council_grove", _("伊蘭迪雅"),
            _("那就讓我去前線看。我不信人類，但我也不想只因為一句『相信長老』，就把箭射進一群沒有拔刀的人。"),
            "td_story_elf_spear_captain_uneasy", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・第一個疑問"))
        call td_story_line(
            "td_story_elf_council_grove", _("大長老・奧德里昂"),
            _("不准。妳們只需要服從。從今晚開始，所有離開王庭的道路封死。"),
            "td_story_elf_spear_captain_angry", "td_story_elf_elder_unstable", "right",
            _("精靈王庭・封林"), cue="impact")

    elif td_game.chapter == 17:
        call td_story_line(
            "td_map_forest_17", _("旁白"),
            _("深林裡的路更窄。被俘的精靈坐在樹根旁，第一句話不是求饒，而是問：為什麼還留著我們的耳朵？"),
            "td_story_hero_determined", "td_story_sage_serious", "narrator",
            _("銀葉林道・留下來的人"))
        call td_story_line(
            "td_map_forest_17", _("長春真人"),
            _("他們真以為我們會割耳朵。這謠言傳得也太缺德了。"),
            "td_story_hero_determined", "td_story_sage_cough", "right",
            _("銀葉林道・俘虜"))
        call td_story_line(
            "td_map_forest_17", _("九霄臨淵"),
            _("軍醫先救。箭也還給他們，一支都別少。少一支，就有人能說我們偷了精靈的東西。"),
            "td_story_hero_determined", "td_story_sage_serious", "left",
            _("銀葉林道・軍令"))
        call td_story_line(
            "td_map_forest_17", _("精靈俘虜"),
            _("長老說你們會砍掉耳朵，讓活著的人帶回去。他還說……失蹤的獵隊，全被盛朝做成軍糧。"),
            "td_story_hero_determined", "td_story_sage_serious", "right",
            _("銀葉林道・俘虜"))
        call td_story_line(
            "td_map_forest_17", _("九霄臨淵"),
            _("軍糧鍋就在那邊。去看。看完替我帶一句話回去：會把俘虜放走的人，未必是朋友；不准你親眼確認的人，一定有東西怕你看見。"),
            "td_story_hero_determined", "td_story_sage_serious", "left",
            _("銀葉林道・回去的證人"))
        call td_story_line(
            "td_story_elf_council_grove", _("伊蘭迪雅"),
            _("退回來的人說，人類替他們包紮，還把箭還了。長老，也許我們真的該停一下。"),
            "td_story_elf_spear_captain_uneasy", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・動搖"))
        call td_story_line(
            "td_story_elf_council_grove", _("奧蕾莉絲"),
            _("我不喜歡人類。但若敵人連傷兵都救，我們至少該問清楚自己到底在替誰射箭。"),
            "td_story_elf_sword_captain_conflicted", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・動搖"))
        call td_story_line(
            "td_story_elf_council_grove", _("大長老・奧德里昂"),
            _("下一次再有人退，家名從古樹上刮掉。"),
            "td_story_elf_spear_captain_angry", "td_story_elf_elder_unstable", "right",
            _("精靈王庭・動搖"), reaction="rage")
        call td_story_line(
            "td_story_elf_council_grove", _("伊蘭迪雅"),
            _("他們帶回來的不只是一張嘴。每支箭的刻痕都對得上，連我故意磨鈍的那支也在。人類若想演戲，沒必要演到這麼細。"),
            "td_story_elf_spear_captain_uneasy", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・動搖"), cue="document")
        call td_story_line(
            "td_story_elf_council_grove", _("希爾芙麗雅"),
            _("刮掉名字，不會讓謊話變真。只會讓活著的人不敢開口。"),
            "td_story_elf_princess_determined", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・裂縫"))

    elif td_game.chapter == 18:
        call td_story_line(
            "td_map_forest_18", _("旁白"),
            _("白石遺跡裡，古樹守衛一具接一具醒來。它們胸口亮著翠光，腳下卻滲出紫黑色泥濘。"),
            "td_story_hero_determined", "td_story_enemy_calm", "narrator",
            _("白石遺跡・不屬於森林的顏色"), cue="tension")
        call td_story_line(
            "td_map_forest_18", _("魘刃"),
            _("那是魔息。精靈的術式講究乾淨，哪怕殺人也像剪枝。這種髒東西，不是他們的。"),
            "td_story_hero_determined", "td_story_enemy_calm", "right",
            _("白石遺跡・魔息"))
        call td_story_line(
            "td_map_forest_18", _("鴉"),
            _("三具守衛胸口都有同一枚密印。印泥裡混著精靈樹脂，底下卻壓著魔族的逆寫符。若不把表層刮開，誰都只會看見長老的命令。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("白石遺跡・第二層印"), cue="document")
        call td_story_line(
            "td_map_forest_18", _("九霄臨淵"),
            _("先不要說長老是魔族。現在只有三件事確定：命令被污染、有人熟悉王室密印、那個人希望兩軍都看不見第二層。證據還差一段。"),
            "td_story_hero_determined", "td_story_crow", "left",
            _("白石遺跡・推論"))
        call td_story_line(
            "td_map_forest_18", _("九霄臨淵"),
            _("不是長老身邊站著魔族。命令沒有經過侍從，密印也沒有離開長老手邊。答案八成就坐在那張椅子上。"),
            "td_story_hero_determined", "td_story_enemy_calm", "left",
            _("白石遺跡・推論"), reaction="sinister")
        call td_story_line(
            "td_story_elf_council_grove", _("希爾芙麗雅"),
            _("真正的奧德里昂長老睡不著時，一定會去摸北側第三條樹根。那是他兒子死去的地方。"),
            "td_story_elf_princess_worried", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・公主的疑心"))
        call td_story_line(
            "td_story_elf_council_grove", _("希爾芙麗雅"),
            _("這幾年，他一次都沒有去過。不是他忘了悲傷，是有人根本不知道那件事。"),
            "td_story_elf_princess_determined", "td_story_elf_elder_unstable", "left",
            _("精靈王庭・公主的疑心"), cue="sorrow")
        call td_story_line(
            "td_story_elf_council_grove", _("奧蕾莉絲"),
            _("我去過第三條根。守衛比王庫還多，長老還下令誰靠近就地處決。以前那裡只有一塊墓牌。"),
            "td_story_elf_sword_captain_conflicted", "td_story_elf_princess_worried", "left",
            _("精靈王庭・公主的疑心"))
        call td_story_line(
            "td_map_forest_18", _("九霄臨淵"),
            _("那就別敲門。查樹根、查密印、查誰最怕我們把精靈救回來。"),
            "td_story_hero_determined", "td_story_crow", "left",
            _("白石遺跡・反查"))

    elif td_game.chapter == 19:
        call td_story_line(
            "td_map_forest_19", _("旁白"),
            _("一片銀葉穿過兩軍之間，釘進臨淵面前的地圖。葉背只寫了六個字：『長老不是長老。』"),
            "td_story_hero_determined", "td_story_elf_princess_determined", "narrator",
            _("銀葉密林・密信"), cue="tension")
        call td_story_line(
            "td_map_forest_19", _("旁白"),
            _("送信的精靈沒有回來。銀葉邊緣沾著血，葉脈被折了三次——精靈王室用來表示『送信者自願承擔死罪』的舊記號。"),
            "td_story_hero_determined", "td_story_elf_princess_determined", "narrator",
            _("銀葉密林・密信"), cue="sorrow")
        call td_story_line(
            "td_map_forest_19", _("鴉"),
            _("葉柄抹了三層治療術，只有王室法師做得到。她沒有求救，只給證據。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("銀葉密林・鴉的判讀"))
        call td_story_line(
            "td_map_forest_19", _("九霄臨淵"),
            _("回那位銀髮公主：我們會打進王庭，但不燒樹。附上樹根圖，標出紫色裂紋的位置。"),
            "td_story_hero_determined", "td_story_crow", "left",
            _("銀葉密林・回信"))
        call td_story_line(
            "td_map_forest_19", _("鴉"),
            _("怎麼送？封林後每一隻鳥都會被射下來。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("銀葉密林・回信"))
        call td_story_line(
            "td_map_forest_19", _("九霄臨淵"),
            _("不用送進去。把圖掛在我們明天要攻的第一座哨塔。她若真的在看戰場，就會知道我相信這封信；假長老也會因此急著動她。"),
            "td_story_hero_determined", "td_story_crow", "left",
            _("銀葉密林・回信"), reaction="sinister")
        call td_story_line(
            "td_story_forest_war_council", _("魘刃"),
            _("你連世界樹的根都畫好了？"),
            "td_story_hero_determined", "td_story_enemy_calm", "right",
            _("東境軍帳・破局"), reaction="shock")
        call td_story_line(
            "td_story_forest_war_council", _("九霄臨淵"),
            _("來之前畫的。你在冰原講那麼大聲，我總不能完全不理。"),
            "td_story_hero_determined", "td_story_enemy_calm", "left",
            _("東境軍帳・破局"), reaction="deadpan")
        call td_story_line(
            "td_story_elf_council_grove", _("奧蕾莉絲"),
            _("公主若選了人類，我會先罵她。罵完之後，我替她守門。"),
            "td_story_elf_sword_captain_angry", "td_story_elf_princess_worried", "left",
            _("精靈王庭・姊妹"))
        call td_story_line(
            "td_story_elf_council_grove", _("伊蘭迪雅"),
            _("我也是。森林可以被騙一次，不能被騙到把自己的公主也殺了。"),
            "td_story_elf_spear_captain_uneasy", "td_story_elf_princess_worried", "left",
            _("精靈王庭・姊妹"), cue="resolve")
        call td_story_line(
            "td_story_elf_council_grove", _("旁白"),
            _("那一夜，希爾芙麗雅照常走進樹心替傷兵治療。門在她身後合上，十二層藤鎖同時落下。她終於明白，長老等的不是她認錯，而是等她把懷疑說給足夠多人聽。"),
            "td_story_elf_princess_worried", "td_story_elf_elder_revealed", "narrator",
            _("精靈王庭・樹心牢"), cue="impact")

    else:
        call td_story_line(
            "td_story_elf_council_grove", _("希爾芙麗雅"),
            _("你若真是長老，就叫出我六歲時在第三條根刻下的名字。你替他活了那麼久，總不會連這件事都不知道。"),
            "td_story_elf_princess_determined", "td_story_elf_elder_revealed", "left",
            _("精靈王庭・樹心牢"))
        call td_story_line(
            "td_story_elf_council_grove", _("大長老・奧德里昂"),
            _("小孩子刻過什麼，不值得一個統治者記得。妳只要知道，外面的人類已經替妳準備好亡國的罪名。"),
            "td_story_elf_princess_worried", "td_story_elf_elder_revealed", "right",
            _("精靈王庭・樹心牢"), reaction="sinister")
        call td_story_line(
            "td_story_elf_council_grove", _("大長老・奧德里昂"),
            _("盛朝已到王庭外。誰敢後退，我就先殺了樹心牢裡的公主。"),
            "td_story_elf_sword_captain_angry", "td_story_elf_elder_revealed", "right",
            _("精靈王庭・腐根終局"), cue="tension", reaction="rage")
        call td_story_line(
            "td_story_elf_council_grove", _("伊蘭迪雅"),
            _("公主如果少一根頭髮，我回來後第一槍先捅你。長老也一樣。"),
            "td_story_elf_spear_captain_angry", "td_story_elf_elder_revealed", "left",
            _("精靈王庭・腐根終局"), reaction="rage")
        call td_story_line(
            "td_story_elf_council_grove", _("伊蘭迪雅"),
            _("近衛裡還有人只是在怕。奧蕾莉絲會先奪旗，我會打斷藤鎖。人類軍若守約，就只碰紫色的東西。"),
            "td_story_elf_spear_captain_angry", "td_story_elf_elder_revealed", "left",
            _("精靈王庭・臨時同盟"))
        call td_story_line(
            "td_story_elf_council_grove", _("奧蕾莉絲"),
            _("我會攔住王庭近衛。人類要打裂紋，別打樹心。若你們失手，我會先砍你們。"),
            "td_story_elf_sword_captain_angry", "td_story_hero_determined", "left",
            _("精靈王庭・臨時同盟"))
        call td_story_line(
            "td_story_forest_war_council", _("九霄臨淵"),
            _("弓手全部換鈍頭箭。看到銀髮法師就讓路；看到紫色裂紋，集火打裂紋。今天不是來滅精靈，是來把躲在裡面的東西挖出來。"),
            "td_story_hero_determined", "td_story_sage_serious", "left",
            _("世界樹外・最後軍令"), reaction="sinister")
        call td_story_line(
            "td_story_forest_war_council", _("長春真人"),
            _("老臣喜歡這種打法。聽起來很瘋，但至少瘋得有道理。"),
            "td_story_hero_determined", "td_story_sage_gentle", "right",
            _("世界樹外・最後軍令"), reaction="awkward")
    return


label td_forest_epilogue:
    window hide
    $ td_set_menu_music()
    call td_story_line(
        "td_story_world_tree_aftermath", _("旁白"),
        _("王庭深處沒有屍體。只有一面裂掉的鏡子，和逃走的紫黑色血跡。古樹沉默很久，才慢慢垂下一片銀葉。"),
        "td_story_hero_determined", "td_story_elf_princess_worried", "narrator",
        _("世界樹下・戰後"), cue="sorrow")
    call td_story_line(
        "td_story_world_tree_aftermath", _("希爾芙麗雅"),
        _("鏡子裡殘留的是換形魔。他披著長老的臉，讓我們替魔族把人類拖進戰爭。"),
        "td_story_elf_princess_worried", "td_story_elf_elder_revealed", "left",
        _("世界樹下・真相"))
    call td_story_line(
        "td_story_world_tree_aftermath", _("奧蕾莉絲"),
        _("真正的長老呢？那個教我們念第一句樹語、會偷偷把祭酒換成果汁的老頭，到底死在哪一年？"),
        "td_story_elf_sword_captain_conflicted", "td_story_elf_princess_worried", "left",
        _("世界樹下・沒找到的人"), cue="sorrow")
    call td_story_line(
        "td_story_world_tree_aftermath", _("鴉"),
        _("北側第三條根下有一道封死二十年的空室。裡面只有舊血和被刮掉的名字。現在還不能確認死亡時間。"),
        "td_story_crow", "td_story_elf_princess_worried", "left",
        _("世界樹下・沒找到的人"), cue="document")
    call td_story_line(
        "td_story_world_tree_aftermath", _("九霄臨淵"),
        _("把名字記好，把家修好，再找出誰放他進來。活人的事很多，跪著做不完。"),
        "td_story_hero_determined", "td_story_elf_princess_worried", "left",
        _("世界樹下・真相"))
    call td_story_line(
        "td_story_world_tree_aftermath", _("希爾芙麗雅"),
        _("我不能只留下來修樹。那個東西用長老的臉教過我術法，也看過王室所有密卷。只要他還在外面，我留在這裡，森林就只是在等第二次。"),
        "td_story_elf_princess_healing", "td_story_hero_determined", "left",
        _("世界樹下・新的同行"))
    call td_story_line(
        "td_story_world_tree_aftermath", _("希爾芙麗雅"),
        _("我跟你們走。路上我能照顧傷員。我的嫡傳治療術叫『閻王筆』，原本只是替快死的人把名字暫時留住。傳說最後一式，甚至能改寫死亡。"),
        "td_story_elf_princess_healing", "td_story_hero_determined", "left",
        _("世界樹下・閻王筆"), cue="reveal")
    call td_story_line(
        "td_story_world_tree_aftermath", _("九霄臨淵"),
        _("誰教妳最後一式？"),
        "td_story_hero_determined", "td_story_elf_princess_worried", "left",
        _("世界樹下・閻王筆"))
    call td_story_line(
        "td_story_world_tree_aftermath", _("希爾芙麗雅"),
        _("長老。二十年前開始教的。……我知道你在想什麼，我也開始怕了。所以在查清以前，我不會碰那一頁。"),
        "td_story_hero_determined", "td_story_elf_princess_worried", "right",
        _("世界樹下・閻王筆"), cue="tension")
    call td_story_line(
        "td_story_world_tree_aftermath", _("長春真人"),
        _("聽起來很適合王城財政。能順便改欠帳嗎？王城最近真的挺窮。"),
        "td_story_sage_cough", "td_story_elf_princess_smile", "left",
        _("世界樹下・閻王筆"), reaction="awkward")
    call td_story_line(
        "td_story_world_tree_aftermath", _("希爾芙麗雅"),
        _("不能。死人歸閻王，欠錢歸債主。債主通常比較可怕。"),
        "td_story_sage_cough", "td_story_elf_princess_smile", "right",
        _("世界樹下・閻王筆"), reaction="deadpan")
    call td_story_line(
        "td_story_world_tree_aftermath", _("奧蕾莉絲"),
        _("公主，去吧。王庭的刀我來收，森林的傷我來扛。妳要做的事，比留在這裡跟我們一起哭更大。"),
        "td_story_elf_sword_captain_smile", "td_story_elf_princess_smile", "left",
        _("世界樹下・姊妹的笑"))
    call td_story_line(
        "td_story_world_tree_aftermath", _("伊蘭迪雅"),
        _("家交給我們。妳去把那個披著別人臉的混帳找出來，順便告訴人類，精靈不是只會被騙。"),
        "td_story_elf_spear_captain_smile", "td_story_elf_princess_smile", "left",
        _("世界樹下・姊妹的笑"), cue="resolve")
    call td_story_line(
        "td_story_world_tree_aftermath", _("希爾芙麗雅"),
        _("我會回來。等我回來時，我希望森林還會笑。"),
        "td_story_elf_princess_smile", "td_story_hero_determined", "left",
        _("世界樹下・新的同行"))
    $ td_elf_princess_recruited = True
    $ td_announce_item_acquired("yanwang_pen")
    jump start
