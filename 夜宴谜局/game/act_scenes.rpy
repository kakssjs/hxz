## 场景点触枢纽（v0.4 交互重做）
## 三幕的"选择要做的事"菜单改为宴会全景点触：
## - 透明热区：点人交谈、点物搜证，不显示黄色光点
## - 悬停显示名称与提示（tooltip）
## - 右上更漏 HUD，左下功能牌（视线网络），右下条件性的"前往下一幕"
## 交谈沿用宴会视频底层，人物从原位置向前。

image bg crowd = "images/backgrounds/crowd.jpg"

################################################################################
## 三幕枢纽画面
################################################################################

screen act1_scene():
    ## 第一幕 · 听乐（暖光）
    $ tt = GetTooltip()

    add Solid("#3a1c0830")

    use crowd_hotspots_act1
    use act_hud("第一幕 · 听乐")

    if store.ke_left <= 2:
        textbutton "前往观舞 →" action Jump("act2_start") style "hud_nav" xpos 0.97 ypos 0.92 xanchor 1.0

    use scene_tooltip(tt)


screen act2_scene():
    ## 第二幕 · 观舞（鼓声暖红）
    $ tt = GetTooltip()

    add Solid("#5a140838")

    use crowd_hotspots_act2
    use act_hud("第二幕 · 观舞")

    if store.ke_left <= 2:
        textbutton "前往暂歇 →" action Jump("act3_start") style "hud_nav" xpos 0.97 ypos 0.92 xanchor 1.0

    use scene_tooltip(tt)


screen act3_scene():
    ## 第三幕 · 暂歇（夜色转沉）
    $ tt = GetTooltip()

    add Solid("#121a2e40")

    use crowd_hotspots_act3
    use act_hud("第三幕 · 暂歇")

    if store.ke_left <= 2 or has_clue("miji_dizheng"):
        textbutton "前往清吹 →" action Jump("act4_start") style "hud_nav" xpos 0.97 ypos 0.92 xanchor 1.0

    use scene_tooltip(tt)


screen act4_scene():
    ## 第四幕 · 清吹（箫笛幽静，青灰调）
    $ tt = GetTooltip()

    add Solid("#18243848")

    use crowd_hotspots_act4
    use act_hud("第四幕 · 清吹")

    if store.ke_left <= 2 or has_clue("pinghou_zhiyu"):
        textbutton "前往散宴 →" action Jump("act5_start") style "hud_nav" xpos 0.97 ypos 0.92 xanchor 1.0

    use scene_tooltip(tt)


## 墨点呼吸：让场景"活"起来
transform dot_pulse:
    block:
        ease 1.3 alpha 0.7
        ease 1.3 alpha 1.0
        repeat

## 更漏告急时的红光脉冲
transform hud_urgent_pulse:
    block:
        ease 0.9 alpha 0.55
        ease 0.9 alpha 1.0
        repeat


################################################################################
## 热区（坐标基于新版宴会视频 1280x720 帧中的人物/陈设位置，对应 crowd.jpg）
################################################################################

## 通用墨点按钮（带呼吸动画）
screen dot(x, y, tip, jump_to, size=1.0):
    button:
        background None
        hover_background None
        padding (0, 0)
        xysize ((88 if "交谈" in tip or "询问" in tip else 48), (120 if "交谈" in tip or "询问" in tip else 44))
        xpos x ypos y xanchor 0.5 yanchor 0.5
        action Jump(jump_to)
        tooltip tip


