## 第二幕【观舞】——权威文本来自 前三幕对话(1).docx

label act2_start:
    $ store.ke_left = 12
    $ store.exposed_this_act = False
    $ store.deming_left = False
    $ store.deming_left_at = None
    $ store.zhuxian_moved = False
    scene bg act2 with dissolve
    show azan at truecenter
    a "鼓声一响，人就容易乱。狂欢是狂欢，罪状是罪状。别被热闹带着走，盯住那些不凑热闹的人。"
    hide azan
    jump act2_hub

label act2_hub:
    ## 德明离席时机：若未搭话，默认第10刻离席；若搭话过，提前到第8刻
    if not store.deming_left:
        if flag("act2_talked_deming") and elapsed() >= 8:
            $ store.deming_left = True
        elif (not flag("act2_talked_deming")) and elapsed() >= 10:
            $ store.deming_left = True

    ## 朱铣挪步窗口：第一幕若惊动过他，窗口提前且收紧
    $ zx_window_start = 6 if (flag("zhuxian_wary_from_flower") or flag("zhuxian_wary_late") or has_clue("zengcuo_huashi")) else 5
    $ zx_window_end = 8 if (flag("zhuxian_wary_from_flower") or flag("zhuxian_wary_late") or has_clue("zengcuo_huashi")) else 9
    if elapsed() >= zx_window_start and elapsed() <= zx_window_end:
        $ store.zhuxian_moved = True

    if store.ke_left <= 0:
        jump act2_timeup
    if store.exposed_this_act:
        jump act2_exposed

    call screen act2_scene

## ---------------- 场景点触：物件搜证 ----------------
label act2_obj_jiegu:
    $ spend_time(1)
    $ set_flag("act2_seen_jiegu")
    a "羯鼓，‘八音之首’，声音透空碎远。韩公亲自击鼓，挽起袖子，像个狂士。但你看他的眼睛，他没看鼓，他在看席间的人。"
    if has_clue("jiegu"):
        $ learn_clue("ziwu_yujing", "自污语境")
    jump act2_hub

label act2_obj_wuwu:
    $ spend_time(1)
    $ set_flag("act2_seen_wuwu")
    a "软舞六幺，重舞袖转身。她舞得很稳，但她的视线从来不跟着袖子走，她在看鼓槌。或者说，她在看敲鼓的人。"
    $ learn_clue("liuyao", "六幺")
    if flag("seen_pipa") and flag("liji_looked_zhuxian"):
        $ learn_clue("wuzhe_huiwang", "舞者回望")
    jump act2_hub

label act2_obj_yizi:
    $ spend_time(1)
    $ set_flag("act2_seen_yizi")
    a "榻是高坐具，椅子也是。你看，鼓声这么急，坐在椅子上的人，脚尖都在跟着打节拍，唯独一个人没有。"
    $ learn_clue("gaoxing_zuoju", "高型坐具")
    jump act2_hub

label act2_vision:
    $ spend_time(1)
    if has_clue("liexi_qinshu"):
        narrator_c "满堂视线大多汇聚在王屋山和鼓上。唯独朱铣，不看舞，视线在席间轮转——你能清晰看到他趁乱往榻侧挪步的轨迹。"
    else:
        narrator_c "满堂视线大多汇聚在王屋山和鼓上。唯独朱铣，不看舞，视线在席间轮转（看韩熙载、看舒雅、看榻边）。"
    $ learn_clue("bukan_wu_de_ren", "不看舞的人")
    jump act2_hub

label act2_obj_deming_gone:
    $ set_flag("act2_deming_gone_noted")
    a "他已经走了。"
    $ learn_clue("deming_yiqu", "德明已去")
    jump act2_hub

## ---------------- 德明和尚 ----------------
label act2_deming:
    show deming at guest_forward(0.46, 0.56)
    pause 0.65
    call introduce_guest("deming")
    if elapsed() <= 7:
        menu:
            "如何与德明交谈？"

            "闲聊":
                $ spend_time(1)
                $ set_flag("act2_talked_deming")
                dm_c "（背对着你，含糊道）筵席之外，尚有一方静地。世人纠缠，何苦来哉。"
                a "和尚背对筵席，是出世，不是接头；他没有递消息的路子。别被这反常姿态骗了。"
                $ learn_clue("chushi_feijietou", "出世非接头")

            "赠花+试探" if store.has_flower:
                $ spend_time(3)
                dm_c "（不接花）阿弥陀佛。红尘俗物，施主自留。贫僧这里没有你要找的人。"
                a "出世之人，连花都不接。他这儿没线索，赶紧看别人。"

            "诘问（高危）":
                $ spend_time(3)
                gh "和尚可替人递过消息？"
                dm_c "（不答，只念经）阿弥陀佛。"
                a "舒雅走过来：‘画师何必扰方外客？’"
                $ mark_exposed("诘问方外客，舒雅出面阻拦")
                hide deming
                jump act2_exposed

            "（离开，回到场景）":
                pass
    else:
        dm_c "（已经转身准备走）贫僧告辞，回归静处。"
        a "和尚要走。你若没早跟他搭话，现在只能拿到个离席线索。"
        $ learn_clue("deming_yiqu", "德明已去")
        $ store.deming_left = True
    hide deming
    jump act2_hub

