# Story bridges that explain why each new campaign begins.

label td_story_transition_black_iron:
    call td_story_line(
        "td_story_coalition_camp", _("旁白"),
        _("聖京守住了第一夜。天亮後，城門前沒有慶功酒，只有一百七十三副擔架，和還在往傷兵名冊上添字的筆。"),
        "td_story_hero_determined", "td_story_sage_serious", "narrator",
        _("聖京軍帳・第一夜之後"), cue="sorrow")
    call td_story_line(
        "td_story_coalition_camp", _("長春真人"),
        _("蒼狼撤得太乾脆了。老臣原以為他們至少會再試一次，現在看來，那一千騎只是替後面的人量城牆。"),
        "td_story_hero_determined", "td_story_sage_serious", "right",
        _("聖京軍帳・第一夜之後"))
    call td_story_line(
        "td_story_coalition_camp", _("鴉"),
        _("蒼狼退兵前放了三隻信鷹。第一隻往北，第二隻往山國，第三隻落在裂谷墨國的營裡。回信只有四個字：少帝未亂。"),
        "td_story_hero_determined", "td_story_crow", "left",
        _("聖京軍帳・鴉的密報"), cue="document")
    call td_story_line(
        "td_story_coalition_camp", _("長春真人"),
        _("所以他們不是各自來搶。他們在交換我們的傷口，下一國會照著上一國沒撕開的地方下刀。"),
        "td_story_hero_determined", "td_story_sage_serious", "right",
        _("聖京軍帳・第一夜之後"))
    call td_story_line(
        "td_story_coalition_camp", _("九霄臨淵"),
        _("那也好。蒼狼替我證明城裡不會亂，裂谷替我送來下一份考題。先把傷兵送回去，再去風谷。"),
        "td_story_hero_determined", "td_story_crow", "right",
        _("聖京軍帳・出發"))
    call td_story_line(
        "td_story_coalition_camp", _("九霄臨淵"),
        _("還有，把蒼狼射進城牆的箭都拔下來。箭桿沒壞的，下一仗還給他們的盟友。王城現在沒錢浪費。"),
        "td_story_hero_determined", "td_story_crow", "left",
        _("聖京軍帳・出發"), reaction="deadpan")
    return


label td_story_transition_desert:
    call td_story_line(
        "td_story_coalition_camp", _("旁白"),
        _("黑鋼投降後的第七天，他沒有進盛京受封。他帶著還能走的舊部，先回頭埋了被假軍報害死的人。盛軍就在三里外等，沒有人催。"),
        "td_story_hero_determined", "td_story_warlord_stern", "narrator",
        _("西境軍帳・沙來之前"))
    call td_story_line(
        "td_story_coalition_camp", _("黑鋼統帥"),
        _("我把三份軍報看了二十遍。印是真的，傳令兵也是真的；可替我補糧的人早在出發前就撤了。那群人不只想借我的刀，也沒打算讓我活著回去。"),
        "td_story_hero_determined", "td_story_warlord_stern", "right",
        _("西境軍帳・沙來之前"), reaction="rage")
    call td_story_line(
        "td_story_coalition_camp", _("長春真人"),
        _("朝廷裡的人很忙，通常能一次做兩件髒事。讓你替他殺人，再讓死人替他閉嘴，算盤打得挺省。"),
        "td_story_warlord_remorse", "td_story_sage_cough", "right",
        _("西境軍帳・沙來之前"), reaction="awkward")
    call td_story_line(
        "td_story_coalition_camp", _("九霄臨淵"),
        _("你若想走，我給糧、給馬，也給你一份洗清罪名的口供。但那三座村莊不會因為你被騙就自己長回來。"),
        "td_story_hero_determined", "td_story_warlord_remorse", "left",
        _("西境軍帳・留下的理由"))
    call td_story_line(
        "td_story_coalition_camp", _("黑鋼統帥"),
        _("我知道。就是因為知道，才走不了。屋頂我會修，背後那群人我也會抓。先說前面——瀚海把商道封了，你若不往西，盛京兩個月後連藥都買不到。"),
        "td_story_hero_determined", "td_story_warlord_resolved", "right",
        _("西境軍帳・留下的理由"), cue="resolve")
    call td_story_line(
        "td_map_desert_campaign", _("鴉"),
        _("殿下，風向變了。瀚海軍前面的獅群只是誘餌，真正的殺招在沙子裡。"),
        "td_story_hero_determined", "td_story_crow", "right",
        _("瀚海邊境・沙來之前"), cue="tension")
    call td_story_line(
        "td_map_desert_campaign", _("九霄臨淵"),
        _("所以不回城。盛京若等敵人把繩子勒緊才動，就只剩求饒。全軍改走西線，先把鹽路搶回來。"),
        "td_story_hero_determined", "td_story_crow", "left",
        _("瀚海邊境・西進軍令"), cue="impact")
    return


label td_story_transition_frost:
    call td_story_line(
        "td_map_frost_campaign", _("旁白"),
        _("赤金郡主留下後，瀚海停戰書用了九天才送到。第十天，她把皇兄派來的第四名刺客綁在馬後；同一天，北境三座哨站失去消息。"),
        "td_story_hero_determined", "td_story_enemy_calm", "narrator",
        _("北進軍議・沒有回信的哨站"), cue="tension")
    call td_story_line(
        "td_map_frost_campaign", _("赤金郡主"),
        _("我的皇兄不會善罷甘休。你現在帶我北上，瀚海會說你挾持皇族，凜冬也會把我們當入侵者。兩邊都能名正言順地殺你。"),
        "td_story_hero_determined", "td_story_princess_reflective", "right",
        _("北進軍議・兩面之敵"))
    call td_story_line(
        "td_map_frost_campaign", _("九霄臨淵"),
        _("不北上，三座哨站的人也不會活過來。妳留下不是替我少一個敵人，是讓妳的百姓多一條不用陪皇兄送死的路。"),
        "td_story_hero_determined", "td_story_princess_reflective", "left",
        _("北進軍議・兩面之敵"))
    call td_story_line(
        "td_map_frost_campaign", _("旁白"),
        _("隊伍越過最後一片沙地時，風裡落下第一粒雪。極北沒有迎客的路，只有一道黑甲人影站在風雪正中。"),
        "td_story_hero_determined", "td_story_enemy_calm", "narrator",
        _("凜冬邊界・雪中的來客"))
    call td_story_line(
        "td_map_frost_campaign", _("魘刃"),
        _("人類還在為幾座城互相割喉，根本沒發現自己已經躺上砧板。精靈在東境囤糧，半獸人越過荒脊……"),
        "td_story_hero_determined", "td_story_enemy_calm", "right",
        _("凜冬邊界・雪中的來客"))
    call td_story_line(
        "td_map_frost_campaign", _("鴉"),
        _("魔族的斥候畫的不是城門，是水渠。圖十二天前就在殿下桌上。"),
        "td_story_hero_determined", "td_story_crow", "right",
        _("凜冬邊界・雪中的來客"))
    call td_story_line(
        "td_map_frost_campaign", _("魘刃"),
        _("……你都知道？"),
        "td_story_hero_determined", "td_story_enemy_calm", "right",
        _("凜冬邊界・雪中的來客"), reaction="shock")
    call td_story_line(
        "td_map_frost_campaign", _("九霄臨淵"),
        _("知道不等於相信。有人故意把每一點動靜都送到人類耳邊，巴不得我們先怕起來。我要看清楚是誰。"),
        "td_story_hero_determined", "td_story_enemy_calm", "left",
        _("凜冬邊界・雪中的來客"))
    return
