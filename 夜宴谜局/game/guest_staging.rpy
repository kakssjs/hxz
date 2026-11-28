## 人物从宴会中的原位置向前靠近；不更换背景。
transform guest_forward(sx, sy):
    anchor (0.5, 1.0)
    pos (sx, sy)
    zoom 0.42
    alpha 0.0
    parallel:
        ease 0.18 alpha 1.0
    parallel:
        ease 0.65 zoom 0.92 ypos 0.94 xpos (sx * 0.65 + 0.175)

init python:
    ## 人物介绍：名字 + 身份 + 介绍卡图（来自 images/intro/，由 make_intro_cards.py 生成）
    guest_profiles = {
        "han": ("韩熙载", "韩熙载，今夜宴会的主人。", "images/intro/han.png"),
        "lang": ("郎粲", "郎粲，新科状元，今夜受邀赴宴。", "images/intro/lang.png"),
        "zhu": ("朱铣", "朱铣，紫微郎，列席于韩公近旁。", "images/intro/zhu.png"),
        "chen": ("陈致雍", "陈致雍，太常博士。", "images/intro/chen.png"),
        "lijiaming": ("李家明", "李家明，教坊副使，掌着席间的节奏。", "images/intro/lijiaming.png"),
        "liji": ("李姬", "李姬，席间弹奏琵琶的乐伎。", "images/intro/liji.png"),
        "wangwushan": ("王屋山", "王屋山，今夜献舞的舞者。", "images/intro/wangwushan.png"),
        "shuya": ("舒雅", "舒雅，韩公门生，照应着席间宾客。", "images/intro/shuya.png"),
        "deming": ("德明", "德明和尚，今夜赴宴的方外客。", "images/intro/deming.png"),
    }

## 介绍卡特效：半身像从侧边滑入放大，带渐显；停顿后滑出
transform intro_card_tf:
    xalign 0.0
    ypos 0.42
    alpha 0.0
    xoffset -60
    parallel:
        easein 0.4 alpha 1.0 xoffset 0
    block:
        pause 2.2
        easeout 0.4 alpha 0.0 xoffset -40

screen guest_intro_card(name, desc, img):
    zorder 120

    frame:
        at intro_card_tf
        style "intro_card_frame"

        hbox:
            spacing 14
            yalign 0.5

            if img:
                add Transform(img, xysize=(140, 200), fit="contain")

            vbox:
                yalign 0.5
                spacing 4

                text name:
                    style "intro_card_name"

                text desc:
                    style "intro_card_desc"

    ## 停顿结束自动收回
    timer 2.7 action Hide("guest_intro_card")

style intro_card_frame is default:
    background Solid("#12140fe0")
    padding (16, 12, 16, 12)

style intro_card_name is default:
    size 26
    color "#e7c987"
    outlines [(1, "#000000aa", 0, 1)]

style intro_card_desc is default:
    size 18
    color "#d8cba8"
    outlines [(1, "#000000aa", 0, 1)]

label introduce_guest(tag):
    if not flag("introduced_" + tag):
        $ set_flag("introduced_" + tag)
        $ guest_name, guest_description, guest_img = guest_profiles[tag]
        show screen guest_intro_card(guest_name, guest_description, guest_img)
        pause 0.4
        narrator_c "[guest_description]"
    return
