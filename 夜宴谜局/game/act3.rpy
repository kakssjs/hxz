## 第三幕【暂歇】——权威文本来自 前三幕对话(1).docx
## 本幕的核心产出是【第三证：袖中密笺】

label act3_start:
    $ store.ke_left = 12
    $ store.exposed_this_act = False
    $ store.chuangta_click_count[3] = 0
    $ store.zx_anxiu_seen = False
    $ store.yuandun_risk = 0
    scene bg act3 with dissolve
    show azan at truecenter
    a "人一松，东西就容易离手。这一段最乱，也最容易藏东西。看准了再动，别乱翻。"
    hide azan
    jump act3_hub

label act3_hub:
    if store.ke_left <= 0:
        jump act3_timeup
    if store.exposed_this_act:
        jump act3_exposed

    ## 朱铣按袖窗口：根据前两幕是否惊动过他，决定窗口与是否先看玩家
    $ zx_wary = flag("zhuxian_wary_from_flower") or flag("zhuxian_wary_late") or has_clue("zengcuo_huashi") or flag("act2_exposed_on_zhuxian")
    $ zx_window_start3 = 3 if zx_wary else 6
    $ zx_window_end3 = 5 if zx_wary else 8

    call screen act3_scene

## ---------------- 场景点触：物件搜证 ----------------
label act3_obj_chuangta:
    $ store.chuangta_click_count[3] = store.chuangta_click_count[3] + 1
    $ spend_time(1)
    if store.chuangta_click_count[3] == 1:
        a "床榻帷帐，内寝之地。外客不该走到这儿来。"
        $ learn_clue("neiqin_bianjie3", "内寝边界（暂歇）")
    else:
        if flag("act3_shinv_watching") or flag("shinv_remembers"):
            $ mark_exposed("侍女死盯着你，连点两次床榻当场触发露相")
            jump act3_exposed
        elif flag("shuya_mixed_familiar"):
            a "舒雅恰好过来替你挡了一下，没人注意到你又看了一次。"
        else:
            a "你又看了一次，这回没人留意，但不要再试了。"
    jump act3_hub

label act3_obj_cha:
    $ spend_time(1)
    $ set_flag("act3_seen_cha")
    a "暂歇饮茶，茶盏和酒盏分列。这时候，谁起身、谁换座，最容易看清。"
    $ learn_clue("chazhan3", "茶盏（暂歇）")
    $ set_flag("act3_shinv_watching")
    jump act3_hub

label act3_obj_pingfeng:
    $ spend_time(1)
    $ set_flag("act3_seen_pingfeng")
    a "屏风后头暗，此时若有人要私语，必定挑这儿。"
    jump act3_hub

label act3_obj_yuandun:
    $ spend_time(1)
    $ store.yuandun_risk = store.yuandun_risk + 1
    if store.yuandun_risk == 1:
        a "圆墩，下等人或侍女坐的。你弯腰看这个，太扎眼了。"
    if store.yuandun_risk >= 2:
        $ mark_exposed("侍女：‘画师在找掉落的物件吗？’——累计两次被盯上")
        jump act3_exposed
    jump act3_hub

