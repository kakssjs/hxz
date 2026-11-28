## 第一幕【听乐】——权威文本来自 前三幕对话(1).docx，本文件是忠实的交互实现
## 不改写原文剧情，仅把文字脚本转成 Ren'Py 的可点击流程

label act1_start:
    $ reset_all_state()
    scene bg act1
    show azan at truecenter
    a "先看座次，再听问话。别一上来就盯着某个人看，被人发现你在打量，这画就画不成了。"
    hide azan
    jump act1_hub

label act1_hub:
    if store.ke_left <= 0:
        jump act1_timeup
    if store.exposed_this_act:
        jump act1_exposed
    call screen act1_scene

## ---------------- 场景点触：物件搜证 ----------------
label act1_obj_zuota:
    $ spend_time(1)
    $ set_flag("seen_zuota")
    scene bg act1
    a "榻为尊贵坐具，同榻者为上宾。你看，韩熙载和郎粲坐在一起。郎粲虽是状元，但能上主榻，说明韩公很给他面子。"
    $ learn_clue("zuoci_zunbei", "同榻尊卑")
    jump act1_hub

label act1_obj_dengguayi:
    $ spend_time(1)
    $ set_flag("seen_dengguayi")
    a "这是高型坐具，坐在这种椅子上的人，身份不如榻上，但位置极好。你看朱铣，坐得不远不近，正好能听清主人说的每一句话。"
    $ learn_clue("liexi_qinshu", "列席亲疏")
    jump act1_hub

label act1_obj_pipa:
    $ spend_time(1)
    $ set_flag("seen_pipa")
    a "曲颈琵琶，自西域传入，竖抱拨弦。这满屋子人，其实都在看这把琴。"
    $ learn_clue("qujing_pipa", "曲颈琵琶")
    jump act1_hub

label act1_obj_paiban:
    $ spend_time(1)
    $ set_flag("seen_paiban")
    a "檀木拍板，分握两手撞击，控着全场的节奏。李家明手稳，耳朵也尖，这席间谁多说了半句话，他准能记住。"
    $ learn_clue("paiban", "拍板")
    jump act1_hub

label act1_obj_pingfeng:
    $ spend_time(1)
    $ set_flag("seen_pingfeng")
    a "屏风既分隔段落，又作画中画。这屏风后头能藏人，也能偷听。待会儿第四幕，你少不了要往屏风后头钻。"
    $ learn_clue("pingfeng_zhangmu", "屏风障目")
    jump act1_hub

label act1_obj_chazhan:
    $ spend_time(1)
    $ set_flag("seen_chazhan")
    a "茶盏和酒盏分列，注子在温碗里温着。你一碰这桌子，旁边添茶的侍女可就记住你了。"
    $ learn_clue("zhuzi_wenwan", "注子温碗与茶盏")
    $ set_flag("shinv_remembers")
    jump act1_hub

label act1_obj_neiqin:
    $ n = store.chuangta_click_count.get(1, 0) + 1
    $ store.chuangta_click_count[1] = n
    if n == 1 and elapsed() < 10:
        $ spend_time(1)
        $ set_flag("seen_chuangta")
        a "内寝边界，外客不宜久留。离远点看，别过去。"
        $ learn_clue("neiqin_bianjie", "内寝边界")
    else:
        $ mark_exposed("连续张望内寝，被舒雅当场拦下")
        jump act1_exposed
    jump act1_hub

label act1_obj_jiegu:
    $ spend_time(1)
    $ set_flag("seen_jiegu")
    a "羯鼓。现在还没人敲，等会儿主人要亲自击鼓。他一敲鼓，这满堂的视线就要乱。"
    $ learn_clue("jiegu", "羯鼓")
    jump act1_hub

label act1_flower:
    $ store.has_flower = True
    a "花能搭桥。赠给谁，谁才愿意听你的试探话。但别乱送，送错人，聪明的可就不理你了。"
    $ learn_clue("xin_yi_hua", "辛夷花与花囊")
    jump act1_hub