## ---------------- 朱铣 ----------------
label act2_zhuxian:
    show zhu at guest_forward(0.665, 0.68)
    pause 0.65
    call introduce_guest("zhu")
    menu:
        "如何与朱铣交谈？"

        "闲聊":
            $ spend_time(1)
            zhu_c "主人亲自击鼓，这夜宴真是尽兴。顾画师不去看舞？"
            a "他嘴上让你看舞，自己却盯着别处。你发现没有，他的脚尖是朝着榻边偏的。"

        "观察视线（不对话）":
            $ spend_time(1)
            if flag("act2_watched_zhuxian"):
                $ set_flag("zhuxian_watched_often")
            $ set_flag("act2_watched_zhuxian")
            if store.zhuxian_moved:
                narrator_c "朱铣不看舞，视线在席间轮转，趁众人喝彩，脚步悄悄挪近榻侧。"
                if has_clue("fanhua_tingzhe"):
                    narrator_c "（朱铣听到你方才从韩公那儿听来的‘外头’二字，视线从主人身上移开了一瞬。）"
                    $ learn_clue("fanhua_huzheng", "反话互证")
            else:
                narrator_c "朱铣还在原处，没什么异常动作。"

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            gh "朱大人为何不看舞？"
            zhu_c "（收回视线）舞是看个热闹，我看这鼓点，是不是能震出些旁的动静。"
            a "他在用打机锋的方式敷衍你。没露底，但也没接‘北地书信’的话。这人不简单。"

        "诘问":
            $ spend_time(3)
            gh "你方才在找什么？"
            zhu_c "（目光一冷）顾画师，看舞便看舞，莫要盯错了人。"
            if flag("zhuxian_wary_from_flower") or flag("zhuxian_wary_late") or has_clue("zengcuo_huashi"):
                a "他警惕度已经很高，这一问直接露底。"
                $ set_flag("act2_exposed_on_zhuxian")
                $ mark_exposed("诘问朱铣，警惕度过高当场识破")
                hide zhu
                jump act2_exposed
            else:
                a "没露底，但也留下了存疑标记。"
                $ learn_clue("cunyi_biaoji", "存疑标记")

        "（离开，回到场景）":
            pass
    hide zhu
    jump act2_hub

## ---------------- 韩熙载 ----------------
label act2_hanxizai:
    show han at guest_forward(0.30, 0.52)
    pause 0.65
    call introduce_guest("han")
    menu:
        "如何与韩熙载交谈？"

        "闲聊":
            $ spend_time(1)
            han_c "（停鼓，笑说）鼓点一急，烦恼都能暂忘。诸位且舞，不必管外头是什么年月。"
            a "‘不必管外头是什么年月’，越说不管，说明外头盯得越紧。这是自污保命的做派。"
            $ learn_clue("fanhua_tingzhe", "反话听者（升级：自污语境）")

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            gh "韩公心中，真的没有烦心事？"
            han_c "（叹口气，立刻又笑起来）顾画师，今夜只谈风月，只谈风月！来来来，看舞，看舞！"
            a "他不接话，立刻用舞来挡。别逼他，他不想害你。"

        "诘问（舒雅会直接挡驾，必定露相）":
            $ spend_time(1)
            a "舒雅已经冲上来挡驾。"
            $ mark_exposed("诘问主人，舒雅立刻挡驾")
            hide han
            jump act2_exposed

        "（离开，回到场景）":
            pass
    hide han
    jump act2_hub

## ---------------- 王屋山 ----------------
label act2_wangwushan:
    show wangwushan at guest_forward(0.69, 0.76)
    pause 0.65
    call introduce_guest("wangwushan")
    menu:
        "如何与王屋山交谈？"

        "闲聊":
            $ spend_time(1)
            if flag("seen_pipa"):
                wws_c "顾画师，方才李姬姐姐的琵琶，弹得好听吗？"
                a "她记得你看过李姬。这舞女观察力不弱。"
                $ learn_clue("wuzhe_huiwang", "舞者回望")
            else:
                wws_c "奴家只认鼓点。鼓急则舞急。"
                a "她低着头，看似怯弱，其实很聪明。她知道今夜这鼓声不是为她敲的。"

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            wws_c "（摇头不接）奴家命薄，不敢受画师的花。画师若要看舞，只管看便是。"
            a "问不出东西的。对她来说，这满屋子人，只有鼓是真实的。"

        "（离开，回到场景）":
            pass
    hide wangwushan
    jump act2_hub