screen crowd_hotspots_act1():
    ## —— 人物（坐标按新版宴会视频 2026-11-29 重新标定）——
    use dot(0.10, 0.55, "李姬｜点击交谈", "act1_liji")
    use dot(0.30, 0.42, "韩熙载｜点击交谈", "act1_hanxizai")
    use dot(0.62, 0.44, "郎粲｜点击交谈", "act1_langcan")
    use dot(0.665, 0.56, "朱铣｜点击交谈", "act1_zhuxian")
    use dot(0.46, 0.44, "陈致雍｜点击交谈", "act1_chenzhiyong")
    use dot(0.53, 0.44, "李家明｜点击交谈", "act1_lijiaming")
    use dot(0.69, 0.64, "王屋山｜点击交谈", "act1_wangwushan")
    use dot(0.36, 0.44, "舒雅｜点击交谈", "act1_shuya")
    ## 阿簪：领花（领过即消失）
    if not store.has_flower:
        use dot(0.10, 0.88, "阿簪｜领取辛夷花", "act1_flower", size=0.8)

    ## —— 物件（搜过即消失）——
    if not flag("seen_zuota"):
        use dot(0.575, 0.48, "坐榻（罗汉床）｜搜证 · 1 刻", "act1_obj_zuota", size=0.9)
    if not flag("seen_dengguayi"):
        use dot(0.475, 0.68, "灯挂椅｜搜证 · 1 刻", "act1_obj_dengguayi", size=0.9)
    if not flag("seen_pipa"):
        use dot(0.105, 0.70, "曲颈琵琶｜搜证 · 1 刻", "act1_obj_pipa", size=0.9)
    if not flag("seen_paiban"):
        use dot(0.43, 0.58, "檀木拍板｜搜证 · 1 刻", "act1_obj_paiban", size=0.9)
    if not flag("seen_pingfeng"):
        use dot(0.135, 0.36, "彩绘山水屏风｜搜证 · 1 刻", "act1_obj_pingfeng", size=0.9)
    if not flag("seen_chazhan"):
        use dot(0.545, 0.70, "宴饮长桌与矮几｜搜证 · 1 刻", "act1_obj_chazhan", size=0.9)
    if not flag("seen_jiegu"):
        use dot(0.80, 0.60, "红漆羯鼓（鼓架）｜搜证 · 1 刻", "act1_obj_jiegu", size=0.9)
    ## 内寝：反复张望有露相风险，标记不消失
    use dot(0.94, 0.40, "床榻与帷帐（内寝）｜张望 · 1 刻（勿连看）", "act1_obj_neiqin", size=0.9)

    ## 视线网络（不耗刻）—— 收纳进左上功能牌，不占场景
    use nav_plaque(0.03, 0.06, "视线网络（不耗刻）", "act1_vision")


screen crowd_hotspots_act2():
    ## —— 人物 ——
    use dot(0.30, 0.42, "韩熙载｜点击交谈", "act2_hanxizai")
    use dot(0.665, 0.56, "朱铣｜点击交谈", "act2_zhuxian")
    use dot(0.69, 0.64, "王屋山｜点击交谈", "act2_wangwushan")
    use dot(0.36, 0.44, "舒雅｜点击交谈", "act2_shuya")
    use dot(0.53, 0.44, "李家明｜点击交谈", "act2_lijiaming")
    if not store.deming_left:
        use dot(0.46, 0.44, "德明和尚｜点击交谈", "act2_deming")
    elif not flag("act2_deming_gone_noted"):
        use dot(0.46, 0.44, "德明已去｜查看空位", "act2_obj_deming_gone", size=0.8)

    ## —— 物件 ——
    if not flag("act2_seen_jiegu"):
        use dot(0.80, 0.60, "红漆羯鼓与鼓槌（韩公擂鼓）｜搜证 · 1 刻", "act2_obj_jiegu", size=0.9)
    if not flag("act2_seen_wuwu"):
        use dot(0.72, 0.66, "六幺舞步（王屋山）｜搜证 · 1 刻", "act2_obj_wuwu", size=0.9)
    if not flag("act2_seen_yizi"):
        use dot(0.475, 0.68, "靠背椅（列席者）｜观察 · 1 刻", "act2_obj_yizi", size=0.9)

    ## 视线网络（耗 1 刻）—— 收纳进左上功能牌，不占场景
    use nav_plaque(0.03, 0.06, "视线网络（1 刻）", "act2_vision")


screen crowd_hotspots_act3():
    ## —— 人物 ——
    use dot(0.665, 0.56, "朱铣｜点击交谈/观察", "act3_zhuxian")
    use dot(0.53, 0.44, "李家明｜点击交谈", "act3_lijiaming")
    use dot(0.36, 0.44, "舒雅｜点击交谈", "act3_shuya")
    use dot(0.30, 0.42, "韩熙载｜点击交谈", "act3_hanxizai")
    use dot(0.69, 0.64, "王屋山/李姬｜点击交谈", "act3_women")
    use dot(0.42, 0.50, "侍女｜询问", "act3_shinv", size=0.8)

    ## —— 物件 ——
    ## 帷帐/圆墩：反复有露相风险，标记不消失
    use dot(0.94, 0.40, "金花帷帐大床（内寝）｜查看 · 1 刻（勿连看）", "act3_obj_chuangta", size=0.9)
    if not flag("act3_seen_cha"):
        use dot(0.545, 0.70, "茶盏食几｜搜证 · 1 刻", "act3_obj_cha", size=0.9)
    if not flag("act3_seen_pingfeng"):
        use dot(0.135, 0.36, "彩绘山水屏风｜观察 · 1 刻", "act3_obj_pingfeng", size=0.9)
    use dot(0.46, 0.75, "竹编圆墩｜查看 · 1 刻（勿连看）", "act3_obj_yuandun", size=0.9)