label act1_vision:
    scene bg act1 with dissolve
    if flag("seen_dengguayi"):
        narrator_c "多数人看琵琶，朱铣看韩熙载——视线更清晰：你还看到朱铣那条不看舞的轨迹。"
        $ learn_clue("bukan_wu_de_ren_pre", "不看舞的人（前置）")
    else:
        narrator_c "多数人看琵琶，朱铣看韩熙载。"
    jump act1_hub

## ---------------- 郎粲 ----------------
label act1_langcan:
    show lang at guest_forward(0.62, 0.56)
    pause 0.65
    call introduce_guest("lang")
    menu:
        "如何与郎粲交谈？"

        "闲聊":
            $ spend_time(1)
            if flag("seen_zuota"):
                lang_c "新科状元登第，人人道我前程似锦！顾兄也是来听曲的？你看这榻上，视野最好，韩公特意邀我同坐。"
                a "他话锋全在自己功名上，一个字没问韩公近期见了谁。这种满脑子只有自己的，多半不是密探。"
                $ learn_clue("hongxingyu_langcan", "红鲱鱼初筛：郎粲")
            else:
                lang_c "顾兄也来听曲？李姬这琵琶弹得好。"
                a "他连自己坐主榻都不提。你先去看看座次，再来探他，能听出不一样的话。"

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            $ store.gave_flower_set.add("langcan")
            gh "（递上辛夷花，试探问）韩公近来常接外客？"
            lang_c "外客？这夜夜笙歌的，哪天没客？不过北地来的倒是少见，多是些江南名士。顾兄问这个作甚？莫非也想攀个门路？"
            a "答得坦荡，没觉得这问题敏感。他要是密探，哪敢这么大声嚷‘北地少见’。"

        "诘问（高危）":
            $ spend_time(3)
            gh "你可知韩公是否与外臣结党？"
            lang_c "顾画师，你这话可不好乱说！今夜是风雅局，莫谈国事！"
            a "状元郎这一嗓子，全席都知道你在试探了。"
            $ mark_exposed("诘问郎粲，惹得满场侧目")
            hide lang
            jump act1_exposed

        "（离开，回到场景）":
            pass
    hide lang
    jump act1_hub

## ---------------- 朱铣 ----------------
label act1_zhuxian:
    show zhu at guest_forward(0.665, 0.68)
    pause 0.65
    call introduce_guest("zhu")
    menu:
        "如何与朱铣交谈？"

        "闲聊":
            $ spend_time(1)
            zhu_c "顾画师今夜是奉诏观乐，还是私人赴宴？画院待诏，平日可不常来这等喧闹之地。"
            a "他在反探你的底细。别交底，随便应付过去。"

        "赠花+试探" if store.has_flower:
            if "langcan" in store.gave_flower_set:
                $ spend_time(1)
                zhu_c "顾画师与郎状元相熟？这花，还是留给状元郎吧。"
                a "赠错花了。后续对朱铣诘问的露相概率会翻倍。"
                $ learn_clue("zengcuo_huashi", "赠错花识")
                $ set_flag("zhuxian_wary_from_flower")
            elif elapsed() <= 4:
                $ spend_time(3)
                $ store.gave_flower_set.add("zhuxian")
                zhu_c "辛夷？顾画师好雅兴。韩公近日堂上客多，不过多为风月茶酒。至于北地来的书信？顾画师若是想听北地旧事，怕是找错人了。"
                a "他不接‘北地书信’的话茬，反而用‘北地旧事’来反试你。这人滴水不漏。"
                $ learn_clue("fanpao_huatou", "反抛话头")
            else:
                $ spend_time(3)
                $ store.gave_flower_set.add("zhuxian")
                zhu_c "（接过花，扫了一眼你）风月茶酒而已，何足挂齿。"
                a "太晚了，他已经起了防备。"
                $ set_flag("zhuxian_wary_late")

        "诘问（极高危）":
            $ spend_time(3)
            gh "你方才为何问北地书信？"
            zhu_c "（收笑，眼神锐利如刀）顾待诏不观乐，倒像在核客簿。画院待诏，何时兼了内廷的差事？"
            a "被他看穿了。"
            $ set_flag("zhuxian_wary_late")
            $ mark_exposed("直接诘问朱铣，被其借敬茶挡住视线识破")
            hide zhu
            jump act1_exposed

        "（离开，回到场景）":
            pass
    hide zhu
    jump act1_hub

