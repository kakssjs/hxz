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
    guest_profiles = {
        "han": ("韩熙载", "韩熙载，今夜宴会的主人。"),
        "lang": ("郎粲", "郎粲，新科状元，今夜受邀赴宴。"),
        "zhu": ("朱铣", "朱铣，紫微郎，列席于韩公近旁。"),
        "chen": ("陈致雍", "陈致雍，太常博士。"),
        "lijiaming": ("李家明", "李家明，教坊副使，掌着席间的节奏。"),
        "liji": ("李姬", "李姬，席间弹奏琵琶的乐伎。"),
        "wangwushan": ("王屋山", "王屋山，今夜献舞的舞者。"),
        "shuya": ("舒雅", "舒雅，韩公门生，照应着席间宾客。"),
        "deming": ("德明", "德明和尚，今夜赴宴的方外客。"),
    }

label introduce_guest(tag):
    if not flag("introduced_" + tag):
        $ set_flag("introduced_" + tag)
        $ guest_name, guest_description = guest_profiles[tag]
        narrator_c "[guest_description]"
    return
