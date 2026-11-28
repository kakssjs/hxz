## 第五幕【散宴】/终幕——按 工作大纲.md 第六节细纲实现（原标注提案，经作者确认补全）
## 机制：更漏将尽（本幕每次行动耗 2 刻）→ 门口抉择 → 三结局
## 结局：画中知己（全证据+零露相）/ 带图而归（证据不全靠机变）/ 夜宴之囚（强制失败）

default persistent.endings_seen = {}

label act5_start:
    $ store.ke_left = 12
    $ store.exposed_this_act = False

    ## 分档判定：证据（密笺 + 屏后之语）与露相次数
    $ has_any = has_clue("miji_dizheng") or has_clue("pinghou_zhiyu")
    if has_any and store.busted_count < 3:
        if has_clue("miji_dizheng") and has_clue("pinghou_zhiyu") and store.busted_count == 0:
            $ set_flag("route_zhiji")
        else:
            $ set_flag("route_tuoshen")
    else:
        $ set_flag("route_bailu")

    scene bg act4 with dissolve
    narrator_c "席面撤了，烛火矮了。宾客执手道别——散宴到了。"
    if flag("route_zhiji"):
        a "物证、话证，外加一双清白的眼——今晚你占尽了理。走正门，堂堂正正地出去。"
    elif flag("route_tuoshen"):
        a "手里只有一半的东西。门口那一关，得靠你这张嘴。"
    else:
        a "两手空空，还惹了一身眼。今晚这门，不好出。"
    narrator_c "更漏在这一幕走得飞快——每一步都是两刻。"
    jump act5_gate

label act5_gate:
    scene bg exposed with dissolve
    narrator_c "府门。灯笼在夜风里晃，门房的影子比人高。"

    if flag("route_zhiji"):
        narrator_c "舒雅快步迎上，长揖：'主人吩咐——请顾画师留步。'"
        menu:
            "门口抉择"

            "出示画院文书（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                narrator_c "你递上待诏文书。舒雅验看无误，侧身让开门扉。"
                jump ending_zhiji

            "以贺画为由搭话（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                narrator_c "'韩公的夜宴，总要留一幅全图贺礼。'舒雅闻言一笑：'主人正想见画师。'"
                jump ending_zhiji

            "强行闯出（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                narrator_c "你撞开人群冲出门去。舒雅在身后长揖不放，没有追——"
                a "门是出了。韩熙载要说的那句话，你永远没听到。"
                jump ending_tuoshen

    elif flag("route_tuoshen"):
        narrator_c "朱铣拦在门前，笑容很淡：'顾画师留步。夜深了，画师要去哪儿？'"
        menu:
            "门口抉择"

            "以画作由头搭话（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                if has_clue("fanhua_tingzhe") or has_clue("liji_yanshen") or has_clue("zuoci_zunbei") or flag("shuya_mixed_familiar"):
                    narrator_c "'散宴的画缺不得席。朱大人若不信，大可陪我回席看完这最后一笔。'"
                    narrator_c "朱铣盯着你看了很久——你的说辞每一处都有席上人证。他终于侧开半步。"
                    jump ending_tuoshen
                else:
                    narrator_c "'画？顾画师今晚离席的次数，比落笔的次数多。'"
                    narrator_c "朱铣抬手，门房灯笼骤灭。"
                    jump ending_bailu

            "出示画院文书（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                narrator_c "朱铣接过文书，眯眼一笑：'画院？紫微郎的耳目，可没那么好糊弄。'"
                narrator_c "他抬手，门房灯笼骤灭。"
                jump ending_bailu

            "强行闯出（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                narrator_c "你冲向门扉——两名府卫自阴影里跨出，按住了你的肩。"
                jump ending_bailu

    else:
        narrator_c "两名府卫横戟门前：'韩府有客失礼，请画师留步。'"
        menu:
            "门口抉择"

            "作揖告退（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                narrator_c "你长揖告退。府卫纹丝不动。"
                jump ending_bailu

            "出示画院文书（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                narrator_c "文书递出去，又被打回来——今夜没有文书能出这扇门。"
                jump ending_bailu

            "强行闯出（2 刻）":
                $ spend_time(2)
                if store.ke_left <= 0:
                    jump act5_late
                narrator_c "你冲向门扉——被府卫当场按住。"
                jump ending_bailu

