## 游戏主入口
## 衔接顺序：主菜单（启动即显示）-> 点「开始夜宴」-> 入画动画（点击可跳过）-> 开场 -> 第一幕 -> 第二幕 -> 第三幕 -> （第四幕待第四/五幕台词定稿后再接）
## 注意：不定义 splashscreen——启动直接进主菜单，避免开机先看 15 秒视频无法操作。

label start:
    scene black
    with dissolve
    show entry_movie with Dissolve(0.8)
    show screen entry_hint
    pause 14.5
    hide screen entry_hint
    hide entry_movie with Dissolve(0.8)
    narrator_c "你是顾画师，画院待诏。今夜奉命暗访韩府夜宴，一边作画，一边替朝廷辨认席间的暗探。"
    narrator_c "随行的只有阿簪——她不是席上的人，只负责在你耳边提个醒。"
    jump act1_start

## 第四幕【清吹】与第五幕【散宴】剧本尚未定稿（见 工作大纲.md 第五、六节的提案细纲）
## 定稿后在此替换为正式内容，当前先给一个过场占位，避免原型在第三幕后直接崩溃
label act4_start:
    scene bg exposed
    centered "{color=#d8c9a8}第四幕【清吹】、第五幕【散宴】剧本待编剧定稿后补全{/color}\n{size=-6}（当前原型到第三幕结束）{/size}"
    pause 2.0
    return
