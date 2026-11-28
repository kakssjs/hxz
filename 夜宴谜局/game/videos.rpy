## 视频演出系统
## 视频来源见根目录素材与 素材对照表.md：
##   - entry.webm      ：18.mp4，《韩熙载夜宴图》原画渐变为宴会厅的"入画"动画（保留环境音）
##   - menu_bg.webm    ：1409ea...mp4，夜宴全景俯瞰（去音轨，主菜单循环背景）
##   - char_*.webm     ：0~12.mp4 编号角色动作渲染（去音轨，人物特写演出）
## 全部为 VP9 webm，桌面与网页版均可播放。

image black_overlay = Solid("#000000")

## 主菜单背景：5 秒循环
image mm_movie = Movie(
    play="videos/menu_bg.webm",
    loop=True,
    size=(1280, 720),
    start_image="gui/main_menu_still.jpg",
    image="gui/main_menu_still.jpg")

## 启动入画动画：播完后定格最后一帧（灯火通明的宴会厅），再淡入主菜单
image entry_movie = Movie(
    play="videos/entry.webm",
    loop=False,
    keep_last_frame=True,
    size=(1280, 720),
    start_image="gui/main_menu_still.jpg",
    image="gui/main_menu_still.jpg")

## 角色特写片段（对照 素材对照表.md 的人物↔编号映射，2/4/6/11 号经画面核对确认）
image clip_liji        = Movie(play="videos/char_0.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_langcan     = Movie(play="videos/char_1.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_han_rise    = Movie(play="videos/char_2.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_zhuxian     = Movie(play="videos/char_3.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_lijiaming   = Movie(play="videos/char_4.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_deming      = Movie(play="videos/char_5.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_han_sit     = Movie(play="videos/char_6.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_wuwu        = Movie(play="videos/char_7.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_langcan2    = Movie(play="videos/char_8.webm",  loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_han_tall    = Movie(play="videos/char_9.webm",  loop=False, keep_last_frame=True, size=(720, 1280),  start_image="black", image="black")
image clip_lijiaming2  = Movie(play="videos/char_10.webm", loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_deming2     = Movie(play="videos/char_11.webm", loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")
image clip_lijiaming3  = Movie(play="videos/char_12.webm", loop=False, keep_last_frame=True, size=(1280, 720), start_image="black", image="black")

## 特写片段的定位变换：zoomv 用于缩放（竖版视频用），yal 控制纵向位置
transform clip_fit(zoomv=1.0, yal=0.5):
    xalign 0.5
    yalign yal
    zoom zoomv

init python:
    def clip_caption(who, sub):
        """生成特写片段底部的人名条（深色字适配浅色视频背景）"""
        if sub:
            t = who + ("　" + sub if sub else "")
        else:
            t = who
        return Text(t, size=32, color="#31281d", text_align=0.5,
                    outlines=[(1, "#f5ecd8aa", 0, 0)])

## 入画动画期间的跳过提示（呼吸闪烁，避免玩家以为只是"一个视频"）
screen entry_hint():
    zorder 100

    text "点击任意位置跳过" at entry_hint_pulse:
        style "entry_hint_text"

transform entry_hint_pulse:
    alpha 0.35
    block:
        ease 1.2 alpha 0.9
        ease 1.2 alpha 0.35
        repeat

style entry_hint_text:
    size 18
    color "#e2d3ac"
    xalign 0.975
    yalign 0.955
    outlines [(2, "#000000cc", 1, 1)]

## 播放一段角色特写（黑场过渡 → 全屏视频 → 人名条 → 点击或到时退出）
label show_clip(clip_img, who, sub="", zoomv=1.0, yal=0.5, dur=4.5):
    window hide
    show black_overlay zorder 90 with Dissolve(0.35)
    show expression clip_img at clip_fit(zoomv=zoomv, yal=yal) zorder 91 with Dissolve(0.35)
    show expression clip_caption(who, sub) at Position(xalign=0.5, yalign=0.93) zorder 92 with dissolve
    pause dur
    hide black_overlay
    hide expression clip_img
    with Dissolve(0.4)
    window auto
    return

## 只播一次的版本（flagname 记录已播标记）
label show_clip_once(clip_img, who, sub="", zoomv=1.0, yal=0.5, dur=4.5, flagname=None):
    if flagname:
        if flag(flagname):
            return
        $ set_flag(flagname)
    call show_clip(clip_img, who=who, sub=sub, zoomv=zoomv, yal=yal, dur=dur)
    return

## 宴会全景是持续的视频底层；对话不换场景、不插入全屏人物特写。
image banquet_movie = Movie(
    play="videos/menu_bg.webm", loop=True, size=(1280, 720),
    start_image="images/backgrounds/crowd.jpg",
    image="images/backgrounds/crowd.jpg")