## ---------------- 朱铣：按袖藏笺核心交互 ----------------
label act3_zhuxian:
    show zhu at guest_forward(0.665, 0.68)
    pause 0.65
    call introduce_guest("zhu")
    $ zx_wary = flag("zhuxian_wary_from_flower") or flag("zhuxian_wary_late") or has_clue("zengcuo_huashi") or flag("act2_exposed_on_zhuxian")
    $ in_window = elapsed() >= (3 if zx_wary else 6) and elapsed() <= (5 if zx_wary else 8)
    menu:
        "如何与朱铣交谈/观察？"

        "闲聊":
            $ spend_time(1)
            zhu_c "方才那一阵鼓，敲得人耳热心燥。此时饮一杯茶，正好。顾画师不歇歇？"
            a "他嘴上说歇，眼睛却往榻边瞟。盯住他的袖子。"

        "观察动作（按袖）" if elapsed() >= 3 and elapsed() <= 8:
            $ spend_time(1)
            if in_window:
                if flag("zhuxian_watched_often"):
                    a "他在看你，千万别回看！等他移开视线再动！"
                    menu:
                        "要不要回看？"
                        "忍住不回看":
                            narrator_c "你压下视线，没有对上他的目光。"
                            narrator_c "朱铣按袖，随即起身离开。"
                            $ store.zx_anxiu_seen = True
                            $ learn_clue("xiudi_zhijiao", "袖底纸角")
                        "回看过去（高危）":
                            $ mark_exposed("在朱铣看你时回看，当场被他察觉")
                            hide zhu
                            jump act3_exposed
                else:
                    narrator_c "朱铣迅速走到榻边，按袖藏笺，随即起身离开。窗口只有这几刻，若错过，密笺消失。"
                    $ store.zx_anxiu_seen = True
                    $ learn_clue("xiudi_zhijiao", "袖底纸角")
            else:
                narrator_c "朱铣还没有动作，再等等。"

        "开屏风+拾取密笺" if store.zx_anxiu_seen and not has_clue("miji_dizheng"):
            $ spend_time(3)
            narrator_c "你借菊开屏风靠近，在朱铣起身敬茶的间隙，抽取袖中密笺。"
            if flag("shuya_mixed_familiar"):
                a "舒雅去拦住了其他外客，拾取动作的露相判定降低一档。"
            $ learn_clue("miji_dizheng", "第三证　藏匿：袖中密笺")
            narrator_c "笺文：‘今夜情形，需尽快入奏。韩府客杂，有北音。’"
        "赠花+试探" if store.has_flower:
            $ spend_time(3)
            zhu_c "花？顾画师这时候还有雅兴。不过，茶凉了，花也留不住，顾画师还是自己收着吧。"
            a "他不接花。他在赶你走，说明他马上要有动作了。"

        "直接抓袖（极度高危）":
            $ spend_time(1)
            zhu_c "（退半步，袖口收拢）顾待诏找什么？"
            a "太莽了，你被他当场抓住了。"
            $ mark_exposed("无前置直接抓袖，被朱铣当场抓住")
            hide zhu
            jump act3_exposed

        "（离开，回到场景）":
            pass
    hide zhu
    jump act3_hub

## ---------------- 李家明 ----------------
label act3_lijiaming:
    show lijiaming at guest_forward(0.53, 0.56)
    pause 0.65
    call introduce_guest("lijiaming")
    menu:
        "如何与李家明交谈？"

        "闲聊":
            $ spend_time(1)
            if elapsed() <= 4:
                lijm_c "顾画师，刚才舞罢，谁先离席、谁在榻边站过，我都记着。朱大人可是最先往榻边去的。"
                a "有他这句话，你盯榻边就更容易了。"
                $ learn_clue("lixi_youji", "离席有记")
                $ set_flag("act3_lijiaming_told")
            else:
                lijm_c "哎呀，人太多，我记混了。好像是李姬先走的？"
                a "他记性开始乱了。没用了。"

        "（离开，回到场景）":
            pass
    hide lijiaming
    jump act3_hub

## ---------------- 舒雅 ----------------
label act3_shuya:
    show shuya at guest_forward(0.36, 0.56)
    pause 0.65
    call introduce_guest("shuya")
    $ spend_time(1)
    shuya_c "内寝边界，外客不宜久留。请诸位移到外间饮茶。"
    a "他是在赶人，也是在护主。你如果跟他混个脸熟，他待会儿能帮你挡挡别人的视线。"
    $ set_flag("shuya_mixed_familiar")
    $ learn_clue("shuya_danren", "舒雅挡人")
    hide shuya
    jump act3_hub

## ---------------- 侍女 ----------------
label act3_shinv:
    menu:
        "如何应对侍女？"

        "询问（1 刻）":
            $ spend_time(1)
            narrator_c "（惊慌）画师要添茶吗？方才那位大人（指朱铣）也刚换了茶。"
            a "她记住了朱铣换茶，也记住了你盯着她。别在她面前翻东西。"
            $ set_flag("shinv_remembers")

        "闲聊安抚（1 刻）":
            $ spend_time(1)
            narrator_c "你夸她茶点摆得齐整，她涨红了脸福了一福，退到屏风边去了。"
            a "哄好了。至少这一幕里，她不会一直盯着你。"
            if flag("act3_shinv_watching"):
                $ store.chuangta_click_count[3] = max(0, store.chuangta_click_count[3] - 1)

        "买通打探（3 刻，中危）":
            $ spend_time(3)
            narrator_c "（收了你塞的碎银，声音压得极低）奴婢只看见……那位朱大人今晚往榻边去了两回。"
            a "又一条指向朱铣的旁证。但收买下人传出去，是要惹祸的。"
            $ learn_clue("shinv_guan_cha", "侍女侧证")
            $ set_flag("shinv_remembers")

        "（离开，回到场景）":
            pass
    jump act3_hub

