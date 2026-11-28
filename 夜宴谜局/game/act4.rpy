## 第四幕【清吹】——按 工作大纲.md 第五节细纲实现（原标注提案，经作者确认补全）
## 核心机制：乐声掩盖与换气间隙——屏后偷听必须先观察乐师气口
## 衔接：第三幕已拿到【第三证：袖中密笺】（或未拿到），本幕产出【屏后之语】

label act4_start:
    $ store.ke_left = 12
    $ store.exposed_this_act = False
    $ store.pinghou_visits = 0
    scene bg act4 with dissolve
    show azan at truecenter
    a "曲声转清了，鼓撤了，换箫笛。你袖里那张密笺贴身藏好——这一幕，别让它见光。"
    a "屏风后头能偷听。可清吹气口长，听得全实话的，只有乐声停的那一瞬。"
    hide azan
    jump act4_hub

label act4_hub:
    if store.ke_left <= 0:
        jump act4_timeup
    if store.exposed_this_act:
        jump act4_exposed
    call screen act4_scene

## ---------------- 场景点触：物件搜证 ----------------
label act4_obj_yuebu:
    $ spend_time(1)
    $ set_flag("act4_seen_yuebu")
    narrator_c "乐师们换上了笛箫。你盯着执笛那人的肩——起伏缓，换气长，一曲三停。"
    a "记住了：乐声一断，就是屏后唯一听得全话的空当。"
    $ set_flag("qingqi_rhythm")
    $ learn_clue("sheng_yu_chouche", "笙与筹策")
    jump act4_hub

label act4_obj_pinghou:
    ## 屏后偷听：未观察气口只能听到碎片；观察过后一次听全
    ## 第三次及以后进入有巡场露相风险（舒雅混熟可挡）
    $ store.pinghou_visits = store.pinghou_visits + 1
    if store.pinghou_visits >= 3:
        if flag("shuya_mixed_familiar"):
            a "舒雅打屏风边走过，眼皮一抬，替你把外客的目光挡了。这一趟，稳。"
        else:
            $ mark_exposed("屏后偷听被巡场的舒雅撞个正着")
            jump act4_exposed
    $ spend_time(1)
    if not flag("qingqi_rhythm"):
        narrator_c "你贴在屏风后。笛声正满，只捞到几个碎片——'……入奏……韩府……北……'余下的全被乐声盖住。"
        a "乐声一停才是实话。先去乐部看气口，再来屏后。"
    else:
        narrator_c "你等的就是那口气——笛声一断，屏风后传来压得极低的语音。"
        narrator_c "'笺在袖。客杂，须趁散宴前递出府去。'——是朱铣的声音，一字不差。"
        $ learn_clue("pinghou_zhiyu", "屏后之语")
        a "物证、话证都齐了。散宴送客时走正门，别回头。"
    jump act4_hub

label act4_obj_deming_gone:
    narrator_c "德明的位置空着——他自第二幕离席，再没回来。"
    a "佛门清净地，不趟这浑水。倒也省得你再防他一个。"
    if not has_clue("deming_yiqu"):
        $ learn_clue("deming_yiqu", "德明已去")
    jump act4_hub

## ---------------- 人物 ----------------
label act4_zhuxian:
    show zhu at guest_forward(0.665, 0.76)
    pause 0.65
    call introduce_guest("zhu")
    menu:
        "朱铣（清吹席上）"

        "观察袖口（1 刻）":
            $ spend_time(1)
            if has_clue("xiudi_zhijiao") or has_clue("miji_dizheng"):
                narrator_c "他隔着袖子捏了捏指尖，又飞快垂手——笺，不在了。他的手在抖。"
                a "笺丢了的人才这么慌。朱铣心虚，实了。"
                $ learn_clue("zhuxian_xinxu", "朱铣心虚")
            else:
                narrator_c "他袖口平整，神色如常。你没抓到过他按袖，看不出破绽。"
                a "早前没盯住他按袖那一下，现在就少了这条心虚的实证。"

        "闲聊（1 刻）":
            $ spend_time(1)
            zhu_c "散宴在即。顾画师这幅夜宴图……可算画完了？"
            a "他在探你画到哪一步——也在探你注意到了他多少。"

        "赠花试探（3 刻）" if store.has_flower:
            $ spend_time(3)
            zhu_c "（不接花，退半步）画师的雅兴，还是留给旁人罢。"
            a "他连花都不接了。笺一丢，他谁都不敢沾。"

        "（离开）":
            pass
    hide zhu
    jump act4_hub

label act4_hanxizai:
    show han at guest_forward(0.265, 0.7)
    pause 0.65
    call introduce_guest("han")
    $ spend_time(1)
    han_c "（执杯，半阖眼）顾画师，你说这满堂宾客——曲终人散之后，谁还记得谁？"
    a "他这话是说给你听的。他知道你是谁、来做什么——他没拦，反倒给你递了台阶。"
    $ learn_clue("han_gong_si_zhi", "韩公似知")
    hide han
    jump act4_hub

label act4_shuya:
    show shuya at guest_forward(0.345, 0.47)
    pause 0.65
    call introduce_guest("shuya")
    $ spend_time(1)
    shuya_c "顾画师还未回席？散宴将至，请自重。"
    a "他在巡场。屏风后头的动静瞒不过他——除非第三幕你跟他混熟过。"
    hide shuya
    jump act4_hub

label act4_lijiaming:
    show lijiaming at guest_forward(0.462, 0.48)
    pause 0.65
    call introduce_guest("lijiaming")
    $ spend_time(1)
    lijm_c "清吹的气口长，一句能藏三句话。顾画师耳朵若好使——往屏风那边多站站。"
    a "他这是明示你屏后偷听的窍门。这满席的人，个个都像知道你要听什么。"
    hide lijiaming
    jump act4_hub

label act4_wangwushan:
    show wangwushan at guest_forward(0.7, 0.8)
    pause 0.65
    call introduce_guest("wangwushan")
    $ spend_time(1)
    wws_c "舞罢了，只听箫。箫声起时，这席上再没人看我们。"
    a "她退到了灯影外。这一幕，她帮不上你，你也别难为她。"
    hide wangwushan
    jump act4_hub

label act4_liji:
    show liji at guest_forward(0.115, 0.75)
    pause 0.65
    call introduce_guest("liji")
    $ spend_time(1)
    liji_c "琵琶收了，换箫笛。画师若要听什么——听那停顿处。"
    a "连李姬都在暗示你换气间隙。这满堂的人，好像都盼着你听见点什么。"
    hide liji
    jump act4_hub

## ---------------- 结算 ----------------
label act4_exposed:
    scene bg exposed with vpunch
    a "[exposed_reason]"
    a "本轮已得线索保留，已耗时间 [elapsed()] 刻。屏后的事，改次再听。"
    $ store.exposed_this_act = False
    $ store.ke_left = 12
    scene bg act4
    jump act4_hub

label act4_timeup:
    a "清吹将阑，散宴的脚步近了。你把画收进袖中——最后一幕了。"
    jump act5_start
