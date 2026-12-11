# Chapter briefings and the first-chapter tutorial entry.

default td_tutorial_completed = False


init python:
    TD_CHAPTER_BRIEFINGS = {
        1: dict(nation=_("蒼狼蠻朝"), scene="td_story_sacred_pass", title=_("聖京雄關・血色黎明"), lines=[
            dict(speaker=_("旁白"), image="td_story_hero_sorrow", side="narrator",
                text=_("聖京雄關外，難民把官道塞成一條灰白色的河。有人抱著空襁褓，有人背著兩袋米，更多人只剩一張臉，像被夜色削過。")),
            dict(speaker=_("旁白"), image="td_story_hero_sorrow", side="narrator",
                text=_("喪鐘才停兩個時辰，臨淵便從宮城趕到關牆。龍袍還沒量尺寸，先帝留在他袖口的血也還沒洗乾淨。沒有人向新帝賀喜，因為關外每一聲哭，都比萬歲更急。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right", cue="sorrow",
                text=_("殿下，老臣來晚了。城下有個婦人找不到兒子，老臣陪她翻了三段壕溝。找到了，但人沒了。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("把名字記下，讓她先進城。死人很多，活人還在等。前線基座呢？")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("蒼狼前鋒沒有帶攻城車，只帶快馬和短弓。他們不是來奪城，是來試少帝會不會慌。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("所以第一波只會派一個人。他們要看我們先開哪一座基座、把錢花在哪裡，再把答案送給後軍。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("撤回來的士兵已經清出四處陣地。軍餉都在這裡，殿下可以直接下令建塔。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("那就先把弓箭塔和兵營放在能互相照應的地方。先撐過斥候，再接他們的後軍。")),
            dict(speaker=_("長春真人"), image="td_story_sage_gentle", side="right",
                text=_("明白。這一戰我教殿下最基本的築陣：弓箭在上，兵營在下，士兵牽住敵人時，箭才有時間把人射倒。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("第一座塔不必漂亮，只要位置正確。先讓敵人停下，再讓弓箭有時間工作。殿下往後能守多少人，就從今天這一步怎麼放開始。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("蒼狼想看我亂不亂。那就讓他們看清楚：盛京換了皇帝，不代表換了膽子。")),
        ]),
        2: dict(nation=_("裂谷墨國"), scene="td_map_level_2", title=_("風谷黑旗・車軸聲"), lines=[
            dict(speaker=_("旁白"), image="td_story_hero_determined", side="narrator",
                text=_("第一場血戰後，聖京沒有歡呼。城牆下的木板還濕著，風谷外已經立起裂谷墨國的黑旗。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("墨國收到蒼狼的回報後，把原定三日後的行軍提前了。他們認為我們雖然沒亂，金錢和箭矢卻已經被第一戰耗掉。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("領兵的是墨骨侯。他帶了六百輛空礦車，說是運鐵，實際上是準備把我們的糧全拖回裂谷。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("車很重，護車步兵穿黑鐵甲，走直路不快，過彎更慢。轉彎處有三座基座已用軍資打通。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("弓箭能磨掉普通兵，碰上整片黑甲就會吃力。這也是他們敢把空車開到我們門口的原因：墨骨侯覺得我們沒有能破甲的東西。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("墨骨侯相信重甲不會停。那就挑他最相信自己不會停下來的地方，逼他停。")),
            dict(speaker=_("長春真人"), image="td_story_sage_gentle", side="right",
                text=_("殿下，第一戰資料整理完了。從這裡開始，機台可以強化到三級。別急著亂升，先看敵人穿什麼甲。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("他們來搶糧，我們就拿他們的車軸教士兵一件事：真正的防線，不是牆，是算準敵人哪裡會慢。")),
        ]),
        3: dict(nation=_("擎天岳國"), scene="td_map_level_3", title=_("雙路賊影・山國試探"), lines=[
            dict(speaker=_("旁白"), image="td_story_crow", side="narrator",
                text=_("風谷黑旗退去後，擎天岳國沒有追擊。他們把軍隊拆成兩條細線，像兩把小刀，從山脊左右滑下來。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("擎天岳國原本守著山口，與盛朝沒有血仇。如今肯下山，是因為八國盟約答應：誰先摸清聖京的空防，誰就能分到北側三郡。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("東路是疑兵，西路藏了空軍。還有一名賊，身上帶著不像軍令的捲軸。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("那人不跟軍隊吃飯，也不領軍餉。他只在基座附近停留，腰間的皮筒有工坊火漆。若讓他穿過城門，丟的不只是一條防線。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("擎天岳國最愛用高處看低處。他們要我們把兵力分散，再讓飛行斥候從空中漏進城門。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("兩條路最後都進同一扇門。主力留在匯流口，前段只做拖延。想讓我選一條路，那我就不選。")),
            dict(speaker=_("長春真人"), image="td_story_sage_gentle", side="right",
                text=_("天上的敵人，兵營攔不住。弓箭和魔法才打得到。若那賊真的帶圖紙，務必留下。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("擎天拿地形逼我們犯錯，我們就拿匯流點教他們：路多，不代表出口也多。")),
        ]),
        4: dict(nation=_("大澤楚國"), scene="td_map_level_4", title=_("餓狼出籠・泥澤鐵牌"), lines=[
            dict(speaker=_("旁白"), image="td_story_sage_serious", side="narrator",
                text=_("大澤楚國沒有正式宣戰。他們只把一群餓狼放進草地，讓狼替人踩陷阱，替死士試箭。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("山國撤走的當晚，大澤商人便用三車鹽換走了他們的路圖。嘴上沒有盟約，買賣倒做得很快。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("狼群速度很快，數量又多。牠們脖子上都有大澤鐵牌，不是野獸，是被逼到瘋的活兵器。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("能打鐵牌就打鐵牌，能截鏈就截鏈。牠們不是自己跑來送死的。")),
            dict(speaker=_("長春真人"), image="td_story_sage_gentle", side="right",
                text=_("殿下要救狼，守軍可能得多挨幾口。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("我知道。所以先說清楚，不逼任何士兵拿命逞善良。能斷鏈就斷，斷不了就保人。仁慈若沒有順序，只是在叫別人付錢。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("最後一批後面還跟一個賊。他沒碰軍旗，只沿著工匠隊的路走。")),
            dict(speaker=_("長春真人"), image="td_story_sage_gentle", side="right",
                text=_("那多半是砲台圖紙。大澤自己不擅長重砲，卻很會偷別人剛發明的東西。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("先保城，再留賊。圖紙拿回來，狼能少死幾隻，我們的人也能少死幾個。")),
        ]),
        5: dict(nation=_("裂谷墨國"), scene="td_map_level_5", title=_("被謊言蒙蔽的刀・黑鋼統帥"), lines=[
            dict(speaker=_("旁白"), image="td_story_warlord_stern", side="narrator",
                text=_("第五日清晨，黑鋼統帥親自壓上。三路黑甲軍向聖京收束，像要把城門釘進地裡。")),
            dict(speaker=_("旁白"), image="td_story_warlord_stern", side="narrator",
                text=_("前四日裡，盛軍俘虜過七名墨國士兵。七個人都說自己是來替被屠的邊村報仇，卻沒有兩個人說得出同一個村名。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("戰報說他屠村三處，焚糧五倉。可斥候又說，他沿路放走了兩批百姓，還替一個孩子擋箭。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("三份屠村軍報的印是真的，墨跡也真。問題是沒有村名，沒有戶冊，只有足夠讓黑鋼相信自己非打不可的仇。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("我還查到傳令兵的家人，在軍報送達前一晚全部失蹤。有人不是只偽造紙，是拿活人的命替謊話封口。"), cue="document"),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("有人把他的刀磨利，再把刀柄塞進他手裡。這一仗不能只贏，還要把握刀的人留下來。")),
            dict(speaker=_("長春真人"), image="td_story_sage_cough", side="right",
                text=_("生擒黑鋼？殿下，這種事一般叫作找死。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("所以不能一般地打。截三路、斷傳令、留退口。讓他知道我們能殺他，卻偏偏不殺。")),
        ]),
        6: dict(nation=_("瀚海沙皇國"), scene="td_map_desert_campaign", title=_("沙來之前・赤金帝城的算盤"), lines=[
            dict(speaker=_("旁白"), image="td_story_hero_determined", side="narrator",
                text=_("黑鋼的刀歸入盛軍後，西境商道反而更安靜。不是安全，是瀚海把能逃的人都趕走了。")),
            dict(speaker=_("旁白"), image="td_story_hero_determined", side="narrator",
                text=_("沿途商鎮關著門。井邊的繩被割斷，藥鋪的櫃子搬得乾乾淨淨。瀚海沒有急著殺人，它先讓每個活人都知道：不服從，就會餓。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("赤金帝城封了鹽、鐵、藥三條路。商隊被迫繞進沙海，過路稅翻了四倍。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("他們沒有急著攻城，是在等盛京自己斷血。前面的獅群只是讓我們以為敵人還在用老招。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("瀚海不是來替誰報仇，是來算帳。只要盛朝在內亂中餓上三個月，他們就能把商道價格翻十倍。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("沙漠的敵人跑法跟草原不同。獅群、蠍兵、重騎會輪流試路，別被第一批誘餌騙走全部火力。")),
            dict(speaker=_("黑鋼統帥"), image="td_story_warlord_resolved", side="right",
                text=_("讓我守右路。瀚海人愛拿缺糧嚇人，我剛被這招坑過，這次換我看誰先急。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("你守右路，但不追進沙丘。這裡每一處看似空的地方，都可能是在等我們證明自己會犯第二次錯。")),
        ]),
        7: dict(nation=_("瀚海沙皇國"), scene="td_map_desert_7", title=_("風沙迷陣・看不見的戰線"), lines=[
            dict(speaker=_("旁白"), image="td_story_crow", side="narrator",
                text=_("峽谷起了風，黃沙貼著石壁往前捲。沙道上留下兩串新馬蹄印。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("昨夜有三名斥候追進霧裡，只回來一匹馬。從現在起，看不見的地區不是空地，是敵人替我們畫好的陷阱。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("殿下，彎道上有深有淺兩串蹄印。瀚海軍可能會分兩批過來。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("彎道先派人守。看到第二批旗，再吹一聲號。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("瀚海軍在迷霧裡插了反光銅片，想讓我們誤判人數。昨夜風向變過，西側沙丘被削矮了。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("他們以為自己藏在沙裡。其實沙也會背叛主人。等他們走近一點。")),
        ]),
        8: dict(nation=_("瀚海沙皇國"), scene="td_map_desert_8", title=_("赤日斷水・兩天的水"), lines=[
            dict(speaker=_("旁白"), image="td_story_sage_serious", side="narrator",
                text=_("赤日照著斷井。傷兵營裡的水只剩兩天，布條吸滿汗，再擰也擰不出一滴。")),
            dict(speaker=_("旁白"), image="td_story_sage_serious", side="narrator",
                text=_("軍需官把最後十二桶水鎖了兩次，仍有人在夜裡撬門。被抓的是個十三歲的雜役，他只是想替發燒的姊姊裝半碗。沒有人忍心打他。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("赤日軍團堵住峽口了。他們不用急著贏，只要守住水，我們自己會倒。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("敵軍也缺水。他們補給線比我們長三倍，後隊的皮囊已經用沙子墊重，騙前軍以為水還夠。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("水先給重傷的人。前線守到太陽落山，不追擊，不喊餓，不讓他們知道我們也快乾了。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("另外，把我的水袋掛到傷兵營門口。不是做樣子，是告訴所有人這個順序從我開始。若有人撬鎖，先問他家裡是不是還有人等水。")),
            dict(speaker=_("長春真人"), image="td_story_sage_cough", side="right",
                text=_("這仗打的是誰先渴到心慌。老臣年紀大，先聲明，心慌不算叛國。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("真人放心。你若倒了，我會把水帳記在你欠王城的藥錢裡。")),
        ]),
        9: dict(nation=_("瀚海沙皇國"), scene="td_map_desert_9", title=_("獅群與砲火・被鎖住的怒吼"), lines=[
            dict(speaker=_("旁白"), image="td_story_hero_determined", side="narrator",
                text=_("第三條沙道開啟時，獅群先衝出來。牠們餓得肋骨可見，脖子上的鐵鍊卻擦得很亮。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("前兩戰放回去的獅子，有三隻又被抓回來了。瀚海在牠們腳底抹鹽，逼牠們沿同一條路找水。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("軍隊躲在獅群後面，又是這一套。讓野獸替人死，自己站遠遠的看。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("把攻擊壓低。先打鐵鍊，別打獅子。鏈斷了，牠們第一個咬的不是我們。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("瀚海馴獸官站在後方高台。只要他們活著，獅群會一直被趕回路上。")),
            dict(speaker=_("長春真人"), image="td_story_sage_cough", side="right",
                text=_("打斷鍊子，獅子回頭咬自己人。這帳可別算在老臣頭上。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("帳算在逼牠們餓著上戰場的人頭上。")),
        ]),
        10: dict(nation=_("瀚海沙皇國"), scene="td_map_desert_10", title=_("赤金之刃・皇室刺客"), lines=[
            dict(speaker=_("旁白"), image="td_story_princess_proud", side="narrator",
                text=_("赤金城外，郡主披紅甲而來。她的軍陣乾淨、狠、漂亮，像一把細長的劍。")),
            dict(speaker=_("旁白"), image="td_story_princess_reflective", side="narrator",
                text=_("這已是她半年內第六次被派去最危險的前線。前三次是平亂，兩次是斷後；每一次，她皇兄都剛好留在最安全的宮牆裡。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("赤金郡主親自到陣前。她身後還跟了三批刺客，藏得很好，但殺氣不往我們這邊走。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("不是衝我們來的。是瀚海皇室的『赤蠍』。她皇兄想讓她死在我們手上，好拿她的死統一沙漠民心。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("她若活著回去，軍心跟她；她若死在這裡，仇恨跟她皇兄。那位皇子不管哪一邊都賺，只有郡主和百姓要付錢。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("她為百姓打仗，她皇兄為皇位算命。這種兄妹，真讓人想回去抱一下鴉。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("殿下，屬下拒絕。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("放出假調令。讓刺客以為她會從南坡撤退。弓手埋兩側，只抓活的。她要真相，不要我們的好話。")),
        ]),
        11: dict(nation=_("凜冬雪國"), scene="td_map_frost_campaign", title=_("雪中的來客・黑甲人影"), lines=[
            dict(speaker=_("旁白"), image="td_story_enemy_calm", side="narrator",
                text=_("沙塵被第一場雪壓進泥裡。極北沒有迎客的路，只有一道黑甲人影站在風雪正中。")),
            dict(speaker=_("旁白"), image="td_story_enemy_calm", side="narrator",
                text=_("他沒有軍旗，也沒有護衛。可北境失聯的三座哨站，門都從裡面打開，守軍只是被繳械，沒有一具屍體。這比屠城更像一句刻意留下的話。")),
            dict(speaker=_("魘刃"), image="td_story_enemy_calm", side="right",
                text=_("人類還在為幾座城互相割喉，根本沒發現自己已經躺上砧板。精靈在東境囤糧，半獸人越過荒脊。")),
            dict(speaker=_("魘刃"), image="td_story_enemy_calm", side="right",
                text=_("你父親活著時，各族怕他，所以不敢越線。現在那條線沒了。等他們一起試過人類的血，再談團結就只剩替屍體排隊。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("魔族斥候畫的不是城門，是水渠。圖十二天前就在殿下桌上。")),
            dict(speaker=_("魘刃"), image="td_story_enemy_rage", side="right", reaction="shock",
                text=_("……你都知道？")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("知道不等於相信。有人故意把每一點動靜送到人類耳邊，巴不得我們先怕起來。我要看清楚是誰。")),
            dict(speaker=_("赤金郡主"), image="td_story_princess_resolved", side="right",
                text=_("在沙漠時我答應教你烈焰。火球落點要自己選，冷卻三十秒。別拿去烤真人鬍子。")),
            dict(speaker=_("長春真人"), image="td_story_sage_cough", side="right", reaction="awkward",
                text=_("老臣的鬍子是王朝資產，請列入不可攻擊目標。")),
        ]),
        12: dict(nation=_("凜冬雪國"), scene="td_map_frost_12", title=_("霜風裂谷・會吃人的雪"), lines=[
            dict(speaker=_("旁白"), image="td_story_sage_serious", side="narrator",
                text=_("霜風裂谷的雪不是落下來的，像從骨頭裡長出來。士兵沒有交戰，指節卻先開始發紫。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("魘刃的人在路旁留下火盆和乾柴，數量剛好夠撤兵用。他要我們回頭，卻又不肯說自己究竟想證明什麼。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("殿下，下頭有兩條路。雪深的地方有新腳印，剛有人走過。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("魘刃在換路。他沒有全力突破，只讓小隊一次次試我們的補位速度。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("他在測人，不是在測城。先顧匯流口，撤下快凍僵的人。能活著退，才有下一次站上去。")),
            dict(speaker=_("長春真人"), image="td_story_sage_gentle", side="right",
                text=_("讓兵營靠近匯流口。有一邊漏了人，另一邊還能補上。")),
        ]),
        13: dict(nation=_("凜冬雪國"), scene="td_map_frost_13", title=_("冰空來敵・真假目標"), lines=[
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("有翼龍，也有寒鐵步兵。先後順序一直換，看起來像亂，其實每次都在逼我們抬頭。")),
            dict(speaker=_("赤金郡主"), image="td_story_princess_reflective", side="right",
                text=_("昨天他用翼龍逼我們抬頭，今天又把重甲提前半刻。不是戰術重複，是在看我們會不會照昨天的答案抄。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("天上飛的，地上爬的，加上這暴風雪，壓力挺大。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("飛行兵只是遮視線。真正要進來的是下面那批重甲。天上的交給弓箭和魔法，地上的留給兵營。")),
            dict(speaker=_("赤金郡主"), image="td_story_princess_reflective", side="right",
                text=_("你每次都像提前看過敵人的作戰書。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("沒有。只是會飛的東西太吵，吵到像是怕我們看地上。")),
            dict(speaker=_("長春真人"), image="td_story_sage_cough", side="right", reaction="deadpan",
                text=_("殿下這話若寫進兵法，老臣怕後人讀了想打人。")),
        ]),
        14: dict(nation=_("凜冬雪國"), scene="td_map_frost_14", title=_("黑甲觀戰者・白熊撞陣"), lines=[
            dict(speaker=_("旁白"), image="td_story_enemy_calm", side="narrator",
                text=_("冰堡前，披甲白熊撞進防線。魘刃仍站在山脊上，像在看一場與自己無關的雪。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("他收過黑鋼修村的名冊，也收過郡主遣散赤蠍刺客的口供。兩份都看了很久，最後只問：他們為何願意信少帝。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("那個黑甲怪人看了我們這麼久，也差不多該看膩了吧。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("他不是在看城。他在看黑鋼和郡主為什麼會留下。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("魘刃沒有補刀潰兵，也沒有殺信使。他在收所有人對殿下的評價。")),
            dict(speaker=_("長春真人"), image="td_story_sage_gentle", side="right",
                text=_("那他看懂了嗎？")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("沒有。所以他明天會自己來問。")),
        ]),
        15: dict(nation=_("凜冬雪國"), scene="td_map_frost_15", title=_("一人之下，萬人之上・魘刃"), lines=[
            dict(speaker=_("旁白"), image="td_story_enemy_calm", side="narrator",
                text=_("絕地冰城下，風忽然停了。所有雪都像被一隻手按住，只剩黑甲將軍一步步走出來。")),
            dict(speaker=_("旁白"), image="td_story_enemy_wounded", side="narrator",
                text=_("二十年前，他也曾走向另一個九霄。那一戰打碎七座冰峰，魘刃只輸一招。九霄鎮嶽沒有殺他，只留下一句：你能壓住萬人，卻還壓不住自己的怕。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("魘刃。當年敗在先帝手下，從此被天下稱作『一人之下，萬人之上』的將軍。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right",
                text=_("他身後的軍隊沒有推攻城器。這不是總攻，是問答。只是他問問題的方式，是把城門打碎。")),
            dict(speaker=_("魘刃"), image="td_story_enemy_rage", side="right",
                text=_("九霄臨淵！你能收一把被騙的刀，也能替一個被兄長追殺的女人留路。可天下不是兩個人。你拿什麼讓整個人族在真正的災禍前站成一排？"), cue="reveal"),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("那就回答。一路藏著的陣勢全部打開，弓箭守遠，兵營拖中，大砲與魔法守最後彎道。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right",
                text=_("只要讓他踏進城門，我們就輸。殿下，這不是比誰殺得多，是比誰先犯錯。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left",
                text=_("我知道。算完了，讓他來。")),
        ]),
    }

    # The first playable stage in each five-stage chapter opens with a short,
    # non-combat scene set entirely inside the attacking nation.  These scenes
    # reveal the lie, fear or power struggle that causes the next invasion;
    # the protagonist's side never appears in them.
    TD_ARC_FOREIGN_PROLOGUES = {
        1: dict(scene="td_story_coalition_camp", title=_("第一章序幕・正義的謊言"), lines=[
            dict(speaker=_("系統"), side="narrator", text=_("地點：裂谷墨國北境軍府。時間是盛中正朝先帝駕崩後的第一個夜晚。盛京仍在敲喪鐘，數百里外的黑鋼軍卻已完成集結，只等統帥下令越境。")),
            dict(speaker=_("系統"), side="narrator", text=_("裂谷監國墨衡掌管軍令與糧礦，他希望趁盛朝權力交替奪取邊境資源；黑鋼統帥則只肯為受害百姓拔劍。於是墨衡準備用一套偽造得近乎完美的證據，把侵略包裝成正義。")),
            dict(speaker=_("裂谷監國・墨衡"), image="td_story_rift_chancellor", side="right", text=_("黑鋼統帥，這是盛朝屠殺裂谷礦民的軍令、三十二名難民的血指印，還有被截斷的運糧名冊。你若仍按兵不動，明日死的便是更多百姓。")),
            dict(speaker=_("黑鋼統帥"), image="td_story_warlord_stern", side="left", text=_("軍令寫在三年前，墨跡卻像昨夜才乾；三十二枚指印的傷口也在同一處。這些人究竟是誰？")),
            dict(speaker=_("裂谷監國・墨衡"), image="td_story_rift_chancellor", side="right", text=_("礦奴不識字，只能由官吏代筆。將軍若只因文書不夠漂亮便拒絕救人，盛朝最希望看見的正是這份遲疑。")),
            dict(speaker=_("黑鋼統帥"), image="td_story_warlord_stern", side="left", text=_("我出兵不是為裂谷搶礦，也不是替八國分盛朝的城。我只為那些沒有兵器、卻被當成敵人的百姓討一個公道。")),
            dict(speaker=_("裂谷監國・墨衡"), image="td_story_rift_chancellor", side="right", text=_("所以你才配得上『黑鋼』二字。天亮後越過草原，所有人都會知道，是誰替正義拔出了第一把劍。")),
            dict(speaker=_("旁白"), side="narrator", text=_("黑鋼軍旗離營後，墨衡把真正的礦民求援信投入火盆。信上求的不是出兵，而是請裂谷停止加徵糧稅。")),
        ]),
        6: dict(scene="td_map_desert_campaign", title=_("第二章序幕・皇兄的局"), lines=[
            dict(speaker=_("系統"), side="narrator", text=_("地點：瀚海沙皇國的赤金帝城，皇族議事殿。西境正遭逢旱季，赤日峽沿線村落缺水；城外卻有滿載清水的駝隊被皇室扣下，百姓並不知道水源其實近在咫尺。")),
            dict(speaker=_("系統"), side="narrator", text=_("瀚海皇太子忌憚皇妹在軍民之間的聲望。他暗中封閉水渠，再把斷水嫁禍給盛朝，打算讓赤金郡主率軍出征：她若勝，疆土與功勞歸皇室；她若死，太子便除掉最有威脅的繼承人。")),
            dict(speaker=_("瀚海皇太子"), image="td_story_sand_crown_prince", side="left", text=_("赤日峽的井又枯了。皇妹，盛朝扣住上游商道，七日後便會有第一座村莊斷水。這封軍報，你親自看。")),
            dict(speaker=_("赤金郡主"), image="td_story_princess_proud", side="right", text=_("若我奪回峽口，你答應各部的三年免稅與放糧，必須即刻兌現。百姓不是皇室爭功的籌碼。")),
            dict(speaker=_("瀚海皇太子"), image="td_story_sand_crown_prince", side="left", text=_("聖旨與國庫金印都在這裡。妳替他們取回水，我替妳承擔朝堂上的罪名。瀚海需要的從來不是一位躲在宮裡的郡主。")),
            dict(speaker=_("赤金郡主"), image="td_story_princess_proud", side="right", text=_("整軍。明日出關。只打守軍，不碰商旅與沿途村落；誰違令，我先斬誰。")),
            dict(speaker=_("內廷司水官"), side="right", text=_("殿下，斷水其實是您下令封住北渠；那份免稅聖旨，也只有皇印，沒有正文。若郡主活著回來——")),
            dict(speaker=_("瀚海皇太子"), image="td_story_sand_crown_prince", side="left", text=_("她勝，瀚海得到峽口，功勞歸皇室；她死，朝中便少一個比我更得民心的人。至於水，等軍報傳遍各部，再開渠也不遲。")),
            dict(speaker=_("旁白"), side="narrator", text=_("宮牆外，滿載清水的駝隊被扣在陰影裡。赤金郡主帶著救民的決心出征，卻不知道最先掐住百姓喉嚨的人，正是她的皇兄。")),
        ]),
        11: dict(scene="td_map_frost_campaign", title=_("第三章序幕・雪國的試問"), lines=[
            dict(speaker=_("系統"), side="narrator", text=_("地點：凜冬雪國最北端的冰晶議政宮。各族調兵的情報被鋪滿長桌，攝政王認定先帝死後的人類已失去維持神州秩序的力量，卻不願先拿自己的軍隊冒險。")),
            dict(speaker=_("系統"), side="narrator", text=_("被召來的魘刃曾敗在九霄鎮嶽手中，他不忠於雪國，也不急著替魔族開戰。攝政王要他南下試探新帝；魘刃則想親眼確認，盛朝究竟仍是能共同抵禦災禍的強者，還是只剩名號的空殼。")),
            dict(speaker=_("雪國攝政王"), side="left", text=_("精靈囤糧、半獸人越過荒脊、魔族測繪水渠。等真正的災禍降臨，人族仍會為幾座城彼此割喉。這些軍報，你都看過了。")),
            dict(speaker=_("魘刃"), image="td_story_enemy_calm", side="right", text=_("情報是真的，卻只挑了最容易令人恐懼的那一半。你要我替雪國奪地，便不必拿天下大義包住野心。")),
            dict(speaker=_("雪國攝政王"), side="left", text=_("我不要城。我只想知道，先帝死後的人族還有沒有資格站在眾族之前。你輸給過最強的人，也只有你能問出這個答案。")),
            dict(speaker=_("魘刃"), image="td_story_enemy_rage", side="right", text=_("那便不是征服，是試問。我會一路打到答案面前；若他們一碰便碎，日後也只會拖累所有人。")),
            dict(speaker=_("雪國攝政王"), side="left", text=_("若他們撐住呢？")),
            dict(speaker=_("魘刃"), image="td_story_enemy_calm", side="right", text=_("我的刀便轉向真正的災禍。至於你刻意藏起的另一半情報，等我回來，再慢慢算。")),
        ]),
        16: dict(scene="td_story_elf_council_grove", title=_("第四章序幕・腐根的命令"), lines=[
            dict(speaker=_("系統"), side="narrator", text=_("地點：東境世界樹根部的精靈王庭。近月來母樹枝葉大量枯萎，紫黑色病根沿地底擴散；議會卻把災變歸咎於尚未越過界碑的人類火種與鐵器。")),
            dict(speaker=_("系統"), side="narrator", text=_("精靈大長老握有封存斥候報告與調動長弓軍的權力。公主與兩位教頭察覺證詞互相矛盾，卻還不知道長老的意志正被病根侵蝕；這場出征表面是保護森林，真正推動軍令的卻是藏在王座下的東西。")),
            dict(speaker=_("精靈大長老"), image="td_story_elf_elder_calm", side="left", text=_("世界樹正在枯萎，人類的鐵器與火種已越過界碑。傳令三千長弓，先發制人。")),
            dict(speaker=_("希爾芙麗雅"), image="td_story_elf_princess_worried", side="right", text=_("送回來的土壤沒有煤灰，河水也沒有油污。三隊斥候都說人類尚未入林，為何他們的證詞全被封存？")),
            dict(speaker=_("精靈大長老"), image="td_story_elf_elder_unstable", side="left", text=_("因為懷疑命令的人，往往比林外的敵人更危險。妳要等第一棵母樹燃燒，才肯相信火會灼傷葉子嗎？")),
            dict(speaker=_("精靈劍衛教頭"), image="td_story_elf_sword_captain_conflicted", side="right", text=_("我會領軍，但第一輪箭落在營外。若人類停步，我要親自查驗污染源。")),
            dict(speaker=_("精靈大長老"), image="td_story_elf_elder_revealed", side="left", text=_("去吧。只要恐懼先越過界碑，之後射向哪裡，便不再由妳決定。")),
            dict(speaker=_("旁白"), side="narrator", text=_("議會散去後，紫黑色的細根從王座下爬上大長老的手腕。它吞下每一個疑問，再把恐懼吐成軍令。")),
        ]),
        21: dict(scene="td_map_orc_21", title=_("第五章序幕・借來的仇恨"), lines=[
            dict(speaker=_("系統"), side="narrator", text=_("地點：西北荒脊的斷牙村。半獸人的豐收慶典才剛結束，一支披著盛朝甲冑的部隊便在夜裡屠村；天亮後，倖存者只看見人類徽章、整齊刀痕與尚未乾透的血。")),
            dict(speaker=_("系統"), side="narrator", text=_("這些證據全是魔族織影者刻意留下的。他能模仿黑鋼統帥的外貌與招式，目的不是奪城，而是讓半獸人相信盛朝背叛和平，再讓雙方在復仇中互相消耗。悲憤的戰士長尚不知道，自己追殺的敵人從未來過這裡。")),
            dict(speaker=_("旁白"), side="narrator", text=_("斷牙村的慶典尚未散席，一支披著人類甲冑的小隊便封住三條出口。領隊有黑鋼統帥的臉，也有一雙月光照不出的翅膀。")),
            dict(speaker=_("冒牌黑鋼統帥"), image="td_story_demon_mirrorweaver", side="left", text=_("一個都別留。刀口照著黑鋼軍的角度，徽章塞進死者手裡；我要他們醒來時，連懷疑都覺得是在背叛族人。")),
            dict(speaker=_("半獸人戰士長"), image="td_story_orc_warchief_grief", side="right", text=_("祭酒還是熱的……老人、孩子，沒有一個拿得起兵器。盛朝若把和平當成笑話，我便讓他們記住斷牙村。")),
            dict(speaker=_("半獸人斥候"), side="left", text=_("所有證據都指向人類，可足印太整齊，像是故意留下。戰士長，要不要再查一夜？")),
            dict(speaker=_("半獸人戰士長"), image="td_story_orc_warchief", side="right", text=_("再等一夜，兇手便能屠第二座村。集結各部；我們不為土地，只替死者討血。")),
            dict(speaker=_("魔族織影者"), image="td_story_demon_mirrorweaver_furious", side="left", text=_("去吧。兩邊都相信自己在復仇，死人就不必分人類或半獸人——靈魂全都歸我。")),
        ]),
        26: dict(scene="td_map_vampire_26", title=_("第六章序幕・三年後的死期"), lines=[
            dict(speaker=_("系統"), side="narrator", text=_("地點：西南邊境卡菲莊園的地下作戰室。人類火砲、銀器工坊與獵人據點快速增加，一份蓋有兵部真印的『淨夜草案』也被送進莊園；吸血鬼高層因此連夜召開生存會議。")),
            dict(speaker=_("系統"), side="narrator", text=_("伊莉莎白的情報網推算，若人類照目前速度擴軍，族人三年內便會失去所有藏身地。她們準備的是摧毀軍事中樞的先制攻擊，並非屠殺平民；然而情報的最後一頁遭人撕走，上面其實蓋著九霄臨淵駁回淨化計畫的印章。")),
            dict(speaker=_("卡菲情報官"), side="right", text=_("人類的新式火砲已能擊穿血盾，銀器工坊半年增加三倍；西境獵人的據點，也從七處擴成二十一處。這是剛截到的『淨夜草案』。")),
            dict(speaker=_("伊莉莎白"), image="td_vampire_elizabeth_warning", side="left", text=_("照這個速度，不必等他們正式宣戰。三年之內，吸血鬼就會失去所有藏身地；等到那時再求和，只是在請人類挑選我們的死法。")),
            dict(speaker=_("卡蜜拉"), image="td_vampire_carmilla_angry", side="right", text=_("人類從小就聽著吸血鬼獵人的故事長大。既然他們早把我們當怪物，就趁武器還沒造完，先毀掉軍營和軍械庫。")),
            dict(speaker=_("莉莉絲"), image="td_vampire_lilith_shocked", side="right", text=_("草案上的兵部印是真的，獵人擴軍也是真的；可最後一頁被撕掉了。沒有表決結果，也沒有皇帝批示。送情報的人為何只讓我們看最可怕的部分？")),
            dict(speaker=_("外地商人"), side="left", text=_("因為反對淨化的人早被獵人收買。再等一份完整公文，木樁便會先送到莊園。這是人類軍事中樞的地圖，信不信由三位決定。")),
            dict(speaker=_("伊莉莎白"), image="td_vampire_elizabeth_angry", side="left", text=_("地下夜軍全數集結。只打軍營、獵人據點與軍械庫；平民放行，投降者不殺。我們要奪回三年後仍能活著談判的資格。")),
            dict(speaker=_("旁白"), side="narrator", text=_("商人離開後，從袖底抽出被撕掉的末頁。頁上蓋著九霄臨淵的駁回印，紙角則在夜雨中燃起魔族的紫焰。")),
        ]),
    }

    # One campaign chapter contains five playable stages. These preludes make
    # the aggressor's motive and the political stakes clear before the first
    # battlefield of each arc, instead of explaining the war after it starts.
    TD_ARC_PRELUDES = {
        1: dict(scene="td_story_world_map", title=_("第一章・八國叩關"), lines=[
            dict(speaker=_("旁白"), side="narrator", text=_("九霄鎮嶽的喪鐘傳出盛京那一刻，九譽神州沒有跟著哀悼。八國邊境同時拔營，像八把早已擱在桌下的刀，終於等到握刀的人鬆手。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right", text=_("他們不是一條心。蒼狼要試新帝，裂谷要糧與礦，擎天想拆掉雄關，大澤則盼所有人先死一半。所謂盟約，只是約好先咬盛朝。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right", text=_("先帝活著時，一個眼神便能讓他們把軍旗收回去。如今他們要確認，九霄家的下一個人，究竟是幼主，還是另一場噩夢。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left", text=_("讓難民先進關。八國各有算盤，便不可能同時把命押上來。我們守住前五場，先把他們彼此的猜忌打出來。")),
            dict(speaker=_("旁白"), side="narrator", text=_("聖京雄關因此成了天下第一張試紙。每一支箭、每一袋糧、每一具沒人認領的屍體，都在替新帝回答同一個問題：盛朝還站不站得住。")),
        ]),
        6: dict(scene="td_map_desert_campaign", title=_("第二章・瀚海孤刃"), lines=[
            dict(speaker=_("旁白"), side="narrator", text=_("草原戰火未熄，盛朝軍便沿商道向西。瀚海沙皇國控制神州最肥的商路；盛朝只要虛弱一年，他們便能用水、鹽與糧價勒住整個中原。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right", text=_("瀚海皇子答應各部：攻下赤日峽口，三年免稅。他還把赤金郡主推到最前線。勝了，功勞歸皇室；死了，正好少一個能跟他爭民心的人。")),
            dict(speaker=_("赤金郡主"), image="td_story_princess_proud", side="right", text=_("盛朝只要退回關內，瀚海百姓就能少繳三年糧。這筆帳，我沒有不打的理由。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left", text=_("那就把帳攤開。瀚海缺的不是土地，是有人故意讓百姓相信，搶別人的糧比質問自己的皇帝容易。")),
            dict(speaker=_("旁白"), side="narrator", text=_("黃沙裡沒有單純的侵略者，也沒有乾淨的守軍。只有兩群被逼到缺水的人，隔著一條被皇權標價的商道拔刀。")),
        ]),
        11: dict(scene="td_map_frost_campaign", title=_("第三章・凜冬問戰"), lines=[
            dict(speaker=_("旁白"), side="narrator", text=_("第一場雪把沙塵壓進泥裡，也把魘刃送到盛軍面前。這位半人半魔的將軍不替雪國搶城；他要搶的是人族在末日前仍能站著說話的資格。")),
            dict(speaker=_("魘刃"), image="td_story_enemy_calm", side="right", text=_("精靈在東境囤糧，半獸人越過荒脊，魔族的斥候已經開始畫人類水渠。你們卻還為幾座城互相割喉。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right", text=_("情報大半是真的，送情報的人卻刻意留下痕跡。他們想讓人族先恐慌，再接受魘刃用刀統一所有人的辦法。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left", text=_("魘刃輸給父皇後，只相信比他更強的人。那就一路讓他看：人能站在一起，不只因為前面有一把更大的刀。")),
            dict(speaker=_("旁白"), side="narrator", text=_("於是凜冬的五場戰役既是入侵，也是試問。答錯，冰城會吞掉盛軍；答對，天下第二強的刀或許會改變方向。")),
        ]),
        16: dict(scene="td_story_forest_war_council", title=_("第四章・腐根迷局"), lines=[
            dict(speaker=_("旁白"), side="narrator", text=_("東境精靈數百年只驅逐越界者，從不主動越過界碑。這一次，三千長弓卻在盛軍進林前便已上弦，命令來自一位二十年來從未離開王庭的大長老。")),
            dict(speaker=_("希爾芙麗雅"), image="td_story_elf_princess_worried", side="right", text=_("長老說人類會燒掉世界樹，可第一輪箭刻意落在營外。想開戰的人坐在王庭，真正拉弓的人卻不想殺。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right", text=_("精靈的命令沒有經過侍從，傷兵也被禁止回報。有人披著長老的臉，把每一句懷疑都先變成叛國。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left", text=_("我們進森林，不燒樹、不割耳，也不追潰兵。我要讓還願意思考的精靈活著回去，把他們親眼看見的答案帶進王庭。")),
            dict(speaker=_("旁白"), side="narrator", text=_("這五場仗真正要攻下的從來不是森林，而是一個被恐懼封住的真相：古樹的根，早已滲出不屬於精靈的紫黑色。")),
        ]),
        21: dict(scene="td_map_orc_21", title=_("第五章・灰燼借刀"), lines=[
            dict(speaker=_("旁白"), side="narrator", text=_("半獸人與人類的和平很薄，卻維持了十七年。直到斷牙村慶典那夜，有人披著黑鋼統帥的臉屠光全村，還把盛朝徽章壓進死者手裡。")),
            dict(speaker=_("半獸人戰士長"), image="td_story_orc_warchief_grief", side="right", text=_("老人、小孩、連祭桌上的酒都還是熱的。你要我們拿什麼相信那不是人類做的？")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right", text=_("兇手故意留下太完整的證據。刀口像黑鋼，腳印像人類，只有影子在月光下多了一對翅。")),
            dict(speaker=_("魘刃"), image="td_story_enemy_calm", side="right", text=_("魅魔擅長換臉與幻覺。她需要的不是哪一邊勝，是兩邊死得夠多。死人靈魂，能替更古老的東西鋪路。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left", text=_("先擋住復仇的軍隊，再把真正的兇手拖到所有人面前。這仗不能只贏；只贏一邊，正好替魔族收屍。")),
        ]),
        26: dict(scene="td_map_vampire_26", title=_("第六章・醇血硝煙"), lines=[
            dict(speaker=_("旁白"), side="narrator", text=_("斷牙之亂平息後，卡菲莊園忽然封閉道路，地下夜軍同時完成集結。她們的行軍圖不指向村鎮，而是人類的軍營、軍械庫與獵人據點。")),
            dict(speaker=_("鴉"), image="td_story_crow", side="right", text=_("伊莉莎白不是憑空恐慌。銀器、新式火砲與獵人據點確實在急速增加；若照她的算法發展下去，吸血鬼三年內便無處可逃。")),
            dict(speaker=_("長春真人"), image="td_story_sage_serious", side="right", text=_("可朝廷那份『淨夜草案』早被殿下駁回。有人把草案送進莊園，卻故意撕掉最後的駁回頁。")),
            dict(speaker=_("九霄臨淵"), image="td_story_hero_determined", side="left", text=_("她們看見的危險有一半是真的，所以謊言才有用。我們要同時攔下吸血鬼的先制攻擊與人類私軍的淨化行動，再把被撕掉的一頁放回所有人眼前。")),
            dict(speaker=_("旁白"), side="narrator", text=_("夜雨落進咖啡田，深焙香氣遮住鐵鏽味。兩邊都相信自己正在阻止滅族，真正推動戰爭的人，則等著替勝者補上最後一刀。")),
        ]),
    }


label td_show_arc_prelude:
    if td_game.chapter not in TD_ARC_PRELUDES:
        return
    $ td_arc_prelude = TD_ARC_PRELUDES[td_game.chapter]
    $ td_arc_line_index = 0
    while td_arc_line_index < len(td_arc_prelude["lines"]):
        $ td_arc_line = td_arc_prelude["lines"][td_arc_line_index]
        $ td_arc_speaker = td_arc_line.get("speaker", _("旁白"))
        $ td_arc_side = td_arc_line.get("side", "narrator")
        $ td_arc_image = td_arc_line.get("image", None)
        if td_arc_side == "left":
            $ td_arc_left = td_arc_image
            $ td_arc_right = None
        elif td_arc_side == "right":
            $ td_arc_left = None
            $ td_arc_right = td_arc_image
        else:
            $ td_arc_left = None
            $ td_arc_right = None
        call td_story_line(
            td_arc_prelude["scene"], td_arc_speaker, td_arc_line["text"],
            td_arc_left, td_arc_right, td_arc_side, td_arc_prelude["title"])
        $ td_arc_line_index += 1
    return


label td_replay_arc_prologue(arc):
    window hide
    $ td_replay_previous_game = td_game
    $ td_game = TDGame((int(arc) - 1) * 5 + 1)
    if td_game.chapter in TD_ARC_FOREIGN_PROLOGUES:
        call td_show_foreign_prologue
    elif td_game.level.get("briefing"):
        call expression td_game.level["briefing"]
    $ td_game = td_replay_previous_game
    $ td_set_menu_music()
    return


label td_show_foreign_prologue:
    if td_game.chapter not in TD_ARC_FOREIGN_PROLOGUES:
        return
    $ td_foreign_prologue = TD_ARC_FOREIGN_PROLOGUES[td_game.chapter]
    $ td_foreign_line_index = 0
    while td_foreign_line_index < len(td_foreign_prologue["lines"]):
        $ td_foreign_line = td_foreign_prologue["lines"][td_foreign_line_index]
        $ td_foreign_speaker = td_foreign_line.get("speaker", _("旁白"))
        $ td_foreign_side = td_foreign_line.get("side", "narrator")
        $ td_foreign_image = td_foreign_line.get("image", None)
        if td_foreign_side == "left":
            $ td_foreign_left = td_foreign_image
            $ td_foreign_right = None
        elif td_foreign_side == "right":
            $ td_foreign_left = None
            $ td_foreign_right = td_foreign_image
        else:
            $ td_foreign_left = None
            $ td_foreign_right = None
        call td_story_line(
            td_foreign_prologue["scene"], td_foreign_speaker,
            td_foreign_line["text"], td_foreign_left, td_foreign_right,
            td_foreign_side, td_foreign_prologue["title"])
        $ td_foreign_line_index += 1
    $ td_arc_prologues_seen[td_game.chapter] = True
    return


label td_show_current_briefing_lines:
    $ td_briefing = TD_CHAPTER_BRIEFINGS[td_game.chapter]
    $ td_briefing_index = 0
    while td_briefing_index < len(td_briefing["lines"]):
        $ td_briefing_line = td_briefing["lines"][td_briefing_index]
        $ td_line_speaker = td_briefing_line.get("speaker", _("長春真人")) if isinstance(td_briefing_line, dict) else _("長春真人")
        $ td_line_text = td_briefing_line.get("text", "") if isinstance(td_briefing_line, dict) else td_briefing_line
        $ td_line_image = td_briefing_line.get("image", "td_story_sage_serious") if isinstance(td_briefing_line, dict) else ("td_story_sage_serious" if td_briefing_index == 0 else "td_story_sage_gentle")
        $ td_line_side = td_briefing_line.get("side", ("narrator" if td_line_speaker == _("旁白") else ("left" if td_line_speaker == _("九霄臨淵") else "right"))) if isinstance(td_briefing_line, dict) else "right"
        if td_line_side == "narrator":
            $ td_line_left_image = td_briefing_line.get("left", None) if isinstance(td_briefing_line, dict) else None
            $ td_line_right_image = td_briefing_line.get("right", td_line_image) if isinstance(td_briefing_line, dict) else td_line_image
        else:
            $ td_line_left_image = td_briefing_line.get("left", td_line_image if td_line_side == "left" else "td_story_hero_determined") if isinstance(td_briefing_line, dict) else "td_story_hero_determined"
            $ td_line_right_image = td_briefing_line.get("right", "td_story_sage_serious" if td_line_side == "left" else td_line_image) if isinstance(td_briefing_line, dict) else td_line_image
        $ td_line_title = td_briefing_line.get("title", td_briefing.get("title", _("%s來襲・戰前軍議") % td_briefing["nation"])) if isinstance(td_briefing_line, dict) else td_briefing.get("title", _("%s來襲・戰前軍議") % td_briefing["nation"])
        $ td_line_cue = td_briefing_line.get("cue", None) if isinstance(td_briefing_line, dict) else None
        $ td_line_reaction = td_briefing_line.get("reaction", None) if isinstance(td_briefing_line, dict) else None
        call td_story_line(
            td_briefing["scene"],
            td_line_speaker,
            td_line_text,
            td_line_left_image,
            td_line_right_image,
            td_line_side,
            td_line_title,
            cue=td_line_cue,
            reaction=td_line_reaction)
        $ td_briefing_index += 1
    return


label td_begin_tutorial:
    window hide
    $ td_set_menu_music()
    $ td_game = TDGame(1, tutorial=True)
    if not td_arc_prologues_seen.get(1, False):
        call td_show_foreign_prologue
    call td_show_arc_prelude
    call td_show_current_briefing_lines

    $ td_set_ambient(1)
    call td_show_map_introduction
    jump td_play


label td_chapter_briefing:
    window hide
    $ td_set_menu_music()
    if td_game.chapter == 2:
        call td_story_transition_black_iron
    elif td_game.chapter == 6:
        call td_story_transition_desert
    elif td_game.chapter == 11:
        call td_story_transition_frost
    if not td_arc_prologues_seen.get(td_game.chapter, False):
        call td_show_foreign_prologue
    call td_show_arc_prelude
    call td_show_map_introduction
    if 16 <= td_game.chapter <= 20:
        call td_forest_chapter_briefing
        call td_late_chapter_choice
        $ td_set_ambient(td_game.chapter)
        jump td_play
    elif td_game.chapter == 25:
        call td_finale_chapter_briefing
        call td_late_chapter_choice
        $ td_set_ambient(td_game.chapter)
        jump td_play
    elif 21 <= td_game.chapter <= 24:
        call td_orc_chapter_briefing
        call td_late_chapter_choice
        # Preserve the screen call for saves from the old pre-battle draft.
        if td_game.chapter == 23 and not getattr(td_game, "site_draft_complete", True):
            call screen td_ch23_site_selection
        $ td_set_ambient(td_game.chapter)
        jump td_play
    elif 26 <= td_game.chapter <= 30:
        call td_vampire_chapter_briefing
        call td_late_chapter_choice
        $ td_set_ambient(td_game.chapter)
        jump td_play
    elif TD_LEVELS[td_game.chapter].get("briefing"):
        call expression TD_LEVELS[td_game.chapter]["briefing"]
        $ td_set_ambient(td_game.chapter)
        jump td_play
    call td_show_current_briefing_lines
    if td_game.chapter == 5:
        call screen td_story_choice(
            td_game.map_image,
            _("黑鋼統帥和軍報寫得不一樣。這一仗要怎麼打？"),
            TD_STORY_CHOICES["warlord_approach"],
            _("黑鋼統帥・戰前決斷"),
            hint=TD_STORY_CHOICE_HINTS["warlord_approach"])
        $ td_story_choices["warlord_approach"] = _return
        if td_story_choice_value("warlord_approach") == "evidence":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("鴉，去把他收到的軍報全找出來。我要看是誰這麼急著讓我們互殺。"), "td_story_hero_determined", "td_story_crow", "left", _("黑鋼統帥・戰前決斷"))
            call td_story_line(td_game.map_image, _("鴉"), _("遵命。活口與軍報，都會送回來。"), "td_story_hero_determined", "td_story_crow", "right", _("黑鋼統帥・戰前決斷"))
        elif td_story_choice_value("warlord_approach") == "civilians":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("先撤三路百姓。黑鋼軍不殺平民，我們就在撤離路上設障礙，逼他慢下來。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("黑鋼統帥・戰前決斷"))
            call td_story_line(td_game.map_image, _("長春真人"), _("不拿百姓當餌，反過來利用他的軍令。明白。"), "td_story_hero_determined", "td_story_sage_gentle", "right", _("黑鋼統帥・戰前決斷"))
        else:
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("封死三條退路，再把黑鋼和主力切開。這場仗要停，就不能讓他死。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("黑鋼統帥・戰前決斷"))
            call td_story_line(td_game.map_image, _("長春真人"), _("在三路軍裡生擒主將……難是難，不過陣圖已經畫好了，對吧？"), "td_story_hero_determined", "td_story_sage_serious", "right", _("黑鋼統帥・戰前決斷"))
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("昨晚畫完了。照著走。"), "td_story_hero_determined", "td_story_sage_gentle", "left", _("黑鋼統帥・戰前決斷"), reaction="sinister")
    elif td_game.chapter == 10:
        call screen td_story_choice(
            td_game.map_image,
            _("郡主背後跟著皇室刺客。要怎麼讓她相信？"),
            TD_STORY_CHOICES["princess_approach"],
            _("赤金郡主・戰前決斷"),
            hint=TD_STORY_CHOICE_HINTS["princess_approach"])
        $ td_story_choices["princess_approach"] = _return
        if td_story_choice_value("princess_approach") == "warn":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("再送一封。附上赤蠍箭尾和刺客口供，她認得皇室暗號。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("赤金郡主・戰前決斷"))
            call td_story_line(td_game.map_image, _("長春真人"), _("有她能親自確認的證據，這次不只是我們各說各話。"), "td_story_hero_determined", "td_story_sage_gentle", "right", _("赤金郡主・戰前決斷"))
        elif td_story_choice_value("princess_approach") == "protect":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("先準備藥和水。她的傷兵一倒下就帶回來，別讓刺客混進去補刀。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("赤金郡主・戰前決斷"))
            call td_story_line(td_game.map_image, _("長春真人"), _("還沒開打，已先替敵軍留床位……她若還看不懂，老臣就真的沒辦法了。"), "td_story_hero_determined", "td_story_sage_gentle", "right", _("赤金郡主・戰前決斷"))
        else:
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("放出假調令，讓刺客以為她會從南坡撤退。弓手埋在兩側，只抓活的。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("赤金郡主・戰前決斷"))
            call td_story_line(td_game.map_image, _("長春真人"), _("再把郡主引到假的撤退點？"), "td_story_hero_determined", "td_story_sage_serious", "right", _("赤金郡主・戰前決斷"))
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("不用。她看到的是假旗，站的位置是安全的。刺客不知道。"), "td_story_hero_determined", "td_story_sage_gentle", "left", _("赤金郡主・戰前決斷"), reaction="sinister")
    elif td_game.chapter == 15:
        call screen td_story_choice(
            td_game.map_image,
            _("魘刃曾敗於先帝，自此再無人能壓過他。如今他要用這一戰衡量你。"),
            TD_STORY_CHOICES["shadow_approach"],
            _("魘刃・戰前決斷"),
            hint=TD_STORY_CHOICE_HINTS["shadow_approach"])
        $ td_story_choices["shadow_approach"] = _return
        if td_story_choice_value("shadow_approach") == "recruit":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("替他留口氣。他一路看著我們走到這裡，總該讓他把真正想說的話講完。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("魘刃・戰前決斷"))
            call td_story_line(td_game.map_image, _("長春真人"), _("老臣也想知道，他繞了這麼大一圈到底在怕什麼。"), "td_story_hero_determined", "td_story_sage_gentle", "right", _("魘刃・戰前決斷"))
        elif td_story_choice_value("shadow_approach") == "defeat":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("不跟主力硬撞。先拔掉傳令旗、號角和三個副將，讓他的軍隊收不到命令。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("魘刃・戰前決斷"))
            call td_story_line(td_game.map_image, _("長春真人"), _("等魘刃發現時，身邊只剩他自己。這樣的確死得少。"), "td_story_hero_determined", "td_story_sage_gentle", "right", _("魘刃・戰前決斷"))
        else:
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("把一路藏著的陣勢全打開。魘刃要看的不是小勝，是我們真正能走到哪裡。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("魘刃・戰前決斷"))
            call td_story_line(td_game.map_image, _("長春真人"), _("底牌全開，正面擊潰那位先帝之下的第一將。殿下，這次是真的不能算錯。"), "td_story_hero_determined", "td_story_sage_serious", "right", _("魘刃・戰前決斷"))
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("算完了。讓他來。"), "td_story_hero_determined", "td_story_sage_gentle", "left", _("魘刃・戰前決斷"), reaction="sinister")
    $ td_set_ambient(td_game.chapter)
    jump td_play


label td_late_chapter_choice:
    if td_game.chapter == 20:
        call screen td_story_choice(
            td_game.map_image,
            _("換形魔挾持希爾芙麗雅，腐化已深入世界樹。這一刀要落在哪裡？"),
            TD_STORY_CHOICES["forest_final"],
            _("腐根終局・王庭決斷"),
            hint=TD_STORY_CHOICE_HINTS["forest_final"])
        $ td_story_choices["forest_final"] = _return
        if td_story_choice_value("forest_final") == "roots":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("只打紫色裂紋。銀髮法師一出現就讓路。今天救人，也救這棵樹。"), "td_story_hero_determined", "td_story_elf_princess", "left", _("腐根終局・王庭決斷"))
            call td_story_line(td_game.map_image, _("希爾芙麗雅"), _("我會從樹心裡替你們標出腐化的位置。別射歪，我也站在裡面。"), "td_story_hero_determined", "td_story_elf_princess", "right", _("腐根終局・王庭決斷"))
        elif td_story_choice_value("forest_final") == "elder":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("先壓住那張長老的臉。人質活著，真相才有開口的機會。"), "td_story_hero_determined", "td_story_elf_princess", "left", _("腐根終局・王庭決斷"))
        else:
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("準備火油，但沒有我的命令不准點。燒根很快，救一座森林要幾百年。"), "td_story_hero_determined", "td_story_sage_serious", "left", _("腐根終局・王庭決斷"))
    elif td_game.chapter == 25:
        call screen td_story_choice(
            td_game.map_image,
            _("對付披著父皇外貌的魔族，這場戰鬥要下什麼命令？"),
            TD_STORY_CHOICES["emperor_final_25"],
            _("孤城終局・父子決斷"),
            hint=TD_STORY_CHOICE_HINTS["emperor_final_25"])
        $ td_story_choices["emperor_final_25"] = _return
        if td_story_choice_value("emperor_final_25") == "eradicate":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("軍令只有一句：完全消滅冒名的魔族。那是父皇的臉，卻不是父皇；誰也不准因為我的私情替敵人留退路。"), "td_story_hero_determined", "td_story_possessed_emperor", "left", _("孤城終局・父子決斷"), reaction="sinister")
        elif td_story_choice_value("emperor_final_25") == "release":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("集中攻擊魔魂，盡量保住父皇的肉身。但若防線撐不住，我會親自改令。"), "td_story_hero_determined", "td_story_possessed_emperor", "left", _("孤城終局・父子決斷"))
        else:
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("先拖到玄冰棺前，再試著重新封印。所有人只負責爭取時間，不准為一具被奪走的肉身白白送命。"), "td_story_hero_determined", "td_story_possessed_emperor", "left", _("孤城終局・父子決斷"))
    elif td_game.chapter == 30:
        call screen td_story_choice(
            td_game.map_image,
            _("伊莉莎白已無路可退。要用什麼方式結束卡菲莊園的戰爭？"),
            TD_STORY_CHOICES["vampire_final"],
            _("卡菲莊園・終局決斷"),
            hint=TD_STORY_CHOICE_HINTS["vampire_final"])
        $ td_story_choices["vampire_final"] = _return
        if td_story_choice_value("vampire_final") == "receipts":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("把莊園購買動物血的帳本全部公開，讓兩邊的人逐頁查驗。這場戰爭不能只靠誰比較會說話來結束。"), "td_story_hero_determined", "td_vampire_elizabeth", "left", _("卡菲莊園・終局決斷"))
        elif td_story_choice_value("vampire_final") == "force":
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("在所有人面前放下武器、承認戰敗。我會保證投降者的安全，但莊園必須先停止抵抗。"), "td_story_hero_determined", "td_vampire_elizabeth", "left", _("卡菲莊園・終局決斷"))
        else:
            call td_story_line(td_game.map_image, _("九霄臨淵"), _("我可以暫時壓下帳本的消息，換取停戰與撤軍。但秘密只能買時間，不能真正結束恐懼。"), "td_story_hero_determined", "td_vampire_elizabeth", "left", _("卡菲莊園・終局決斷"))
    return