## ---------------- 韩熙载 ----------------
label act3_hanxizai:
    show han at guest_forward(0.30, 0.52)
    pause 0.65
    call introduce_guest("han")
    menu:
        "如何与韩熙载交谈？"

        "闲聊（1 刻）":
            $ spend_time(1)
            han_c "（半靠在榻上，眼神迷离）哎呀，顾画师，这舞一停，人就像散了架。人生啊，不就是图个这半刻的安生吗？"
            a "他半醉半醒。这句‘半刻安生’，是真话。他累了。"

        "问今夜见闻（2 刻）":
            $ spend_time(2)
            han_c "（眯眼看你）今夜的客人，个个都是旧面孔。旧面孔、旧曲子、旧酒——画师，画里若全是旧的，还有什么好画？"
            a "他在暗示：席上没有生面孔。真要找‘外来的’，得盯旧人里的新动作。"
            if has_clue("lijiaming_zhi_zhuxian") or flag("act3_lijiaming_told"):
                $ learn_clue("han_gong_si_zhi", "韩公似知")

        "试探北地之事（3 刻，高危）":
            $ spend_time(3)
            han_c "（笑意淡下去，声音也低）北地？顾画师，风月场里问边事，是扫兴。你手里那支笔，画歌舞，比画人心稳当。"
            a "他点破了你心里的事，又替你把话头按了回去。再追问，就是撕破脸。"
            $ mark_exposed("试探韩公北地之事，被他绵里藏针挡回并起疑")
            hide han
            jump act3_exposed

        "（离开，回到场景）":
            pass
    hide han
    jump act3_hub

## ---------------- 王屋山 / 李姬 ----------------
label act3_women:
    show wangwushan at guest_forward(0.69, 0.76)
    pause 0.65
    call introduce_guest("wangwushan")
    menu:
        "如何与王屋山/李姬交谈？"

        "与王屋山闲聊（1 刻）":
            $ spend_time(1)
            wws_c "舞罢了，只想歇息。"
            a "她真的累了。别在这时候难为她。"

        "与李姬闲聊（1 刻）":
            $ spend_time(1)
            hide wangwushan
            show liji at guest_forward(0.10, 0.62)
            pause 0.65
            call introduce_guest("liji")
            liji_c "画师，可要听曲？"
            a "她们都累了，这里是男人们的事。"
            hide liji
            show wangwushan at guest_forward(0.69, 0.76)

        "问散席后去向（2 刻）":
            $ spend_time(2)
            wws_c "（摇头）散了便散了，奴家只知道曲终人散。"
            if has_clue("liji_yanshen"):
                narrator_c "（李姬在远处低头调弦，不敢看你。）"
                a "李姬在躲你。她那一眼看到的，比你想象的更麻烦。"
            a "问不出她们的去向。歌姬舞娘，从来只进不出这府门。"

        "（离开，回到场景）":
            pass
    hide wangwushan
    jump act3_hub

## ---------------- 结算 ----------------
label act3_exposed:
    scene bg exposed with vpunch
    a "[exposed_reason]"
    a "本轮已得线索保留，已耗时间：[elapsed()] 刻。建议重入：利用李家明的线索加速，利用舒雅的掩护降低风险。"
    $ store.exposed_this_act = False
    $ store.ke_left = 12
    scene bg act3
    jump act3_hub

label act3_timeup:
    if has_clue("miji_dizheng"):
        a "暂歇将尽，你已拿到袖中密笺。这一幕的核心任务完成了。"
        jump azan_bridge_3
    else:
        a "暂歇将尽，密笺的窗口已经错过。你保留了已有的线索，宴席即将转入清吹。"
        jump azan_bridge_3_missed

label azan_bridge_3:
    call azan_transition("act4_start", recap="密笺到手，三证有了最硬的一块。纸上‘有北音’三个字，够回家交差，也够把人钉死。", tease="清吹要起了。乐声幽处，屏风后会有人语。耳朵比眼睛管用，气口比曲子要紧。")
    return

label azan_bridge_3_missed:
    call azan_transition("act4_start", recap="密笺没到手，这一趟少了一件硬证。别慌——席还没散，话还没断，事犹可为。", tease="清吹要起了。乐声幽处，屏风后会有人语。耳朵比眼睛管用，气口比曲子要紧。")
    return