## ---------------- 舒雅 ----------------
label act2_shuya:
    show shuya at guest_forward(0.36, 0.56)
    pause 0.65
    call introduce_guest("shuya")
    menu:
        "如何与舒雅交谈？"

        "闲聊":
            $ spend_time(1)
            if flag("act2_watched_zhuxian"):
                shuya_c "主人击鼓尽兴，各位请看舞步便是。画师看舞便好，席间人事，主人自有分寸。"
                a "他在护主。你盯朱铣太久了，他察觉到了。但他没有声张。"
                $ learn_clue("shuya_liuyi", "舒雅留意")
            else:
                shuya_c "主人击鼓尽兴，各位请看舞步便是，旁的不必多问。"
                a "简单的挡客。别惹他。"

        "赠花+试探" if store.has_flower:
            $ spend_time(2)
            $ store.gave_flower_set.add("shuya_act2")
            if flag("shuya_mixed_familiar"):
                shuya_c "（接过花，难得笑了一下）又是顾画师。主人击鼓时，你最好离鼓架远些——替你提个醒。"
                a "他收了花还提点你一句。这份人情算是结下了。"
                $ learn_clue("shuya_danren", "舒雅挡人")
            else:
                shuya_c "（摆手不受）舞正酣，顾画师去看舞罢。"
                a "花没送出去。第三幕再想跟他混熟也不迟。"

        "诘问（高危）":
            $ spend_time(3)
            shuya_c "（拦在你身前）画师要看舞，请到席上看。鼓架前不是你该站的地方。"
            a "他直接把你请回席了。再纠缠下去，要露相。"
            $ mark_exposed("诘问舒雅，被其拦回席位")
            hide shuya
            jump act2_exposed

        "（离开，回到场景）":
            pass
    hide shuya
    jump act2_hub

## ---------------- 李家明 ----------------
label act2_lijiaming:
    show lijiaming at guest_forward(0.53, 0.56)
    pause 0.65
    call introduce_guest("lijiaming")
    menu:
        "如何与李家明交谈？"

        "闲聊":
            $ spend_time(1)
            lijm_c "这羯鼓，全天下能敲出韩公这气派的，不多！顾画师，你觉得这鼓点配六幺，绝不绝？"
            a "他是真懂乐。但你看他眼睛，他看着鼓，余光却在席间扫。记性好得很。"

        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            lijm_c "（压低声音）顾画师，方才你不在，我看朱大人往榻边靠了靠，也不知是不是喝多了。"
            a "他又在倒消息了。朱铣确实往榻边靠了，这条算是真的。"
            $ learn_clue("lijiaming_zhi_zhuxian", "李家明指认")

        "问乐律（1 刻）":
            $ spend_time(1)
            lijm_c "羯鼓配六幺，鼓急则舞急。可顾画师你瞧，今夜的鼓点比往年急——韩公这是借鼓撒气呢。"
            a "连他都听出韩公心里有事。鼓声里的事，比鼓声外还多。"
            $ set_flag("act2_lijiaming_drums")
            if has_clue("jiegu") or has_clue("ziwu_yujing"):
                $ learn_clue("fanhua_huzheng", "反话互证")

        "诘问（中危）":
            $ spend_time(3)
            lijm_c "（一收扇子）哎，顾画师这话没头没尾。我一个管乐班的，只管丝竹，不管人事。"
            a "他不接茬了，还多了个心眼记下你。消息贩子的嘴，得哄不能逼。"
            $ set_flag("lijiaming_on_guard")

        "（离开，回到场景）":
            pass
    hide lijiaming
    jump act2_hub

## ---------------- 结算 ----------------
label act2_exposed:
    scene bg exposed with vpunch
    a "[exposed_reason]"
    a "本轮已得线索保留，已耗时间：[elapsed()] 刻。建议重入：留意朱铣的挪步窗口，别硬碰。"
    $ store.exposed_this_act = False
    $ store.ke_left = 12
    scene bg act2
    jump act2_hub

label act2_timeup:
    a "鼓声渐歇，这一幕的观舞到此为止。你保留了已有的线索，宴席即将转入暂歇。"
    jump azan_bridge_2

label azan_bridge_2:
    call azan_transition("act3_start", recap="舞罢鼓歇，也有人借乱动了身子。你盯住的袖口、记住的离席，都到了收网的时候。", tease="宴至中段，人乏茶温。人一松，东西就容易离手——这一段最乱，也最藏得住事。")
    return
