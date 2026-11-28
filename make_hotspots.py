# -*- coding: utf-8 -*-
"""生成场景点触标记：金色墨点（普通/悬停）"""
from PIL import Image, ImageDraw

OUT = r"D:\chatgpt\hxz\夜宴谜局\game\images\ui\\"
import os
os.makedirs(OUT, exist_ok=True)

S = 48
GOLD = (212, 175, 105)
GOLD_HI = (246, 224, 170)

def dot(path, color, ring_w, glow):
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    cx = S // 2
    # 外圈
    d.ellipse([cx - 16, cx - 16, cx + 16, cx + 16], outline=color + (230,), width=ring_w)
    if glow:
        d.ellipse([cx - 21, cx - 21, cx + 21, cx + 21], outline=color + (120,), width=2)
    # 中心墨点
    d.ellipse([cx - 7, cx - 7, cx + 7, cx + 7], fill=color + (240,))
    # 光晕
    if glow:
        d.ellipse([cx - 4, cx - 4, cx + 4, cx + 4], fill=(255, 240, 210, 220))
    img.save(path)

dot(OUT + "dot_idle.png", GOLD, 2, False)
dot(OUT + "dot_hover.png", GOLD_HI, 3, True)
print("hotspot dots saved")