label act5_late:
    a "更漏滴尽，府门落栓。你没能走出去。"
    jump ending_bailu

################################################################################
## 结局
################################################################################

label ending_zhiji:
    scene black with dissolve
    narrator_c "韩熙载没有唤仆从，自己提灯走到门前。"
    han_c "顾画师。画里的夜宴，画出七分就够了——剩下三分，留在酒里。"
    narrator_c "他从袖中取出一卷素绢，竟是今晚席间随手画就的梅花小稿，塞进你手里。"
    han_c "回去替我谢过主上。就说：韩某老了，酒阑人散，各安其分。"
    narrator_c "你走出府门，回头——灯影里，他的轮廓被拉得很长。"
    narrator_c "他早就知道你是谁、来做什么。他没拦，因为你盯的那个人，也是他要看的。"
    narrator_c "这一夜的画与话，你们心照不宣。"
    $ persistent.endings_seen["zhiji"] = True
    call screen ending_card(1, "画中知己", "物证话证俱全，全程未露相。韩熙载亲送出府——一夜心照不宣。")
    return

label ending_tuoshen:
    scene black with dissolve
    narrator_c "你侧身混出府门，檐下灯笼把影子钉在墙上。"
    narrator_c "怀里的证据不全，画也缺了一角。但宫里要的不是全画——是'韩府有没有北音'这句回话。"
    a "你带回的东西，够交差，不够定案。画师，今夜你赌赢了一半。"
    narrator_c "至于另一半——还藏在朱铣那截留着余温的袖子里。"
    $ persistent.endings_seen["tuoshen"] = True
    call screen ending_card(2, "带图而归", "证据不全，靠机变混出府门。交得了差，定不了案。")
    return

label ending_bailu:
    scene black with dissolve
    narrator_c "灯笼骤灭。黑暗里伸出三只手，按住了你的肩。"
    narrator_c "画箱落地，画卷散开——那半幅未完成的夜宴图，被府卫踩着烛油拖过长廊。"
    narrator_c "你被扣在韩府偏厅。天亮之前，'画院待诏夜闯韩府'的罪名，就会摆上主上的案头。"
    a "……对不起，画师。这一局，我们从头再来过。"
    $ persistent.endings_seen["bailu"] = True
    call screen ending_card(3, "夜宴之囚", "露相太多或两手空空。强制失败——从头再来。")
    return

################################################################################
## 结局卡
################################################################################

screen ending_card(num, title, desc):
    modal True

    add Solid("#0b0906")

    frame:
        style "ending_frame"
        xpos 0.5 ypos 0.42 xanchor 0.5 yanchor 0.5

        vbox:
            spacing 12

            text "结　局　[num]/3":
                style "ending_kicker"

            text title:
                style "ending_title"

            text desc:
                style "ending_desc"

    hbox:
        xalign 0.5
        ypos 660
        spacing 40

        textbutton "回主菜单" action MainMenu() style "hud_nav"
        textbutton "读取画卷" action ShowMenu("load") style "hud_nav"

style ending_frame:
    background Frame("gui/gm_panel.png", 28, 28, 28, 28)
    padding (46, 30, 46, 30)
    xsize 760

style ending_kicker:
    size 18
    color "#a8894f"
    xalign 0.5

style ending_title:
    size 52
    color "#ecdfc0"
    xalign 0.5
    outlines [(2, "#100c06cc", 1, 1)]

style ending_desc:
    size 21
    color "#c9bc9c"
    xalign 0.5
    text_align 0.5
    layout "subtitle"
