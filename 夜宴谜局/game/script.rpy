## 游戏主入口
## 衔接顺序：主菜单（启动即显示）-> 点「开始夜宴」-> 入画动画（点击可跳过）-> 开场
##           -> 第一幕【听乐】 -> 第二幕【观舞】 -> 第三幕【暂歇】 -> 第四幕【清吹】 -> 第五幕【散宴】（三结局）
## 注意：不定义 splashscreen 的画面内容——启动直接进主菜单，避免开机先看 15 秒视频无法操作。

## 环境音：取自 18.mp4 宴会厅氛围声，启动后全程低音量循环（主菜单与游戏中连续）
label splashscreen:
    play music "audio/banquet_amb.ogg" loop volume 0.4 fadein 3.0
    scene expression "gui/ancient_painting.jpg"
    with Dissolve(0.5)
    pause 1.5
    return

label start:
    scene black
    with dissolve
    show entry_movie with Dissolve(0.8)
    show screen entry_hint
    pause 14.5
    hide screen entry_hint
    scene banquet_movie with Dissolve(0.8)
    narrator_c "你是顾画师，画院待诏。今夜奉命暗访韩府夜宴，一边作画，一边替朝廷辨认席间的暗探。"
    narrator_c "随行的只有阿簪——她不是席上的人，只负责在你耳边提个醒。"
    jump act1_start
