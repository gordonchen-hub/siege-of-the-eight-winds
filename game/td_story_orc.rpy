# Chapters 21-25: the half-orc war, the Yanwang Pen conspiracy, and the
# possessed emperor. Dialogue is deliberately split into short spoken beats.

label td_orc_chapter_briefing:
    if td_game.chapter == 21:
        call td_story_line(
            td_game.map_image, _("旁白"),
            _("世界樹事件後，東境還沒來得及把箭收回箭筒，荒脊那邊又傳來戰鼓。半獸人不派使者，只把一面染血的祭旗插在邊境。"),
            "td_story_hero_determined", "td_story_elf_princess_worried", "narrator",
            _("斷牙邊境・血旗"), cue="tension")
        call td_story_line(
            td_game.map_image, _("旁白"),
            _("在那之前，希爾芙麗雅已跟著盛軍走了二十一天。她替傷兵縫合過胸口，也替三個只剩一口氣的人留住名字；每一次落筆，鴉都在旁邊記下術式的反應。沒有人提復活。"),
            "td_story_hero_determined", "td_story_elf_princess_healing", "narrator",
            _("斷牙邊境・二十一日"))
        call td_story_line(
            td_game.map_image, _("希爾芙麗雅"),
            _("臨淵，我把前六式重新驗過了。血能認身體，名字能牽住魂，玄冰皇陵也讓你父皇的肉身沒有腐壞。若最後一式真的存在……條件全都在。"),
            "td_story_hero_determined", "td_story_elf_princess_determined", "right",
            _("斷牙邊境・出征前夜"))
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("妳是在問我，還是在告訴自己這是補償森林的機會？"),
            "td_story_hero_determined", "td_story_elf_princess_worried", "left",
            _("斷牙邊境・出征前夜"))
        call td_story_line(
            td_game.map_image, _("希爾芙麗雅"),
            _("兩個都是。所以我才先來問。我想試著把你父皇帶回來，但你若說不，我不會碰皇陵。"),
            "td_story_hero_determined", "td_story_elf_princess_worried", "right",
            _("斷牙邊境・出征前夜"))
        call td_story_line(
            td_game.map_image, _("長春真人"),
            _("公主，這話不能拿來安慰人。死是界線，不是簾子。掀開就能回家，世上早亂套了。"),
            "td_story_sage_serious", "td_story_elf_princess_determined", "left",
            _("斷牙邊境・出征前夜"))
        call td_story_line(
            td_game.map_image, _("希爾芙麗雅"),
            _("『閻王筆』不是治療術的名字。最後一式，是循著血與名字，把離散的魂重新寫回身體。"),
            "td_story_sage_serious", "td_story_elf_princess_healing", "right",
            _("斷牙邊境・閻王筆"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("二十年前，真正的奧德里昂第一次停用王室暗印。也是從那年起，他不再讓任何人碰北側第三條樹根。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("斷牙邊境・鴉的補充"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("最後一式的原卷也沒有作者名，只有長老的批註。現在我們無法證明那是救人的術，還是有人故意留下的門。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("斷牙邊境・鴉的補充"), cue="document")
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("先別落筆。能從死人那裡回來的，不一定還是我們認得的人。"),
            "td_story_hero_determined", "td_story_elf_princess_worried", "left",
            _("斷牙邊境・軍令"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("還有一件事。荒脊上只看到兩小隊赤翼飛龍，其餘飛獸都被留在更北邊。這一戰的主力幾乎全走地面。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("斷牙邊境・敵情"), cue="document")
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("那就留一層弓箭和魔法看天上，其他軍資壓到地面。別因為飛得少，就當成完全沒有。"),
            "td_story_hero_determined", "td_story_crow", "left",
            _("斷牙邊境・敵情"))
        call td_story_line(
            td_game.map_image, _("斷牙戰主・格魯罕"),
            _("人類！你們披著黑鋼統帥的甲，殺進我們的春牙祭。老人、小孩，一個都沒留！今天這筆血，由你們還！"),
            "td_story_orc_warchief", "td_story_hero_determined", "left",
            _("斷牙邊境・戰書"), cue="tension", reaction="rage")
        call td_story_line(
            td_game.map_image, _("黑鋼統帥"),
            _("我的甲？我人在盛京替你們修屋頂，哪來的空去殺半獸人！把活著看見我的人帶來，我當面問！"),
            "td_story_warlord_stern", "td_story_orc_warchief", "left",
            _("斷牙邊境・對罵"), reaction="rage")
        call td_story_line(
            td_game.map_image, _("斷牙戰主・格魯罕"),
            _("活著的人有一百多雙眼睛！他們看見你的臉、你的刀、你的徽章。你要我說整個村都在撒謊？"),
            "td_story_warlord_stern", "td_story_orc_warchief_grief", "right",
            _("斷牙邊境・對罵"))
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("格魯罕不是瘋了，是有人把他推到只剩復仇一條路。先擋，不追殺；能抓活口就抓活口。"),
            "td_story_hero_determined", "td_story_orc_warchief", "right",
            _("斷牙邊境・軍令"))

    elif td_game.chapter == 22:
        call td_story_line(
            td_game.map_image, _("旁白"),
            _("春牙祭的灰燼還溫著。彩布燒成黑色，孩子的木鼓裂成兩半。奇怪的是，祭場找不到一個死者的魂。"),
            "td_story_hero_determined", "td_story_orc_warchief_grief", "narrator",
            _("慶典灰燼"), cue="sorrow")
        call td_story_line(
            td_game.map_image, _("旁白"),
            _("停戰只維持到日落。格魯罕准許臨淵帶十個人進祭場，自己的戰士則把刀橫在出口。若查不出東西，十個人都不會離開。"),
            "td_story_hero_determined", "td_story_orc_warchief_grief", "narrator",
            _("慶典灰燼・一個日落"))
        call td_story_line(
            td_game.map_image, _("黑鋼統帥"),
            _("這是我的徽章，鉚釘也是墨國軍造。可春牙祭那晚，我人在盛京修屋頂。三千人都看過我摔下來。"),
            "td_story_warlord_stern", "td_story_orc_warchief", "left",
            _("慶典灰燼・對質"), reaction="awkward")
        call td_story_line(
            td_game.map_image, _("斷牙戰主・格魯罕"),
            _("徽章是真的。臉也有上百人看見。你現在要我信，兇手不是你？"),
            "td_story_warlord_stern", "td_story_orc_warchief_grief", "right",
            _("慶典灰燼・對質"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("兇手踩過二十七處血泊，靴底卻沒有沾血。那不是人，是讓所有人一起看見同一張臉的幻術。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("慶典灰燼・證物"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("另外，真正的黑鋼慣用左腳破門。祭場門板的凹痕卻偏右。臉能騙人，打了幾十年的習慣很難偷。"),
            "td_story_warlord_stern", "td_story_crow", "right",
            _("慶典灰燼・證物"), cue="document")
        call td_story_line(
            td_game.map_image, _("希爾芙麗雅"),
            _("我用閻王筆找不到死者。不是魂散了，是有人比我更早把名字拿走。"),
            "td_story_elf_princess_worried", "td_story_hero_determined", "left",
            _("慶典灰燼・失蹤的魂"))
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("格魯罕，今天先把刀往下壓一寸。我替你找兇手。找不到，這條命讓你拿。"),
            "td_story_hero_determined", "td_story_orc_warchief", "left",
            _("慶典灰燼・短暫停戰"))
        call td_story_line(
            td_game.map_image, _("黑鋼統帥"),
            _("不用只押他的。兇手用了我的臉，這筆帳有我一份。查案以前，我把刀留在祭場；你若看到我拔第二把，先砍我。"),
            "td_story_warlord_remorse", "td_story_orc_warchief_grief", "left",
            _("慶典灰燼・短暫停戰"))
        call td_story_line(
            td_game.map_image, _("斷牙戰主・格魯罕"),
            _("一寸。只壓一寸。你若騙我，荒脊會把你們的城門啃乾淨。"),
            "td_story_orc_warchief", "td_story_hero_determined", "left",
            _("慶典灰燼・短暫停戰"), reaction="rage")

    elif td_game.chapter == 23:
        call td_story_line(
            td_game.map_image, _("斷牙戰主・格魯罕"),
            _("我們跟人類的和平很薄，但撐了十九年。一次屠村，就有人希望兩邊把它撕乾淨。"),
            "td_story_orc_warchief", "td_story_hero_determined", "left",
            _("黑岩裂地・借刀之局"))
        call td_story_line(
            td_game.map_image, _("斷牙戰主・格魯罕"),
            _("我父親簽那張約時，被族裡罵成人類的狗。他只回一句：能讓孩子不用學著分辨箭聲，挨罵很便宜。如今那群孩子死在慶典上，我差點親手把他的十九年燒掉。"),
            "td_story_orc_warchief_grief", "td_story_hero_determined", "left",
            _("黑岩裂地・薄薄的和平"), cue="sorrow")
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("不是希望，是計算。殺一個村只能得幾百條命；讓兩族開戰，會有幾萬條。"),
            "td_story_orc_warchief", "td_story_hero_determined", "right",
            _("黑岩裂地・借刀之局"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("裂谷底下抓到一名引魂薩滿。他說有人用『長老的聲音』教他收魂，報酬是一張黑鋼統帥的臉。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("黑岩裂地・密報"))
        call td_story_line(
            td_game.map_image, _("希爾芙麗雅"),
            _("那個聲音，是二十年前教我閻王筆的人。她不是只偷臉，連記憶和語氣都偷得像真的。"),
            "td_story_elf_princess_worried", "td_story_crow", "left",
            _("黑岩裂地・偷來的老師"), cue="sorrow")
        call td_story_line(
            td_game.map_image, _("希爾芙麗雅"),
            _("她每次都叫我先寫名字，再問傷者願不願意活。真正的長老不會那樣。他總是先問，因為活下來有時比死更痛。這麼明顯的差別，我竟然二十年都沒想過。"),
            "td_story_elf_princess_worried", "td_story_crow", "left",
            _("黑岩裂地・偷來的老師"))
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("不是妳沒想，是她每天只改一點。謊話若一次長得太醜，誰都看得見；最可怕的是它陪妳長大。"),
            "td_story_hero_determined", "td_story_elf_princess_worried", "left",
            _("黑岩裂地・偷來的老師"))
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("兇手不是在挑一邊嫁禍。她同時當過精靈長老、半獸神諭，也當過黑鋼。她要的不是勝負，是屍體。"),
            "td_story_hero_determined", "td_story_crow", "left",
            _("黑岩裂地・借來的臉"))
        call td_story_line(
            td_game.map_image, _("長春真人"),
            _("所以這一仗不能打成殲滅戰。敵人死越多，對方越賺。"),
            "td_story_hero_determined", "td_story_sage_serious", "right",
            _("黑岩裂地・軍議"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("裂地兩側共有十二座玄武岩台。搬運繩都接好了，每一座都能架塔。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("黑岩裂地・十二座岩台"), cue="document")
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("把位置都標出來。先看敵軍走哪條路，留點錢應付下一波。"),
            "td_story_hero_determined", "td_story_crow", "left",
            _("黑岩裂地・戰前整備"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("還有一名圖紙竊賊混在最後的隊伍。他身上是蒼藍色的四階機關圖，像是趁兩族交戰時從地底工房偷出來的。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("黑岩裂地・被偷的圖"), cue="document")
        call td_story_line(
            td_game.map_image, _("長春真人"),
            _("擊倒他後要親手拾取。圖紙可讓一種機台開放四階，但指定的工坊得先達 Lv.8，而且這張圖只能用一次。"),
            "td_story_sage_serious", "td_story_hero_determined", "left",
            _("黑岩裂地・圖紙說明"))
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("先把圖拿回來，贏下這場再選。戰場上做不能後悔的決定，通常都不會是好決定。"),
            "td_story_hero_determined", "td_story_sage_serious", "left",
            _("黑岩裂地・軍令"))

    elif td_game.chapter == 24:
        call td_story_line(
            td_game.map_image, _("旁白"),
            _("引魂薩滿供出的路通往月魂濕地。盛軍與半獸人各派一半斥候，沿途找到七座空祭壇；每一座都刻著不同種族的名字，血槽卻流向同一面黑鏡。"),
            "td_story_hero_determined", "td_story_orc_warchief", "narrator",
            _("月魂濕地・七座空壇"), cue="tension")
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("春牙祭的魂、森林戰死者的魂，甚至前五戰失蹤的名字，全在這裡轉過一次。她從八國開戰那天就開始收。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("月魂濕地・七座空壇"), cue="document")
        call td_story_line(
            td_game.map_image, _("鏡魅・維絲娜"),
            _("猜得真快。可惜，快了二十年，還是慢了一夜。"),
            "td_story_hero_determined", "td_story_demon_mirrorweaver", "right",
            _("月魂濕地・鏡中人"), cue="tension", reaction="sinister")
        call td_story_line(
            td_game.map_image, _("鏡魅・維絲娜"),
            _("我穿著奧德里昂的臉教她閻王筆，又借黑鋼的臉替你們點火。人類、精靈、半獸人，每死一個，筆墨就多一滴。"),
            "td_story_elf_princess_worried", "td_story_demon_mirrorweaver_furious", "right",
            _("月魂濕地・二十年的局"))
        call td_story_line(
            td_game.map_image, _("鏡魅・維絲娜"),
            _("九霄鎮嶽活著時，我不敢碰皇陵。他的魂太重，連死都壓著門。可妳替我把名字、血脈和回魂路全寫好了，我只需要把真正的客人送進去。"),
            "td_story_elf_princess_worried", "td_story_demon_mirrorweaver_furious", "right",
            _("月魂濕地・二十年的局"), cue="reveal")
        call td_story_line(
            td_game.map_image, _("希爾芙麗雅"),
            _("所以我救過的每一個人……都是在替妳練習怎麼把他帶回來？"),
            "td_story_elf_princess_worried", "td_story_demon_mirrorweaver", "left",
            _("月魂濕地・二十年的局"), cue="sorrow")
        call td_story_line(
            td_game.map_image, _("鏡魅・維絲娜"),
            _("妳救的人是真的活了。別把自己說得那麼無辜，也別把自己說得那麼有罪。最好用的工具，就是每次做的事都像好事。"),
            "td_story_elf_princess_worried", "td_story_demon_mirrorweaver", "right",
            _("月魂濕地・二十年的局"), reaction="sinister")
        call td_story_line(
            td_game.map_image, _("鏡魅・維絲娜"),
            _("別哭。妳真的很有天分。只是妳以為要寫回去的是九霄鎮嶽，我要妳寫的，是先代魔王。"),
            "td_story_elf_princess_worried", "td_story_demon_mirrorweaver", "right",
            _("月魂濕地・真正目標"))
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("玄冰皇陵失守。棺沒有被抬走，裡面的九龍甲卻開始自己呼吸。"),
            "td_story_hero_determined", "td_story_crow", "right",
            _("月魂濕地・皇陵急報"))
        call td_story_line(
            td_game.map_image, _("希爾芙麗雅"),
            _("我沒有落最後一筆。真的沒有。"),
            "td_story_elf_princess_worried", "td_story_crow", "left",
            _("月魂濕地・皇陵急報"), reaction="shock")
        call td_story_line(
            td_game.map_image, _("鴉"),
            _("她不需要。公主前六式留下的牽引，加上戰場收來的魂，已經足夠讓門從另一邊推開。"),
            "td_story_elf_princess_worried", "td_story_crow", "right",
            _("月魂濕地・皇陵急報"), cue="reveal")
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("把人類與半獸人的停戰令一起送出去。她要死人，我就讓今天一個都不死。"),
            "td_story_hero_determined", "td_story_demon_mirrorweaver", "left",
            _("月魂濕地・破局"))
        call td_story_line(
            td_game.map_image, _("鏡魅・維絲娜"),
            _("你以為你能救所有人？少帝，英雄故事都是用屍體寫的。"),
            "td_story_demon_mirrorweaver_furious", "td_story_hero_determined", "left",
            _("月魂濕地・破局"), reaction="sinister")
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("那就換一種寫法。"),
            "td_story_hero_determined", "td_story_demon_mirrorweaver_furious", "right",
            _("月魂濕地・破局"), reaction="sinister")

    elif td_game.chapter == 25:
        call td_story_line(
            td_game.map_image, _("旁白"),
            _("白晝升起時，斷牙各部已在雪原排成最後一道長陣。格魯罕沒有帶攻城器，只把所有從屠村現場撿回的盛朝徽章掛在戰旗上。"),
            "td_story_orc_warchief", "td_story_hero_determined", "narrator",
            _("白晝防線・最後對質"), cue="tension")
        call td_story_line(
            td_game.map_image, _("斷牙戰主・格魯罕"),
            _("我給你最後一次回答。若黑鋼沒有屠村，就交出真正下令的人；若你仍只會說證據是假的，我便親手打開城門找。"),
            "td_story_orc_warchief", "td_story_hero_determined", "left",
            _("白晝防線・最後對質"), reaction="rage")
        call td_story_line(
            td_game.map_image, _("九霄臨淵"),
            _("我會把兇手和證據一起交給你。但今天若讓復仇先越過真相，下一座被嫁禍的村莊只會換成人類。"),
            "td_story_hero_determined", "td_story_orc_warchief", "right",
            _("白晝防線・最後對質"))
        call td_story_line(
            td_game.map_image, _("旁白"),
            _("兩軍交鋒前，一名被俘的『人類斥候』咬碎毒牙。屍體倒地時，臉皮像濕紙般剝落，露出額角細小的魔紋。"),
            "td_story_demon_mirrorweaver_shocked", "td_story_orc_warchief", "narrator",
            _("白晝防線・第一道裂縫"), cue="reveal")
        call td_story_line(
            td_game.map_image, _("斷牙戰主・格魯罕"),
            _("停不了整支軍，但我會帶這具屍體回去重查每一份軍報。少帝，今日各憑本事；下次見面，我要帶真正的答案。"),
            "td_story_orc_warchief", "td_story_hero_determined", "left",
            _("白晝防線・未完的答案"))
    return


label td_finale_chapter_briefing:
    call td_story_line(
        td_game.map_image, _("旁白"),
        _("第二十五關開戰前，斷牙戰旗先出現在城門內側。格魯罕帶來的不是戰書，而是從四國假軍報上拓下的同一枚魔族暗印。"),
        "td_story_orc_warchief", "td_story_hero_determined", "narrator",
        _("孤城終局・真相抵達"), cue="reveal")
    call td_story_line(
        td_game.map_image, _("鴉"),
        _("還有一件事。先帝的石槨昨夜被從內側震開，守陵人全部倒在沒有血的刀痕旁。魔族偷走了父皇的肉身與九龍甲，正沿這條直道走回來。"),
        "td_story_crow", "td_story_hero_sorrow", "right",
        _("孤城終局・空棺"), cue="document")
    call td_story_line(
        td_game.map_image, _("先代魔王"),
        _("九霄鎮嶽的肉身比我想得更強。骨血記得每一式刀法，九龍甲也仍認得它真正的主人——你們想從這條路上攔我，就來試試。"),
        "td_story_hero_sorrow", "td_story_possessed_emperor", "right",
        _("孤城終局・借屍者"), cue="tension", reaction="sinister")
    call td_story_line(
        td_game.map_image, _("斷牙戰主・格魯罕"),
        _("我們查清了。斷牙村的屠殺、盛朝徽章、引我們越境的情報，全是魔族偽造。半獸人被仇恨牽著鼻子，替真正的兇手流了太多血。"),
        "td_story_orc_warchief", "td_story_hero_determined", "left",
        _("孤城終局・受騙者的回答"))
    call td_story_line(
        td_game.map_image, _("斷牙戰主・格魯罕"),
        _("錯是我們犯的，就由我們先補。劈斧手、玄鬃重騎、引魂薩滿全交給你；他們會從城門衝出去，把那個冒用先帝身體的魔物拖在直道上。"),
        "td_story_orc_warchief", "td_story_hero_determined", "left",
        _("孤城終局・半獸援軍"), reaction="rage")
    call td_story_line(
        td_game.map_image, _("長春真人"),
        _("龍威震碎其餘陣地，只剩上方一座基座還能開火，軍資也只剩二百金。九龍甲外纏著厚重魔氣，尋常火力很難穿透；這一座機台必須慎選。"),
        "td_story_sage_serious", "td_story_possessed_emperor", "left",
        _("孤城終局・一塔一線"))
    call td_story_line(
        td_game.map_image, _("旁白"),
        _("道路沒有岔路，也沒有能繞行的掩體。半獸援軍已在城門內整隊，魘刃則守住中央；眾人只能看著那道披著九龍甲的身影，一步步踏上直道。"),
        "td_story_possessed_emperor", "td_story_orc_warchief", "narrator",
        _("孤城終局・最後直道"), cue="tension")

    $ td_final_boss_key = "shadow_general"
    call td_story_line(
        td_game.map_image, _("魘刃"),
        _("這一戰，其他武將都別派。二十年前我敗在九霄鎮嶽刀下，這筆舊帳只能由我親自接；我要求出戰，也只准把中央防線交給我。"),
        "td_story_enemy_calm", "td_story_hero_determined", "left",
        _("孤城終局・魘刃雪恥"))
    call td_story_line(
        td_game.map_image, _("九霄臨淵"),
        _("准。此戰固定由你出戰，不換其他武將。魘刃，你先替自己接完二十年前那一刀；所有人只負責拖住他，不必替我贏。等他走到城門前，我會親自出去。"),
        "td_story_hero_determined", "td_story_possessed_emperor", "left",
        _("孤城終局・最後軍令"), reaction="sinister")
    return
