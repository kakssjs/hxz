## 幕间串场：阿簪以旁白身份总结上一幕、引出下一幕。
## azan_transition(-next, recap, tease) 在转场黑屏上显示阿簪立绘与旁白卡，点击继续。

## 串场卡动画：从左侧滑入，带轻微上浮
transform azan_bridge_tf:
    xpos 0.5 ypos 0.62 xanchor 0.5 yanchor 0.5
    alpha 0.0
    yoffset 30
    easein 0.5 alpha 1.0 yoffset 0

## 阿簪立绘入场：右下角步入
transform azan_bridge_azan:
    xalign 0.78 yalign 1.0
    alpha 0.0
    xoffset 120
    easein 0.6 alpha 1.0 xoffset 0

screen azan_bridge(next_label, recap, tease):
    zorder 200
    modal True

    ## 转场黑幕
    add Solid("#0a0805f2")

    ## 阿簪立于右下
    add "images/characters/azan.png" at azan_bridge_azan zoom 0.95

    ## 旁白卡：串场文案
    frame:
        at azan_bridge_tf
        style "azan_bridge_frame"

        vbox:
            spacing 8

            text "阿簪":
                style "azan_bridge_name"

            null height 2

            text recap:
                style "azan_bridge_recap"

            text tease:
                style "azan_bridge_tease"

            text "（轻点继续）":
                style "azan_bridge_hint"

    ## 点击或按键继续
    key "dismiss" action Jump(next_label)
    button:
        background None
        hover_background None
        xfill True
        yfill True
        action Jump(next_label)

style azan_bridge_frame is default:
    background Frame("gui/gm_panel.png", 28, 28, 28, 28)
    padding (30, 22, 30, 22)
    xsize 760

style azan_bridge_name is default:
    size 30
    color "#e7c987"
    outlines [(1, "#000000aa", 0, 1)]

style azan_bridge_recap is default:
    size 21
    color "#e5d8b8"
    line_spacing 8

style azan_bridge_tease is default:
    size 21
    color "#b9a97f"
    line_spacing 8
    top_margin 6

style azan_bridge_hint is default:
    size 15
    color "#7a7059"
    top_margin 10
    xalign 1.0

## 供各幕调用的串场 label：显示串场卡，玩家点击后跳转下一幕
label azan_transition(next_label, recap, tease):
    window hide
    call screen azan_bridge(next_label, recap, tease)
    return