## ---------------- 陈致雍 ----------------
label act1_chenzhiyong:
    show chen at guest_forward(0.46, 0.56)
    pause 0.65
    call introduce_guest("chen")
    menu:
        "如何与陈致雍交谈？"

        "闲聊":
            $ spend_time(1)
            chen_c "座次衣冠自有礼制，乐起当肃容。你看那榻上两人，便是贵客。外客列席，不可越次。"
            a "这人把规矩看得比命大。掌礼仪的，没密奏渠道，不用在他身上费时辰。"
            $ learn_clue("hongxingyu_chenzhiyong", "红鲱鱼初筛：陈致雍")
            $ set_flag("talked_chen")

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            $ store.gave_flower_set.add("chenzhiyong")
            gh "韩公近来可接北地信使？"
            chen_c "荒唐！夜宴乃雅集，岂容外臣私相传递？若有此事，礼法难容！顾画师莫要听信小人流言。"
            a "他真生气了。看他这反应，不像是装的。"

        "诘问（高危）":
            $ spend_time(3)
            gh "太常寺近来可收过北边的文书？"
            chen_c "（拂袖）太常掌礼乐郊庙，不掌边报！顾画师连这个也要问礼官，是无礼了！"
            a "他火了，满席的人都听见他教训你。"
            $ mark_exposed("诘问陈致雍，被他当众教训引侧目")
            hide chen
            jump act1_exposed

        "（离开，回到场景）":
            pass
    hide chen
    jump act1_hub

## ---------------- 李家明 ----------------
label act1_lijiaming:
    show lijiaming at guest_forward(0.53, 0.56)
    pause 0.65
    call introduce_guest("lijiaming")
    menu:
        "如何与李家明交谈？"

        "闲聊":
            $ spend_time(1)
            if flag("seen_paiban") or flag("talked_chen"):
                lijm_c "顾画师也懂拍板？这板我执了十年。今夜曲目我都记着，谁爱听哪一段、谁先来的，我心里有数。"
                a "百事通。不过，记性太好，容易让人觉得他别有用心。"
                $ learn_clue("yueqi_yinhua", "乐器引话")
            else:
                lijm_c "顾画师，听曲，听曲。"

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            $ store.gave_flower_set.add("lijiaming")
            lijm_c "（压低声音）北地信使？这我倒没留意。不过啊，方才开席前，朱紫微郎在廊下站了许久，不知是不是在等什么人……"
            a "他像个消息贩子，什么都往外倒。但他只说了朱铣，没提书信，听着像真的。"

        "（离开，回到场景）":
            pass
    hide lijiaming
    jump act1_hub

## ---------------- 李姬 ----------------
label act1_liji:
    show liji at guest_forward(0.10, 0.62)
    pause 0.65
    call introduce_guest("liji")
    menu:
        "如何与李姬交谈？"

        "闲聊":
            $ spend_time(1)
            liji_c "曲颈琵琶，竖抱拨弦。顾画师若想听曲，小女子便弹。"
            a "她只谈琴，不抬头看人。满席的暗流，她大概不想卷进去。"

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            $ store.gave_flower_set.add("liji")
            gh "李姬可知韩公近日见的客？"
            narrator_c "（李姬手指一滑，弦上失手，短促一声。她慌忙按住，抬头看了一眼朱铣的方向，又迅速低下。）"
            a "你看，你一问，她就慌了。她方才看的那一眼，是朱铣。"
            $ learn_clue("liji_yanshen", "李姬视线")
            $ set_flag("liji_looked_zhuxian")

        "（离开，回到场景）":
            pass
    hide liji
    jump act1_hub