screen crowd_hotspots_act4():
    ## —— 人物 ——
    use dot(0.665, 0.56, "朱铣｜点击交谈/观察", "act4_zhuxian")
    use dot(0.30, 0.42, "韩熙载｜点击交谈", "act4_hanxizai")
    use dot(0.36, 0.44, "舒雅｜点击交谈", "act4_shuya")
    use dot(0.53, 0.44, "李家明｜点击交谈", "act4_lijiaming")
    use dot(0.69, 0.64, "王屋山｜点击交谈", "act4_wangwushan")
    use dot(0.10, 0.55, "李姬｜点击交谈", "act4_liji")
    use dot(0.46, 0.44, "德明已去｜空位", "act4_obj_deming_gone", size=0.8)

    ## —— 物件 ——
    if not flag("act4_seen_yuebu"):
        use dot(0.545, 0.70, "笛与筹策（乐部）｜观察气口 · 1 刻", "act4_obj_yuebu", size=0.9)
    ## 屏风：可反复进入屏后（第 3 次起有巡场露相风险，舒雅混熟可挡）
    use dot(0.135, 0.36, "彩绘山水屏风｜屏后偷听 · 1 刻", "act4_obj_pinghou", size=0.9)


################################################################################
## HUD 与提示
################################################################################

screen act_hud(act_title):
    frame:
        style "hud_plaque"
        xpos 0.985 ypos 0.03 xanchor 1.0

        vbox:
            spacing 2

            text act_title:
                style "hud_act"

            if store.ke_left <= 3:
                text "更漏 · [ke_left] 刻" at hud_urgent_pulse style "hud_time_urgent"
            else:
                text "更漏 · [ke_left] 刻":
                    style "hud_time"

    ## 右上角更漏牌下方：回主菜单 / 退出游戏（探索时随时可离开）
    hbox:
        style_prefix "hud_sys"
        xpos 0.985 ypos 0.16 xanchor 1.0

        textbutton "☰ 主菜单" action MainMenu()
        textbutton "✕ 退出" action Quit(confirm=False)


style hud_time_urgent:
    size 24
    color "#e0524a"
    outlines [(1, "#000000aa", 0, 1)]

screen nav_plaque(x, y, caption, jump_to):
    textbutton caption action Jump(jump_to) style "hud_nav" xpos x ypos y xanchor 0.0 yanchor 0.5

screen scene_tooltip(tt):
    if tt is not None:
        text "[tt!t]":
            style "hud_tip"
            xpos 0.5 ypos 0.955 xanchor 0.5 yanchor 0.5

style hud_plaque:
    background Frame("gui/gm_panel.png", 28, 28, 28, 28)
    padding (16, 10, 16, 10)

style hud_act:
    size 15
    color "#9c8f72"

style hud_time:
    size 24
    color "#f2e4bb"
    outlines [(1, "#000000aa", 0, 1)]

style hud_tip:
    size 19
    color "#e5d8b8"
    text_align 0.5
    outlines [(2, "#14100bcc", 0, 1)]

style hud_nav is navigation_button
style hud_nav_text is navigation_button_text

style hud_nav:
    background Frame("gui/gm_panel.png", 28, 28, 28, 28)
    xpadding 16
    ypadding 8

style hud_nav_text:
    size 20
    idle_color "#d8c9a8"
    hover_color "#f6e7bd"

## 右上角系统按钮（主菜单/退出，位于更漏牌下方）：小巧低调，不遮挡画面
style hud_sys_button is button
style hud_sys_button_text is button_text

style hud_sys_button:
    background Frame("gui/gm_panel.png", 28, 28, 28, 28)
    xpadding 12
    ypadding 5
    left_margin 6

style hud_sys_button_text:
    size 17
    idle_color "#c4b48f"
    hover_color "#f6e7bd"
    outlines [(1, "#000000aa", 0, 1)]
