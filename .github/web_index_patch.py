# -*- coding: utf-8 -*-
"""CI 用：把 Ren'Py 网页模板换成夜宴谜局主题。
用法：python3 web_index_patch.py <renpy-sdk>/web <游戏项目目录>

web_build 总是从 SDK 模板重新生成 index.html，且命令行模式下
launcher 不会读取游戏根目录的 web-presplash.jpg（project.current 未指向游戏），
所以必须在构建前直接修补 SDK 模板：index.html 换配色、presplash 换图。
web-icon.png 不需要处理：构建从游戏项目根目录读取并生成全套 PWA 图标。"""
import io
import shutil
import sys
import os

web_tpl = sys.argv[1]
game_dir = sys.argv[2]

s = io.open(os.path.join(web_tpl, "index.html"), encoding="utf-8").read()

repl = [
    ('<title>Ren\'Py Web Game</title>', '<title>夜宴谜局</title>'),
    ('<meta name="theme-color" content="#000" />', '<meta name="theme-color" content="#14100b" />'),
    ('html {\n      background: #444;', 'html {\n      background: #14100b;'),
    ('#canvas {\n      background: #000;\n    }', '#canvas {\n      background: #14100b;\n    }'),
    ('#statusDiv, #inputDiv {\n      background: rgba(0, 0, 0, 0.75);',
     '#statusDiv, #inputDiv {\n      background: rgba(20, 16, 11, 0.92);\n      border: 1px solid rgba(201, 164, 92, 0.45);'),
    ('#statusTextDiv {\n      overflow: auto;\n      max-height: 40vh;\n      color: #ccc;',
     '#statusTextDiv {\n      overflow: auto;\n      max-height: 40vh;\n      color: #d8c9a8;'),
    ('#statusProgress {\n      display: none;\n      width: 100%;\n    }',
     '#statusProgress {\n      display: none;\n      width: 100%;\n      height: 8px;\n      -webkit-appearance: none;\n      appearance: none;\n      border: 1px solid rgba(201, 164, 92, 0.5);\n      background: #241a10;\n    }\n'
     '    #statusProgress::-webkit-progress-bar {\n      background: #241a10;\n    }\n'
     '    #statusProgress::-webkit-progress-value {\n      background: #c9a45c;\n    }\n'
     '    #statusProgress::-moz-progress-bar {\n      background: #c9a45c;\n    }'),
    ('#inputPrompt {\n      color: #eee;', '#inputPrompt {\n      color: #d8c9a8;'),
    ('#inputText {\n      width: 100%;\n      font-size: 175%;\n      padding: 5px;\n      background: inherit;\n      color: #eee;\n    }',
     '#inputText {\n      width: 100%;\n      font-size: 175%;\n      padding: 5px;\n      background: inherit;\n      color: #f0e2bd;\n    }'),
    ('#ContextButton {\n      text-decoration: none;\n      color: lightgrey;',
     '#ContextButton {\n      text-decoration: none;\n      color: #d8c9a8;'),
    ('#ContextMenu a {\n      text-decoration: none;\n      color: lightgrey;\n      background: #444;\n      height: 48px;\n      width: 250px;\n      border-radius: 5px;\n      border: 1px solid lightgrey;',
     '#ContextMenu a {\n      text-decoration: none;\n      color: #d8c9a8;\n      background: #241a10;\n      height: 48px;\n      width: 250px;\n      border-radius: 5px;\n      border: 1px solid rgba(201, 164, 92, 0.6);'),
    ('#ContextMenu a:hover {\n      text-decoration: none;\n      background: #666666;\n      color: #ffffff\n    }',
     '#ContextMenu a:hover {\n      text-decoration: none;\n      background: #3a2610;\n      color: #f4e3b6\n    }'),
]

miss = 0
for old, new in repl:
    if new in s:
        continue  # 已是目标值（幂等重跑）
    if old not in s:
        print("[MISS]", old[:60].replace("\n", "\\n"))
        miss += 1
        continue
    s = s.replace(old, new)

io.open(os.path.join(web_tpl, "index.html"), "w", encoding="utf-8", newline="\n").write(s)
print("index.html patched, missing:", miss)

# 用游戏的加载页主视觉替换模板默认图（紫色 Ren'Py 图）
game_presplash = os.path.join(game_dir, "web-presplash.jpg")
if os.path.exists(game_presplash):
    shutil.copy(game_presplash, os.path.join(web_tpl, "web-presplash.jpg"))
    print("presplash replaced")
else:
    print("[WARN] game web-presplash.jpg not found:", game_presplash)

if miss:
    sys.exit(1)