## ---------------- 王屋山 ----------------
label act1_wangwushan:
    show wangwushan at guest_forward(0.69, 0.76)
    pause 0.65
    call introduce_guest("wangwushan")
    menu:
        "如何与王屋山交谈？"

        "闲聊":
            $ spend_time(1)
            wws_c "奴家只等鼓点。鼓响，便舞。"
            a "她安静得像画里人。等会儿观舞，你得多看她。"

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            narrator_c "（王屋山摇摇头，不接花，也不答话，只低头摆弄衣角。）"
            a "逼不出来的。她只认鼓，不认人。"

        "询问舞技":
            $ spend_time(1)
            wws_c "六幺要曲终方成一舞。奴家自小只练这一支。"
            a "她答起舞来话倒是多了两句——聊舞不聊人，这是她唯一肯开的口。"
            $ set_flag("talked_wws_dance")

        "（离开，回到场景）":
            pass
    hide wangwushan
    jump act1_hub

## ---------------- 舒雅 ----------------
label act1_shuya:
    show shuya at guest_forward(0.36, 0.56)
    pause 0.65
    call introduce_guest("shuya")
    menu:
        "如何与舒雅交谈？"

        "闲聊（护主挡客）" if not flag("seen_chuangta"):
            $ spend_time(1)
            shuya_c "顾画师，主人今夜宴饮，只谈风月。旁的不必多问。"
            a "他护主心切，防着外客。别在他面前乱走动。"

        "赠花+试探" if store.has_flower and not flag("seen_chuangta"):
            $ spend_time(2)
            $ store.gave_flower_set.add("shuya")
            if "hanxizai" in store.gave_flower_set or has_clue("han_dangzhu"):
                shuya_c "（接过花，看了你一眼）顾画师向主人敬花，又来赠我……你这个人，倒是周到。"
                a "他收了花，语气松了半分。往后你有些小动作，他可能睁一只眼闭一只眼。"
                $ set_flag("shuya_mixed_familiar")
                $ learn_clue("shuya_danren", "舒雅挡人")
            else:
                shuya_c "（不接）门生不收外客的礼。顾画师的心意，替主人领了。"
                a "花没收成。这人油盐不进，先去别处。"

        "（离开，回到场景）":
            pass
    if flag("seen_chuangta"):
        shuya_c "顾画师请自重，榻边非客位，内寝非外人可近。"
        a "他护主心切，防着外客。你方才看过床榻，他已经留意你了。"
    $ spend_time(1)
    hide shuya
    jump act1_hub

## ---------------- 韩熙载 ----------------
label act1_hanxizai:
    show han at guest_forward(0.30, 0.52)
    pause 0.65
    call introduce_guest("han")
    menu:
        "如何与韩熙载交谈？"

        "闲聊":
            $ spend_time(1)
            han_c "顾画师，来，满饮此杯。今夜这场面，名士风流，佳人琵琶，画下来肯定好看。外头那些烦心事，管他作甚！"
            a "‘烦心事管他作甚’，越这么说，说明外头越是烦心。这是反话。"
            $ learn_clue("fanhua_tingzhe", "反话听者（前置）")

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            $ store.gave_flower_set.add("hanxizai")
            gh "韩公还关心外客？北地书信？"
            han_c "（笑意微僵，但语气更亲热）哦？顾画师还关心外客？北地书信？哎呀，我这里只有李姬的弦、王屋山的舞。书信？没有没有。"
            a "他连说了两个‘没有’，这是在挡。他心里明镜似的，知道你是来查他的。"
            $ learn_clue("han_dangzhu", "韩公两声没有")

        "（离开，回到场景）":
            pass
    hide han
    jump act1_hub

## ---------------- 结算 ----------------
label act1_exposed:
    scene bg exposed with vpunch
    a "[exposed_reason]"
    a "本轮已得线索保留，已耗时间：[elapsed()] 刻。建议重入：先看座次/先赠花搭桥。"
    $ store.exposed_this_act = False
    $ store.ke_left = 12
    scene bg act1
    jump act1_hub

label act1_timeup:
    a "更漏将尽，这一幕的听乐到此为止。你保留了已有的线索，宴席即将转入观舞。"
    jump azan_bridge_1

label azan_bridge_1:
    $ clue_total = len(store.clue_order)
    call azan_transition("act2_start", recap="[clue_total] 条线索在手，画也添了笔墨。听乐席上，众人皆看琵琶，唯有人看人——你记下的是谁的视线？", tease="鼓点要起了。韩公要亲自擂鼓，狂欢一开，人心最松。盯住那些不凑热闹的。")
    return
