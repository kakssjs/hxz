## 游戏基本选项

define config.name = _("夜宴谜局")
define gui.show_name = True
define config.version = "0.2"

define gui.about = _("改编自《韩熙载夜宴图》的互动推理叙事游戏。\n\n当前版本包含第一至第三幕，第四、五幕正在创作中。\n\n玩法节奏参考《火影忍者》手游“赤夜前夕”关卡，仅借鉴机制，不使用其人物、台词与美术。")

define build.name = "yeyan_miju"

define config.has_sound = True
define config.has_music = True
define config.has_voice = False

define config.enter_transition = dissolve
define config.exit_transition = dissolve
define config.after_load_transition = None
define config.end_game_transition = None

define config.window = "auto"
define config.window_show_transition = Dissolve(.2)
define config.window_hide_transition = Dissolve(.2)

default preferences.text_cps = 0
default preferences.afm_time = 15

## 界面默认使用简体中文翻译（模板字符串经 tl/schinese 显示为中文）
define config.language = "schinese"
define config.save_directory = "yeyan_miju-0.1"
define config.window_icon = "gui/window_icon.png"

init python:
    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
